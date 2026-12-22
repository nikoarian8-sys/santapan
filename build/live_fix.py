"""Penyesuaian data live (dari Google Sheets) sebelum disimpan ke data/live.json."""
import datetime

NAMA = {'beras': 'Beras'}                 # nama tampil; di Sheet mungkin masih nama lama
ACUAN_BERAS = ('ipj', '2')                # Info Pangan Jakarta: Beras IR. II (IR 64) Ramos
PERTAMA = '2026-12-28'                    # update mingguan pertama yang bisa memakai acuan baru
TREN_AMAN = '2027-04-01'                  # sebelum ini tren beras masih membandingkan premium vs biasa

def apply(db, seed, hari_ini=None):
    hari_ini = hari_ini or datetime.date.today().isoformat()
    for b in db['bahan']:
        if b['id'] in NAMA: b['nama'] = NAMA[b['id']]
    dipetakan = any(m['bahan_id'] == 'beras' and (m['sumber'], str(m['kode'])) == ACUAN_BERAS for m in db.get('sumber_harga', []))
    baru = next(h for h in seed['harga'] if h['bahan_id'] == 'beras')
    for h in db['harga']:
        if h['bahan_id'] in NAMA and 'nama' in h: h['nama'] = NAMA[h['bahan_id']]
        # harga otomatis yang masih memakai beras premium; harga isian tim (manual) tidak disentuh
        if h['bahan_id'] == 'beras' and h.get('metode') == 'otomatis' and (not dipetakan or str(h['tanggal'])[:10] < PERTAMA):
            h.update(harga_per_kg=baru['harga_per_kg'], tanggal=baru['tanggal'], sumber=baru['sumber'])
    t = db.get('tren')
    if t and hari_ini < TREN_AMAN:
        (t.get('bahan') or {}).pop('beras', None); (t.get('kelompok') or {}).pop('beras', None)
    return db
