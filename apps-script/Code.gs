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
const CACHE_SECONDS = 21600; // 6 jam (maksimum CacheService); setiap update harga/menu sudah memanggil clearCache()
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
  try { hitungPergerakan(); } catch (e) { Logger.log('Pergerakan gagal: ' + e.message); }
  clearCache();
}

/* ============ UPDATE HARGA OLEH TIM (2 mingguan) ============
   siapkanUpdateHarga()  : sekali saja. Membuat tab "Update_Harga" di DB Harga + pemicu tiap jam.
   Tim cukup mengisi kolom HARGA BARU (harga per kemasan yang tertulis). Tiap jam skrip memindahkan
   harga ke Harga_Terkini + Harga_Log, lalu mengosongkan kolom isian. Perubahan > 35% perlu dicentang "Yakin". */
const UH_HEAD = ['Kelompok', 'Bahan', 'Kemasan standar', 'Harga terakhir (Rp/kemasan)', 'Dicek terakhir',
  'HARGA BARU (Rp)', 'Ukuran dicek (g/ml, kosong = standar)', 'Yakin?', 'Tempat cek', 'Catatan', 'Status', 'id', 'gram_std'];
const UH_TEMPAT = ['Pasar tradisional', 'Supermarket', 'Astro', 'Sayurbox', 'Segari', 'Tokopedia/Shopee', 'Lainnya'];

function siapkanUpdateHarga() {
  const ss = open_('DB_HARGA');
  let sh = ss.getSheetByName('Update_Harga'); if (!sh) sh = ss.insertSheet('Update_Harga', 0);
  isiUpdateHarga_(sh);
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'terapkanUpdateHarga').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('terapkanUpdateHarga').timeBased().everyHours(1).create();
  Logger.log('Tab Update_Harga siap: ' + sheetUrl_(ss.getId()));
}

/** Bangun ulang daftar (mis. setelah ada bahan baru). Isian yang belum diproses tetap dipertahankan. */
function isiUpdateHarga_(sh) {
  const ss = sh.getParent();
  const bahan = readTable_(ss.getSheetByName('Bahan')).filter(b => String(b.aktif) !== '0');
  const cur = {}; readTable_(ss.getSheetByName('Harga_Terkini')).forEach(h => cur[h.bahan_id] = h);
  const keep = {};
  if (sh.getLastRow() > 2) sh.getRange(3, 1, sh.getLastRow() - 2, UH_HEAD.length).getValues().forEach(r => { if (r[5] !== '' || r[9] !== '') keep[r[11]] = r; });
  const rows = bahan.filter(b => (cur[b.id] || {}).metode !== 'otomatis')
    .sort((a, b) => String(a.kategori_nama).localeCompare(String(b.kategori_nama)) || String(a.nama).localeCompare(String(b.nama)))
    .map(b => {
      const h = cur[b.id] || {}, g = +b.satuan_beli || 1000, u = b.satuan || 'g';
      const kem = g >= 1000 ? 'per ' + (g / 1000) + (u === 'ml' ? ' l' : ' kg') : 'per ' + g + ' ' + u;
      const k = keep[b.id];
      return [b.kategori_nama || b.kategori, b.nama, kem, h.harga_per_kg ? Math.round(+h.harga_per_kg * g / 1000) : '', h.tanggal || '',
        k ? k[5] : '', k ? k[6] : '', k ? k[7] === true : false, k ? k[8] : '', k ? k[9] : '', '', b.id, g];
    });
  sh.clear(); sh.clearConditionalFormatRules();
  sh.getRange(1, 1).setValue('Isi kolom HARGA BARU dengan harga per kemasan yang tertulis (contoh: 18500). Beda ukuran? Isi juga "Ukuran dicek". Harga masuk ke aplikasi otomatis dalam 1 jam.')
    .setFontStyle('italic').setFontColor('#5f6f65');
  sh.getRange(2, 1, 1, UH_HEAD.length).setValues([UH_HEAD]).setFontWeight('bold').setBackground('#e3f1dc').setWrap(true);
  sh.getRange(2, 6, 1, 1).setBackground('#fde9a6');
  if (rows.length) {
    const n = rows.length, body = sh.getRange(3, 1, n, UH_HEAD.length);
    body.setValues(rows);
    sh.getRange(3, 6, n, 1).setBackground('#fff8dc').setNumberFormat('#,##0');
    sh.getRange(3, 4, n, 1).setNumberFormat('#,##0').setFontColor('#5f6f65');
    sh.getRange(3, 5, n, 1).setFontColor('#5f6f65');
    sh.getRange(3, 8, n, 1).insertCheckboxes();
    sh.getRange(3, 9, n, 1).setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(UH_TEMPAT, true).setAllowInvalid(true).build());
    sh.getRange(3, 6, n, 2).setDataValidation(SpreadsheetApp.newDataValidation().requireNumberGreaterThan(0).setAllowInvalid(false)
      .setHelpText('Isi angka saja, tanpa titik/Rp').build());
    const old = sh.getRange(3, 5, n, 1);
    sh.setConditionalFormatRules([SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=AND($E3<>"",TODAY()-DATEVALUE($E3)>21)').setFontColor('#c0392b').setBold(true).setRanges([old]).build()]);
  }
  sh.setFrozenRows(2); sh.setFrozenColumns(2);
  sh.hideColumns(12, 2);
  [150, 220, 110, 120, 100, 120, 130, 70, 150, 200, 260].forEach((w, i) => sh.setColumnWidth(i + 1, w));
}

function terapkanUpdateHarga() {
  const ss = open_('DB_HARGA'), sh = ss.getSheetByName('Update_Harga');
  if (!sh || sh.getLastRow() < 3) return;
  const tz = 'Asia/Jakarta', today = Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd');
  const rng = sh.getRange(3, 1, sh.getLastRow() - 2, UH_HEAD.length), vals = rng.getValues();
  const curSh = ss.getSheetByName('Harga_Terkini');
  const head = curSh.getRange(1, 1, 1, curSh.getLastColumn()).getValues()[0], col = n => head.indexOf(n);
  const cur = curSh.getRange(2, 1, Math.max(1, curSh.getLastRow() - 1), head.length).getValues();
  const idx = {}; cur.forEach((r, i) => idx[r[col('bahan_id')]] = i);
  const logRows = [], touched = []; let changed = 0;
  vals.forEach((r, ri) => {
    const price = +r[5]; if (!price) return;
    const id = r[11], g = +r[6] || +r[12] || 1000, perkg = Math.round(price / g * 1000);
    const i = idx[id], lama = i != null ? +cur[i][col('harga_per_kg')] : 0;
    const ch = lama ? perkg / lama - 1 : 0, pct = (ch >= 0 ? '+' : '') + Math.round(ch * 100) + '%';
    if (lama && Math.abs(ch) > MAX_CHANGE && r[7] !== true) { r[10] = 'Ditahan: ' + pct + ' dari harga lama. Centang "Yakin?" bila benar.'; touched.push(ri); return; }
    const src = 'Survei tim' + (r[8] ? ': ' + r[8] : '');
    if (i != null) { cur[i][col('harga_per_kg')] = perkg; cur[i][col('tanggal')] = today; cur[i][col('sumber')] = src; cur[i][col('metode')] = 'manual'; }
    else { const row = head.map(() => ''); row[col('bahan_id')] = id; row[col('nama')] = r[1]; row[col('harga_per_kg')] = perkg; row[col('tanggal')] = today; row[col('sumber')] = src; row[col('metode')] = 'manual'; idx[id] = cur.push(row) - 1; }
    logRows.push([today, id, perkg, src, '', price + ' / ' + g, 'manual', r[9] || '']);
    r[3] = Math.round(perkg * (+r[12] || 1000) / 1000); r[4] = today; r[5] = ''; r[6] = ''; r[7] = false; r[9] = '';
    r[10] = '✓ Tersimpan ' + Utilities.formatDate(new Date(), tz, 'dd/MM HH:mm') + (lama ? ' (' + pct + ')' : ''); changed++; touched.push(ri);
  });
  // tulis hanya baris yang diproses, agar isian tim yang sedang diketik tidak tertimpa
  touched.forEach(ri => sh.getRange(3 + ri, 4, 1, 8).setValues([vals[ri].slice(3, 11)]));
  if (!changed) return;
  curSh.getRange(2, 1, cur.length, head.length).setValues(cur);
  const log = ss.getSheetByName('Harga_Log');
  log.getRange(log.getLastRow() + 1, 1, logRows.length, logRows[0].length).setValues(logRows);
  hitungPergerakan(); clearCache();
}

/** Opsional: pengingat email tiap 2 minggu (Senin pagi) ke alamat di Script Property TIM_HARGA (pisahkan dengan koma). */
function pasangPengingatHarga() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'kirimPengingatHarga').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('kirimPengingatHarga').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(8).create();
}
function kirimPengingatHarga() {
  const to = PropertiesService.getScriptProperties().getProperty('TIM_HARGA'); if (!to) return;
  const week = +Utilities.formatDate(new Date(), 'Asia/Jakarta', 'w'); if (week % 2) return;
  const ss = open_('DB_HARGA');
  MailApp.sendEmail(to, 'Santapan: waktunya update harga', 'Halo tim, mohon isi harga terbaru di tab Update_Harga:\n' + sheetUrl_(ss.getId()) +
    '\n\nIsi kolom HARGA BARU dengan harga per kemasan. Baris dengan tanggal merah sudah lebih dari 3 minggu belum dicek. Terima kasih!');
}

/* ============ PERGERAKAN HARGA ============
   Membandingkan harga sekarang dengan ±1 bulan dan ±3 bulan lalu (dari Harga_Log), per bahan dan per kelompok.
   Hasil: tab "Pergerakan" di DB Harga, dan ringkasan "tren" yang ikut dikirim ke aplikasi. */
const TREN_KELOMPOK = {
  unggas: { nama: 'Ayam & unggas', ids: ['ayam', 'dada', 'ati', 'bebek'] },
  daging: { nama: 'Daging', ids: ['sapi', 'sapig', 'iga', 'kambing', 'buntut', 'hatisapi', 'kornet', 'bakso'] },
  ikan: { nama: 'Ikan & seafood', kat: 'I' },
  telur: { nama: 'Telur', ids: ['telur', 'puyuh'] },
  cabai: { nama: 'Cabai & bawang', ids: ['cmk', 'cmb', 'crw', 'chj', 'bm', 'bp', 'bombay'] },
  sayur: { nama: 'Sayuran', kat: 'S' },
  buah: { nama: 'Buah', kat: 'B' },
  beras: { nama: 'Beras', ids: ['beras', 'berasmerah', 'ketan'] }
};

function hitungPergerakan() {
  const ss = open_('DB_HARGA'), D = 864e5, now = Date.now();
  const bahan = {}; readTable_(ss.getSheetByName('Bahan')).forEach(b => bahan[b.id] = b);
  const ser = {};
  readTable_(ss.getSheetByName('Harga_Log')).forEach(r => {
    if (!/^(ok|seed|manual)$/.test(String(r.status))) return;
    const t = Date.parse(r.tanggal); if (isNaN(t) || !(+r.harga_per_kg > 0)) return;
    (ser[r.bahan_id] = ser[r.bahan_id] || []).push([t, +r.harga_per_kg]);
  });
  const at = (s, days, minDays) => {   // harga terakhir pada/ sebelum (sekarang - days); minimal minDays lalu
    const lim = now - days * D; let v = null;
    s.forEach(([t, p]) => { if (t <= lim) v = [t, p]; });
    if (!v && s.length && s[0][0] <= now - minDays * D) v = s[0];
    return v;
  };
  const per = {};
  Object.keys(ser).forEach(id => {
    const s = ser[id].sort((a, b) => a[0] - b[0]), last = s[s.length - 1];
    const m1 = at(s, 28, 21), m3 = at(s, 84, 70);
    per[id] = { now: last[1], tgl: last[0], u30: m1 && m1[0] < last[0] ? last[1] / m1[1] - 1 : null, u90: m3 && m3[0] < last[0] ? last[1] / m3[1] - 1 : null };
  });
  const median = a => { if (!a.length) return null; a = a.slice().sort((x, y) => x - y); const m = Math.floor(a.length / 2); return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; };
  const kel = {};
  Object.keys(TREN_KELOMPOK).forEach(k => {
    const g = TREN_KELOMPOK[k], ids = g.ids || Object.keys(bahan).filter(id => bahan[id].kategori === g.kat);
    const a30 = ids.map(id => per[id] && per[id].u30).filter(v => v != null), a90 = ids.map(id => per[id] && per[id].u90).filter(v => v != null);
    kel[k] = { nama: g.nama, u30: median(a30), u90: median(a90), n: a30.length, ids };
  });
  const r2 = v => v == null ? null : Math.round(v * 1000) / 1000;
  const tren = { tanggal: Utilities.formatDate(new Date(), 'Asia/Jakarta', 'yyyy-MM-dd'), kelompok: {}, bahan: {} };
  Object.keys(kel).forEach(k => { if (kel[k].u30 != null && kel[k].n >= 1) tren.kelompok[k] = { nama: kel[k].nama, u30: r2(kel[k].u30), u90: r2(kel[k].u90), ids: kel[k].ids }; });
  Object.keys(per).forEach(id => { if (per[id].u30 != null) tren.bahan[id] = r2(per[id].u30); });
  PropertiesService.getScriptProperties().setProperty('TREN', JSON.stringify(tren));

  let sh = ss.getSheetByName('Pergerakan'); if (!sh) sh = ss.insertSheet('Pergerakan');
  sh.clear();
  const f = v => v == null ? '–' : (v >= 0 ? '+' : '') + Math.round(v * 100) + '%';
  const out = [['Pergerakan harga · dihitung ' + tren.tanggal, '', '', '', ''], ['', '', '', '', ''], ['Kelompok', 'vs ±1 bulan lalu', 'vs ±3 bulan lalu', 'Jumlah bahan terukur', '']];
  Object.keys(kel).forEach(k => out.push([kel[k].nama, f(kel[k].u30), f(kel[k].u90), kel[k].n, '']));
  out.push(['', '', '', '', '']); out.push(['Bahan', 'Harga/kg sekarang', 'vs ±1 bulan lalu', 'vs ±3 bulan lalu', 'Terakhir diperbarui']);
  Object.keys(per).sort((a, b) => Math.abs(per[b].u30 || 0) - Math.abs(per[a].u30 || 0))
    .forEach(id => out.push([(bahan[id] || {}).nama || id, Math.round(per[id].now), f(per[id].u30), f(per[id].u90), Utilities.formatDate(new Date(per[id].tgl), 'Asia/Jakarta', 'yyyy-MM-dd')]));
  sh.getRange(1, 1, out.length, 5).setValues(out);
  sh.getRange('A1').setFontWeight('bold').setFontSize(14);
  [3, 5 + Object.keys(kel).length].forEach(r => sh.getRange(r, 1, 1, 5).setFontWeight('bold').setBackground('#e3f1dc'));
  sh.setFrozenRows(0); sh.setColumnWidth(1, 220);
  return tren;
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
  // ---- Corong: berapa yang lanjut, di mana berhenti, berapa lama, di mana minta penjelasan
  const med = a => { a = a.filter(x => x != null && !isNaN(x)).sort((x, y) => x - y); return a.length ? a[Math.floor(a.length / 2)] : null; };
  const dtk = v => v == null ? '-' : v < 90 ? Math.round(v) + ' dtk' : (v / 60).toFixed(1).replace('.', ',') + ' mnt';
  const ses = {};
  w.forEach(r => { (ses[r.uid] = ses[r.uid] || []).push(r); });
  const first = (rs, ev) => { const x = rs.filter(r => r.ev === ev); return x.length ? Math.min.apply(null, x.map(r => r.t.getTime())) : null; };
  const appOpen = new Set(w.filter(r => r.ev === 'buka').map(r => r.uid));
  const did = new Set(w.filter(r => r.ev !== 'buka' && r.ev !== 'keluar' && r.ev !== 'halaman_resep').map(r => r.uid));
  const bounced = [...appOpen].filter(u => !did.has(u)).length;
  sec('Corong susun menu · 28 hari');
  kv('Buka aplikasi (pengguna unik)', appOpen.size);
  kv('Pergi tanpa menekan apa pun (bounce)', bounced + ' (' + pct(bounced, appOpen.size) + ')');
  const NM = ['Penghuni', 'Jadwal', 'Alat masak', 'Pola makan & alergi', 'Gaya masakan', 'Kalori', 'Tidak suka', 'Stok dapur', 'Budget'];
  const started = uniq(w, 'start'); kv('Mulai susun menu', started + ' (' + pct(started, appOpen.size) + ' dari yang buka)');
  const help = {}; w.filter(r => r.ev === 'bantuan').forEach(r => { const k = +r.d.step || 0; help[k] = (help[k] || 0) + 1; });
  let prev = started;
  NM.forEach((nm, i) => {
    const n = uniq(w, 'step' + (i + 1)), nx = i < 8 ? 'step' + (i + 2) : 'plan';
    const times = Object.keys(ses).map(u => { const a = first(ses[u], 'step' + (i + 1)), b = first(ses[u], nx); return a != null && b != null && b >= a && b - a < 30 * 60e3 ? (b - a) / 1000 : null; });
    kv('Langkah ' + (i + 1) + ' · ' + nm, n + ' orang · ' + pct(n, started) + ' dari yang mulai · hilang ' + (prev ? Math.max(0, prev - n) : 0) + ' · ±' + dtk(med(times)) + (help[i + 1] ? ' · ? ditekan ' + help[i + 1] + '×' : ''));
    prev = n;
  });
  const done = uniq(w, 'plan'); kv('Rencana jadi', done + ' orang · ' + pct(done, started) + ' dari yang mulai · ' + pct(done, appOpen.size) + ' dari yang buka');

  // ---- Lama tinggal (dikirim saat layar ditutup / pindah aplikasi)
  const kel = w.filter(r => r.ev === 'keluar' && +r.d.detik > 0);
  const kApp = kel.filter(r => !String(r.d.layar || '').startsWith('/')), kWeb = kel.filter(r => String(r.d.layar || '').startsWith('/'));
  sec('Lama tinggal · 28 hari');
  kv('Lama di aplikasi per kunjungan (median)', dtk(med(kApp.map(r => +r.d.detik))) + ' (' + kApp.length + ' kunjungan)');
  kv('Lama di halaman resep (median)', dtk(med(kWeb.map(r => +r.d.detik))) + ' (' + kWeb.length + ' kunjungan)');
  kv('Layar terakhir sebelum pergi (aplikasi)', top(kApp, r => r.d.layar, 8).map(e => e[0] + ' ' + e[1]).join(', ') || '-');
  const byPage = {}; kWeb.forEach(r => { const p = String(r.d.layar).replace(/^\/resep\/|\/$/g, '') || 'resep'; (byPage[p] = byPage[p] || []).push(+r.d.detik); });
  kv('Halaman resep paling lama dibaca (median)', Object.entries(byPage).filter(e => e[1].length >= 2).map(e => [e[0], med(e[1])]).sort((a, b) => b[1] - a[1]).slice(0, 8).map(e => e[0] + ' ' + dtk(e[1])).join(', ') || '-');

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
    varian: readTable_(r.getSheetByName('Varian')),
    tren: (() => { try { return JSON.parse(PropertiesService.getScriptProperties().getProperty('TREN') || 'null'); } catch (e) { return null; } })()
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
  try { getDB_(); } catch (e) { /* diisi ulang saat permintaan berikutnya */ }
}

/** Dipanggil tiap jam oleh pemicu: isi ulang cache bila sudah kosong, supaya server selalu cepat menjawab. */
function hangatkanCache() { getDB_(); }

/** Jalankan SEKALI: pasang pemicu tiap jam untuk hangatkanCache. */
function pasangPemanasCache() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'hangatkanCache').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('hangatkanCache').timeBased().everyHours(1).create();
  hangatkanCache();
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
