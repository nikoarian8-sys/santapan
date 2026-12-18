# Detailed recipe database for Menu Seminggu.
# Format per recipe:
#   R(id, nama, jenis U/L/V/N, masakan 'a|b', waktu makan (U only), alat, nasi 0/1, porsi_note,
#     groups=[(kelompok, 'bahan:gram[:catatan], ...')], steps=['langkah ~ menit ~ api', ...])
# Grams are per 1 adult portion. Heat: kecil/sedang/besar or empty.
RECIPES = []
def R(id, nama, jenis, masakan, waktu, alat, nasi, groups, steps, catatan=''):
    RECIPES.append(dict(id=id, nama=nama, jenis=jenis, masakan=masakan, waktu=waktu, alat=alat,
                        nasi=nasi, groups=groups, steps=steps, catatan=catatan))

BK = 'Bumbu kuning (haluskan)'
BH = 'Bumbu halus'
BU = 'Bumbu cemplung'
UT = 'Bahan utama'
SY = 'Sayuran'
LN = 'Lainnya'
SB = 'Sambal'

# ---------- NASI PUTIH (komponen pendamping) ----------
R('nasi', 'Nasi putih', 'N', 'indo', '', '', 0,
  [(UT, 'beras:70')],
  ['Cuci beras 2–3 kali sampai air bilasan agak jernih, tiriskan ~ 3 ~ ',
   'Rice cooker: tambahkan air 1,2–1,3 kali volume beras (setinggi satu ruas jari di atas beras), tekan cook ~ 25 ~ ',
   'Tanpa rice cooker: rebus beras dengan air di panci sampai air terserap (aron, ±10 menit api sedang), lalu kukus 20 menit',
   'Diamkan 10 menit setelah matang, lalu aduk agar pulen ~ 10 ~ '])

# ---------- MENU LENGKAP (U) ----------
R('nasgor', 'Nasi goreng telur', 'U', 'indo', 'bld', '', 0,
  [(UT, 'beras:80:masak jadi nasi, lebih enak nasi semalam,telur:55'),
   (BH, 'bm:10,bp:5,cmk:8'),
   (SY, 'kol:30:iris tipis'), (LN, 'kecap:10,minyak:10,garam:1')],
  ['Masak beras jadi nasi (lihat Nasi putih), dinginkan; nasi dingin tidak menggumpal ~ 30 ~ ',
   'Ulek atau blender bawang merah, bawang putih dan cabai ~ 5 ~ ',
   'Panaskan minyak, tumis bumbu halus sampai harum dan tidak langu ~ 3 ~ sedang',
   'Dorong bumbu ke pinggir, masukkan telur, orak-arik sampai setengah matang ~ 2 ~ sedang',
   'Masukkan nasi dan kol, siram kecap dan garam, aduk rata sampai nasi panas dan sedikit kering ~ 5 ~ besar'])
R('bubur', 'Bubur ayam', 'U', 'indo', 'b', '', 0,
  [(UT, 'beras:50,ayam:60'), (BU, 'jahe:3:memarkan,bp:3:geprek,kaldu:2,garam:2'),
   ('Taburan', 'dbawang:5:iris,seledri:3:iris,kacang:10:goreng,kecap:5')],
  ['Rebus ayam dengan jahe, bawang putih dan garam sampai matang, angkat lalu suwir; simpan kaldunya ~ 25 ~ sedang',
   'Masak beras dengan kaldu ayam (1 bagian beras : 8 bagian kaldu) sambil sesekali diaduk agar tidak gosong ~ 40 ~ kecil',
   'Masukkan kaldu bubuk, aduk sampai bubur kental dan lembut ~ 5 ~ kecil',
   'Goreng kacang tanah sampai kecokelatan, tiriskan ~ 5 ~ sedang',
   'Sajikan bubur dengan ayam suwir, kacang, daun bawang, seledri dan kecap'])
R('tinutuan', 'Tinutuan (bubur Manado)', 'U', 'manado', 'b', '', 0,
  [(UT, 'beras:40'), (SY, 'labu:80:potong dadu,jagung:50:sisir,bayam:40,kangkung:30'),
   (BU, 'bp:3:geprek,dbawang:5:iris,garam:2')],
  ['Rebus beras dengan air (1 : 10) sampai mulai pecah ~ 20 ~ sedang',
   'Masukkan labu dan jagung, masak sambil diaduk sampai labu lunak dan bubur mengental ~ 15 ~ kecil',
   'Masukkan bawang putih, daun bawang dan garam ~ 2 ~ kecil',
   'Terakhir masukkan bayam dan kangkung, aduk 2 menit sampai layu, angkat ~ 2 ~ kecil'],
  'Enak disajikan dengan sambal dabu-dabu atau ikan asin.')
R('rotipgg', 'Roti panggang telur', 'U', 'western', 'b', '', 0,
  [(UT, 'roti:80,telur:55'), (LN, 'mentega:8,tomat:30:iris,selada:10')],
  ['Olesi kedua sisi roti dengan margarin ~ 1 ~ ',
   'Panggang roti di teflon sampai kecokelatan, 1–2 menit tiap sisi ~ 4 ~ sedang',
   'Ceplok telur di teflon yang sama sampai putihnya matang ~ 3 ~ kecil',
   'Susun roti, selada, tomat dan telur'])
R('oat', 'Oatmeal pisang', 'U', 'western|sehat', 'b', '', 0,
  [(UT, 'oat:45,susu:200'), (LN, 'pisang:60:iris,gula:5')],
  ['Didihkan susu di panci kecil ~ 3 ~ sedang',
   'Masukkan oat, masak sambil diaduk sampai kental ~ 3 ~ kecil',
   'Tuang ke mangkuk, beri irisan pisang dan sedikit gula'])
R('pancake', 'Pancake pisang', 'U', 'western', 'bs', '', 0,
  [('Adonan', 'tepung:50,telur:30,susu:80,gula:10,mentega:5:lelehkan'), (LN, 'pisang:60')],
  ['Kocok telur, susu, gula dan margarin leleh ~ 2 ~ ',
   'Masukkan tepung, aduk sampai tidak bergerindil; jangan diaduk berlebihan ~ 2 ~ ',
   'Lumuri teflon tipis dengan margarin, tuang 1 sendok sayur adonan ~ 1 ~ kecil',
   'Masak sampai permukaan berlubang-lubang, balik, masak 1 menit lagi ~ 12 ~ kecil',
   'Sajikan dengan irisan pisang'])
R('omelet', 'Omelet sayur', 'U', 'western|sehat', 'b', '', 0,
  [(UT, 'telur:110'), (SY, 'wortel:20:parut,dbawang:5:iris,tomat:20:potong dadu'), (LN, 'minyak:5,garam:1')],
  ['Kocok telur dengan garam, masukkan wortel, daun bawang dan tomat ~ 2 ~ ',
   'Panaskan sedikit minyak di teflon, tuang adonan, ratakan ~ 1 ~ sedang',
   'Tutup teflon, masak dengan api kecil sampai bagian atas set ~ 4 ~ kecil',
   'Lipat dua, angkat'])
R('uduk', 'Nasi uduk telur dadar', 'U', 'indo', 'bl', 'r', 0,
  [(UT, 'beras:80,santan:40'), (BU, 'serai:5:memarkan,rempah:1:daun salam,garam:2'),
   ('Pelengkap', 'telur:55,bm:5:goreng jadi bawang goreng,kacang:10:goreng,minyak:8')],
  ['Cuci beras, masukkan ke rice cooker bersama santan, air secukupnya (takaran seperti nasi biasa), serai, daun salam dan garam ~ 3 ~ ',
   'Masak sampai matang, aduk, diamkan 10 menit ~ 35 ~ ',
   'Iris tipis bawang merah, goreng sampai kuning keemasan ~ 5 ~ sedang',
   'Goreng kacang tanah sampai kecokelatan ~ 5 ~ sedang',
   'Kocok telur dengan sedikit garam, dadar tipis, gulung dan iris ~ 4 ~ sedang',
   'Sajikan nasi dengan telur iris, kacang dan bawang goreng'])
R('mieg', 'Mi goreng telur sayur', 'U', 'chindo|indo', 'bld', '', 0,
  [(UT, 'mie:70,telur:50'), (SY, 'sawi:50:potong 3 cm'), ('Bumbu', 'bp:5:cincang,bm:5:iris,kecap:10,stiram:5:opsional,minyak:10')],
  ['Rebus mi sampai setengah matang, tiriskan, lumuri sedikit minyak ~ 4 ~ besar',
   'Tumis bawang putih dan bawang merah sampai harum ~ 2 ~ sedang',
   'Masukkan telur, orak-arik ~ 2 ~ sedang',
   'Masukkan sawi, mi, kecap (dan saus tiram bila dipakai), aduk cepat sampai rata dan sawi layu ~ 4 ~ besar'])
R('bihun', 'Bihun goreng', 'U', 'chindo', 'bld', '', 0,
  [(UT, 'bihun:60,telur:30'), (SY, 'wortel:20:korek api,kol:30:iris'), ('Bumbu', 'bp:5:cincang,bm:5:iris,kecap:8,minyak:10')],
  ['Seduh bihun dengan air panas 3 menit, tiriskan ~ 3 ~ ',
   'Tumis bawang sampai harum, masukkan telur, orak-arik ~ 3 ~ sedang',
   'Masukkan wortel dan kol, tumis sampai layu ~ 3 ~ sedang',
   'Masukkan bihun dan kecap, aduk sampai rata dan bumbu meresap ~ 4 ~ sedang'])
R('sandwich', 'Sandwich telur keju', 'U', 'western', 'bs', '', 0,
  [(UT, 'roti:80,telur:55,keju:15:iris'), (LN, 'selada:10,tomat:20:iris,mentega:5')],
  ['Kocok telur, buat dadar tipis seukuran roti ~ 4 ~ sedang',
   'Olesi roti dengan margarin ~ 1 ~ ',
   'Susun roti, selada, telur, keju dan tomat, tutup dengan roti, potong diagonal ~ 2 ~ '])
R('soto', 'Soto ayam', 'U', 'indo|jawa', 'bld', '', 1,
  [(UT, 'ayam:100'), (BK, 'kunyit:4,bm:6,bp:5,kemiri:4,bkering:1'), (BU, 'serai:5:memarkan,rempah:1:daun salam & jeruk,garam:2'),
   ('Isian & pelengkap', 'bihun:15,tauge:30,telur:30:opsional, rebus,seledri:3,jnipis:5,minyak:5')],
  ['Rebus ayam dengan 1,5 L air (untuk 4 porsi) sampai matang ~ 30 ~ sedang',
   'Tumis bumbu kuning bersama serai dan daun salam sampai harum dan matang ~ 5 ~ sedang',
   'Masukkan tumisan ke kaldu ayam, beri garam, masak 10 menit agar bumbu menyatu ~ 10 ~ kecil',
   'Angkat ayam, goreng sebentar atau langsung suwir ~ 5 ~ ',
   'Seduh bihun dan tauge; rebus telur 10 menit lalu belah bila dipakai ~ 10 ~ ',
   'Tata bihun, tauge, ayam suwir dan telur (bila ada) di mangkuk, siram kuah panas, beri seledri dan perasan jeruk nipis'])
R('sopayam', 'Sop ayam sayur', 'U', 'indo', 'ld', '', 1,
  [(UT, 'ayam:80'), (SY, 'wortel:50:potong bulat,kentang:60:potong dadu,kol:40:potong lebar'),
   ('Bumbu', 'bp:5:geprek lalu tumis,bkering:1,garam:2'), ('Taburan', 'dbawang:5,seledri:3')],
  ['Rebus ayam potong dengan air sampai mendidih, buang busa ~ 20 ~ sedang',
   'Tumis bawang putih geprek sebentar, masukkan ke rebusan ~ 2 ~ sedang',
   'Masukkan kentang dan wortel, masak sampai empuk ~ 12 ~ sedang',
   'Masukkan kol, merica dan garam, masak 3 menit ~ 3 ~ sedang',
   'Matikan api, taburi daun bawang dan seledri'])
R('gado', 'Gado-gado', 'U', 'indo', 'l', '', 0,
  [(SY, 'kol:40,kcpj:30:potong 4 cm,tauge:30,kentang:50'), ('Lauk', 'tahu:50,tempe:30,telur:30:opsional, rebus,minyak:5'),
   ('Bumbu kacang', 'kacang:35:goreng,gmerah:8,bp:3,crw:3,jnipis:5')],
  ['Rebus kentang sampai empuk, potong-potong ~ 15 ~ sedang',
   'Rebus kol, kacang panjang dan tauge sebentar (masing-masing 2–3 menit) ~ 8 ~ besar',
   'Goreng tahu dan tempe; rebus telur 10 menit bila dipakai ~ 12 ~ sedang',
   'Ulek kacang goreng, bawang putih, cabai rawit, gula merah dan garam, tambahkan air hangat sampai kental, beri perasan jeruk nipis ~ 8 ~ ',
   'Tata sayur, tahu, tempe (dan telur bila dipakai), siram bumbu kacang'])
R('bolognese', 'Spageti bolognese', 'U', 'western', 'ld', '', 0,
  [(UT, 'pasta:90,sapig:70'), ('Saus', 'tomat:80:cincang,bombay:25:cincang,bp:5:cincang,stomat:15,garam:1,minyak:8'), (LN, 'keju:10:parut')],
  ['Rebus pasta dalam air mendidih bergaram sesuai petunjuk kemasan ~ 10 ~ besar',
   'Tumis bawang bombay dan bawang putih sampai layu ~ 3 ~ sedang',
   'Masukkan daging giling, aduk sampai berubah warna dan butirannya terpisah ~ 5 ~ sedang',
   'Masukkan tomat, saus tomat, garam dan sedikit air, masak sampai saus mengental ~ 15 ~ kecil',
   'Sajikan pasta dengan saus dan keju parut'])
R('schotel', 'Makaroni schotel', 'U', 'western', 'ld', 'o', 0,
  [(UT, 'pasta:70:makaroni,sosis:40:iris'), ('Adonan', 'telur:40,susu:80,keju:20:parut,bombay:20:cincang,mentega:8,garam:1')],
  ['Rebus makaroni sampai al dente, tiriskan ~ 10 ~ besar',
   'Tumis bombay dan sosis dengan margarin ~ 4 ~ sedang',
   'Kocok telur dan susu, campur dengan makaroni, tumisan sosis dan separuh keju ~ 3 ~ ',
   'Tuang ke loyang yang dioles margarin, taburi sisa keju ~ 2 ~ ',
   'Panggang di oven 180 °C sampai permukaan kecokelatan ~ 30 ~ '])
R('aglio', 'Spageti aglio olio udang', 'U', 'western', 'ld', '', 0,
  [(UT, 'pasta:90,udang:60:kupas'), ('Bumbu', 'bp:10:iris tipis,cmb:5:iris,minyak:15,seledri:3,garam:1')],
  ['Rebus spageti sampai al dente, sisakan setengah gelas air rebusan ~ 10 ~ besar',
   'Panaskan minyak dengan api kecil, masukkan bawang putih dan cabai sampai keemasan; jangan sampai gosong ~ 3 ~ kecil',
   'Masukkan udang, masak sampai berubah warna ~ 3 ~ sedang',
   'Masukkan spageti dan sedikit air rebusan, aduk sampai mengilap, beri garam dan seledri ~ 2 ~ sedang'])
R('oyakodon', 'Oyakodon (nasi ayam telur)', 'U', 'asia', 'ld', '', 1,
  [(UT, 'dada:90:potong dadu,telur:55'), ('Kuah', 'bombay:30:iris,kecap:10,gula:3'), (LN, 'dbawang:5')],
  ['Didihkan 80 ml air per porsi dengan kecap dan gula ~ 2 ~ sedang',
   'Masukkan bombay, masak sampai layu ~ 3 ~ sedang',
   'Masukkan ayam, masak sampai matang ~ 6 ~ sedang',
   'Tuang telur kocok lepas, tutup, masak sampai telur setengah matang ~ 2 ~ kecil',
   'Tuang di atas nasi hangat, taburi daun bawang'])
R('liwet', 'Nasi liwet teri', 'U', 'sunda', 'ld', 'r', 0,
  [(UT, 'beras:80,teri:15'), ('Bumbu', 'bm:8:iris,bp:4:iris,crw:3:utuh,serai:5:memarkan,rempah:1:daun salam,minyak:8,garam:2')],
  ['Goreng teri sampai kering, sisihkan setengahnya untuk taburan ~ 5 ~ sedang',
   'Tumis bawang merah, bawang putih, serai dan daun salam sampai harum ~ 3 ~ sedang',
   'Masukkan beras yang sudah dicuci, tumisan, teri, cabai rawit utuh, garam dan air ke rice cooker ~ 2 ~ ',
   'Masak sampai matang, aduk, taburi sisa teri ~ 30 ~ '])
# camilan
R('pisgor', 'Pisang goreng', 'U', 'indo', 's', '', 0,
  [(UT, 'pisang:80'), ('Adonan', 'tepung:25,gula:5'), (LN, 'minyak:12')],
  ['Campur tepung, gula, sejumput garam dan air sampai kental seperti adonan bakwan ~ 3 ~ ',
   'Belah pisang memanjang, celupkan ke adonan ~ 2 ~ ',
   'Goreng dalam minyak panas sampai keemasan, balik sekali ~ 8 ~ sedang'])
R('bakwan', 'Bakwan sayur', 'U', 'indo', 's', '', 0,
  [('Adonan', 'tepung:35,bp:2:haluskan,garam:1'), (SY, 'kol:30:iris halus,wortel:20:korek api,tauge:15,dbawang:3'), (LN, 'minyak:12')],
  ['Campur tepung, bawang putih halus, garam dan air sampai kental ~ 3 ~ ',
   'Masukkan semua sayuran, aduk rata ~ 2 ~ ',
   'Ambil sesendok sayur, goreng dalam minyak panas sampai kering keemasan ~ 12 ~ sedang'])
R('tahuisi', 'Tahu isi', 'U', 'indo|sunda', 's', '', 0,
  [(UT, 'tahu:80'), ('Isian', 'wortel:20:parut,tauge:20,bp:2'), ('Adonan', 'tepung:20,garam:1'), (LN, 'minyak:12')],
  ['Tumis bawang putih, wortel dan tauge sebentar dengan sedikit garam ~ 4 ~ sedang',
   'Belah tahu di satu sisi, isi dengan tumisan ~ 6 ~ ',
   'Celup tahu ke adonan tepung encer ~ 2 ~ ',
   'Goreng sampai kering keemasan ~ 10 ~ sedang'])
R('mendoan', 'Tempe mendoan', 'U', 'sunda|jawa', 's', '', 0,
  [(UT, 'tempe:70:iris tipis lebar'), ('Adonan', 'tepung:20,tepbrs:10,dbawang:5:iris,bp:2:haluskan,bkering:1,garam:1'), (LN, 'minyak:12')],
  ['Campur kedua tepung, bawang putih, ketumbar, garam, daun bawang dan air sampai agak encer ~ 3 ~ ',
   'Celup tempe ke adonan ~ 2 ~ ',
   'Goreng sebentar dalam minyak panas, angkat saat masih lemas (mendo) ~ 6 ~ besar'])
R('kolak', 'Kolak pisang ubi', 'U', 'indo', 's', '', 0,
  [(UT, 'pisang:60:potong,ubi:50:potong dadu'), ('Kuah', 'santan:40,gmerah:20,rempah:1:daun pandan atau salam,garam:1')],
  ['Rebus 200 ml air per porsi dengan gula merah dan daun pandan sampai gula larut ~ 5 ~ sedang',
   'Masukkan ubi, masak sampai empuk ~ 12 ~ sedang',
   'Masukkan pisang dan santan, masak sambil diaduk agar santan tidak pecah ~ 6 ~ kecil'])
R('bubkh', 'Bubur kacang hijau', 'U', 'indo', 'bs', '', 0,
  [(UT, 'kcijo:40:rendam 2 jam'), ('Kuah', 'santan:40,gmerah:20,jahe:3:memarkan,garam:1')],
  ['Rendam kacang hijau minimal 2 jam agar cepat empuk'],
  'Langkah merendam bisa dilakukan semalam.')
RECIPES[-1]['steps'] += ['Rebus kacang hijau dengan jahe dan air (1 : 6) sampai pecah dan empuk ~ 40 ~ sedang',
   'Masukkan gula merah dan garam, aduk sampai larut ~ 5 ~ kecil',
   'Tuang santan, aduk terus sampai mendidih ~ 5 ~ kecil']
R('buah', 'Buah potong', 'U', 'sehat', 's', '', 0,
  [(UT, 'pepaya:120,pisang:50')],
  ['Kupas dan potong pepaya, buang biji ~ 4 ~ ', 'Potong pisang, sajikan dingin ~ 1 ~ '])
R('singkong', 'Singkong goreng bawang', 'U', 'indo', 's', '', 0,
  [(UT, 'singkong:120'), ('Bumbu', 'bp:3:haluskan,garam:1'), (LN, 'minyak:10')],
  ['Rebus singkong dengan bawang putih halus dan garam sampai merekah ~ 25 ~ sedang',
   'Tiriskan dan dinginkan sebentar ~ 10 ~ ',
   'Goreng sampai bagian luar renyah ~ 8 ~ besar'])
R('rotibakar', 'Roti bakar keju', 'U', 'western', 's', '', 0,
  [(UT, 'roti:60,keju:15:parut'), (LN, 'mentega:8,gula:5')],
  ['Olesi roti dengan margarin ~ 1 ~ ',
   'Taburi keju dan gula, tangkupkan ~ 1 ~ ',
   'Panggang di teflon sampai kedua sisi kecokelatan ~ 5 ~ kecil'])
R('bolupisang', 'Bolu pisang panggang', 'U', 'western', 's', 'o', 0,
  [('Adonan', 'pisang:50:lumatkan,tepung:25,telur:15,gula:15,mentega:10:lelehkan')],
  ['Panaskan oven 180 °C ~ 10 ~ ',
   'Kocok telur dan gula sampai larut, masukkan pisang lumat dan margarin leleh ~ 5 ~ ',
   'Masukkan tepung, aduk balik sampai rata ~ 2 ~ ',
   'Tuang ke loyang, panggang sampai tusukan lidi keluar bersih ~ 40 ~ '])
R('wedges', 'Kentang wedges', 'U', 'western', 's', 'a|o', 0,
  [(UT, 'kentang:150:potong baji'), ('Bumbu', 'minyak:5,bkering:1,garam:1')],
  ['Cuci kentang, potong baji dengan kulitnya, keringkan ~ 5 ~ ',
   'Lumuri minyak, merica, ketumbar dan garam ~ 2 ~ ',
   'Masak di air fryer 200 °C, kocok keranjang di tengah waktu (oven: 220 °C, 30 menit) ~ 20 ~ '])
R('smoothie', 'Smoothie pisang', 'U', 'sehat', 'bs', 'b', 0,
  [(UT, 'pisang:80,susu:150,oat:10')],
  ['Masukkan pisang, susu dingin dan oat ke blender ~ 1 ~ ', 'Blender sampai halus, sajikan segera ~ 1 ~ '])
R('jagungrbs', 'Jagung rebus', 'U', 'indo', 's', '', 0,
  [(UT, 'jagung:150'), (LN, 'mentega:5,garam:1')],
  ['Rebus jagung dalam air bergaram sampai empuk ~ 20 ~ sedang', 'Olesi margarin selagi panas'])

# ---------- LAUK (L) ----------
R('aygoreng', 'Ayam goreng kunyit', 'L', 'indo', '', '', 1,
  [(UT, 'ayam:150:potong sesuai selera'), (BK, 'kunyit:5,bm:5,bp:5,kemiri:3,bkering:1'),
   (BU, 'rempah:1:daun salam,serai:3:memarkan,lengkuas:3:memarkan,garam:2'), (LN, 'minyak:15:untuk menggoreng (yang terserap)')],
  ['Cuci ayam, lumuri sedikit garam dan jeruk nipis bila ada, bilas ~ 5 ~ ',
   'Haluskan bumbu kuning: kunyit, bawang merah, bawang putih, kemiri dan ketumbar ~ 5 ~ ',
   'Ungkep: masukkan ayam, bumbu halus, daun salam, serai, lengkuas, garam dan air sampai ayam hampir terendam ~ 2 ~ ',
   'Masak dengan api sedang, ayam dibalik sesekali, sampai air menyusut dan bumbu meresap ~ 30 ~ sedang',
   'Panaskan minyak banyak, goreng ayam sampai kuning kecokelatan, 4–5 menit tiap sisi ~ 10 ~ sedang',
   'Tiriskan; ampas bumbu bisa digoreng terpisah jadi kremesan'],
  'Ungkepan bisa dibuat sekaligus untuk 2–3 hari dan disimpan di kulkas.')
R('aykecap', 'Ayam kecap', 'L', 'indo|chindo', '', '', 1,
  [(UT, 'ayam:150'), ('Bumbu', 'bm:8:iris,bp:6:cincang,bombay:20:iris,tomat:20:potong,kecap:20,minyak:8')],
  ['Goreng ayam setengah matang agar tidak hancur saat dimasak ~ 8 ~ sedang',
   'Tumis bawang merah, bawang putih dan bombay sampai layu ~ 3 ~ sedang',
   'Masukkan ayam, kecap dan 100 ml air per porsi ~ 2 ~ sedang',
   'Masak sampai kuah mengental dan ayam matang, masukkan tomat 2 menit terakhir ~ 20 ~ kecil'])
R('aybakar', 'Ayam bakar kecap', 'L', 'indo|jawa', '', '', 1,
  [(UT, 'ayam:150'), (BK, 'kunyit:3,bm:8,bp:6'), (BU, 'rempah:1,gmerah:5,garam:1'), ('Olesan', 'kecap:20,minyak:5')],
  ['Ungkep ayam dengan bumbu halus, daun salam, gula merah dan air sampai air menyusut ~ 35 ~ sedang',
   'Campur sisa bumbu ungkep dengan kecap dan minyak untuk olesan ~ 2 ~ ',
   'Bakar di teflon atau grill pan sambil dioles dan dibalik sampai kecokelatan ~ 12 ~ sedang'])
R('ayrica', 'Ayam rica-rica', 'L', 'manado', '', '', 1,
  [(UT, 'ayam:150'), (BH, 'cmk:20,crw:8,bm:10,bp:6,jahe:5'), (BU, 'serai:5,rempah:1:daun jeruk,dbawang:5'), (LN, 'minyak:10')],
  ['Rebus ayam sebentar, buang airnya agar kuah tidak keruh ~ 8 ~ besar',
   'Tumis bumbu halus dengan serai dan daun jeruk sampai matang dan berminyak ~ 7 ~ sedang',
   'Masukkan ayam dan sedikit air, masak sampai bumbu mengering dan melekat ~ 25 ~ sedang',
   'Masukkan daun bawang, aduk, angkat'])
R('aygulai', 'Gulai ayam', 'L', 'padang', '', '', 1,
  [(UT, 'ayam:150'), (BH, 'kunyit:5,cmk:10,bm:10,bp:6,kemiri:5,jahe:3,bkering:1'),
   (BU, 'serai:5,rempah:1:daun salam & jeruk,garam:2'), (LN, 'santan:65')],
  ['Tumis bumbu halus dengan serai dan daun salam/jeruk sampai harum ~ 6 ~ sedang',
   'Masukkan ayam, aduk sampai berubah warna ~ 5 ~ sedang',
   'Tuang santan dan air secukupnya, masak sambil diaduk agar santan tidak pecah ~ 35 ~ kecil',
   'Masak sampai kuah mengental dan ayam empuk, beri garam ~ 10 ~ kecil'])
R('rendang', 'Rendang sapi', 'L', 'padang', '', '', 1,
  [(UT, 'sapi:110:potong melawan serat'), (BH, 'cmk:20,bm:12,bp:6,jahe:5,lengkuas:5,kunyit:3'),
   (BU, 'serai:5,rempah:1:daun salam & jeruk,garam:2'), (LN, 'santan:130,kelapa:15:sangrai lalu haluskan (kerisik)')],
  ['Masak santan dengan bumbu halus dan bumbu cemplung sampai mendidih sambil diaduk ~ 15 ~ sedang',
   'Masukkan daging, kecilkan api ~ 2 ~ ',
   'Masak sambil sesekali diaduk sampai santan menyusut dan keluar minyak (kalio) ~ 90 ~ kecil',
   'Sangrai kelapa parut sampai cokelat, haluskan jadi kerisik, masukkan ~ 10 ~ kecil',
   'Terus aduk dengan api kecil sampai bumbu kering dan berwarna cokelat gelap ~ 60 ~ kecil'],
  'Masak sekaligus banyak; rendang tahan 1 minggu di kulkas.')
R('dendeng', 'Dendeng balado', 'L', 'padang', '', '', 1,
  [(UT, 'sapi:90'), ('Balado', 'cmk:25:giling kasar,bm:10:giling kasar,tomat:15,jnipis:5,garam:2'), (LN, 'minyak:15')],
  ['Rebus daging utuh sampai empuk ~ 45 ~ sedang',
   'Iris tipis, pipihkan dengan ulekan ~ 5 ~ ',
   'Goreng sampai kering ~ 8 ~ sedang',
   'Tumis cabai dan bawang giling kasar dengan tomat dan garam sampai matang, beri air jeruk nipis ~ 6 ~ sedang',
   'Siramkan balado di atas dendeng'])
R('semur', 'Semur daging kentang', 'L', 'indo|jawa', '', '', 1,
  [(UT, 'sapi:90,kentang:60:potong besar'), (BH, 'bm:8,bp:5,bkering:1'), (BU, 'rempah:1:daun salam'), (LN, 'kecap:25,minyak:5')],
  ['Rebus daging sampai setengah empuk ~ 40 ~ sedang',
   'Tumis bumbu halus dengan daun salam sampai harum ~ 4 ~ sedang',
   'Masukkan tumisan, kecap dan kentang ke rebusan daging ~ 2 ~ ',
   'Masak sampai kentang empuk dan kuah mengental ~ 30 ~ kecil'])
R('telbalado', 'Telur balado', 'L', 'padang|indo', '', '', 1,
  [(UT, 'telur:110'), ('Balado', 'cmk:15:giling kasar,bm:10,tomat:20,gula:2,garam:1'), (LN, 'minyak:15')],
  ['Rebus telur 10 menit, kupas ~ 12 ~ sedang',
   'Goreng telur sampai kulitnya berkerut kecokelatan ~ 5 ~ sedang',
   'Tumis cabai, bawang dan tomat giling kasar sampai matang dan berminyak, beri gula dan garam ~ 8 ~ sedang',
   'Masukkan telur, aduk sampai terbalut sambal ~ 2 ~ kecil'])
R('teldadar', 'Telur dadar padang', 'L', 'padang', '', '', 1,
  [(UT, 'telur:110'), ('Campuran', 'cmk:8:iris,bm:8:iris,dbawang:10:iris,tepbrs:5,garam:1'), (LN, 'minyak:15')],
  ['Kocok telur dengan semua bahan campuran ~ 3 ~ ',
   'Panaskan minyak agak banyak di wajan cekung ~ 2 ~ sedang',
   'Tuang adonan, biarkan mengembang tebal, balik sekali ~ 8 ~ sedang'])
R('orek', 'Tempe orek kecap', 'L', 'jawa|indo', '', '', 1,
  [(UT, 'tempe:100:potong korek api'), ('Bumbu', 'bm:8:iris,bp:5:iris,cmb:8:iris serong,lengkuas:3:memarkan,kecap:12,gmerah:5'), (LN, 'minyak:10')],
  ['Goreng tempe sampai kering, tiriskan ~ 8 ~ sedang',
   'Tumis bawang, cabai dan lengkuas sampai harum ~ 3 ~ sedang',
   'Masukkan kecap, gula merah dan 2 sdm air, masak sampai mengental ~ 2 ~ sedang',
   'Masukkan tempe, aduk sampai bumbu kering dan melapisi tempe ~ 3 ~ kecil'])
R('bacem', 'Tahu tempe bacem', 'L', 'jawa', '', '', 1,
  [(UT, 'tahu:80,tempe:60'), (BH, 'bm:6,bp:4,bkering:1'), (BU, 'lengkuas:3,rempah:1:daun salam'), ('Larutan', 'gmerah:15,kecap:10'), (LN, 'minyak:10')],
  ['Masukkan tahu, tempe, bumbu halus, lengkuas, daun salam, gula merah, kecap dan air sampai terendam ~ 3 ~ ',
   'Rebus sampai air habis dan bumbu meresap ~ 40 ~ kecil',
   'Goreng sebentar sampai kecokelatan; jangan terlalu lama agar tidak pahit ~ 5 ~ sedang'])
R('perkedel', 'Perkedel kentang', 'L', 'indo', '', '', 1,
  [(UT, 'kentang:120'), ('Bumbu', 'bm:5:goreng,bkering:1,dbawang:3,seledri:2,garam:1'), (LN, 'telur:20:untuk celupan,minyak:12')],
  ['Kupas kentang, potong, goreng sampai matang (bukan direbus, agar tidak lembek) ~ 12 ~ sedang',
   'Haluskan kentang selagi panas dengan bawang goreng, merica dan garam ~ 5 ~ ',
   'Masukkan daun bawang dan seledri, bentuk bulat pipih ~ 6 ~ ',
   'Celup ke telur kocok, goreng sampai kecokelatan ~ 8 ~ sedang'])
R('pecel', 'Pecel lele sambal', 'L', 'jawa', '', '', 1,
  [(UT, 'lele:150'), ('Bumbu rendam', 'kunyit:3,bp:4,garam:2'), (SB, 'cmk:10,crw:5,tomat:20,bm:6,terasi:2'), ('Lalapan', 'timun:30,kol:20'), (LN, 'minyak:20')],
  ['Bersihkan lele, lumuri kunyit, bawang putih halus dan garam, diamkan 15 menit ~ 15 ~ ',
   'Goreng lele dalam minyak panas sampai kering ~ 12 ~ sedang',
   'Goreng cabai, bawang merah, tomat dan terasi sebentar, lalu ulek kasar dengan garam ~ 8 ~ sedang',
   'Sajikan dengan lalapan timun dan kol'])
R('ikgoreng', 'Kembung goreng sambal', 'L', 'indo', '', '', 1,
  [(UT, 'kembung:150'), ('Bumbu rendam', 'kunyit:3,bp:4,jnipis:5,garam:2'), (SB, 'cmk:10,crw:5,tomat:20,bm:6'), (LN, 'minyak:15')],
  ['Bersihkan ikan, kerat badannya, lumuri bumbu rendam 15 menit ~ 15 ~ ',
   'Goreng ikan sampai kering dan tidak lengket, jangan sering dibalik ~ 12 ~ sedang',
   'Goreng bahan sambal sebentar lalu ulek dengan garam ~ 8 ~ sedang'])
R('pepes', 'Pepes ikan nila', 'L', 'sunda', '', 's', 1,
  [(UT, 'nila:150'), (BK, 'kunyit:4,bm:8,bp:5,kemiri:4,cmb:8'), (BU, 'tomat:20:iris,rempah:2:daun salam & kemangi,serai:5,garam:2'), (LN, 'dpisang:30:untuk membungkus')],
  ['Haluskan bumbu kuning dengan garam ~ 5 ~ ',
   'Lumuri ikan dengan bumbu halus, diamkan 15 menit ~ 15 ~ ',
   'Letakkan ikan di atas daun pisang dengan tomat, daun salam dan serai, bungkus rapat, semat lidi ~ 5 ~ ',
   'Kukus sampai matang ~ 30 ~ sedang',
   'Bakar sebentar di teflon atau atas api agar harum (opsional) ~ 5 ~ sedang'])
R('woku', 'Ikan woku', 'L', 'manado', '', '', 1,
  [(UT, 'nila:150'), (BK, 'kunyit:4,cmk:10,crw:5,bm:8,bp:5,jahe:3'), (BU, 'serai:5,rempah:1:daun jeruk,tomat:30,dbawang:10,garam:2'), (LN, 'minyak:8,jnipis:4')],
  ['Lumuri ikan dengan sedikit garam, diamkan 10 menit ~ 10 ~ ',
   'Tumis bumbu halus dengan serai dan daun jeruk sampai harum ~ 5 ~ sedang',
   'Tambahkan 150 ml air per porsi, didihkan ~ 3 ~ sedang',
   'Masukkan ikan, masak sampai matang tanpa sering diaduk ~ 12 ~ kecil',
   'Masukkan tomat dan daun bawang, masak 2 menit ~ 2 ~ kecil'])
R('tongkol', 'Tongkol balado', 'L', 'padang|indo', '', '', 1,
  [(UT, 'tongkol:130'), ('Balado', 'cmk:15,bm:10,tomat:20,garam:2'), (LN, 'minyak:15')],
  ['Kukus atau rebus tongkol 10 menit, potong-potong ~ 12 ~ sedang',
   'Goreng tongkol sampai kulitnya kering ~ 8 ~ sedang',
   'Tumis bahan balado yang digiling kasar sampai matang dan berminyak ~ 8 ~ sedang',
   'Masukkan tongkol, aduk rata ~ 2 ~ kecil'])
R('udbalado', 'Udang balado', 'L', 'indo', '', '', 1,
  [(UT, 'udang:100:kupas, sisakan ekor'), ('Balado', 'cmk:15,bm:10,bp:4,tomat:20,gula:2,garam:1'), (LN, 'minyak:10')],
  ['Bersihkan udang, buang kotoran di punggungnya ~ 8 ~ ',
   'Tumis bahan balado yang digiling kasar sampai matang ~ 8 ~ sedang',
   'Masukkan udang, masak sampai berubah warna merah ~ 4 ~ sedang'])
R('cumi', 'Cumi saus tiram', 'L', 'chindo', '', '', 1,
  [(UT, 'cumi:100:potong cincin'), ('Bumbu', 'bombay:20:iris,bp:5:cincang,cmb:8:iris,stiram:10,kecap:5'), (LN, 'minyak:8')],
  ['Bersihkan cumi, buang tinta dan tulang rawan, potong cincin ~ 10 ~ ',
   'Tumis bawang putih, bombay dan cabai sampai harum ~ 3 ~ sedang',
   'Masukkan cumi, saus tiram dan kecap ~ 1 ~ besar',
   'Masak cepat dengan api besar; lebih dari 3 menit cumi jadi alot ~ 3 ~ besar'])
R('aymentega', 'Ayam goreng mentega', 'L', 'chindo', '', '', 1,
  [(UT, 'ayam:150'), ('Saus', 'mentega:10,bombay:25:iris,bp:5:cincang,kecap:15,jnipis:5'), (LN, 'minyak:10')],
  ['Lumuri ayam dengan garam dan jeruk nipis 10 menit ~ 10 ~ ',
   'Goreng ayam sampai matang dan kecokelatan ~ 15 ~ sedang',
   'Lelehkan margarin, tumis bawang putih dan bombay sampai layu ~ 3 ~ sedang',
   'Masukkan kecap dan sedikit air, lalu ayam, aduk sampai saus melapisi ayam ~ 3 ~ sedang'])
R('fuyunghai', 'Fuyunghai', 'L', 'chindo', '', '', 1,
  [(UT, 'telur:110'), (SY, 'kol:20:iris,wortel:15:serut,dbawang:5'), ('Adonan', 'tepung:10,garam:1'), ('Saus asam manis', 'stomat:20'), (LN, 'minyak:15')],
  ['Kocok telur dengan tepung, garam dan sayuran ~ 3 ~ ',
   'Goreng adonan dalam minyak agak banyak sampai tebal dan kecokelatan, balik sekali ~ 8 ~ sedang',
   'Masak saus tomat dengan sedikit air dan larutan tepung sampai mengental ~ 3 ~ kecil',
   'Siram saus di atas fuyunghai'])
R('katsu', 'Chicken katsu', 'L', 'asia', '', '', 1,
  [(UT, 'dada:120'), ('Pelapis', 'tepung:10,telur:20,tproti:25,garam:1'), ('Pelengkap', 'kol:30:iris sangat halus'), (LN, 'minyak:15')],
  ['Belah dan pipihkan dada ayam setebal 1 cm, bumbui garam dan merica ~ 5 ~ ',
   'Balut berurutan: tepung terigu, telur kocok, tepung roti; tekan agar menempel ~ 5 ~ ',
   'Goreng dalam minyak banyak sampai keemasan, 3–4 menit tiap sisi ~ 8 ~ sedang',
   'Tiriskan 2 menit, potong, sajikan dengan kol iris'])
R('teriyaki', 'Ayam teriyaki', 'L', 'asia', '', '', 1,
  [(UT, 'dada:120:potong dadu'), ('Saus', 'kecap:15,stiram:5,jahe:3:parut,bp:4:cincang,gula:3'), (LN, 'bombay:25:iris,minyak:8')],
  ['Campur bahan saus dengan 2 sdm air ~ 2 ~ ',
   'Tumis bombay sampai layu ~ 3 ~ sedang',
   'Masukkan ayam, masak sampai berubah warna ~ 5 ~ sedang',
   'Tuang saus, masak sampai mengental dan mengilap ~ 5 ~ sedang'])
R('dadapgg', 'Dada ayam panggang', 'L', 'sehat|western', '', '', 1,
  [(UT, 'dada:130'), ('Marinasi', 'bp:4:parut,jnipis:5,bkering:1,garam:1'), (LN, 'minyak:5')],
  ['Pipihkan dada ayam agar tebalnya rata ~ 3 ~ ',
   'Marinasi dengan bawang putih, jeruk nipis, merica dan garam minimal 15 menit ~ 15 ~ ',
   'Panggang di teflon yang dioles minyak, 5–6 menit tiap sisi, jangan sering dibalik ~ 12 ~ sedang',
   'Diamkan 3 menit sebelum dipotong agar tetap juicy ~ 3 ~ '])
R('ikkukus', 'Ikan kukus jahe', 'L', 'sehat|chindo', '', 's', 1,
  [(UT, 'nila:150'), ('Bumbu', 'jahe:8:iris korek api,bp:4:iris,dbawang:10:iris,kecap:8,minyak:5')],
  ['Kerat ikan, lumuri sedikit garam, letakkan di piring tahan panas, taburi separuh jahe ~ 5 ~ ',
   'Kukus sampai matang ~ 15 ~ besar',
   'Panaskan minyak, tumis bawang putih dan sisa jahe sebentar ~ 2 ~ sedang',
   'Siramkan kecap, minyak bawang dan daun bawang di atas ikan'])
R('pepestahu', 'Pepes tahu', 'L', 'sunda|sehat', '', 's', 1,
  [(UT, 'tahu:120,telur:20'), (BH, 'bm:6,bp:3,cmb:5,kemiri:3,garam:1'), (BU, 'rempah:1:daun salam'), (LN, 'dpisang:30')],
  ['Hancurkan tahu, campur dengan telur dan bumbu halus ~ 5 ~ ',
   'Bungkus dengan daun pisang bersama daun salam ~ 8 ~ ',
   'Kukus sampai padat dan matang ~ 25 ~ sedang'])
R('babikecap', 'Babi kecap', 'L', 'chindo', '', '', 1,
  [(UT, 'babi:120:potong dadu'), ('Bumbu', 'bp:6:cincang,bm:6:iris,jahe:3:iris,kecap:20'), (LN, 'minyak:5')],
  ['Tumis bawang dan jahe sampai harum ~ 3 ~ sedang',
   'Masukkan daging, aduk sampai berubah warna ~ 5 ~ sedang',
   'Tuang kecap dan air sampai daging terendam setengahnya ~ 2 ~ ',
   'Masak dengan api kecil sampai empuk dan kuah mengental ~ 45 ~ kecil'])
R('aypgg', 'Ayam panggang oven', 'L', 'western', '', 'o', 0,
  [(UT, 'ayam:170'), ('Bumbu oles', 'bp:5:parut,mentega:8,jnipis:5,bkering:1,garam:2'), ('Pendamping', 'kentang:80:potong')],
  ['Lumuri ayam dengan semua bumbu oles, diamkan 30 menit ~ 30 ~ ',
   'Panaskan oven 200 °C ~ 10 ~ ',
   'Tata ayam dan kentang di loyang, panggang, olesi lagi dengan bumbu di tengah waktu ~ 45 ~ ',
   'Diamkan 5 menit sebelum disajikan ~ 5 ~ '])
R('gudeg', 'Gudeg nangka telur', 'L', 'jawa', '', '', 1,
  [(UT, 'nangka:150:potong,telur:55:rebus kupas'), (BH, 'bm:8,bp:5,kemiri:4,bkering:1'),
   (BU, 'lengkuas:3,rempah:1:daun salam,gmerah:15,garam:2'), (LN, 'santan:65')],
  ['Rebus nangka muda sampai empuk, buang airnya ~ 25 ~ sedang',
   'Masukkan nangka, telur, bumbu halus, lengkuas, daun salam, gula merah dan santan ~ 3 ~ ',
   'Masak dengan api kecil sampai santan menyusut dan nangka berwarna cokelat ~ 90 ~ kecil'],
  'Semakin lama dimasak, semakin legit.')
R('sapotahu', 'Sapo tahu ayam', 'L', 'chindo', '', '', 1,
  [(UT, 'tahu:100,dada:40:iris'), (SY, 'sawi:40,wortel:20:iris,jamur:30'), ('Saus', 'bp:5:cincang,stiram:10,tepung:5:larutkan'), (LN, 'minyak:10')],
  ['Potong tahu, goreng sampai kulitnya kering ~ 8 ~ sedang',
   'Tumis bawang putih, masukkan ayam sampai berubah warna ~ 4 ~ sedang',
   'Masukkan wortel, jamur, saus tiram dan sedikit air ~ 3 ~ sedang',
   'Masukkan tahu dan sawi, kentalkan dengan larutan tepung ~ 3 ~ sedang'])
R('satiati', 'Sambal goreng ati kentang', 'L', 'indo|jawa', '', '', 1,
  [(UT, 'ati:100:potong dadu,kentang:50:potong dadu'), (BH, 'cmk:12,bm:8,bp:4'), (BU, 'rempah:1,lengkuas:3'), (LN, 'santan:40,minyak:8,garam:1')],
  ['Rebus ati ampela sampai matang, potong dadu ~ 20 ~ sedang',
   'Goreng kentang dadu sampai kering ~ 8 ~ sedang',
   'Tumis bumbu halus dengan daun salam dan lengkuas sampai harum ~ 5 ~ sedang',
   'Masukkan ati, kentang dan santan, masak sampai kuah menyusut ~ 10 ~ kecil'])

# ---------- SAYUR (V) ----------
R('kangkung', 'Tumis kangkung terasi', 'V', 'indo', '', '', 0,
  [(SY, 'kangkung:120:petik'), ('Bumbu', 'bp:5:iris,bm:5:iris,cmb:8:iris,terasi:2:opsional,garam:1'), (LN, 'minyak:8')],
  ['Petik kangkung, cuci, tiriskan ~ 5 ~ ',
   'Tumis bawang dan cabai (plus terasi bila dipakai) sampai harum ~ 2 ~ sedang',
   'Masukkan kangkung dan garam, aduk cepat dengan api besar sampai layu ~ 2 ~ besar'])
R('bening', 'Sayur bening bayam jagung', 'V', 'jawa|sehat', '', '', 0,
  [(SY, 'bayam:100:petik,jagung:40:sisir'), ('Bumbu', 'bm:4:iris,garam:1')],
  ['Didihkan air dengan bawang merah iris ~ 4 ~ besar',
   'Masukkan jagung, masak sampai empuk ~ 6 ~ sedang',
   'Masukkan bayam dan garam, masak 1 menit saja, segera angkat ~ 1 ~ sedang'])
R('asem', 'Sayur asem', 'V', 'sunda', '', '', 0,
  [(SY, 'labu:50,kcpj:30,jagung:40,kacang:10'), (BH, 'bm:4,bp:3,cmb:5'), (BU, 'asam:5,gmerah:5,rempah:1:daun salam,garam:1')],
  ['Rebus kacang tanah dan jagung lebih dulu sampai setengah empuk ~ 15 ~ sedang',
   'Masukkan bumbu halus, asam jawa, gula merah dan daun salam ~ 2 ~ sedang',
   'Masukkan labu dan kacang panjang, masak sampai empuk ~ 8 ~ sedang',
   'Cicipi, seimbangkan asam, manis dan asin ~ 1 ~ '])
R('lodeh', 'Sayur lodeh', 'V', 'jawa', '', '', 0,
  [(SY, 'labu:50,kcpj:30,terong:30,tempe:20'), (BH, 'bm:5,bp:3,cmb:5'), (BU, 'rempah:1,lengkuas:2,garam:1'), (LN, 'santan:50')],
  ['Tumis bumbu halus dengan daun salam dan lengkuas sampai harum ~ 4 ~ sedang',
   'Tuang air, didihkan, masukkan labu, kacang panjang dan tempe ~ 10 ~ sedang',
   'Masukkan terong dan santan, aduk terus agar santan tidak pecah ~ 8 ~ kecil'])
R('capcay', 'Capcay', 'V', 'chindo', '', '', 0,
  [(SY, 'kol:40,wortel:30:iris,sawi:30,brokoli:30:per kuntum,jamur:20'), ('Saus', 'bp:5:cincang,stiram:8:opsional,tepung:3:larutkan'), (LN, 'minyak:8')],
  ['Tumis bawang putih sampai harum ~ 2 ~ sedang',
   'Masukkan wortel dan brokoli dengan sedikit air, masak 3 menit ~ 3 ~ besar',
   'Masukkan kol, jamur, sawi dan saus tiram bila dipakai (atau sedikit garam) ~ 3 ~ besar',
   'Kentalkan dengan larutan tepung, angkat selagi sayur masih renyah ~ 1 ~ besar'])
R('gulaids', 'Gulai daun singkong', 'V', 'padang', '', '', 0,
  [(SY, 'dsingkong:100'), (BH, 'cmk:5,bm:5,bp:3,kunyit:2'), (BU, 'serai:3,rempah:1,garam:1'), (LN, 'santan:50')],
  ['Rebus daun singkong sampai empuk, peras, potong kasar ~ 20 ~ besar',
   'Rebus bumbu halus dengan santan, serai dan daun jeruk sambil diaduk ~ 8 ~ sedang',
   'Masukkan daun singkong, masak sampai kuah agak menyusut ~ 8 ~ kecil'])
R('buncis', 'Tumis buncis wortel', 'V', 'indo', '', '', 0,
  [(SY, 'buncis:70:potong serong,wortel:40:korek api'), ('Bumbu', 'bp:4:iris,bm:4:iris,garam:1'), (LN, 'minyak:6')],
  ['Tumis bawang merah dan bawang putih sampai harum ~ 2 ~ sedang',
   'Masukkan wortel dan buncis, aduk ~ 2 ~ sedang',
   'Tambahkan 3 sdm air dan garam, tutup, masak sampai sayur empuk tapi masih renyah ~ 5 ~ sedang'])
R('karedok', 'Karedok', 'V', 'sunda', '', '', 0,
  [(SY, 'kcpj:30:potong kecil,kol:30:iris,tauge:30,timun:30:potong dadu'), ('Bumbu kacang mentah', 'kacang:25:goreng,gmerah:6,bp:2,crw:2,jnipis:5,garam:1')],
  ['Ulek kacang goreng, bawang putih, cabai rawit, gula merah dan garam, tambahkan sedikit air matang ~ 8 ~ ',
   'Beri perasan jeruk nipis ~ 1 ~ ',
   'Aduk bumbu dengan sayuran mentah tepat sebelum disajikan ~ 2 ~ '])
R('brokoli', 'Tumis brokoli jamur', 'V', 'chindo|sehat', '', '', 0,
  [(SY, 'brokoli:80:per kuntum,jamur:50:suwir'), ('Bumbu', 'bp:5:cincang,stiram:8:opsional,garam:1'), (LN, 'minyak:6')],
  ['Rebus brokoli 1 menit, tiriskan ~ 2 ~ besar',
   'Tumis bawang putih, masukkan jamur sampai layu ~ 3 ~ sedang',
   'Masukkan brokoli, garam dan saus tiram bila dipakai, aduk 1 menit ~ 1 ~ besar'])
R('tauge', 'Tumis tauge tahu', 'V', 'indo', '', '', 0,
  [(SY, 'tauge:80'), ('Lauk', 'tahu:40:potong dadu'), ('Bumbu', 'bp:4,bm:4,cmb:5,kecap:5,garam:1'), (LN, 'minyak:6')],
  ['Goreng tahu dadu sampai kering ~ 6 ~ sedang',
   'Tumis bawang dan cabai sampai harum ~ 2 ~ sedang',
   'Masukkan tauge, tahu, kecap dan garam, aduk cepat 1 menit ~ 1 ~ besar'])
R('sop', 'Sayur sop', 'V', 'indo|sehat', '', '', 0,
  [(SY, 'wortel:40,kentang:40,kol:40,buncis:20'), ('Bumbu', 'bp:4:geprek,bkering:1,garam:1'), ('Taburan', 'dbawang:5,seledri:2')],
  ['Didihkan air dengan bawang putih yang sudah ditumis ~ 5 ~ besar',
   'Masukkan wortel dan kentang, masak sampai setengah empuk ~ 8 ~ sedang',
   'Masukkan buncis dan kol, merica dan garam ~ 4 ~ sedang',
   'Taburi daun bawang dan seledri, angkat'])
R('pakcoy', 'Tumis pakcoy bawang putih', 'V', 'chindo|sehat', '', '', 0,
  [(SY, 'pakcoy:120:belah dua'), ('Bumbu', 'bp:6:cincang,garam:1'), (LN, 'minyak:6')],
  ['Tumis bawang putih dengan api kecil sampai keemasan ~ 2 ~ kecil',
   'Masukkan pakcoy, garam dan 2 sdm air, aduk dengan api besar sampai layu ~ 2 ~ besar'])
R('urap', 'Urap sayur', 'V', 'jawa', '', 's', 0,
  [(SY, 'bayam:40,kcpj:30,tauge:30,kol:30'), ('Bumbu kelapa', 'kelapa:30,cmb:4,bp:2,gmerah:4,rempah:1:daun jeruk,garam:1')],
  ['Rebus sayuran satu per satu sebentar, tiriskan ~ 8 ~ besar',
   'Haluskan cabai, bawang putih, gula merah dan garam, campur dengan kelapa parut dan daun jeruk ~ 5 ~ ',
   'Kukus kelapa berbumbu agar tidak cepat basi ~ 10 ~ sedang',
   'Aduk sayuran dengan kelapa tepat sebelum disajikan'])
R('terong', 'Terong balado', 'V', 'padang', '', '', 0,
  [(SY, 'terong:100:potong panjang'), ('Balado', 'cmk:12,bm:8,tomat:15,garam:1'), (LN, 'minyak:12')],
  ['Goreng terong sebentar sampai layu, tiriskan ~ 5 ~ sedang',
   'Tumis bahan balado yang digiling kasar sampai matang ~ 8 ~ sedang',
   'Masukkan terong, aduk perlahan ~ 2 ~ kecil'])
R('lalapan', 'Lalapan dan sambal tomat', 'V', 'sunda|indo', '', '', 0,
  [('Lalapan', 'timun:50,kol:30,selada:20'), (SB, 'tomat:25,cmk:8,crw:4,bm:5,terasi:1:opsional,garam:1,minyak:5')],
  ['Cuci bersih sayuran lalapan, potong ~ 5 ~ ',
   'Goreng cabai, bawang dan tomat (plus terasi bila dipakai) sebentar ~ 5 ~ sedang',
   'Ulek kasar dengan garam ~ 5 ~ '])
R('salad', 'Salad sayur', 'V', 'western|sehat', '', '', 0,
  [(SY, 'selada:50,tomat:40,timun:40,wortel:20:serut'), ('Dressing', 'jnipis:5,minyak:5,gula:2,garam:1')],
  ['Cuci dan keringkan sayuran, potong ~ 5 ~ ',
   'Kocok air jeruk nipis, minyak, gula dan garam ~ 2 ~ ',
   'Aduk sayuran dengan dressing tepat sebelum disajikan'])
