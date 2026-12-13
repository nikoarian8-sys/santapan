/**
 * Santapan — backend (Google Apps Script)
 *
 * Tiga database di Google Sheets:
 *   1. DB Harga : Bahan, Harga_Terkini, Harga_Log, Sumber_Harga, Log_Update
 *   2. DB Menu  : Menu
 *   3. DB Resep : Resep_Bahan, Resep_Langkah, Varian
 *
 * Fungsi yang dijalankan manual (sekali):
 *   setupDatabases()      -> membuat 3 Sheet dari data/seed.json, menyimpan ID-nya
 *   installWeeklyTrigger()-> update harga tiap Senin 06.00 WIB
 *   syncFromSeed()        -> ambil resep & bahan baru dari GitHub tanpa mengubah harga/riwayat
 * Otomatis:
 *   updatePrices()        -> ambil harga Panel Harga Bapanas + Info Pangan Jakarta
 *   doGet(e)              -> Web App: ?action=db (semua data) | ?action=harga | ?action=status
 */

const SEED_URL_DEFAULT = 'https://raw.githubusercontent.com/nikoarian8-sys/santapan/main/data/seed.json';
const CACHE_KEY = 'ms_db_v1';
const CACHE_SECONDS = 1800;
const MAX_CHANGE = 0.35; // perubahan harga > 35% minggu ke minggu ditahan untuk dicek manual

const SCHEMA = {
  DB_HARGA: {
    title: 'Santapan - DB Harga',
    tabs: {
      Bahan: ['id', 'nama', 'kategori', 'kategori_nama', 'satuan_beli', 'satuan', 'kkal_100g', 'tag', 'aktif'],
      Harga_Terkini: ['bahan_id', 'nama', 'harga_per_kg', 'tanggal', 'sumber', 'metode'],
      Harga_Log: ['tanggal', 'bahan_id', 'harga_per_kg', 'sumber', 'kode', 'nilai_asli', 'status', 'catatan'],
      Sumber_Harga: ['bahan_id', 'sumber', 'kode', 'nama_di_sumber', 'faktor', 'prioritas'],
      Log_Update: ['waktu', 'bapanas', 'ipj', 'diperbarui', 'ditahan', 'gagal', 'catatan']
    }
  },
  DB_MENU: {
    title: 'Santapan - DB Menu',
    tabs: { Menu: ['id', 'nama', 'jenis', 'masakan', 'waktu_makan', 'alat', 'menit', 'pakai_nasi', 'catatan', 'aktif'] }
  },
  DB_RESEP: {
    title: 'Santapan - DB Resep',
    tabs: {
      Resep_Bahan: ['resep_id', 'urut', 'kelompok', 'bahan_id', 'gram_per_porsi', 'catatan', 'opsional'],
      Resep_Langkah: ['resep_id', 'urut', 'langkah', 'menit', 'api'],
      Varian: ['resep_id', 'varian_id', 'nama', 'ganti', 'teks', 'menit', 'catatan', 'aktif']
    }
  }
};

/* ============ SETUP ============ */

function setupDatabases() {
  const props = PropertiesService.getScriptProperties();
  const url = props.getProperty('SEED_URL') || SEED_URL_DEFAULT;
  const res = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('Seed tidak bisa diambil dari ' + url + ' (HTTP ' + res.getResponseCode() + ')');
  const seed = JSON.parse(res.getContentText());

  const names = {};
  (seed.bahan || []).forEach(b => names[b.id] = b.nama);
  const data = {
    Bahan: seed.bahan,
    Harga_Terkini: (seed.harga || []).map(h => Object.assign({ nama: names[h.bahan_id] || '' }, h)),
    Harga_Log: (seed.harga || []).map(h => ({ tanggal: h.tanggal, bahan_id: h.bahan_id, harga_per_kg: h.harga_per_kg, sumber: h.sumber, kode: '', nilai_asli: '', status: 'seed', catatan: '' })),
    Sumber_Harga: seed.sumber_harga,
    Log_Update: [],
    Menu: seed.menu,
    Resep_Bahan: seed.resep_bahan,
    Resep_Langkah: seed.resep_langkah,
    Varian: seed.varian || []
  };

  let folder = null;
  const folderId = props.getProperty('FOLDER_ID');
  if (folderId) { try { folder = DriveApp.getFolderById(folderId); } catch (e) { folder = null; } }
  if (!folder) { folder = DriveApp.createFolder('Santapan'); props.setProperty('FOLDER_ID', folder.getId()); }

  Object.keys(SCHEMA).forEach(key => {
    const def = SCHEMA[key];
    let ss = null;
    const existing = props.getProperty(key);
    if (existing) { try { ss = SpreadsheetApp.openById(existing); } catch (e) { ss = null; } }
    if (!ss) {
      ss = SpreadsheetApp.create(def.title);
      DriveApp.getFileById(ss.getId()).moveTo(folder);
      props.setProperty(key, ss.getId());
    }
    Object.keys(def.tabs).forEach((tab, i) => {
      let sh = ss.getSheetByName(tab);
      if (!sh) sh = i === 0 && ss.getSheets().length === 1 && ss.getSheets()[0].getLastRow() === 0 ? ss.getSheets()[0].setName(tab) : ss.insertSheet(tab);
      writeTable_(sh, def.tabs[tab], data[tab] || []);
    });
  });
  clearCache();
  Logger.log('Selesai. DB Harga: %s | DB Menu: %s | DB Resep: %s',
    sheetUrl_(props.getProperty('DB_HARGA')), sheetUrl_(props.getProperty('DB_MENU')), sheetUrl_(props.getProperty('DB_RESEP')));
}

function writeTable_(sh, headers, rows) {
  sh.clear();
  const values = [headers].concat(rows.map(r => headers.map(h => r[h] === undefined || r[h] === null ? '' : r[h])));
  sh.getRange(1, 1, values.length, headers.length).setValues(values);
  sh.setFrozenRows(1);
  sh.getRange(1, 1, 1, headers.length).setFontWeight('bold').setBackground('#e9f2e1');
  // kolom teks yang bisa terbaca sebagai angka/tanggal dipaksa jadi teks
  ['id', 'bahan_id', 'resep_id', 'kode', 'tag', 'masakan', 'waktu_makan', 'alat', 'tanggal'].forEach(h => {
    const c = headers.indexOf(h);
    if (c >= 0 && values.length > 1) sh.getRange(2, c + 1, values.length - 1, 1).setNumberFormat('@');
  });
  sh.autoResizeColumns(1, Math.min(headers.length, 6));
}

function installWeeklyTrigger() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'updatePrices').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('updatePrices').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(6).create();
  Logger.log('Trigger mingguan terpasang: Senin 06.00 (zona waktu proyek).');
}

/**
 * Perbarui resep dari data/seed.json di GitHub.
 * - Menu, Resep_Bahan, Resep_Langkah: ditimpa penuh dari seed (resep dikelola di repo).
 * - Bahan, Harga_Terkini, Sumber_Harga: hanya baris BARU yang ditambahkan; harga & riwayat yang ada tidak diubah.
 */
function syncFromSeed() {
  const props = PropertiesService.getScriptProperties();
  const url = props.getProperty('SEED_URL') || SEED_URL_DEFAULT;
  const res = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('Seed tidak bisa diambil (HTTP ' + res.getResponseCode() + ')');
  const seed = JSON.parse(res.getContentText());
  const m = open_('DB_MENU'), r = open_('DB_RESEP'), h = open_('DB_HARGA');
  writeTable_(m.getSheetByName('Menu') || m.insertSheet('Menu'), SCHEMA.DB_MENU.tabs.Menu, seed.menu);
  writeTable_(r.getSheetByName('Resep_Bahan') || r.insertSheet('Resep_Bahan'), SCHEMA.DB_RESEP.tabs.Resep_Bahan, seed.resep_bahan);
  writeTable_(r.getSheetByName('Resep_Langkah') || r.insertSheet('Resep_Langkah'), SCHEMA.DB_RESEP.tabs.Resep_Langkah, seed.resep_langkah);
  writeTable_(r.getSheetByName('Varian') || r.insertSheet('Varian'), SCHEMA.DB_RESEP.tabs.Varian, seed.varian || []);

  const names = {}; seed.bahan.forEach(b => names[b.id] = b.nama);
  const added = {
    Bahan: appendNew_(h.getSheetByName('Bahan'), SCHEMA.DB_HARGA.tabs.Bahan, seed.bahan, x => x.id),
    Harga_Terkini: appendNew_(h.getSheetByName('Harga_Terkini'), SCHEMA.DB_HARGA.tabs.Harga_Terkini,
      seed.harga.map(x => Object.assign({ nama: names[x.bahan_id] || '' }, x)), x => x.bahan_id),
    Sumber_Harga: appendNew_(h.getSheetByName('Sumber_Harga'), SCHEMA.DB_HARGA.tabs.Sumber_Harga, seed.sumber_harga,
      x => x.bahan_id + '|' + x.sumber + '|' + x.kode)
  };
  clearCache();
  Logger.log('Resep: %s menu, %s baris bahan, %s langkah. Baru ditambahkan: %s', seed.menu.length, seed.resep_bahan.length,
    seed.resep_langkah.length, JSON.stringify(added));
}

function appendNew_(sh, headers, rows, keyFn) {
  const have = new Set(readTable_(sh).map(x => String(keyFn(x))));
  const fresh = rows.filter(x => !have.has(String(keyFn(x))));
  if (!fresh.length) return 0;
  const head = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(String);
  const vals = fresh.map(x => head.map(k => x[k] === undefined || x[k] === null ? '' : x[k]));
  const start = sh.getLastRow() + 1;
  sh.getRange(start, 1, vals.length, head.length).setNumberFormat('@').setValues(vals.map(r => r.map(String)));
  ['harga_per_kg', 'satuan_beli', 'kkal_100g', 'aktif', 'faktor', 'prioritas'].forEach(k => {
    const c = head.indexOf(k); if (c >= 0) sh.getRange(start, c + 1, vals.length, 1).setNumberFormat('0.##').setValues(vals.map(r => [r[c] === '' ? '' : Number(r[c])]));
  });
  return fresh.length;
}

/* ============ UPDATE HARGA MINGGUAN ============ */

function fetchBapanas_() {
  // Panel Harga Badan Pangan Nasional, DKI Jakarta (province_id=11), tingkat konsumen (level_harga_id=3)
  const url = 'https://api-panelhargav2.badanpangan.go.id/api/front/harga-pangan-informasi?province_id=11&city_id=&level_harga_id=3';
  const r = UrlFetchApp.fetch(url, { muteHttpExceptions: true, headers: { Accept: 'application/json', Referer: 'https://panelharga.badanpangan.go.id/' } });
  if (r.getResponseCode() !== 200) throw new Error('Bapanas HTTP ' + r.getResponseCode());
  const j = JSON.parse(r.getContentText());
  const out = {};
  (j.data || []).forEach(x => { const v = +x.today || +x.yesterday || 0; if (v > 0) out[String(x.id)] = { v: v, name: x.name, unit: x.satuan }; });
  return out;
}

function fetchIPJ_() {
  // Info Pangan Jakarta, rata-rata 44 pasar
  const url = 'https://infopangan.jakarta.go.id/api2/v1/public/master-data/commodities?date=';
  const r = UrlFetchApp.fetch(url, { muteHttpExceptions: true, headers: { Accept: 'application/json', Referer: 'https://infopangan.jakarta.go.id/' } });
  if (r.getResponseCode() !== 200) throw new Error('IPJ HTTP ' + r.getResponseCode());
  const j = JSON.parse(r.getContentText());
  const list = (j.data && j.data.data) || [];
  const out = {};
  list.forEach(x => { const v = +x.newest_price || +x.avg_price || 0; if (v > 0) out[String(x.commodity_id)] = { v: v, name: x.name, unit: x.unit, date: x.newest_price_date }; });
  return out;
}

/** Murni (tanpa akses Sheet) agar mudah diuji: hitung harga baru per bahan. */
function computePrices(sources, mapping, current, today) {
  const byBahan = {};
  mapping.slice().sort((a, b) => (+a.prioritas) - (+b.prioritas)).forEach(m => (byBahan[m.bahan_id] = byBahan[m.bahan_id] || []).push(m));
  const result = {}, held = [], failed = [];
  const tryOne = (bid, maps) => {
    for (const m of maps) {
      let v = null, src = '';
      if (m.sumber === 'turunan') { if (result[m.kode]) { v = result[m.kode].harga * +m.faktor; src = 'Turunan dari ' + m.kode; } }
      else if (sources[m.sumber] && sources[m.sumber][String(m.kode)]) { v = sources[m.sumber][String(m.kode)].v * +m.faktor; src = m.sumber === 'bapanas' ? 'Panel Harga Bapanas (DKI, konsumen)' : 'Info Pangan Jakarta'; }
      if (v) return { harga: Math.round(v), sumber: src, kode: m.sumber + ':' + m.kode, asli: v / +m.faktor };
    }
    return null;
  };
  // sumber langsung dulu, turunan sesudahnya
  const ids = Object.keys(byBahan).sort((a, b) => (byBahan[a][0].sumber === 'turunan') - (byBahan[b][0].sumber === 'turunan'));
  ids.forEach(bid => {
    const r = tryOne(bid, byBahan[bid]);
    if (!r) { failed.push(bid); return; }
    const old = current[bid];
    if (old && Math.abs(r.harga - old) / old > MAX_CHANGE) { held.push(Object.assign({ bahan_id: bid, lama: old }, r)); return; }
    result[bid] = r;
  });
  return { result: result, held: held, failed: failed, today: today };
}

function updatePrices() {
  const props = PropertiesService.getScriptProperties();
  const ss = SpreadsheetApp.openById(props.getProperty('DB_HARGA'));
  const today = Utilities.formatDate(new Date(), 'Asia/Jakarta', 'yyyy-MM-dd');
  const sources = {}, notes = [];
  try { sources.bapanas = fetchBapanas_(); } catch (e) { notes.push('Bapanas gagal: ' + e.message); }
  try { sources.ipj = fetchIPJ_(); } catch (e) { notes.push('IPJ gagal: ' + e.message); }

  const mapping = readTable_(ss.getSheetByName('Sumber_Harga'));
  const curSh = ss.getSheetByName('Harga_Terkini');
  const cur = readTable_(curSh);
  const current = {}; cur.forEach(r => current[r.bahan_id] = +r.harga_per_kg);

  const out = computePrices(sources, mapping, current, today);
  const log = ss.getSheetByName('Harga_Log');
  const logRows = [];
  Object.keys(out.result).forEach(bid => { const r = out.result[bid]; logRows.push([today, bid, r.harga, r.sumber, r.kode, r.asli, 'ok', '']); });
  out.held.forEach(r => logRows.push([today, r.bahan_id, r.harga, r.sumber, r.kode, r.asli, 'ditahan', 'berubah > ' + (MAX_CHANGE * 100) + '% dari ' + r.lama]));
  if (logRows.length) log.getRange(log.getLastRow() + 1, 1, logRows.length, logRows[0].length).setValues(logRows);

  // tulis ke Harga_Terkini (hanya baris yang berhasil)
  const head = curSh.getRange(1, 1, 1, curSh.getLastColumn()).getValues()[0];
  const col = n => head.indexOf(n);
  const vals = curSh.getRange(2, 1, curSh.getLastRow() - 1, head.length).getValues();
  vals.forEach(row => {
    const r = out.result[row[col('bahan_id')]];
    if (!r) return;
    row[col('harga_per_kg')] = r.harga; row[col('tanggal')] = today; row[col('sumber')] = r.sumber; row[col('metode')] = 'otomatis';
  });
  curSh.getRange(2, 1, vals.length, head.length).setValues(vals);

  const lu = ss.getSheetByName('Log_Update');
  lu.appendRow([new Date(), Object.keys(sources.bapanas || {}).length, Object.keys(sources.ipj || {}).length,
    Object.keys(out.result).length, out.held.length, out.failed.join(', '), notes.join(' | ')]);
  clearCache();
}

/* ============ STATISTIK & MASUKAN ============
   Aplikasi mengirim POST (text/plain JSON). Disimpan di Sheet "Santapan" (yang memuat script ini):
   tab "Statistik" untuk event pemakaian anonim, tab "Masukan" untuk masukan pengguna. */
const STAT_HEAD = ['waktu', 'uid', 'sesi', 'event', 'perangkat', 'app_terpasang', 'referrer', 'data'];
const FB_HEAD = ['waktu', 'uid', 'nilai', 'pesan', 'kontak', 'perangkat', 'rencana', 'status'];

function doPost(e) {
  try {
    const o = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    const ss = SpreadsheetApp.getActive();
    const lock = LockService.getScriptLock(); lock.waitLock(5000);
    try {
      if (o.type === 'fb') {
        const sh = tab_(ss, 'Masukan', FB_HEAD);
        sh.appendRow([new Date(), cut_(o.uid, 20), +o.rating || '', cut_(o.pesan, 2000), cut_(o.kontak, 120), cut_(o.ua, 10), cut_(o.data, 500), 'baru']);
      } else {
        const sh = tab_(ss, 'Statistik', STAT_HEAD);
        sh.appendRow([new Date(), cut_(o.uid, 20), cut_(o.sid, 12), cut_(o.ev, 30), cut_(o.ua, 10), o.standalone ? 1 : 0, cut_(o.ref, 80), cut_(o.data, 500)]);
      }
    } finally { lock.releaseLock(); }
  } catch (err) { /* abaikan: statistik tidak boleh mengganggu aplikasi */ }
  return ContentService.createTextOutput('ok');
}

function tab_(ss, name, head) {
  let sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(head); sh.setFrozenRows(1); sh.getRange(1, 1, 1, head.length).setFontWeight('bold'); }
  return sh;
}
const cut_ = (v, n) => String(v == null ? '' : v).slice(0, n).replace(/^[=+\-@]/, "'$&");

/** Ringkasan cepat: jalankan manual untuk melihat angka minggu ini di log. */
function ringkasStatistik() {
  const rows = readTable_(SpreadsheetApp.getActive().getSheetByName('Statistik'));
  const since = Date.now() - 7 * 864e5, w = rows.filter(r => new Date(r.waktu).getTime() >= since);
  const users = new Set(w.map(r => r.uid)), ev = {};
  w.forEach(r => ev[r.event] = (ev[r.event] || 0) + 1);
  Logger.log('7 hari terakhir: %s pengunjung unik, %s event', users.size, w.length);
  Logger.log(JSON.stringify(ev, null, 1));
}

/* ============ WEB APP ============ */

function doGet(e) {
  const action = (e && e.parameter && e.parameter.action) || 'db';
  let body;
  try {
    if (action === 'status') body = statusInfo_();
    else if (action === 'harga') body = { harga: readTable_(open_('DB_HARGA').getSheetByName('Harga_Terkini')) };
    else body = getDB_();
  } catch (err) { body = { error: String(err && err.message || err) }; }
  return ContentService.createTextOutput(JSON.stringify(body)).setMimeType(ContentService.MimeType.JSON);
}

function getDB_() {
  const cache = CacheService.getScriptCache();
  const n = +cache.get(CACHE_KEY + '_n');
  if (n) {
    const parts = cache.getAll(Array.from({ length: n }, (_, i) => CACHE_KEY + '_' + i));
    const txt = Array.from({ length: n }, (_, i) => parts[CACHE_KEY + '_' + i]).join('');
    if (txt && Object.keys(parts).length === n) return JSON.parse(txt);
  }
  const h = open_('DB_HARGA'), m = open_('DB_MENU'), r = open_('DB_RESEP');
  const db = {
    meta: { versi: Utilities.formatDate(new Date(), 'Asia/Jakarta', "yyyy-MM-dd'T'HH:mm"), wilayah: 'DKI Jakarta' },
    bahan: readTable_(h.getSheetByName('Bahan')),
    harga: readTable_(h.getSheetByName('Harga_Terkini')),
    sumber_harga: readTable_(h.getSheetByName('Sumber_Harga')),
    menu: readTable_(m.getSheetByName('Menu')),
    resep_bahan: readTable_(r.getSheetByName('Resep_Bahan')),
    resep_langkah: readTable_(r.getSheetByName('Resep_Langkah')),
    varian: readTable_(r.getSheetByName('Varian'))
  };
  const txt = JSON.stringify(db), size = 90000, chunks = {};
  const count = Math.ceil(txt.length / size);
  for (let i = 0; i < count; i++) chunks[CACHE_KEY + '_' + i] = txt.slice(i * size, (i + 1) * size);
  chunks[CACHE_KEY + '_n'] = String(count);
  try { cache.putAll(chunks, CACHE_SECONDS); } catch (e) { /* cache penuh: abaikan */ }
  return db;
}

function statusInfo_() {
  const h = open_('DB_HARGA');
  const lu = readTable_(h.getSheetByName('Log_Update'));
  const harga = readTable_(h.getSheetByName('Harga_Terkini'));
  const now = Date.now();
  const stale = harga.filter(x => x.tanggal && now - Date.parse(x.tanggal) > 35 * 864e5).map(x => x.nama || x.bahan_id);
  return { update_terakhir: lu[lu.length - 1] || null, harga_perlu_dicek: stale };
}

function clearCache() {
  const c = CacheService.getScriptCache();
  const n = +c.get(CACHE_KEY + '_n') || 0;
  c.removeAll([CACHE_KEY + '_n'].concat(Array.from({ length: n }, (_, i) => CACHE_KEY + '_' + i)));
}

/* ============ UTIL ============ */

function open_(key) {
  const id = PropertiesService.getScriptProperties().getProperty(key);
  if (!id) throw new Error(key + ' belum dibuat. Jalankan setupDatabases() dulu.');
  return SpreadsheetApp.openById(id);
}

function readTable_(sh) {
  if (!sh || sh.getLastRow() < 2) return [];
  const v = sh.getRange(1, 1, sh.getLastRow(), sh.getLastColumn()).getValues();
  const head = v.shift().map(String);
  return v.filter(r => r.some(c => c !== '')).map(r => {
    const o = {};
    head.forEach((h, i) => { let c = r[i]; if (c instanceof Date) c = Utilities.formatDate(c, 'Asia/Jakarta', 'yyyy-MM-dd'); o[h] = c; });
    return o;
  });
}

function sheetUrl_(id) { return id ? 'https://docs.google.com/spreadsheets/d/' + id : '-'; }
