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

/* ============ DASHBOARD KEBIASAAN PENGGUNA ============
   buatDashboard() membaca tab "Statistik" dan menulis ringkasan ke tab "Dashboard".
   Jalankan pasangDashboard() sekali: membuat pemicu harian (06:45 WIB) dan langsung mengisi dashboard. */
function pasangDashboard() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'buatDashboard').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('buatDashboard').timeBased().everyDays(1).atHour(6).nearMinute(45).inTimezone('Asia/Jakarta').create();
  buatDashboard();
}

function buatDashboard() {
  const ss = SpreadsheetApp.getActive(), src = ss.getSheetByName('Statistik');
  const tz = 'Asia/Jakarta', now = new Date(), D = 864e5;
  const rows = [];
  if (src && src.getLastRow() > 1) {
    src.getRange(2, 1, src.getLastRow() - 1, 8).getValues().forEach(r => {
      const t = r[0] instanceof Date ? r[0] : new Date(r[0]); if (isNaN(t)) return;
      let d = {}; try { d = r[7] ? JSON.parse(r[7]) : {}; } catch (e) {}
      rows.push({ t, uid: String(r[1]), ev: String(r[3]), dev: String(r[4]), app: +r[5] || 0, ref: String(r[6] || ''), d });
    });
  }
  const win = days => rows.filter(r => now - r.t <= days * D);
  const uniq = (rs, ev) => new Set(rs.filter(r => !ev || r.ev === ev).map(r => r.uid)).size;
  const pct = (a, b) => b ? Math.round(a / b * 100) + '%' : '-';
  const top = (rs, f, n) => { const c = {}; rs.forEach(r => [].concat(f(r) || []).forEach(k => { if (k !== '' && k != null) c[k] = (c[k] || 0) + 1; })); return Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, n || 10); };
  const out = [];
  const sec = t => { out.push(['', '']); out.push([t, '']); };
  const kv = (a, b) => out.push([a, b]);
  out.push(['Dashboard Santapan', 'diperbarui ' + Utilities.formatDate(now, tz, 'dd MMM yyyy HH:mm') + ' WIB']);

  [[7, '7 hari terakhir'], [28, '28 hari terakhir']].forEach(([n, lab]) => {
    const w = win(n), open = w.filter(r => r.ev === 'buka'), vis = new Set(open.map(r => r.uid));
    const ret = new Set(open.filter(r => (+r.d.kunjungan_ke || 1) > 1).map(r => r.uid));
    const planners = new Set(w.filter(r => r.ev === 'plan').map(r => r.uid));
    const web = new Set(w.filter(r => r.ev === 'halaman_resep').map(r => r.uid));
    sec('Ringkasan · ' + lab);
    kv('Pengunjung aplikasi (unik)', vis.size);
    kv('Pengunjung kembali', ret.size + ' (' + pct(ret.size, vis.size) + ')');
    kv('Rencana dibuat', w.filter(r => r.ev === 'plan').length);
    kv('Pengunjung yang membuat rencana', planners.size + ' (' + pct([...vis].filter(u => planners.has(u)).length, vis.size) + ')');
    kv('Rencana dibagikan (gambar/tautan)', w.filter(r => r.ev === 'shimg' || r.ev === 'tautan').length);
    kv('Belanja dikirim ke WhatsApp / disalin', w.filter(r => r.ev === 'wa').length + ' / ' + w.filter(r => r.ev === 'salin').length);
    kv('Pakai dari layar utama HP (terpasang)', pct(new Set(open.filter(r => r.app).map(r => r.uid)).size, vis.size));
    kv('Pengunjung halaman resep (unik)', web.size);
    kv('… lalu membuat rencana', [...web].filter(u => planners.has(u)).length);
    kv('Pengguna yang mencentang daftar belanja', uniq(w, 'centang_belanja'));
  });

  const w = win(28);
  sec('Corong pertanyaan · 28 hari (pengguna unik)');
  kv('Buka aplikasi', uniq(w, 'buka'));
  kv('Mulai susun menu', uniq(w, 'start'));
  ['Penghuni', 'Jadwal', 'Alat masak', 'Pola makan & alergi', 'Gaya masakan', 'Kalori', 'Tidak suka', 'Stok dapur', 'Budget']
    .forEach((nm, i) => kv('Langkah ' + (i + 1) + ' · ' + nm, uniq(w, 'step' + (i + 1))));
  kv('Rencana jadi', uniq(w, 'plan'));

  const plans = w.filter(r => r.ev === 'plan');
  const split = v => String(v || '').split('|').filter(String);
  sec('Pilihan saat menyusun · 28 hari (jumlah rencana)');
  kv('Gaya masakan terpopuler', top(plans, r => split(r.d.gaya), 8).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Pola makan', top(plans, r => split(r.d.diet).length ? split(r.d.diet) : 'bebas', 6).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Alergi', top(plans, r => split(r.d.alergi), 6).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Penghuni (dewasa+anak)', top(plans, r => r.d.orang, 6).map(e => e[0] + ': ' + e[1]).join(', ') || '-');
  const bud = r => { const b = +r.d.budget || 0; return !b ? 'tanpa' : b < 300000 ? '< 300rb' : b < 500000 ? '300–500rb' : b < 800000 ? '500–800rb' : b < 1200000 ? '800rb–1,2jt' : '> 1,2jt'; };
  kv('Budget mingguan', top(plans, bud, 6).map(e => e[0] + ': ' + e[1]).join(', ') || '-');
  kv('Lama rencana (hari)', top(plans, r => r.d.hari, 4).map(e => e[0] + ' hari: ' + e[1]).join(', ') || '-');
  kv('Dengan bayi (MPASI) / Mode Ramadan', pct(plans.filter(r => r.d.bayi).length, plans.length) + ' / ' + pct(plans.filter(r => +r.d.ramadan).length, plans.length));
  kv('Rencana dengan slot kosong', pct(plans.filter(r => +r.d.kosong > 0).length, plans.length));

  sec('Menu · 28 hari');
  kv('Resep paling sering dibuka', top(w.filter(r => r.ev === 'resep'), r => r.d.id, 10).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Paling sering DIGANTI (kurang disukai)', top(w.filter(r => r.ev === 'ganti'), r => r.d.dari, 10).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Paling sering dipilih sebagai pengganti', top(w.filter(r => r.ev === 'ganti'), r => r.d.ke, 10).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Halaman resep terpopuler', top(w.filter(r => r.ev === 'halaman_resep'), r => String(r.d.halaman || '').replace(/^\/resep\/|\/$/g, ''), 10).map(e => e[0] + ' ' + e[1]).join(', ') || '-');

  sec('Kebiasaan · 28 hari');
  const hari = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
  kv('Hari paling sering menyusun', top(plans, r => hari[+Utilities.formatDate(r.t, tz, 'u') % 7], 7).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Jam paling sering menyusun (WIB)', top(plans, r => Utilities.formatDate(r.t, tz, 'HH') + '.00', 6).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  const gaps = w.filter(r => r.ev === 'buka' && r.d.hari_sejak_rencana !== '' && r.d.hari_sejak_rencana != null).map(r => +r.d.hari_sejak_rencana).sort((a, b) => a - b);
  kv('Jeda khas sejak rencana terakhir (median, hari)', gaps.length ? gaps[Math.floor(gaps.length / 2)] : '-');
  kv('Perangkat', top(w.filter(r => r.ev === 'buka'), r => r.dev, 3).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  const host = r => { const m = String(r.ref).match(/^https?:\/\/([^/]+)/); return m ? m[1].replace(/^www\./, '') : 'langsung'; };
  kv('Datang dari (iklan/utm)', top(w.filter(r => r.ev === 'buka'), r => r.d.sumber || null, 8).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  kv('Datang dari (situs)', top(w.filter(r => r.ev === 'buka' || r.ev === 'halaman_resep'), host, 8).map(e => e[0] + ' ' + e[1]).join(', ') || '-');

  sec('Per hari · 28 hari');
  out.push(['Tanggal', 'Pengunjung · Rencana · Halaman resep']);
  for (let i = 27; i >= 0; i--) {
    const day = Utilities.formatDate(new Date(now - i * D), tz, 'yyyy-MM-dd');
    const dr = rows.filter(r => Utilities.formatDate(r.t, tz, 'yyyy-MM-dd') === day);
    out.push([day, uniq(dr, 'buka') + ' · ' + dr.filter(r => r.ev === 'plan').length + ' · ' + dr.filter(r => r.ev === 'halaman_resep').length]);
  }

  let sh = ss.getSheetByName('Dashboard'); if (!sh) sh = ss.insertSheet('Dashboard', 0);
  sh.clear();
  sh.getRange(1, 1, out.length, 2).setValues(out.map(r => [String(r[0]), String(r[1])]));
  sh.getRange('A1').setFontSize(16).setFontWeight('bold');
  out.forEach((r, i) => { if (r[0] && !r[1] && i) sh.getRange(i + 1, 1).setFontWeight('bold').setFontColor('#2f8a4f'); });
  sh.setColumnWidth(1, 330); sh.setColumnWidth(2, 620); sh.getRange(1, 2, out.length, 1).setWrap(true);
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
