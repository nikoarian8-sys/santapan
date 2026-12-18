# Batch 4: fruits (daily fruit slot 'f') and MPASI (jenis 'B').
# MPASI: masakan holds age stages b6 (6-8 bln), b9 (9-11 bln), b12 (12-23 bln); waktu 'm' makan, 's' selingan.
# Grams are per 1 baby portion at 9-11 months (about 1/2-3/4 bowl of 250 ml). The app scales 6-8 mo x0.6, 12-23 mo x1.4.
from recipes import R

# ---------------- BUAH (cuci mulut harian) ----------------
FRUITS = [('semangka', 'Semangka potong', 220, 'Potong semangka, buang kulit dan bijinya.'),
          ('melon', 'Melon potong', 200, 'Belah melon, buang biji dan kulit, potong dadu.'),
          ('pepaya', 'Pepaya potong', 180, 'Kupas pepaya, buang biji, potong.'),
          ('pisang', 'Pisang', 120, 'Sajikan utuh atau dipotong.'),
          ('jeruk', 'Jeruk', 180, 'Kupas dan pisahkan per siung.'),
          ('apel', 'Apel', 150, 'Cuci, potong, buang bagian bijinya.'),
          ('mangga', 'Mangga potong', 200, 'Kupas dan potong daging mangga.'),
          ('nanas', 'Nanas potong', 200, 'Kupas, buang mata nanas, potong.'),
          ('buahnaga', 'Buah naga', 180, 'Belah dan potong buah naga.'),
          ('jambu', 'Jambu biji', 150, 'Cuci dan potong jambu.'),
          ('salak', 'Salak', 150, 'Kupas salak.'),
          ('pir', 'Pir', 150, 'Cuci dan potong pir.'),
          ('anggur', 'Anggur', 120, 'Cuci anggur sebelum disajikan.'),
          ('alpukat', 'Alpukat', 120, 'Belah alpukat, keruk dagingnya.')]
for fid, nm, g, cara in FRUITS:
    R('buah_' + fid, nm, 'U', 'buah|sehat', 'f', '', 0, [('Buah', f'{fid}:{g}')], [cara + ' ~ 3 ~ '])
R('saladbuah', 'Salad buah', 'U', 'buah|indo', 'sf', '', 0,
  [('Buah', 'semangka:50,melon:50,apel:40,anggur:30,mangga:40'), ('Saus', 'mayo:15,susu:15,keju:8:parut')],
  ['Potong dadu semua buah, dinginkan ~ 8 ~ ', 'Campur mayones dan susu, tuang di atas buah, taburi keju ~ 2 ~ '])
R('jusalpukat', 'Jus alpukat', 'U', 'buah|indo', 'sf', 'b', 0,
  [('Bahan', 'alpukat:100,susu:100,gula:5,coklat:2:opsional')],
  ['Blender alpukat, susu, gula dan es batu sampai halus ~ 2 ~ ', 'Tuang ke gelas, beri sedikit cokelat bila suka'])
R('esbuah', 'Es buah segar', 'U', 'buah|indo', 'sf', '', 0,
  [('Buah', 'semangka:50,melon:50,nanas:30,kelapamuda:30'), ('Kuah', 'susu:30,gula:10')],
  ['Potong dadu buah, campur dengan kelapa muda ~ 8 ~ ', 'Tuang susu, gula cair dan es batu'])

# ---------------- MPASI ----------------
LMK = 'Lemak tambahan'
TX69 = '6–8 bulan: saring atau lumatkan sampai halus. 9–11 bulan: cukup cincang halus atau lumat kasar'
def B(id, nama, tahap, waktu, groups, steps, catatan=''):
    R(id, nama, 'B', tahap, waktu, '', 0, groups, steps, catatan)

# makan utama 6-11 bulan
B('mp_ayamwortel', 'Bubur ayam wortel', 'b6|b9', 'm',
  [('Bahan', 'beras:15,dada:30:cincang,wortel:25'), (LMK, 'butter:4')],
  ['Rebus beras dengan 200 ml air sampai jadi bubur kental ~ 25 ~ kecil',
   'Masukkan ayam cincang dan wortel parut, masak sampai matang dan empuk ~ 10 ~ kecil',
   TX69 + ' ~ 3 ~ ', 'Tambahkan butter selagi hangat, aduk rata'],
  'Tanpa garam dan gula. Lemak tambahan menambah energi.')
B('mp_hatibayam', 'Bubur hati ayam bayam', 'b6|b9', 'm',
  [('Bahan', 'beras:15,ati:25:cincang,bayam:20'), (LMK, 'minyak:4')],
  ['Rebus hati ayam sampai matang sempurna, cincang ~ 12 ~ sedang',
   'Masak beras dengan 200 ml air sampai jadi bubur ~ 25 ~ kecil',
   'Masukkan hati dan bayam, masak 3 menit ~ 3 ~ kecil', TX69 + ' ~ 3 ~ ', 'Tambahkan minyak, aduk'],
  'Hati ayam kaya zat besi. Tanpa garam dan gula.')
B('mp_sapibrokoli', 'Bubur daging sapi kentang brokoli', 'b6|b9', 'm',
  [('Bahan', 'sapig:30,kentang:40,brokoli:20'), (LMK, 'butter:4')],
  ['Kukus atau rebus kentang dan brokoli sampai sangat empuk ~ 15 ~ sedang',
   'Masak daging giling dengan sedikit air sampai matang ~ 8 ~ sedang',
   'Haluskan semuanya dengan sedikit air rebusan. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan butter, aduk'],
  'Tanpa garam dan gula.')
B('mp_dorilabu', 'Bubur ikan dori labu kuning', 'b6|b9', 'm',
  [('Bahan', 'beras:15,dori:30,labuk:30'), (LMK, 'santan:10')],
  ['Kukus fillet dori dan labu kuning sampai matang; periksa dan buang duri ~ 12 ~ sedang',
   'Masak beras dengan santan dan 200 ml air jadi bubur ~ 25 ~ kecil',
   'Campur ikan dan labu. ' + TX69 + ' ~ 4 ~ '], 'Tanpa garam dan gula.')
B('mp_telurtahu', 'Bubur telur tahu labu siam', 'b6|b9', 'm',
  [('Bahan', 'beras:15,telur:30,tahu:20,labu:25'), (LMK, 'minyak:4')],
  ['Masak beras dengan 200 ml air jadi bubur ~ 25 ~ kecil',
   'Masukkan labu siam cincang dan tahu, masak sampai empuk ~ 6 ~ kecil',
   'Masukkan kocokan telur sambil diaduk sampai telur matang sempurna ~ 3 ~ kecil',
   TX69 + ' ~ 3 ~ ', 'Tambahkan minyak, aduk'], 'Tanpa garam dan gula.')
B('mp_nilatomat', 'Bubur ikan nila tomat', 'b6|b9', 'm',
  [('Bahan', 'beras:15,nilafil:30,tomat:20,wortel:15'), (LMK, 'butter:4')],
  ['Kukus fillet nila sampai matang, buang duri ~ 10 ~ sedang',
   'Masak beras dengan tomat, wortel dan 200 ml air jadi bubur ~ 25 ~ kecil',
   'Masukkan ikan. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan butter'], 'Tanpa garam dan gula.')
B('mp_ubiayam', 'Bubur ubi ayam keju', 'b6|b9', 'm',
  [('Bahan', 'ubi:40,dada:25,keju:5:parut'), (LMK, 'butter:4')],
  ['Kukus ubi dan ayam sampai matang ~ 18 ~ sedang',
   'Haluskan dengan sedikit air matang. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan butter dan keju parut, aduk'],
  'Keju dalam jumlah kecil boleh; tanpa garam dan gula tambahan.')
B('mp_tempeayam', 'Bubur tempe ayam kangkung', 'b6|b9', 'm',
  [('Bahan', 'beras:15,tempe:20,dada:20,kangkung:20'), (LMK, 'santan:10')],
  ['Kukus tempe dan ayam sampai matang ~ 12 ~ sedang',
   'Masak beras dengan santan dan 200 ml air jadi bubur, masukkan daun kangkung 3 menit terakhir ~ 28 ~ kecil',
   'Campur semua. ' + TX69 + ' ~ 4 ~ '], 'Tanpa garam dan gula.')
B('mp_sapijagung', 'Bubur daging sapi jagung wortel', 'b6|b9', 'm',
  [('Bahan', 'beras:15,sapig:30,jagung:20,wortel:15'), (LMK, 'minyak:4')],
  ['Masak daging giling dengan sedikit air sampai matang ~ 8 ~ sedang',
   'Masak beras, jagung sisir dan wortel dengan 220 ml air jadi bubur ~ 25 ~ kecil',
   'Campur daging. ' + TX69 + ' (jagung disaring kulitnya untuk 6–8 bulan) ~ 5 ~ ', 'Tambahkan minyak'],
  'Tanpa garam dan gula.')
B('mp_udangjagung', 'Nasi tim udang jagung', 'b9', 'm',
  [('Bahan', 'beras:15,udang:25:kupas, cincang,jagung:20,bayam:15'), (LMK, 'butter:4')],
  ['Tim beras dengan 150 ml air sampai lembek ~ 25 ~ kecil',
   'Masukkan udang cincang, jagung dan bayam, masak sampai udang matang ~ 6 ~ kecil',
   'Cincang halus atau lumat kasar ~ 3 ~ ', 'Tambahkan butter'],
  'Perkenalkan udang dalam jumlah kecil dulu dan amati reaksi alergi. Tanpa garam dan gula.')
B('mp_timayam', 'Nasi tim ayam jamur', 'b9', 'm',
  [('Bahan', 'beras:18,dada:30:cincang,jamur:15:cincang halus,wortel:15'), (LMK, 'minyak:4')],
  ['Campur beras, ayam, jamur, wortel dan 150 ml air di mangkuk tahan panas ~ 3 ~ ',
   'Kukus sampai nasi lembek dan ayam matang ~ 35 ~ sedang', 'Aduk dengan minyak, cincang lagi bila perlu ~ 2 ~ '],
  'Tanpa garam dan gula.')
# makan 12-23 bulan (makanan keluarga lembek)
B('mp_sopayam', 'Nasi lembek sop ayam', 'b12', 'm',
  [('Bahan', 'beras:20,dada:35,wortel:20,kentang:30,buncis:10'), ('Bumbu', 'bp:2,garam:0.3'), (LMK, 'minyak:4')],
  ['Masak nasi dengan air lebih banyak agar lembek ~ 25 ~ ',
   'Rebus ayam dengan bawang putih, masukkan kentang, wortel dan buncis potong kecil sampai empuk ~ 20 ~ sedang',
   'Beri sedikit sekali garam; potong ayam kecil-kecil ~ 2 ~ ', 'Sajikan sop di atas nasi lembek'],
  'Bisa diambil dari sop keluarga sebelum dibumbui.')
B('mp_ikantomat', 'Nasi ikan dori saus tomat', 'b12', 'm',
  [('Bahan', 'beras:20,dori:40,tomat:30,bombay:10'), ('Bumbu', 'butter:5,garam:0.3')],
  ['Masak nasi lembek ~ 25 ~ ',
   'Tumis bombay dengan butter, masukkan tomat cincang sampai jadi saus ~ 6 ~ kecil',
   'Masukkan ikan potong dadu, masak sampai matang, beri sedikit garam ~ 5 ~ kecil'])
B('mp_orakarik', 'Nasi telur orak-arik sayur', 'b12', 'm',
  [('Bahan', 'beras:20,telur:50,wortel:15,dbawang:3'), ('Bumbu', 'minyak:5,garam:0.3')],
  ['Masak nasi lembek ~ 25 ~ ', 'Kocok telur dengan wortel parut dan daun bawang cincang ~ 2 ~ ',
   'Orak-arik sampai matang sempurna, beri sedikit garam ~ 4 ~ kecil'])
B('mp_makaroni', 'Sup makaroni daging', 'b12', 'm',
  [('Bahan', 'pasta:20:makaroni,sapig:35,wortel:20,kol:15'), ('Bumbu', 'bp:2,garam:0.3,minyak:4')],
  ['Rebus makaroni sampai sangat empuk ~ 12 ~ sedang',
   'Bentuk daging giling jadi bola kecil, rebus dengan bawang putih, wortel dan kol sampai matang ~ 15 ~ sedang',
   'Masukkan makaroni, beri sedikit garam ~ 2 ~ '])
B('mp_mikuah', 'Mi kuah ayam sayur', 'b12', 'm',
  [('Bahan', 'mie:25,dada:35,sawi:20,wortel:15'), ('Bumbu', 'bp:2,garam:0.3,minyak:4')],
  ['Rebus ayam dengan bawang putih jadi kaldu, suwir ayam ~ 20 ~ sedang',
   'Rebus mi sampai lembut, potong pendek ~ 5 ~ sedang', 'Masukkan wortel dan sawi ke kaldu, lalu mi dan ayam ~ 5 ~ sedang'])
B('mp_semur', 'Nasi semur daging kentang', 'b12', 'm',
  [('Bahan', 'beras:20,sapi:35:potong kecil,kentang:30'), ('Bumbu', 'kecap:4,bp:2,bm:2,minyak:4')],
  ['Rebus daging sampai sangat empuk ~ 50 ~ sedang',
   'Tumis bawang, masukkan daging, kentang, sedikit kecap dan air, masak sampai kentang empuk ~ 20 ~ kecil',
   'Potong kecil; sajikan dengan nasi lembek'], 'Ambil dari semur keluarga sebelum ditambah cabai.')
B('mp_sopikan', 'Sup ikan tahu', 'b12', 'm',
  [('Bahan', 'beras:20,nilafil:35,tahu:30,tomat:15,seledri:1'), ('Bumbu', 'bp:2,jahe:1,garam:0.3')],
  ['Didihkan air dengan bawang putih dan jahe ~ 4 ~ sedang',
   'Masukkan tahu dan ikan potong dadu, masak sampai matang ~ 8 ~ kecil',
   'Masukkan tomat dan sedikit garam; sajikan dengan nasi lembek'])
B('mp_perkedel', 'Perkedel daging kukus', 'b12', 'm',
  [('Bahan', 'kentang:40,sapig:30,telur:15'), ('Bumbu', 'bm:2,dbawang:2,garam:0.3,minyak:3')],
  ['Kukus kentang, haluskan ~ 18 ~ sedang', 'Campur dengan daging giling, telur, bawang dan daun bawang ~ 4 ~ ',
   'Bentuk bulat kecil, kukus sampai matang lalu panggang sebentar di teflon ~ 20 ~ sedang'])
B('mp_pastakeju', 'Pasta keju brokoli', 'b12', 'm',
  [('Bahan', 'pasta:25,brokoli:25,dada:25:cincang'), ('Saus', 'susu:40,keju:8,butter:4')],
  ['Rebus pasta sampai lembut dan brokoli sampai empuk ~ 12 ~ sedang',
   'Masak ayam cincang dengan butter, tuang susu dan keju sampai jadi saus ~ 6 ~ kecil',
   'Campur dengan pasta dan brokoli, potong kecil'])
# selingan
B('mp_purepisang', 'Puree pisang', 'b6|b9', 's', [('Bahan', 'pisang:60')], ['Lumatkan pisang matang dengan garpu sampai halus ~ 3 ~ '], 'Tanpa gula.')
B('mp_purepepaya', 'Puree pepaya', 'b6|b9', 's', [('Bahan', 'pepaya:70')], ['Lumatkan pepaya matang sampai halus ~ 3 ~ '])
B('mp_purealpukat', 'Puree alpukat', 'b6|b9', 's', [('Bahan', 'alpukat:50')], ['Keruk dan lumatkan alpukat matang ~ 3 ~ '], 'Alpukat kaya lemak sehat; tanpa gula atau kental manis.')
B('mp_purelabu', 'Puree labu kuning', 'b6|b9', 's', [('Bahan', 'labuk:60'), (LMK, 'butter:3')], ['Kukus labu kuning sampai empuk ~ 15 ~ sedang', 'Haluskan dengan butter ~ 3 ~ '])
B('mp_pureapel', 'Puree apel kukus', 'b6|b9', 's', [('Bahan', 'apel:70')], ['Kupas apel, potong, kukus sampai lunak ~ 12 ~ sedang', 'Haluskan ~ 3 ~ '])
B('mp_puremangga', 'Puree mangga', 'b9', 's', [('Bahan', 'mangga:60')], ['Lumatkan daging mangga matang ~ 3 ~ '])
B('mp_kentangstik', 'Kentang kukus stik', 'b9|b12', 's', [('Bahan', 'kentang:60'), (LMK, 'butter:3')], ['Potong kentang seukuran jari, kukus sampai lunak ~ 15 ~ sedang', 'Olesi sedikit butter; pastikan bisa dilumatkan dengan jari'], 'Finger food untuk melatih makan sendiri.')
B('mp_pisangpotong', 'Pisang potong (finger food)', 'b9|b12', 's', [('Bahan', 'pisang:60')], ['Potong pisang memanjang seukuran jari ~ 2 ~ '])
B('mp_dadargulung', 'Telur dadar gulung', 'b9|b12', 's', [('Bahan', 'telur:50,wortel:10:parut halus'), (LMK, 'minyak:3')], ['Kocok telur dengan wortel parut ~ 2 ~ ', 'Dadar tipis dengan api kecil sampai matang sempurna, gulung dan potong ~ 5 ~ kecil'])
B('mp_pancake', 'Pancake pisang bayi', 'b9|b12', 's', [('Bahan', 'pisang:50,telur:25,tepung:10')], ['Lumatkan pisang, campur telur dan tepung ~ 3 ~ ', 'Masak kecil-kecil di teflon olesan tipis, balik sekali ~ 8 ~ kecil'], 'Tanpa gula; manis dari pisang.')
B('mp_puding', 'Puding roti susu', 'b9|b12', 's', [('Bahan', 'roti:25,susu:60,telur:20,pisang:20')], ['Sobek roti, rendam dengan campuran susu dan telur ~ 5 ~ ', 'Tambahkan pisang lumat, kukus sampai set ~ 20 ~ sedang'])
B('mp_kacanghijau', 'Bubur kacang hijau saring', 'b9|b12', 's', [('Bahan', 'kcijo:20,santan:15')], ['Rebus kacang hijau sampai pecah dan sangat empuk ~ 40 ~ sedang', 'Saring atau haluskan, tambahkan santan, masak sebentar ~ 5 ~ kecil'], 'Tanpa gula untuk bayi di bawah 1 tahun.')
B('mp_buahlunak', 'Buah potong lunak', 'b12', 's', [('Bahan', 'melon:50,pepaya:40')], ['Potong dadu kecil melon dan pepaya matang ~ 4 ~ '])
B('mp_jagungkeju', 'Jagung kukus keju', 'b12', 's', [('Bahan', 'jagung:50,keju:5'), (LMK, 'butter:3')], ['Kukus jagung sisir sampai empuk ~ 15 ~ sedang', 'Aduk dengan butter dan keju parut'])
B('mp_rotikeju', 'Roti panggang keju', 'b12', 's', [('Bahan', 'roti:30,keju:8,butter:3')], ['Olesi roti dengan butter, taburi keju, panggang di teflon sampai keju leleh ~ 4 ~ kecil', 'Potong memanjang seukuran jari'])

# MPASI nabati (untuk keluarga vegetarian/vegan) — tetap dianjurkan konsultasi dokter anak
VEGNOTE = 'Versi nabati. IDAI menganjurkan protein hewani untuk MPASI; bila keluarga vegetarian/vegan, konsultasikan kebutuhan zat besi dan protein bayi ke dokter anak.'
B('mp_tahutempe', 'Bubur tahu tempe bayam', 'b6|b9', 'm',
  [('Bahan', 'beras:15,tahu:30,tempe:20,bayam:20'), (LMK, 'santan:12')],
  ['Kukus tahu dan tempe sampai matang ~ 12 ~ sedang',
   'Masak beras dengan santan dan 200 ml air jadi bubur, masukkan bayam 3 menit terakhir ~ 28 ~ kecil',
   'Campur semua. ' + TX69 + ' ~ 4 ~ '], VEGNOTE)
B('mp_kacangmerah', 'Bubur kacang merah labu', 'b6|b9', 'm',
  [('Bahan', 'beras:15,kacmerah:15:rendam semalam,labuk:30'), (LMK, 'minyak:5')],
  ['Rebus kacang merah yang sudah direndam sampai sangat empuk ~ 50 ~ sedang',
   'Masak beras dan labu kuning dengan 200 ml air jadi bubur ~ 25 ~ kecil',
   'Campur dengan kacang merah. ' + TX69 + ' (kulit kacang disaring untuk 6–8 bulan) ~ 5 ~ ', 'Tambahkan minyak'], VEGNOTE)
B('mp_timtahu', 'Nasi tim tahu jamur brokoli', 'b9|b12', 'm',
  [('Bahan', 'beras:18,tahu:35,jamur:15,brokoli:20'), (LMK, 'minyak:5')],
  ['Campur beras, tahu cincang, jamur, brokoli dan 150 ml air di mangkuk tahan panas ~ 3 ~ ',
   'Kukus sampai nasi lembek ~ 35 ~ sedang', 'Aduk dengan minyak, cincang sesuai usia ~ 2 ~ '], VEGNOTE)
B('mp_soptahu', 'Nasi lembek sop tahu tempe', 'b12', 'm',
  [('Bahan', 'beras:20,tahu:30,tempe:25,wortel:20,kentang:25'), ('Bumbu', 'bp:2,garam:0.3,minyak:4')],
  ['Masak nasi lembek ~ 25 ~ ', 'Rebus wortel dan kentang dengan bawang putih sampai empuk ~ 15 ~ sedang',
   'Masukkan tahu dan tempe potong kecil, beri sedikit garam ~ 5 ~ kecil'], VEGNOTE)
