# Santapan

Perencana menu mingguan untuk rumah tangga Indonesia. Struktur sama seperti aplikasi PRO lain (Pro Absensi, Pro Scan):
halaman web statis di **GitHub Pages**, data di **Google Sheets**, dan **Apps Script** sebagai jembatan.

```
santapan/
├── index.html              aplikasi (satu file)
├── data/seed.json          isi awal ketiga database + cadangan bila API mati
└── apps-script/
    ├── Code.gs             backend: setup database, API, update harga mingguan
    └── appsscript.json     manifest (zona waktu Asia/Jakarta, web app publik)
```

## Tiga database

| File Google Sheets | Tab | Isi | Siapa yang mengubah |
|---|---|---|---|
| **DB Harga** | `Bahan` | 156 bahan: kategori, satuan beli di pasar, kkal/100 g, tag alergi/diet | Manual, jarang |
| | `Harga_Terkini` | Harga per kg/L yang dipakai aplikasi, tanggal, sumber, `otomatis`/`manual` | Script (otomatis) + manual |
| | `Harga_Log` | Riwayat semua harga mingguan (untuk grafik tren nanti) | Script |
| | `Sumber_Harga` | Pemetaan bahan → kode komoditas di Bapanas / Info Pangan Jakarta, faktor konversi, prioritas | Manual |
| | `Log_Update` | Hasil tiap update: berapa diperbarui, ditahan, gagal | Script |
| **DB Menu** | `Menu` | 242 menu (termasuk 39 MPASI dan 17 buah) + 40 varian + Nasi putih: jenis (U menu lengkap, L lauk, V sayur, N nasi), gaya masakan, waktu makan, alat, total menit, pakai nasi, aktif | Manual |
| **DB Resep** | `Resep_Bahan` | Gram per porsi dewasa, dikelompokkan (Bumbu kuning (haluskan), Bumbu cemplung, dst.) + catatan potong | Manual |
| | `Resep_Langkah` | Langkah berurutan dengan menit dan besar api | Manual |
| | `Varian` | Menu turunan dari resep lain dengan bahan diganti, misalnya katsu ayam → fish katsu / beef katsu | Manual |

Tag pada `Bahan`: M daging darat · R daging merah · P babi · F ikan · S udang/seafood · E telur · D susu · N kacang tanah · K kedelai · G gluten · L cair (ml).
Untuk menonaktifkan bahan atau menu tanpa menghapus, isi `aktif` = 0.

## Harga mingguan

`updatePrices()` jalan tiap **Senin 06.00 WIB**:

1. Ambil harga konsumen DKI Jakarta dari **Panel Harga Bapanas** (`api-panelhargav2.badanpangan.go.id`, province_id 11, level_harga_id 3).
2. Ambil rata-rata 44 pasar dari **Info Pangan Jakarta** (`infopangan.jakarta.go.id/api2/v1/public/master-data/commodities`).
3. Untuk tiap bahan di `Sumber_Harga`, pakai sumber dengan prioritas tertinggi yang punya angka; kalikan `faktor` (misalnya kelapa per butir × 2,5 = per kg parut; turunan: daging giling = 0,88 × daging sapi).
4. Perubahan > 35% dari minggu lalu **ditahan** (status `ditahan` di `Harga_Log`) supaya salah input dari sumber tidak langsung masuk. Cek lalu salin manual ke `Harga_Terkini` bila benar.
5. Bahan tanpa sumber publik (sayur daun, tahu/tempe, saus, bumbu kering, dll.) berstatus `manual`. Aplikasi menandai "perlu dicek" bila tanggalnya lebih dari 5 minggu.

Saat ini 23 bahan otomatis. Bahan yang berkontribusi besar ke biaya (beras, ayam, telur, cabai, bawang, minyak, ikan, daging) sudah tercakup.

## Pemasangan (±15 menit)

1. **GitHub:** repo `nikoarian8-sys/santapan` sudah berisi semua file; aktifkan *Settings → Pages* (branch `main`, root). Catat URL-nya, misalnya `https://nikoarian8-sys.github.io/santapan/`.
2. **Apps Script:** buka script.google.com → *New project* → beri nama "Santapan API".
   - Tempel isi `Code.gs`. Di *Project Settings* centang "Show appsscript.json", lalu tempel isi `appsscript.json`.
   - Di *Project Settings → Script properties* tambahkan `SEED_URL` (opsional; default sudah `https://raw.githubusercontent.com/nikoarian8-sys/santapan/main/data/seed.json`).
3. Jalankan **`setupDatabases`** sekali (izinkan akses Drive/Sheets). Tiga file dibuat di folder Drive "Santapan"; tautannya muncul di *Execution log*.
4. Jalankan **`updatePrices`** sekali untuk tes, lalu **`installWeeklyTrigger`**.
5. *Deploy → New deployment → Web app* (Execute as: Me, Who has access: Anyone). Salin URL `/exec`.
6. Di `index.html`, isi `const API_URL='…/exec';` lalu commit. Selesai.

Cek kesehatan: buka `…/exec?action=status` (update terakhir + daftar harga yang perlu dicek).

## Cara aplikasi memuat data

`index.html` mengambil `API_URL?action=db` (di-cache 30 menit di Apps Script dan di browser).
Bila API belum diisi atau gagal, aplikasi memakai `data/seed.json`, jadi aplikasi tetap jalan.
Setelah mengubah resep di Sheet, perubahan muncul paling lambat 30 menit (atau jalankan `clearCache()`).

## Menambah resep

1. `Menu`: tambah baris dengan `id` unik (huruf kecil, tanpa spasi).
2. `Resep_Bahan`: satu baris per bahan, `bahan_id` harus ada di `Bahan`, gram per **1 porsi dewasa**. Kelompokkan dengan nama yang jelas, misalnya `Bumbu kuning (haluskan)`.
3. `Resep_Langkah`: langkah berurutan; isi `menit` dan `api` (kecil/sedang/besar) bila relevan. Total menit di `Menu` sebaiknya = jumlah menit langkah.
4. Menu dengan `pakai_nasi` = 1 otomatis mendapat komponen **Nasi putih** (70 g beras per porsi dewasa, disesuaikan bila ada target kalori).

## Memperbarui resep dari GitHub

Resep dikelola di `data/seed.json` (repo ini). Setelah ada resep baru di repo, buka Apps Script lalu jalankan **`syncFromSeed`**:
Menu, Resep_Bahan dan Resep_Langkah ditimpa dari repo; bahan, harga dan mapping sumber yang **baru** ditambahkan, sedangkan harga & riwayat yang sudah ada tidak disentuh.
(Edit resep langsung di Sheet akan tertimpa saat `syncFromSeed` dijalankan lagi.)

## Pasang di layar utama HP

Buka situs di Safari → Bagikan → *Add to Home Screen*. Aplikasi terbuka layar penuh dengan ikon Santapan.
Bila ikon lama sudah terpasang, hapus dulu lalu tambahkan lagi agar pengaturan baru terbaca.

## Rencana tersimpan & berbagi

Setiap menu yang disusun tersimpan otomatis di HP (12 terakhir) dan muncul di halaman awal.
Tombol **Bagikan rencana** membuat tautan berisi menu tersebut; dibuka di HP lain, menu yang sama langsung tampil dan ikut tersimpan.

## Varian menu

Satu baris di tab `Varian` membuat menu baru dari resep yang ada, tanpa menulis ulang resepnya.

| Kolom | Contoh | Arti |
|---|---|---|
| `resep_id` | `katsu` | Resep dasar |
| `varian_id`, `nama` | `katsu_ikan`, `Fish katsu (dori)` | Id dan nama menu baru |
| `ganti` | `dada>dori` · `dada>sapi:110` · `+cumi:40` · `-telur` | Ganti bahan (gram tetap / gram baru), tambah bahan, hapus bahan; pisahkan dengan `;` |
| `teks` | `dada ayam>fillet dori\|ayam>ikan` | Ganti kata di langkah & catatan, pisahkan dengan `\|` |
| `menit` | `50` | Opsional, bila waktu masak berbeda |

Perencana menghitung varian sebagai menu sendiri (harga dan kalori ikut bahan barunya), tetapi resep dasar dan variannya tidak akan muncul lebih dari 2 kali dalam seminggu.

## MPASI dan buah

- Menu MPASI ada di tab `Menu` dengan `jenis` = `B`. Kolom `masakan` berisi tahap usia: `b6` (6–8 bulan), `b9` (9–11 bulan), `b12` (12–23 bulan); `waktu_makan` = `m` (makan) atau `s` (selingan). Gram resep untuk 1 porsi usia 9–11 bulan; aplikasi mengalikan ×0,6 untuk 6–8 bulan dan ×1,4 untuk 12–23 bulan.
- Jumlah makan per hari: 6–8 bulan 2 makan + 1 selingan, 9–11 bulan 3 + 1, 12–23 bulan 3 + 2 (mengikuti panduan IDAI). Perencana mengutamakan MPASI yang bahannya sama dengan masakan keluarga hari itu, dan semuanya masuk satu daftar belanja.
- Buah harian: menu dengan `waktu_makan` berisi `f`.

## Mode Ramadan
Di langkah jadwal ada tombol **Mode Ramadan**. Waktu makan berubah jadi Sahur, Makan siang (opsional, untuk anak), Takjil dan Buka puasa.
Takjil memakai menu bertanda `k` di kolom `waktu_makan` (contoh `sk` = camilan + takjil). Sahur memakai menu lauk/siang, dengan preferensi menu yang cepat dan tidak pedas.

## Statistik & masukan
Aplikasi mengirim event anonim (buka, mulai, langkah, rencana dibuat, bagikan, kirim WA) dan masukan pengguna ke `doPost` Apps Script.
Data masuk ke Sheet **Santapan** di tab `Statistik` dan `Masukan` (dibuat otomatis). Tidak memakai layanan pihak ketiga.
Jalankan `ringkasStatistik` untuk ringkasan 7 hari terakhir di log.
