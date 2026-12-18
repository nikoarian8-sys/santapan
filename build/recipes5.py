# Batch 5: Ramadan. Takjil (waktu 'k') and sahur-friendly meals.
# Existing snacks that are classic takjil get 'k' added in build_seed.py (TAKJIL set).
from recipes import R

UT = 'Bahan utama'

R('esteler', 'Es teler', 'U', 'indo|jajanan', 'k', '', 0,
  [(UT, 'alpukat:50:keruk,mangga:40:potong dadu (atau nangka matang),kelapamuda:40:keruk'), ('Kuah', 'susu:40:kental manis atau susu cair,gula:8,santan:20')],
  ['Potong mangga, keruk alpukat dan kelapa muda ke dalam gelas ~ 8 ~ ',
   'Campur susu, santan dan gula, aduk sampai gula larut ~ 2 ~ ',
   'Tuang kuah ke gelas, tambahkan es serut atau es batu'])
R('escampur', 'Es campur', 'U', 'indo|jajanan', 'k', '', 0,
  [(UT, 'kelapamuda:40,mangga:25,alpukat:30,tapioka:10:untuk mutiara'), ('Kuah', 'susu:40,gula:10,pandan:1:untuk sirup')],
  ['Uleni tapioka dengan sedikit air panas, bentuk bulatan kecil, rebus sampai mengapung lalu angkat ke air dingin ~ 15 ~ sedang',
   'Rebus gula dengan 50 ml air dan daun pandan jadi sirup, dinginkan ~ 8 ~ kecil',
   'Tata kelapa muda, mangga, alpukat dan mutiara di gelas ~ 3 ~ ',
   'Siram sirup dan susu, tambahkan es batu'])
R('pisangijo', 'Es pisang ijo', 'U', 'makassar|jajanan', 'k', 's', 0,
  [(UT, 'pisang:80:pisang raja, kukus'), ('Kulit hijau', 'tepung:20,tepbrs:8,santan:30,gula:5,pandan:1:jus daun pandan untuk warna'), ('Bubur sumsum', 'tepbrs:12,santan:60,garam:1,pandan:1'), ('Sirup', 'gula:10,susu:20')],
  ['Kukus pisang sebentar agar lentur, kupas ~ 10 ~ ',
   'Masak tepung terigu, tepung beras, santan, gula dan air pandan sambil diaduk sampai jadi adonan kalis ~ 8 ~ kecil',
   'Pipihkan adonan hijau, bungkus tiap pisang, kukus ~ 15 ~ sedang',
   'Masak tepung beras, santan, garam dan pandan sambil terus diaduk jadi bubur sumsum ~ 8 ~ kecil',
   'Potong pisang ijo, siram bubur sumsum, sirup dan susu, beri es'],
  'Paling enak dibuat siang hari dan didinginkan sebelum berbuka.')
R('kolakcandil', 'Kolak candil ubi', 'U', 'indo|jateng', 'k', '', 0,
  [('Candil', 'ubi:60:kukus, haluskan,tapioka:15,garam:0.5'), ('Kuah', 'gmerah:25,santan:50,pandan:1,garam:1')],
  ['Kukus ubi sampai empuk, haluskan selagi panas ~ 20 ~ sedang',
   'Campur ubi dengan tapioka dan garam, bentuk bulatan kecil ~ 10 ~ ',
   'Rebus 150 ml air dengan gula merah dan pandan sampai larut, saring ~ 6 ~ sedang',
   'Masukkan bulatan ubi, masak sampai mengapung dan kenyal ~ 8 ~ sedang',
   'Tuang santan, aduk pelan sampai mendidih ~ 4 ~ kecil'])
R('bubketan', 'Bubur ketan santan', 'U', 'indo|jateng', 'k', '', 0,
  [(UT, 'ketan:40:rendam 2 jam'), ('Kuah', 'gmerah:15,gula:5,santan:50,pandan:1,garam:1')],
  ['Rebus ketan dengan 300 ml air dan pandan sampai pecah dan kental, aduk sesekali ~ 40 ~ kecil',
   'Masukkan gula merah dan gula, aduk sampai larut ~ 5 ~ kecil',
   'Rebus santan dengan garam terpisah sambil diaduk ~ 5 ~ kecil',
   'Sajikan bubur dengan siraman santan'],
  'Bisa pakai ketan hitam bila ada di pasar.')
R('dadargulung', 'Dadar gulung', 'U', 'indo|jajanan', 'ks', '', 0,
  [('Kulit', 'tepung:30,telur:15,santan:50,pandan:1:jus daun pandan,garam:0.5'), ('Unti kelapa', 'kelapa:40:parut,gmerah:20,pandan:1,garam:0.5'), ('Lain-lain', 'minyak:3')],
  ['Masak kelapa parut, gula merah, pandan dan garam sampai kering dan legit ~ 12 ~ kecil',
   'Kocok tepung, telur, santan, air pandan dan garam jadi adonan encer, saring ~ 5 ~ ',
   'Dadar tipis di wajan anti lengket yang diolesi minyak ~ 15 ~ kecil',
   'Isi tiap dadar dengan unti kelapa, lipat sisi dan gulung ~ 8 ~ '])
R('lemper', 'Lemper ayam', 'U', 'indo|jajanan', 'ks', 's', 0,
  [('Ketan', 'ketan:60:rendam 2 jam,santan:40,garam:1,rempah:1:daun salam'), ('Isian', 'dada:30:rebus, suwir,bm:4,bp:3,gula:2,minyak:5'), ('Bungkus', 'dpisang:10')],
  ['Kukus ketan 20 menit, aronkan dengan santan, garam dan salam di atas api kecil, lalu kukus lagi sampai matang ~ 45 ~ sedang',
   'Tumis bawang halus dengan sedikit minyak, masukkan ayam suwir dan gula, masak sampai kering ~ 10 ~ sedang',
   'Pipihkan ketan, isi ayam, gulung dan bungkus daun pisang ~ 10 ~ ',
   'Bakar sebentar di teflon agar harum (opsional) ~ 5 ~ kecil'])
R('aremarem', 'Arem-arem sayur ayam', 'U', 'jateng|indo', 'kb', 's', 0,
  [('Nasi', 'beras:60,santan:50,garam:1,rempah:1:daun salam'), ('Isian', 'dada:25:dadu kecil,wortel:20:dadu,kentang:25:dadu,bm:4,bp:3,kecap:3,minyak:5'), ('Bungkus', 'dpisang:10')],
  ['Masak beras dengan santan, garam, salam dan 80 ml air sampai jadi aron ~ 15 ~ kecil',
   'Tumis bawang, masukkan ayam, wortel, kentang dan kecap, masak sampai empuk dan kering ~ 15 ~ sedang',
   'Pipihkan aron di daun pisang, isi tumisan, gulung dan sematkan ~ 10 ~ ',
   'Kukus sampai padat dan matang ~ 40 ~ sedang'],
  'Bisa dibuat malam sebelumnya untuk sahur, tinggal dikukus ulang.')
R('pastel', 'Pastel goreng', 'U', 'jajanan|indo', 'ks', '', 0,
  [('Kulit', 'tepung:40,mentega:6,telur:8,garam:0.5'), ('Isian', 'kentang:25:dadu,wortel:15:dadu,soun:5:rendam,telur:15:rebus,bm:3,bp:3'), (UT, 'minyak:15')],
  ['Uleni tepung, mentega, telur, garam dan sedikit air sampai kalis, istirahatkan ~ 15 ~ ',
   'Tumis bawang, masukkan kentang dan wortel, masak sampai empuk, tambahkan soun ~ 10 ~ sedang',
   'Giling tipis kulit, cetak bulat, isi tumisan dan potongan telur, rapatkan dengan dipilin ~ 15 ~ ',
   'Goreng dalam minyak panas sedang sampai kuning keemasan ~ 8 ~ sedang'])
R('lontongisi', 'Lontong isi sayur', 'U', 'indo|jajanan', 'ks', '', 0,
  [('Lontong', 'beras:50,dpisang:10'), ('Isian', 'kentang:20:dadu,wortel:15:dadu,tahu:20:dadu,bm:3,bp:3,minyak:4,garam:1'), ('Pelengkap', 'cmb:2:cabai rawit')],
  ['Tumis bawang, masukkan kentang, wortel dan tahu, bumbui garam, masak sampai empuk ~ 12 ~ sedang',
   'Isi daun pisang dengan beras setengah penuh dan sesendok isian di tengah, gulung dan sematkan ~ 15 ~ ',
   'Rebus terendam air sampai padat ~ 90 ~ sedang',
   'Dinginkan sebelum dipotong; sajikan dengan cabai rawit'],
  'Butuh waktu rebus lama; bisa dibuat sekaligus untuk 2 hari.')
R('sopbuah', 'Sop buah', 'U', 'buah|indo', 'kf', '', 0,
  [('Buah', 'semangka:40,melon:40,alpukat:30,nanas:25,apel:25'), ('Kuah', 'susu:40,gula:8,jnipis:2:sedikit perasan')],
  ['Potong dadu semua buah ~ 10 ~ ',
   'Campur susu, gula dan sedikit air jeruk nipis ~ 2 ~ ',
   'Siram ke buah, tambahkan es batu'])
R('eskelapa', 'Es kelapa muda jeruk', 'U', 'indo|buah', 'k', '', 0,
  [(UT, 'kelapamuda:80:keruk beserta airnya,jnipis:5:peras,gula:8')],
  ['Keruk daging kelapa muda, tuang airnya ke gelas ~ 5 ~ ',
   'Tambahkan perasan jeruk nipis dan gula, aduk, beri es'])
