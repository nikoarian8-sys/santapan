# Batch 2: more Indonesian home dishes, with many vegan options.
from recipes import R, BK, BH, BU, UT, SY, LN, SB

KC = 'Bumbu kacang'

# ---------- MENU LENGKAP ----------
R('ketoprak', 'Ketoprak', 'U', 'indo', 'l', '', 1,
  [(UT, 'tahu:80,bihun:25,tauge:30,timun:30:iris'), (KC, 'kacang:35:goreng,bp:3,crw:3,gmerah:8,garam:1'),
   (LN, 'kecap:10,bm:5:goreng jadi bawang goreng,telur:30:opsional, dadar atau rebus,minyak:8')],
  ['Goreng tahu sampai kulitnya kering, potong dadu ~ 8 ~ sedang',
   'Seduh bihun dan tauge dengan air panas, tiriskan ~ 3 ~ ',
   'Ulek kacang goreng, bawang putih, cabai rawit, gula merah dan garam, tambahkan air hangat sampai kental ~ 8 ~ ',
   'Tata nasi (pengganti ketupat), bihun, tauge, timun dan tahu, siram bumbu kacang dan kecap, taburi bawang goreng ~ 3 ~ '],
  'Tanpa telur, ketoprak sudah vegan.')
R('lotek', 'Lotek', 'U', 'sunda', 'l', '', 1,
  [(SY, 'bayam:40,kcpj:30,tauge:30,kol:30,labu:40'), ('Lauk', 'tahu:40,tempe:30,minyak:6'),
   (KC, 'kacang:35:goreng,cmb:5,bp:3,gmerah:8,asam:2,garam:1')],
  ['Rebus sayuran satu per satu sebentar, tiriskan ~ 10 ~ besar',
   'Goreng tahu dan tempe, potong ~ 8 ~ sedang',
   'Ulek bumbu kacang dengan cabai, bawang putih, gula merah, asam dan garam, encerkan dengan air hangat ~ 8 ~ ',
   'Aduk sayuran dengan bumbu langsung di cobek, sajikan dengan nasi, tahu dan tempe'],
  'Lotek vegan sepenuhnya.')
R('pecelsy', 'Pecel sayur', 'U', 'jawa', 'bl', '', 1,
  [(SY, 'bayam:40,tauge:30,kcpj:30,kol:30,timun:20'), ('Bumbu pecel', 'kacang:35:goreng,cmb:6,bp:3,gmerah:8,asam:2,rempah:1:daun jeruk,garam:1'),
   ('Pelengkap', 'tempe:40:goreng,minyak:6')],
  ['Rebus sayuran (kecuali timun) satu per satu sebentar, tiriskan ~ 10 ~ besar',
   'Goreng tempe ~ 6 ~ sedang',
   'Ulek kacang goreng, cabai, bawang putih, gula merah, asam, daun jeruk dan garam, encerkan dengan air panas ~ 8 ~ ',
   'Sajikan nasi, sayuran dan tempe, siram bumbu pecel'],
  'Bumbu pecel bisa dibuat sekaligus banyak lalu disimpan kering di toples.')
R('tutug', 'Nasi tutug oncom', 'U', 'sunda', 'bld', '', 0,
  [(UT, 'beras:80:masak jadi nasi,oncom:50'), ('Bumbu', 'bm:6:iris,bp:4:iris,crw:3,kemangi:5,garam:1'), (LN, 'minyak:8')],
  ['Masak beras jadi nasi (lihat Nasi putih) ~ 30 ~ ',
   'Bakar atau sangrai oncom sampai harum, hancurkan ~ 6 ~ sedang',
   'Tumis bawang dan cabai sampai harum, masukkan oncom dan garam ~ 4 ~ sedang',
   'Aduk ("tutug") oncom dengan nasi hangat dan kemangi sampai rata ~ 3 ~ '],
  'Vegan. Enak dengan tahu goreng dan lalapan.')
R('rawon', 'Rawon', 'U', 'jawa', 'ld', '', 1,
  [(UT, 'sapi:90:potong dadu'), (BH, 'kluwek:8:ambil isinya,bm:8,bp:5,kemiri:4,kunyit:2,jahe:3'), (BU, 'lengkuas:3,serai:4,rempah:1:daun salam & jeruk,garam:2'),
   ('Pelengkap', 'tauge:30,minyak:6')],
  ['Rebus daging sampai empuk ~ 50 ~ sedang',
   'Rendam isi kluwek dengan air panas, haluskan bersama bumbu lain ~ 8 ~ ',
   'Tumis bumbu halus bersama lengkuas, serai, daun salam dan daun jeruk sampai harum ~ 6 ~ sedang',
   'Masukkan tumisan ke rebusan daging, beri garam, masak agar bumbu meresap ~ 20 ~ kecil',
   'Seduh tauge, sajikan rawon dengan nasi dan tauge'])
R('nasgorsy', 'Nasi goreng sayur', 'U', 'indo|sehat', 'bld', '', 0,
  [(UT, 'beras:80:masak jadi nasi'), (SY, 'kol:30:iris,wortel:20:dadu kecil,sawi:30'), (BH, 'bm:8,bp:5,cmk:6'), (LN, 'kecap:10,minyak:10,garam:1')],
  ['Masak beras jadi nasi, dinginkan ~ 30 ~ ',
   'Tumis bumbu halus sampai harum ~ 3 ~ sedang',
   'Masukkan wortel, kol dan sawi, tumis sampai layu ~ 3 ~ besar',
   'Masukkan nasi, kecap dan garam, aduk sampai rata dan agak kering ~ 5 ~ besar'],
  'Vegan.')
R('bihunsy', 'Bihun goreng sayur', 'U', 'chindo|sehat', 'bld', '', 0,
  [(UT, 'bihun:60'), (SY, 'kol:30,wortel:20,sawi:30,tauge:20'), ('Bumbu', 'bp:5,bm:5,kecap:10,minyak:10,garam:1')],
  ['Seduh bihun 3 menit, tiriskan ~ 3 ~ ',
   'Tumis bawang sampai harum, masukkan wortel dan kol ~ 4 ~ sedang',
   'Masukkan bihun, sawi, tauge, kecap dan garam, aduk cepat sampai rata ~ 4 ~ besar'],
  'Vegan.')
R('sotobening', 'Soto bening sayur', 'U', 'jawa|sehat', 'ld', '', 1,
  [(SY, 'kol:40,tauge:30,wortel:30,dbawang:5,seledri:3'), ('Isian', 'tahu:60:goreng,bihun:15'), (BK, 'kunyit:3,bm:6,bp:5,kemiri:3,bkering:1'),
   (BU, 'serai:4,rempah:1,garam:2,jnipis:5'), (LN, 'minyak:6')],
  ['Tumis bumbu halus dengan serai dan daun salam sampai harum ~ 5 ~ sedang',
   'Tuang air, didihkan, masukkan wortel dan garam ~ 10 ~ sedang',
   'Goreng tahu, potong dadu; seduh bihun ~ 8 ~ sedang',
   'Tata kol, tauge, bihun dan tahu di mangkuk, siram kuah panas, beri seledri dan jeruk nipis'],
  'Soto versi vegan.')
# camilan
R('sumsum', 'Bubur sumsum', 'U', 'jawa', 'bs', '', 0,
  [('Bubur', 'tepbrs:30,santan:40,garam:1,rempah:1:daun pandan'), ('Kinca', 'gmerah:20')],
  ['Larutkan tepung beras dengan santan, air (1 : 5) dan garam ~ 2 ~ ',
   'Masak sambil terus diaduk sampai mengental dan meletup ~ 10 ~ kecil',
   'Rebus gula merah dengan sedikit air dan daun pandan jadi kinca ~ 6 ~ sedang',
   'Sajikan bubur disiram kinca'], 'Vegan.')
R('rujak', 'Rujak buah', 'U', 'indo|sehat', 's', '', 0,
  [('Buah', 'pepaya:60,nanas:50,bengkuang:50,timun:40'), ('Bumbu rujak', 'gmerah:15,asam:3,crw:2,kacang:10:sangrai,garam:1')],
  ['Kupas dan potong buah ~ 8 ~ ',
   'Ulek gula merah, asam, cabai rawit, kacang sangrai dan garam dengan sedikit air ~ 5 ~ ',
   'Sajikan buah dengan bumbu rujak'], 'Vegan.')
R('gejrot', 'Tahu gejrot', 'U', 'sunda', 's', '', 0,
  [(UT, 'tahu:80'), ('Kuah', 'gmerah:10,kecap:5,asam:2,bm:5,bp:3,crw:3,garam:1'), (LN, 'minyak:8')],
  ['Goreng tahu sampai kering, potong-potong ~ 8 ~ sedang',
   'Rebus gula merah, kecap, asam dan garam dengan 100 ml air, dinginkan ~ 5 ~ sedang',
   'Ulek kasar bawang merah, bawang putih dan cabai, siram kuah, masukkan tahu ~ 3 ~ '], 'Vegan.')
R('cireng', 'Cireng', 'U', 'sunda', 's', '', 0,
  [('Adonan', 'tapioka:50,bp:2:haluskan,dbawang:3:iris,garam:1'), (LN, 'minyak:12')],
  ['Didihkan 50 ml air dengan bawang putih dan garam, siram ke sebagian tapioka, aduk ~ 3 ~ sedang',
   'Tambahkan sisa tapioka dan daun bawang, uleni sampai bisa dibentuk ~ 5 ~ ',
   'Bentuk pipih, goreng dengan api sedang sampai mengembang dan renyah ~ 8 ~ sedang'], 'Vegan.')
R('jamurcrispy', 'Jamur crispy', 'U', 'indo', 's', '', 0,
  [(UT, 'jamur:80:suwir, peras'), ('Pelapis', 'tepung:20,tepbrs:10,bp:2:haluskan,bkering:1,garam:1'), (LN, 'minyak:12')],
  ['Suwir jamur, peras airnya ~ 4 ~ ',
   'Campur tepung, tepung beras, bawang putih, merica dan garam ~ 2 ~ ',
   'Balur jamur dengan tepung kering, celup air, balur lagi ~ 4 ~ ',
   'Goreng sampai kering keemasan ~ 8 ~ sedang'], 'Vegan.')
R('bakjagung', 'Bakwan jagung', 'U', 'indo', 's', '', 0,
  [(UT, 'jagung:80:sisir'), ('Adonan', 'tepung:25,bm:4:iris,bp:2,dbawang:3,seledri:2,garam:1'), (LN, 'minyak:12')],
  ['Ulek kasar sebagian jagung agar adonan lengket ~ 3 ~ ',
   'Campur jagung, tepung, bawang, daun bawang, seledri, garam dan sedikit air ~ 3 ~ ',
   'Goreng sesendok-sesendok sampai kering ~ 10 ~ sedang'], 'Vegan.')
R('getuk', 'Getuk singkong', 'U', 'jawa', 's', 's', 0,
  [(UT, 'singkong:100'), (LN, 'gmerah:15,kelapa:20,garam:1')],
  ['Kukus singkong sampai empuk ~ 25 ~ besar',
   'Tumbuk singkong panas dengan gula merah dan garam sampai halus ~ 8 ~ ',
   'Bentuk, sajikan dengan kelapa parut yang dikukus sebentar ~ 5 ~ '], 'Vegan.')
R('kolaklabu', 'Kolak labu', 'U', 'indo', 's', '', 0,
  [(UT, 'labuk:80:potong dadu'), ('Kuah', 'santan:40,gmerah:20,rempah:1:daun pandan,garam:1')],
  ['Rebus gula merah dan daun pandan dengan 200 ml air ~ 5 ~ sedang',
   'Masukkan labu kuning, masak sampai empuk ~ 12 ~ sedang',
   'Tuang santan, aduk sampai mendidih ~ 4 ~ kecil'], 'Vegan.')

# ---------- LAUK ----------
R('tempenyet', 'Tempe penyet sambal', 'L', 'jawa', '', '', 1,
  [(UT, 'tempe:100'), ('Bumbu rendam', 'bp:3,garam:1'), (SB, 'cmk:8,crw:5,tomat:20,bm:5,gmerah:3,garam:1'), (LN, 'minyak:15')],
  ['Rendam tempe dengan air bawang putih dan garam 10 menit ~ 10 ~ ',
   'Goreng tempe sampai kecokelatan ~ 8 ~ sedang',
   'Goreng bahan sambal sebentar, ulek dengan gula merah dan garam ~ 8 ~ sedang',
   'Taruh tempe di atas sambal, penyet dengan ulekan'], 'Vegan.')
R('tahunyet', 'Tahu penyet sambal', 'L', 'jawa', '', '', 1,
  [(UT, 'tahu:120'), ('Bumbu rendam', 'bp:3,garam:1'), (SB, 'cmk:8,crw:5,tomat:20,bm:5,gmerah:3,garam:1'), (LN, 'minyak:15')],
  ['Rendam tahu dengan air bawang putih dan garam 10 menit ~ 10 ~ ',
   'Goreng tahu sampai kulitnya kering ~ 10 ~ sedang',
   'Goreng bahan sambal sebentar, ulek kasar ~ 8 ~ sedang',
   'Penyet tahu di atas sambal'], 'Vegan.')
R('semurtahu', 'Semur tahu tempe', 'L', 'indo|jawa', '', '', 1,
  [(UT, 'tahu:70,tempe:50,kentang:50'), (BH, 'bm:6,bp:4,bkering:1'), (BU, 'rempah:1:daun salam'), (LN, 'kecap:20,minyak:10')],
  ['Goreng tahu, tempe dan kentang sebentar ~ 10 ~ sedang',
   'Tumis bumbu halus dengan daun salam sampai harum ~ 4 ~ sedang',
   'Masukkan kecap dan 150 ml air per porsi, lalu tahu, tempe dan kentang ~ 2 ~ sedang',
   'Masak sampai kuah mengental ~ 15 ~ kecil'], 'Vegan.')
R('keringtempe', 'Kering tempe kacang', 'L', 'jawa', '', '', 1,
  [(UT, 'tempe:80:iris korek api,kacang:15'), ('Bumbu', 'bm:6:iris,bp:4:iris,cmb:6:iris,lengkuas:3,rempah:1,gmerah:15,asam:2,garam:1'), (LN, 'minyak:15')],
  ['Goreng tempe sampai kering dan renyah; goreng kacang ~ 12 ~ sedang',
   'Tumis bawang, cabai, lengkuas dan daun salam sampai harum ~ 3 ~ sedang',
   'Masukkan gula merah, asam, garam dan 2 sdm air, masak sampai karamel kental ~ 4 ~ kecil',
   'Masukkan tempe dan kacang, aduk cepat sampai terbalut, matikan api ~ 2 ~ kecil'],
  'Vegan. Tahan 1–2 minggu di toples tertutup.')
R('osengtempe', 'Oseng tempe cabai hijau', 'L', 'jawa', '', '', 1,
  [(UT, 'tempe:100:potong kotak kecil'), ('Bumbu', 'chj:20:iris serong,bm:6:iris,bp:4:iris,lengkuas:3,rempah:1,gmerah:4,kecap:5,garam:1'), (LN, 'minyak:10')],
  ['Goreng tempe setengah kering ~ 6 ~ sedang',
   'Tumis bawang, lengkuas dan daun salam sampai harum ~ 3 ~ sedang',
   'Masukkan cabai hijau, tumis sampai layu ~ 2 ~ sedang',
   'Masukkan tempe, gula merah, kecap, garam dan 3 sdm air, aduk sampai kering ~ 4 ~ sedang'], 'Vegan.')
R('tahukuning', 'Tahu tempe bumbu kuning', 'L', 'indo|sunda', '', '', 1,
  [(UT, 'tahu:70,tempe:50'), (BK, 'kunyit:4,bm:6,bp:4,kemiri:3,bkering:1'), (BU, 'serai:4,rempah:1,lengkuas:3,garam:2'), (LN, 'minyak:12')],
  ['Ungkep tahu dan tempe dengan bumbu kuning, bumbu cemplung dan air sampai air habis ~ 25 ~ sedang',
   'Goreng sampai kuning kecokelatan ~ 8 ~ sedang'], 'Vegan. Bisa diungkep sekaligus untuk beberapa hari.')
R('tempebalado', 'Tempe balado', 'L', 'padang|indo', '', '', 1,
  [(UT, 'tempe:100:potong tipis'), ('Balado', 'cmk:15,bm:10,tomat:20,gmerah:3,garam:1'), (LN, 'minyak:15')],
  ['Goreng tempe sampai kering ~ 8 ~ sedang',
   'Tumis bahan balado yang digiling kasar sampai matang dan berminyak ~ 8 ~ sedang',
   'Masukkan tempe, aduk rata ~ 2 ~ kecil'], 'Vegan.')
R('botok', 'Botok tahu tempe', 'L', 'jawa', '', 's', 1,
  [(UT, 'tahu:50,tempe:40,kelapa:30'), (BH, 'bm:6,bp:3,cmb:4,gmerah:3,garam:1'), (BU, 'rempah:1,tomat:15:iris,kemangi:4'), (LN, 'dpisang:30')],
  ['Hancurkan tahu dan potong kecil tempe ~ 5 ~ ',
   'Campur dengan kelapa parut, bumbu halus, tomat dan kemangi ~ 4 ~ ',
   'Bungkus dengan daun pisang bersama daun salam ~ 8 ~ ',
   'Kukus sampai matang ~ 30 ~ sedang'], 'Vegan.')
R('pepesjamur', 'Pepes jamur kemangi', 'L', 'sunda|sehat', '', 's', 1,
  [(UT, 'jamur:100:suwir'), (BK, 'kunyit:3,bm:6,bp:4,kemiri:3,cmb:5,garam:1'), (BU, 'tomat:15,kemangi:5,rempah:1'), (LN, 'dpisang:30')],
  ['Aduk jamur dengan bumbu halus, tomat dan kemangi ~ 4 ~ ',
   'Bungkus dengan daun pisang ~ 8 ~ ',
   'Kukus sampai matang ~ 25 ~ sedang'], 'Vegan.')
R('perkedeltahu', 'Perkedel tahu', 'L', 'indo', '', '', 1,
  [(UT, 'tahu:100,telur:20'), ('Bumbu', 'bp:3,bm:4,dbawang:4,seledri:2,bkering:1,garam:1,tepung:5'), (LN, 'minyak:12')],
  ['Hancurkan tahu, peras airnya ~ 4 ~ ',
   'Campur dengan telur, bumbu, daun bawang, seledri dan tepung ~ 3 ~ ',
   'Bentuk bulat pipih, goreng sampai kecokelatan ~ 10 ~ sedang'])
R('aylengkuas', 'Ayam goreng lengkuas', 'L', 'indo|sunda', '', '', 1,
  [(UT, 'ayam:150'), (BK, 'kunyit:4,bm:6,bp:5,kemiri:3,bkering:1'), ('Lengkuas', 'lengkuas:25:parut'), (BU, 'serai:4,rempah:1,garam:2'), (LN, 'minyak:15')],
  ['Ungkep ayam dengan bumbu halus, lengkuas parut, serai, daun salam, garam dan air ~ 35 ~ sedang',
   'Angkat ayam, saring ampas lengkuas ~ 2 ~ ',
   'Goreng ayam, lalu goreng ampas lengkuas jadi serundeng ~ 12 ~ sedang'])
R('opor', 'Opor ayam', 'L', 'jawa|indo', '', '', 1,
  [(UT, 'ayam:150'), (BH, 'bm:8,bp:5,kemiri:5,bkering:1,jahe:3'), (BU, 'lengkuas:3,serai:4,rempah:1,garam:2'), (LN, 'santan:100,minyak:6')],
  ['Tumis bumbu halus dengan lengkuas, serai dan daun salam sampai harum ~ 5 ~ sedang',
   'Masukkan ayam, aduk sampai berubah warna ~ 5 ~ sedang',
   'Tuang santan dan air, masak sambil diaduk agar santan tidak pecah ~ 35 ~ kecil'])
R('aykemangi', 'Ayam suwir kemangi', 'L', 'manado|sunda', '', '', 1,
  [(UT, 'dada:110'), (BH, 'cmk:10,crw:5,bm:6,bp:4'), (BU, 'serai:4,rempah:1,kemangi:8,tomat:20,garam:1'), (LN, 'minyak:8')],
  ['Rebus dada ayam sampai matang, suwir ~ 20 ~ sedang',
   'Tumis bumbu halus dengan serai dan daun jeruk sampai matang ~ 5 ~ sedang',
   'Masukkan ayam, tomat dan garam, aduk sampai bumbu meresap ~ 5 ~ sedang',
   'Matikan api, masukkan kemangi'])
R('ayampop', 'Ayam pop', 'L', 'padang', '', '', 1,
  [(UT, 'ayam:150'), ('Rebusan', 'bp:6:haluskan,jahe:3,serai:4,rempah:1,jnipis:5,garam:2'), (SB, 'cmk:10,tomat:20,bm:5,garam:1'), (LN, 'minyak:10')],
  ['Rebus ayam dengan air kelapa atau air, bawang putih, jahe, serai, daun salam dan garam sampai empuk ~ 35 ~ sedang',
   'Goreng sebentar saja agar warna tetap pucat ~ 3 ~ besar',
   'Rebus cabai, tomat dan bawang, haluskan jadi sambal ~ 8 ~ sedang'])
R('empal', 'Empal gepuk', 'L', 'sunda', '', '', 1,
  [(UT, 'sapi:90'), (BH, 'bm:6,bp:4,bkering:2,lengkuas:4,gmerah:8,garam:2'), (BU, 'rempah:1'), (LN, 'minyak:10')],
  ['Rebus daging utuh sampai empuk ~ 50 ~ sedang',
   'Iris tebal, pukul-pukul hingga pipih ~ 5 ~ ',
   'Ungkep dengan bumbu halus, daun salam dan sedikit kaldu sampai kering ~ 20 ~ kecil',
   'Goreng sebentar sampai kecokelatan ~ 5 ~ sedang'])
R('sapilada', 'Daging sapi lada hitam', 'L', 'chindo', '', '', 1,
  [(UT, 'sapi:90:iris tipis'), ('Saus', 'bombay:30,bp:4,bkering:2,kecap:10,stiram:8,tepung:3'), (SY, 'cmb:10:potong')],
  ['Marinasi daging dengan sedikit kecap dan tepung 15 menit ~ 15 ~ ',
   'Tumis bawang putih dan bombay ~ 3 ~ sedang',
   'Masukkan daging, masak dengan api besar sampai berubah warna ~ 4 ~ besar',
   'Masukkan lada, kecap, saus tiram, cabai dan sedikit air sampai mengental ~ 3 ~ besar'])
R('bandeng', 'Pindang bandeng kecap', 'L', 'jawa', '', '', 1,
  [(UT, 'bandeng:150'), (BH, 'bm:6,bp:4,kunyit:2,kemiri:3'), (BU, 'lengkuas:3,rempah:1,asam:3,gmerah:4,garam:2,crw:3'), (LN, 'kecap:12')],
  ['Bersihkan bandeng, potong-potong ~ 6 ~ ',
   'Rebus bumbu halus dengan bumbu cemplung, kecap dan air ~ 5 ~ sedang',
   'Masukkan bandeng, masak dengan api kecil sampai kuah menyusut ~ 30 ~ kecil'])
R('nilabakar', 'Nila bakar kecap', 'L', 'indo', '', '', 1,
  [(UT, 'nila:150'), ('Bumbu rendam', 'bp:4,kunyit:2,jnipis:5,garam:1'), ('Olesan', 'kecap:15,bm:5,cmb:5,minyak:5')],
  ['Lumuri ikan dengan bumbu rendam 15 menit ~ 15 ~ ',
   'Haluskan bahan olesan, campur kecap dan minyak ~ 4 ~ ',
   'Bakar di teflon atau grill sambil diolesi, 6–7 menit tiap sisi ~ 14 ~ sedang'])
R('udangkecap', 'Udang tumis kecap', 'L', 'chindo|indo', '', '', 1,
  [(UT, 'udang:100'), ('Bumbu', 'bp:5,bombay:20,cmb:6,kecap:12,mentega:5')],
  ['Bersihkan udang ~ 8 ~ ',
   'Tumis bawang putih dan bombay dengan margarin ~ 3 ~ sedang',
   'Masukkan udang, cabai dan kecap, masak sampai udang merah ~ 4 ~ sedang'])
R('telkecap', 'Telur ceplok kecap', 'L', 'indo', '', '', 1,
  [(UT, 'telur:110'), ('Bumbu', 'bm:6:iris,cmb:5:iris,kecap:12,minyak:12')],
  ['Ceplok telur sampai pinggirnya renyah ~ 6 ~ sedang',
   'Tumis bawang merah dan cabai, tambahkan kecap dan 2 sdm air ~ 3 ~ sedang',
   'Masukkan telur ceplok, aduk sampai terbalut kecap ~ 2 ~ kecil'], 'Lauk hemat dan cepat.')
R('orakarik', 'Orak-arik telur sayur', 'L', 'indo', '', '', 1,
  [(UT, 'telur:100'), (SY, 'wortel:30:serut,kol:30:iris,dbawang:5'), ('Bumbu', 'bp:4,bm:4,garam:1,minyak:8')],
  ['Tumis bawang sampai harum ~ 2 ~ sedang',
   'Masukkan wortel dan kol, tumis sampai layu ~ 3 ~ sedang',
   'Masukkan telur kocok dan garam, aduk sampai matang ~ 3 ~ sedang'])

# ---------- SAYUR ----------
R('labusiam', 'Tumis labu siam', 'V', 'indo', '', '', 0,
  [(SY, 'labu:120:potong korek api'), ('Bumbu', 'bm:4,bp:4,cmb:4,garam:1'), (LN, 'minyak:6')],
  ['Tumis bawang dan cabai sampai harum ~ 2 ~ sedang',
   'Masukkan labu siam, garam dan sedikit air, masak sampai layu ~ 6 ~ sedang'], 'Vegan.')
R('kcpjtumis', 'Tumis kacang panjang tempe', 'V', 'jawa|indo', '', '', 0,
  [(SY, 'kcpj:80:potong'), ('Lauk', 'tempe:30:potong kecil'), ('Bumbu', 'bm:4,bp:4,cmb:5,kecap:5,garam:1'), (LN, 'minyak:8')],
  ['Goreng tempe sebentar ~ 5 ~ sedang',
   'Tumis bawang dan cabai ~ 2 ~ sedang',
   'Masukkan kacang panjang dan sedikit air, masak 4 menit, lalu tempe dan kecap ~ 5 ~ sedang'], 'Vegan.')
R('bobor', 'Sayur bobor bayam', 'V', 'jawa', '', '', 0,
  [(SY, 'bayam:100'), (BH, 'bm:4,bp:3,kemiri:2,bkering:1'), (BU, 'lengkuas:2,rempah:1,garam:1'), (LN, 'santan:50')],
  ['Rebus bumbu halus dengan lengkuas, daun salam dan air ~ 5 ~ sedang',
   'Tuang santan, aduk sampai mendidih ~ 4 ~ kecil',
   'Masukkan bayam, masak 1–2 menit ~ 2 ~ kecil'], 'Vegan.')
R('jamurtumis', 'Tumis jamur kemangi', 'V', 'sunda|sehat', '', '', 0,
  [(SY, 'jamur:100:suwir,kemangi:5'), ('Bumbu', 'bm:4,bp:4,cmb:5,tomat:20,garam:1'), (LN, 'minyak:6')],
  ['Tumis bawang dan cabai ~ 2 ~ sedang',
   'Masukkan jamur dan tomat, masak sampai jamur layu ~ 4 ~ sedang',
   'Masukkan kemangi dan garam, angkat'], 'Vegan.')
R('terongkecap', 'Terong kecap', 'V', 'indo|chindo', '', '', 0,
  [(SY, 'terong:100'), ('Bumbu', 'bp:4,bm:4,cmb:4,kecap:10'), (LN, 'minyak:10')],
  ['Goreng terong sebentar sampai layu ~ 5 ~ sedang',
   'Tumis bawang dan cabai, masukkan kecap dan sedikit air ~ 3 ~ sedang',
   'Masukkan terong, aduk sampai terbalut ~ 2 ~ kecil'], 'Vegan.')
R('gulainangka', 'Gulai nangka', 'V', 'padang', '', '', 0,
  [(SY, 'nangka:100'), (BH, 'cmk:6,bm:5,bp:3,kunyit:2,kemiri:2,jahe:2'), (BU, 'serai:3,rempah:1,garam:1'), (LN, 'santan:60')],
  ['Rebus nangka muda sampai empuk ~ 20 ~ sedang',
   'Masak santan dengan bumbu halus dan bumbu cemplung sambil diaduk ~ 8 ~ sedang',
   'Masukkan nangka, masak sampai kuah agak menyusut ~ 12 ~ kecil'], 'Vegan.')
R('sayurlabuk', 'Sayur labu kuning santan', 'V', 'jawa', '', '', 0,
  [(SY, 'labuk:80,kcpj:30'), (BH, 'bm:4,bp:3,cmb:4'), (BU, 'rempah:1,lengkuas:2,garam:1'), (LN, 'santan:50')],
  ['Tumis bumbu halus dengan lengkuas dan daun salam ~ 4 ~ sedang',
   'Tuang air, masukkan labu kuning dan kacang panjang, masak sampai empuk ~ 10 ~ sedang',
   'Masukkan santan, aduk sampai mendidih ~ 4 ~ kecil'], 'Vegan.')
R('capcaykuah', 'Cap cay kuah sayur', 'V', 'chindo|sehat', '', '', 0,
  [(SY, 'sawi:40,wortel:30,kol:30,brokoli:30,jamur:20'), ('Bumbu', 'bp:5,bkering:1,garam:1,tepung:3'), (LN, 'minyak:6')],
  ['Tumis bawang putih ~ 2 ~ sedang',
   'Tuang air, masukkan wortel dan brokoli ~ 4 ~ besar',
   'Masukkan kol, jamur, sawi, merica dan garam, kentalkan sedikit ~ 3 ~ besar'], 'Vegan.')
