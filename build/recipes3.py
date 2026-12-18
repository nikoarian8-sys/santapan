# Batch 3: Italian, Western, Paella, Japanese, Korean, Thai, Manado, Makassar, Jawa Tengah, Jawa Timur, jajanan.
from recipes import R, BK, BH, BU, UT, SY, LN, SB

KC = 'Bumbu kacang'
VARIANTS = []
def V(base, id, nama, ganti='', teks='', menit=None, catatan=''):
    """ganti: 'a>b' swap (keeps gram), 'a>b:120' swap with new gram, '+id:g' add, '-id' remove; separated by ';'
       teks: 'old>new|old2>new2' text replacements in steps and notes"""
    VARIANTS.append(dict(resep_id=base, varian_id=id, nama=nama, ganti=ganti, teks=teks, menit=menit or '', catatan=catatan, aktif=1))

# ================= ITALIA =================
R('carbonara', 'Spageti carbonara', 'U', 'italia', 'ld', '', 0,
  [(UT, 'pasta:90,smokedbeef:40:potong kecil'), ('Saus', 'telur:55:kuning telur + 1 butir utuh,parmesan:15:parut,bkering:1,garam:1'), (LN, 'bp:4:geprek,minyak:5')],
  ['Rebus spageti dalam air bergaram sampai al dente, sisakan setengah gelas air rebusan ~ 10 ~ besar',
   'Kocok telur dengan parmesan dan banyak merica ~ 2 ~ ',
   'Tumis bawang putih dan smoked beef sampai sedikit renyah, buang bawang putihnya ~ 4 ~ sedang',
   'Matikan api, masukkan spageti panas dan sedikit air rebusan, aduk ~ 1 ~ ',
   'Tuang campuran telur sambil terus diaduk cepat agar jadi saus lembut, bukan orak-arik ~ 2 ~ '],
  'Kunci carbonara: api mati saat telur masuk. Versi asli tanpa krim.')
V('carbonara', 'carbonara_fet', 'Fettuccine carbonara', '', 'spageti>fettuccine|Spageti>Fettuccine')
V('carbonara', 'carbonara_ayam', 'Carbonara ayam', 'smokedbeef>dada:60', 'smoked beef>potongan dada ayam')
R('alfredo', 'Fettuccine alfredo jamur', 'U', 'italia', 'ld', '', 0,
  [(UT, 'pasta:90:fettuccine,jamur:50:iris'), ('Saus', 'cream:80,butter:10,parmesan:15,bp:4:cincang,bkering:1,garam:1')],
  ['Rebus fettuccine sampai al dente ~ 11 ~ besar',
   'Lelehkan butter, tumis bawang putih dan jamur sampai layu ~ 4 ~ sedang',
   'Tuang krim, didihkan perlahan, masukkan parmesan, merica dan garam ~ 4 ~ kecil',
   'Masukkan fettuccine, aduk sampai saus melapisi pasta ~ 2 ~ kecil'])
V('alfredo', 'alfredo_ayam', 'Fettuccine alfredo ayam', '+dada:70', 'tumis bawang putih dan jamur>tumis bawang putih, ayam potong dan jamur')
V('bolognese', 'bolognese_fet', 'Fettuccine bolognese', '', 'pasta>fettuccine|spageti>fettuccine')
V('aglio', 'aglio_ayam', 'Aglio olio ayam', 'udang>dada:70', 'udang>ayam')
V('aglio', 'aglio_jamur', 'Aglio olio jamur', 'udang>jamur:70', 'udang>jamur|berubah warna>layu')
R('pomodoro', 'Spageti pomodoro', 'U', 'italia|sehat', 'ld', '', 0,
  [(UT, 'pasta:90'), ('Saus tomat', 'tomat:150:cincang,bp:6:iris,bombay:20:cincang,gula:2,garam:1,minyak:10'), (LN, 'kemangi:3:pengganti basil')],
  ['Rebus spageti sampai al dente ~ 10 ~ besar',
   'Tumis bawang putih dan bombay dengan minyak sampai harum ~ 3 ~ sedang',
   'Masukkan tomat, gula dan garam, masak sampai tomat hancur jadi saus ~ 12 ~ kecil',
   'Aduk spageti dengan saus, beri kemangi ~ 2 ~ '], 'Vegan.')
R('risotto', 'Risotto jamur', 'U', 'italia', 'ld', '', 0,
  [(UT, 'arborio:80,jamur:60:iris'), ('Bumbu', 'bombay:25:cincang halus,bp:4,butter:10,parmesan:15,kaldu:3,garam:1')],
  ['Didihkan 400 ml air per porsi dengan kaldu, jaga tetap panas ~ 5 ~ kecil',
   'Tumis bombay dan bawang putih dengan butter, masukkan beras arborio, aduk 2 menit sampai bening di pinggir ~ 4 ~ sedang',
   'Tuang kaldu sesendok sayur demi sesendok sayur sambil diaduk; tambah lagi setelah terserap ~ 18 ~ sedang',
   'Masukkan jamur yang sudah ditumis, parmesan dan sisa butter, aduk sampai creamy ~ 3 ~ kecil'],
  'Beras arborio ada di supermarket besar. Tanpa arborio, beras biasa bisa dipakai tapi hasilnya kurang creamy.')
V('risotto', 'risotto_ayam', 'Risotto ayam jamur', '+dada:80', 'Masukkan jamur>Masukkan ayam dan jamur')
V('risotto', 'risotto_seafood', 'Risotto seafood', 'jamur>udang:60;+cumi:40', 'jamur yang sudah ditumis>udang dan cumi yang sudah ditumis')
R('lasagna', 'Lasagna daging', 'U', 'italia', 'ld', 'o', 0,
  [(UT, 'pasta:70:lembaran lasagna,sapig:70,mozza:30'), ('Saus merah', 'tomat:80,bombay:20,bp:4,stomat:15,garam:1,minyak:6'), ('Saus putih', 'butter:8,tepung:8,susu:100,keju:10')],
  ['Rebus lembaran lasagna sampai setengah matang ~ 8 ~ besar',
   'Tumis bawang, daging giling, tomat dan saus tomat jadi saus bolognese ~ 15 ~ sedang',
   'Masak butter dan tepung 1 menit, tuang susu sambil diaduk sampai kental, masukkan keju ~ 6 ~ kecil',
   'Susun berlapis: saus merah, lasagna, saus putih, ulangi; atasnya mozzarella ~ 6 ~ ',
   'Panggang 180 °C sampai keju kecokelatan ~ 30 ~ '])
R('tiramisu', 'Tiramisu', 'U', 'italia', 's', '', 0,
  [(UT, 'savoiardi:30,creamcheese:40:pengganti mascarpone,cream:30'), ('Kopi', 'kopi:4:seduh pekat'), (LN, 'gula:12,coklat:3')],
  ['Seduh kopi pekat, dinginkan ~ 5 ~ ',
   'Kocok cream cheese, gula dan krim sampai lembut dan kental ~ 5 ~ ',
   'Celup cepat biskuit ladyfinger ke kopi, susun di wadah ~ 4 ~ ',
   'Tuang lapisan krim, ulangi, taburi cokelat bubuk ~ 4 ~ ',
   'Simpan di kulkas minimal 4 jam'], 'Versi tanpa telur mentah dan tanpa alkohol.')

# ================= WESTERN =================
R('burger', 'Cheeseburger rumahan', 'U', 'western', 'ld', '', 0,
  [(UT, 'rotiburger:60,sapig:110'), ('Isian', 'kejuslice:20,selada:15,tomat:25:iris,bombay:15:iris'), ('Bumbu patty', 'bkering:1,garam:1,minyak:5'), (LN, 'mayo:10,stomat:10')],
  ['Bentuk daging giling jadi patty lebih lebar dari roti, setebal 1,5 cm; bumbui garam dan merica ~ 5 ~ ',
   'Panggang patty di teflon panas 3–4 menit tiap sisi; letakkan keju di atasnya 1 menit terakhir ~ 8 ~ besar',
   'Panggang roti sebentar di teflon ~ 2 ~ sedang',
   'Susun roti, mayones, selada, tomat, patty keju, bombay dan saus tomat ~ 2 ~ '])
V('burger', 'burger_ayam', 'Chicken burger', 'sapig>dada:110', 'Bentuk daging giling jadi patty lebih lebar dari roti, setebal 1,5 cm>Pipihkan dada ayam setebal 1,5 cm|3–4 menit tiap sisi>5 menit tiap sisi sampai matang')
R('fishchips', 'Fish and chips (dori)', 'U', 'western', 'ld', '', 0,
  [(UT, 'dori:130,kentang:150:potong batang'), ('Adonan', 'tepung:30,maizena:10,bakingsoda:1,garam:1'), ('Saus tartar', 'mayo:20,timun:10:cincang halus,jnipis:3'), (LN, 'minyak:20')],
  ['Rendam potongan kentang di air 15 menit, keringkan ~ 15 ~ ',
   'Goreng kentang 5 menit, angkat; goreng lagi dengan api besar sampai renyah ~ 12 ~ sedang',
   'Campur tepung, maizena, soda kue, garam dan air dingin jadi adonan kental ~ 3 ~ ',
   'Keringkan ikan, balur tepung kering lalu celup adonan ~ 3 ~ ',
   'Goreng ikan dalam minyak banyak sampai keemasan, 4–5 menit ~ 5 ~ sedang',
   'Campur mayones, timun cincang dan jeruk nipis jadi saus tartar'])
V('fishchips', 'fishchips_nila', 'Fish and chips (nila fillet)', 'dori>nilafil', 'ikan>fillet nila')
V('fishchips', 'fishchips_kakap', 'Fish and chips (kakap)', 'dori>kakap', 'ikan>fillet kakap')
R('steakayam', 'Chicken steak saus jamur', 'U', 'western', 'ld', '', 0,
  [(UT, 'dada:150,kentang:100'), ('Saus jamur', 'jamur:40,bombay:20,bp:4,cream:40,butter:8,bkering:1,garam:1'), (SY, 'buncis:40,wortel:40'), (LN, 'minyak:6')],
  ['Pipihkan dada ayam, bumbui garam dan merica ~ 5 ~ ',
   'Rebus kentang lalu haluskan dengan sedikit butter jadi mashed potato; rebus buncis dan wortel ~ 20 ~ sedang',
   'Panggang ayam di teflon 5–6 menit tiap sisi ~ 12 ~ sedang',
   'Tumis bawang dan jamur dengan butter, tuang krim, didihkan sampai kental ~ 6 ~ kecil',
   'Sajikan ayam dengan saus, mashed potato dan sayuran'])
V('steakayam', 'steaksapi', 'Beef steak saus jamur', 'dada>sapi:150', 'dada ayam>daging sapi has|Pipihkan>Pukul ringan|5–6 menit tiap sisi>2–3 menit tiap sisi (medium)')
R('nycheese', 'New York cheesecake', 'U', 'western', 's', 'o', 0,
  [('Dasar', 'biskuitmarie:20:hancurkan,butter:8:lelehkan'), ('Isian', 'creamcheese:60,gula:15,telur:15,cream:15,tepung:3,jnipis:2')],
  ['Campur biskuit hancur dan butter leleh, padatkan di dasar loyang, panggang 10 menit 170 °C ~ 12 ~ ',
   'Kocok cream cheese dan gula sampai lembut, masukkan telur satu per satu, lalu krim, tepung dan air jeruk ~ 6 ~ ',
   'Tuang ke loyang, panggang au bain-marie (loyang berisi air) 160 °C ~ 60 ~ ',
   'Matikan oven, biarkan di dalam 1 jam dengan pintu sedikit terbuka, lalu dinginkan di kulkas semalam ~ 60 ~ '])
R('burntcheese', 'Burnt cheesecake (basque)', 'U', 'western', 's', 'o', 0,
  [('Adonan', 'creamcheese:70,gula:18,telur:25,cream:35,tepung:3')],
  ['Panaskan oven 220 °C; lapisi loyang dengan kertas roti yang dibiarkan berkerut ~ 10 ~ ',
   'Kocok cream cheese dan gula sampai lembut, masukkan telur satu per satu ~ 5 ~ ',
   'Masukkan krim dan tepung, aduk sampai rata ~ 2 ~ ',
   'Panggang sampai permukaan gosong cokelat tua tapi tengahnya masih bergoyang ~ 28 ~ ',
   'Dinginkan di suhu ruang, lalu kulkas minimal 4 jam'])
R('paella', 'Paella seafood', 'U', 'western', 'ld', '', 0,
  [(UT, 'beras:80,udang:50,cumi:40,kerang:60'), (SY, 'paprika:30:potong,tomat:40:parut,bombay:20,polong:20'), ('Bumbu', 'bp:5,kunyit:2:pengganti saffron,kaldu:3,garam:1,minyak:10,jnipis:5')],
  ['Tumis bawang dan paprika di wajan lebar, masukkan tomat parut sampai mengental ~ 6 ~ sedang',
   'Masukkan beras (tidak dicuci), kunyit dan kaldu, aduk rata ~ 2 ~ sedang',
   'Tuang air panas (2,5 kali beras), ratakan; mulai saat ini jangan diaduk ~ 2 ~ besar',
   'Masak api sedang sampai air hampir habis ~ 15 ~ sedang',
   'Benamkan udang, cumi, kerang dan kacang polong di atasnya, tutup, masak sampai matang dan dasar berkerak (socarrat) ~ 8 ~ kecil',
   'Diamkan 5 menit, beri perasan jeruk nipis'])
V('paella', 'paella_ayam', 'Paella ayam', 'udang>dada:80;-cumi;-kerang', 'udang, cumi, kerang>potongan ayam (tumis lebih dulu)')

# ================= JEPANG =================
R('ramenshoyu', 'Ramen shoyu ayam', 'U', 'jepang', 'ld', '', 0,
  [(UT, 'ramen:90,dada:70'), ('Kuah', 'kecapasin:15,bp:5,jahe:4,dbawang:8,kaldu:4,minyak:5'), ('Topping', 'telur:55:rebus 7 menit,sawi:30,jagung:20')],
  ['Rebus ayam dengan 500 ml air per porsi, jahe dan bawang putih ~ 20 ~ sedang',
   'Angkat ayam, iris; masukkan kecap asin dan kaldu ke kuah ~ 2 ~ kecil',
   'Rebus telur 7 menit, rendam air es, kupas dan belah ~ 9 ~ besar',
   'Rebus mi ramen terpisah 2–3 menit, tiriskan ~ 3 ~ besar',
   'Tata mi di mangkuk, siram kuah, beri ayam, telur, sawi, jagung dan daun bawang'])
R('ramenshio', 'Ramen shio', 'U', 'jepang', 'ld', '', 0,
  [(UT, 'ramen:90,dada:70'), ('Kuah', 'garam:4,bp:5,jahe:4,kaldu:4,butter:5,dbawang:8'), ('Topping', 'telur:55:rebus 7 menit,jagung:30,sawi:30')],
  ['Rebus ayam dengan jahe dan bawang putih jadi kaldu bening ~ 20 ~ sedang',
   'Bumbui kuah dengan garam dan kaldu; rasanya asin gurih, bukan kecap ~ 2 ~ kecil',
   'Rebus telur 7 menit; rebus mi terpisah ~ 10 ~ besar',
   'Sajikan mi dengan kuah, ayam iris, telur, jagung, sawi, sepotong butter dan daun bawang'])
R('udon', 'Kake udon', 'U', 'jepang', 'ld', '', 0,
  [(UT, 'udon:200'), ('Kuah', 'kecapasin:15,mirin:5:opsional,gula:3,kaldu:3'), ('Topping', 'dbawang:8,telur:55:opsional')],
  ['Didihkan 400 ml air per porsi dengan kecap asin, mirin (bila dipakai), gula dan kaldu ~ 5 ~ sedang',
   'Rebus udon 1–2 menit sampai terurai ~ 2 ~ besar',
   'Tuang kuah ke udon, beri daun bawang dan telur setengah matang bila suka'])
R('yakiudon', 'Yaki udon', 'U', 'jepang', 'ld', '', 0,
  [(UT, 'udon:200,dada:50:iris'), (SY, 'kol:40,wortel:20,bombay:20'), ('Saus', 'kecapasin:10,stiram:8:opsional,gula:2,minyak:8')],
  ['Seduh udon dengan air panas, tiriskan ~ 2 ~ ',
   'Tumis ayam sampai matang, masukkan bombay, wortel dan kol ~ 6 ~ besar',
   'Masukkan udon dan saus, aduk dengan api besar sampai rata ~ 3 ~ besar'])
R('kare', 'Kare ayam Jepang', 'U', 'jepang', 'ld', '', 1,
  [(UT, 'dada:90:potong dadu'), (SY, 'kentang:60,wortel:40,bombay:40'), ('Bumbu', 'karejp:20,minyak:6')],
  ['Tumis bombay sampai kecokelatan agar manis ~ 6 ~ sedang',
   'Masukkan ayam, kentang dan wortel, aduk ~ 3 ~ sedang',
   'Tuang air (150 ml per porsi), masak sampai sayur empuk ~ 15 ~ sedang',
   'Matikan api, masukkan bumbu kare blok, aduk sampai larut, masak lagi 5 menit sampai kental ~ 6 ~ kecil'])
V('kare', 'kare_sapi', 'Kare sapi Jepang', 'dada>sapi', 'ayam>daging sapi|sampai sayur empuk>sampai daging dan sayur empuk (±40 menit)', 50)
R('karaage', 'Karaage ayam', 'L', 'jepang', '', '', 1,
  [(UT, 'ayam:150:fillet paha, potong besar'), ('Marinasi', 'kecapasin:10,jahe:4:parut,bp:4:parut,mirin:5:opsional'), ('Pelapis', 'maizena:20,tepung:10'), (LN, 'minyak:15,jnipis:5,mayo:10')],
  ['Marinasi ayam dengan kecap asin, jahe, bawang putih (dan mirin) minimal 30 menit ~ 30 ~ ',
   'Balur dengan campuran maizena dan tepung ~ 3 ~ ',
   'Goreng 4 menit, angkat, diamkan 3 menit ~ 7 ~ sedang',
   'Goreng lagi 1–2 menit dengan api besar agar renyah ~ 2 ~ besar',
   'Sajikan dengan jeruk nipis dan mayones'])
R('tempura', 'Tempura udang', 'L', 'jepang', '', '', 1,
  [(UT, 'udang:100:kupas, sisakan ekor'), ('Adonan', 'tepung:25,maizena:10,telur:15'), ('Saus', 'kecapasin:10,gula:2,jahe:2'), (LN, 'minyak:15')],
  ['Kerat perut udang agar lurus saat digoreng ~ 8 ~ ',
   'Kocok telur dengan air es, masukkan tepung dan maizena, aduk sebentar saja (boleh bergerindil) ~ 2 ~ ',
   'Celup udang, goreng dalam minyak panas sampai renyah dan pucat keemasan ~ 6 ~ sedang',
   'Campur kecap asin, gula, jahe dan air panas untuk saus celup'])
V('tempura', 'tempura_sayur', 'Tempura sayur', 'udang>ubi:60;+wortel:30;+terong:40', 'Kerat perut udang agar lurus saat digoreng>Iris tipis ubi, wortel dan terong|udang>sayuran')
R('gyoza', 'Gyoza ayam', 'L', 'jepang', '', '', 1,
  [(UT, 'kulitgyoza:40,dada:70:cincang'), ('Isian', 'kol:40:cincang halus,dbawang:5,bp:3,jahe:2,kecapasin:5'), ('Saus', 'kecapasin:8,cuka:5'), (LN, 'minyak:8')],
  ['Remas kol cincang dengan sedikit garam, peras airnya ~ 5 ~ ',
   'Campur ayam cincang, kol, daun bawang, bawang putih, jahe dan kecap asin ~ 3 ~ ',
   'Isi kulit, lipat dan rapatkan dengan lipatan kecil ~ 15 ~ ',
   'Goreng dasar gyoza di teflon berminyak sampai kecokelatan ~ 3 ~ sedang',
   'Tuang 50 ml air, tutup, kukus di teflon sampai air habis ~ 6 ~ sedang',
   'Sajikan dengan saus kecap asin dan cuka'])
V('gyoza', 'gyoza_babi', 'Gyoza babi', 'dada>babi', 'ayam>babi')
V('gyoza', 'gyoza_sayur', 'Gyoza jamur sayur', 'dada>jamur', 'ayam cincang>jamur cincang')
R('nanban', 'Chicken nanban', 'L', 'jepang', '', '', 1,
  [(UT, 'dada:130'), ('Pelapis', 'tepung:10,telur:20'), ('Saus nanban', 'kecapasin:8,cuka:8,gula:6'), ('Saus tartar', 'mayo:20,telur:20:rebus cincang,bombay:5:cincang'), (LN, 'minyak:15')],
  ['Pipihkan dada ayam, bumbui garam ~ 4 ~ ',
   'Balur tepung, celup telur kocok, goreng sampai matang ~ 10 ~ sedang',
   'Didihkan kecap asin, cuka dan gula, celupkan ayam panas ke saus ~ 3 ~ sedang',
   'Campur mayones, telur rebus cincang dan bombay jadi saus tartar, siram di atas ayam'])
V('nanban', 'nanban_ikan', 'Nanban ikan dori', 'dada>dori', 'dada ayam>fillet dori|sampai matang>4–5 menit')
V('katsu', 'katsu_ikan', 'Fish katsu (dori)', 'dada>dori', 'dada ayam>fillet dori|Belah dan pipihkan>Potong|setebal 1 cm>sedang|3–4 menit tiap sisi>2–3 menit tiap sisi')
V('katsu', 'katsu_sapi', 'Beef katsu', 'dada>sapi:110', 'dada ayam>daging sapi has|Belah dan pipihkan>Iris dan pukul tipis')
V('katsu', 'katsu_babi', 'Tonkatsu (babi)', 'dada>babi:120', 'dada ayam>daging babi has')
R('yasai', 'Yasai itame', 'V', 'jepang|sehat', '', '', 0,
  [(SY, 'kol:50,wortel:25,tauge:30,jamur:25'), ('Bumbu', 'bp:4,kecapasin:6,bkering:1,minyak:6')],
  ['Panaskan wajan sampai benar-benar panas, tumis bawang putih ~ 1 ~ besar',
   'Masukkan wortel dan jamur, lalu kol dan tauge ~ 3 ~ besar',
   'Bumbui kecap asin dan merica, angkat selagi renyah ~ 1 ~ besar'], 'Vegan.')
R('dorayaki', 'Dorayaki', 'U', 'jepang', 's', '', 0,
  [('Adonan', 'tepung:35,telur:30,gula:15,madu:5,bakingsoda:1,susu:20'), ('Isian', 'kacmerah:25:rebus jadi selai,gula:10:untuk selai')],
  ['Rebus kacang merah sampai sangat empuk, haluskan dengan gula jadi selai (anko) ~ 60 ~ kecil',
   'Kocok telur, gula dan madu, masukkan susu, tepung dan soda kue ~ 4 ~ ',
   'Tuang adonan sebesar telapak tangan di teflon olesan tipis, masak sampai berlubang, balik ~ 15 ~ kecil',
   'Tangkupkan dua kue dengan selai kacang merah di tengah'], 'Selai kacang merah bisa dibuat sekaligus banyak.')

# ================= KOREA =================
R('tteokbokki', 'Tteokbokki', 'U', 'korea', 'ls', '', 0,
  [(UT, 'tteok:120'), ('Saus', 'gochujang:20,gula:8,kecapasin:5,bp:4,kaldu:2'), (LN, 'dbawang:10,telur:55:opsional, rebus')],
  ['Rendam tteok di air hangat 10 menit bila keras ~ 10 ~ ',
   'Didihkan 200 ml air per porsi dengan gochujang, gula, kecap asin, bawang putih dan kaldu ~ 4 ~ sedang',
   'Masukkan tteok, masak sambil diaduk sampai empuk dan saus mengental ~ 10 ~ sedang',
   'Masukkan daun bawang dan telur rebus bila dipakai'])
R('ramyun', 'Ramyun telur', 'U', 'korea', 'ld', '', 0,
  [(UT, 'ramyun:120,telur:55'), (SY, 'dbawang:10,sawi:30,kimchi:30:opsional')],
  ['Didihkan 550 ml air dengan bumbu ramyun ~ 4 ~ besar',
   'Masukkan mi dan sawi, masak 3 menit ~ 3 ~ besar',
   'Pecahkan telur di tengah, jangan diaduk, masak 1 menit ~ 1 ~ sedang',
   'Beri daun bawang (dan kimchi bila suka)'])
R('pajeon', 'Pajeon (pancake daun bawang)', 'L', 'korea', '', '', 1,
  [(UT, 'dbawang:40:potong 6 cm'), ('Adonan', 'tepung:40,tepbrs:10,telur:20:opsional,garam:1'), ('Saus', 'kecapasin:8,cuka:4,cmb:2'), (LN, 'minyak:12')],
  ['Campur tepung, tepung beras, garam, telur (bila dipakai) dan air dingin jadi adonan encer ~ 3 ~ ',
   'Tata daun bawang di teflon berminyak, siram adonan tipis ~ 2 ~ sedang',
   'Masak sampai bawah renyah, balik, tekan, masak lagi ~ 8 ~ sedang',
   'Potong, sajikan dengan saus kecap asin, cuka dan cabai'])
V('pajeon', 'haemul_pajeon', 'Haemul pajeon (seafood)', '+udang:40;+cumi:30', 'Tata daun bawang>Tata daun bawang, udang dan cumi')
R('kimchirice', 'Nasi goreng kimchi', 'U', 'korea', 'bld', '', 0,
  [(UT, 'beras:80:masak jadi nasi,kimchi:60:cincang,telur:55'), ('Bumbu', 'gochujang:8,bp:4,dbawang:5,minyak:8')],
  ['Masak beras jadi nasi, dinginkan ~ 30 ~ ',
   'Tumis bawang putih dan kimchi sampai harum ~ 3 ~ sedang',
   'Masukkan nasi dan gochujang, aduk rata ~ 4 ~ besar',
   'Sajikan dengan telur ceplok dan daun bawang'])
R('bibimbap', 'Bibimbap', 'U', 'korea', 'ld', '', 1,
  [(SY, 'bayam:40,tauge:30,wortel:30,jamur:30'), ('Topping', 'sapig:50,telur:55'), ('Saus', 'gochujang:12,gula:3,bp:2,minyak:6')],
  ['Rebus bayam dan tauge sebentar, bumbui sedikit garam dan bawang putih ~ 5 ~ besar',
   'Tumis wortel dan jamur masing-masing sebentar ~ 5 ~ sedang',
   'Tumis daging giling dengan sedikit kecap asin dan gula ~ 5 ~ sedang',
   'Ceplok telur; campur gochujang, gula dan sedikit air jadi saus ~ 4 ~ sedang',
   'Tata nasi, sayuran, daging dan telur di mangkuk; aduk dengan saus saat makan'])
R('japchae', 'Japchae', 'U', 'korea', 'ld', '', 0,
  [(UT, 'soun:50'), (SY, 'bayam:30,wortel:20,bombay:20,jamur:30'), ('Saus', 'kecapasin:12,gula:5,bp:4,minyak:8')],
  ['Rebus soun 5 menit, tiriskan, gunting pendek ~ 6 ~ besar',
   'Tumis bombay, wortel dan jamur; rebus bayam sebentar ~ 6 ~ sedang',
   'Campur soun, sayuran, kecap asin, gula dan bawang putih, aduk sampai rata ~ 3 ~ sedang'], 'Vegan.')
R('yangnyeom', 'Ayam goreng Korea (yangnyeom)', 'L', 'korea', '', '', 1,
  [(UT, 'ayam:150'), ('Pelapis', 'maizena:20,tepung:10,garam:1'), ('Saus', 'gochujang:15,madu:10,stomat:10,bp:4,kecapasin:5'), (LN, 'minyak:15')],
  ['Balur ayam dengan maizena, tepung dan garam ~ 3 ~ ',
   'Goreng sampai matang, angkat, goreng lagi sebentar agar renyah ~ 15 ~ sedang',
   'Masak semua bahan saus sampai mendidih dan mengilap ~ 3 ~ kecil',
   'Aduk ayam dengan saus sesaat sebelum disajikan'])

# ================= THAILAND =================
R('tomyum', 'Tom yum udang', 'U', 'thai', 'ld', '', 1,
  [(UT, 'udang:100,jamur:40'), ('Bumbu', 'serai:8:memarkan,lengkuas:5:iris,rempah:2:daun jeruk,crw:5:memarkan,tomat:30'), ('Penyedap', 'kecapikan:10,jnipis:10,gula:3,kaldu:2')],
  ['Didihkan 300 ml air per porsi dengan serai, lengkuas dan daun jeruk 5 menit ~ 6 ~ sedang',
   'Masukkan jamur, tomat dan cabai rawit ~ 3 ~ sedang',
   'Masukkan udang, masak sampai merah ~ 3 ~ sedang',
   'Matikan api, beri kecap ikan, gula, kaldu dan air jeruk nipis; rasa harus asam, pedas, gurih ~ 1 ~ '])
V('tomyum', 'tomyum_ayam', 'Tom yum ayam', 'udang>dada', 'udang, masak sampai merah>ayam iris, masak sampai matang')
V('tomyum', 'tomyum_seafood', 'Tom yum seafood', 'udang>udang:60;+cumi:40;+kerang:60', 'Masukkan udang>Masukkan udang, cumi dan kerang')
V('tomyum', 'tomyum_creamy', 'Tom yum creamy (nam khon)', '+susu:60', 'Matikan api, beri>Tuang susu, lalu matikan api dan beri')
R('tomkha', 'Tom kha gai', 'U', 'thai', 'ld', '', 1,
  [(UT, 'dada:90,jamur:40'), ('Bumbu', 'serai:6,lengkuas:8,rempah:2:daun jeruk,crw:3'), ('Kuah', 'santan:100,kecapikan:8,jnipis:8,gula:3')],
  ['Didihkan santan dan 150 ml air dengan serai, lengkuas dan daun jeruk ~ 6 ~ kecil',
   'Masukkan ayam iris dan jamur, masak sampai matang ~ 8 ~ kecil',
   'Bumbui kecap ikan, gula dan jeruk nipis, beri cabai'])
R('greencurry', 'Kari hijau ayam', 'U', 'thai', 'ld', '', 1,
  [(UT, 'dada:90,terong:50'), ('Bumbu halus', 'chj:15,crw:3,serai:6,lengkuas:4,bp:4,bm:5,bkering:1'), ('Kuah', 'santan:100,kecapikan:8,gula:4,rempah:1:daun jeruk,kemangi:4')],
  ['Haluskan cabai hijau, rawit, serai, lengkuas, bawang dan ketumbar jadi pasta kari ~ 8 ~ ',
   'Tumis pasta kari dengan sedikit santan sampai harum dan berminyak ~ 5 ~ sedang',
   'Masukkan ayam, lalu sisa santan dan terong ~ 10 ~ kecil',
   'Bumbui kecap ikan dan gula, masukkan daun jeruk dan kemangi'])
V('greencurry', 'greencurry_sapi', 'Kari hijau sapi', 'dada>sapi', 'ayam>daging sapi iris tipis')
R('padthai', 'Pad thai', 'U', 'thai', 'ld', '', 0,
  [(UT, 'kwetiau:70,udang:50,tahu:40,telur:30'), (SY, 'tauge:40,dbawang:8'), ('Saus', 'asam:5,gmerah:10,kecapikan:8,bp:4'), (LN, 'kacang:10:sangrai, tumbuk,jnipis:5,minyak:10')],
  ['Rendam kwetiau kering di air hangat 20 menit ~ 20 ~ ',
   'Campur air asam, gula merah dan kecap ikan jadi saus ~ 3 ~ ',
   'Tumis bawang putih, tahu dan udang, dorong ke pinggir, orak-arik telur ~ 5 ~ besar',
   'Masukkan kwetiau dan saus, aduk sampai menyerap ~ 4 ~ besar',
   'Masukkan tauge dan daun bawang, sajikan dengan kacang tumbuk dan jeruk nipis'])
V('padthai', 'padthai_ayam', 'Pad thai ayam', 'udang>dada', 'udang>ayam')
R('krapao', 'Pad kra pao ayam', 'U', 'thai', 'ld', '', 1,
  [(UT, 'dada:110:cincang kasar,telur:55'), ('Bumbu', 'bp:6,crw:6:ulek kasar,kemangi:8:pengganti thai basil'), ('Saus', 'kecapasin:6,kecapikan:5,stiram:6:opsional,gula:3,minyak:10')],
  ['Ulek kasar bawang putih dan cabai rawit ~ 3 ~ ',
   'Ceplok telur di minyak panas sampai pinggirnya renyah ~ 4 ~ besar',
   'Tumis ulekan bawang-cabai, masukkan ayam cincang ~ 5 ~ besar',
   'Masukkan semua saus, aduk sampai kering, matikan api dan masukkan kemangi ~ 2 ~ besar',
   'Sajikan dengan nasi dan telur ceplok'])
V('krapao', 'krapao_sapi', 'Pad kra pao sapi', 'dada>sapig', 'ayam cincang>daging sapi giling')
V('krapao', 'krapao_babi', 'Pad kra pao babi', 'dada>babi', 'ayam cincang>babi cincang')
R('aypandan', 'Ayam pandan (gai hor bai toey)', 'L', 'thai', '', '', 1,
  [(UT, 'ayam:150:potong kecil'), ('Marinasi', 'bp:5,bkering:1,stiram:8:opsional,kecapasin:6,gula:3'), ('Pembungkus', 'pandan:15'), (LN, 'minyak:15')],
  ['Marinasi ayam minimal 30 menit ~ 30 ~ ',
   'Bungkus tiap potong ayam dengan 1–2 helai daun pandan, ikat ~ 15 ~ ',
   'Goreng dengan api sedang sampai matang dan pandan harum ~ 10 ~ sedang'])
R('somtam', 'Som tam (salad pepaya muda)', 'V', 'thai|sehat', '', '', 0,
  [(SY, 'pepayamuda:100:serut,tomat:20,kcpj:20'), ('Bumbu', 'bp:3,crw:3,gmerah:8,kecapikan:6:opsional,jnipis:10,kacang:10:sangrai')],
  ['Serut pepaya muda tipis panjang ~ 6 ~ ',
   'Ulek bawang putih dan cabai, masukkan gula merah, kecap ikan dan jeruk nipis ~ 3 ~ ',
   'Masukkan pepaya, tomat dan kacang panjang, tumbuk ringan sambil diaduk ~ 3 ~ ',
   'Taburi kacang sangrai'])
R('mangoketan', 'Mango sticky rice', 'U', 'thai', 's', 's', 0,
  [(UT, 'ketan:60:rendam 3 jam,mangga:100'), ('Saus santan', 'santan:60,gula:12,garam:1,pandan:2')],
  ['Rendam ketan minimal 3 jam, lalu kukus sampai matang ~ 30 ~ besar',
   'Panaskan santan, gula, garam dan pandan tanpa mendidih ~ 5 ~ kecil',
   'Siram dua pertiga santan ke ketan panas, aduk, diamkan 15 menit ~ 15 ~ ',
   'Sajikan dengan mangga iris dan sisa santan'], 'Vegan.')

# ================= MANADO =================
V('woku', 'woku_ayam', 'Ayam woku', 'nila>ayam', 'ikan>ayam|tanpa sering diaduk>sampai empuk (±25 menit)', 55)
V('ayrica', 'rica_tongkol', 'Tongkol rica-rica', 'ayam>tongkol:130', 'Rebus ayam sebentar, buang airnya agar kuah tidak keruh>Goreng tongkol sebentar|ayam>tongkol')
V('ayrica', 'rica_babi', 'Babi rica-rica', 'ayam>babi:120', 'ayam>daging babi')
R('klapertart', 'Klappertaart', 'U', 'manado', 's', 'o', 0,
  [(UT, 'kelapamuda:60'), ('Adonan', 'susu:80,telur:25,maizena:8,gula:15,butter:8,kayumanis:1'), ('Taburan', 'kacang:5:kenari atau almond')],
  ['Masak susu, gula, maizena dan butter sambil diaduk sampai kental ~ 6 ~ kecil',
   'Dinginkan sebentar, masukkan kuning telur dan kelapa muda ~ 3 ~ ',
   'Kocok putih telur sampai kaku, aduk balik ke adonan ~ 5 ~ ',
   'Tuang ke wadah tahan panas, taburi kayu manis dan kacang ~ 2 ~ ',
   'Panggang au bain-marie 170 °C sampai set dan kecokelatan ~ 40 ~ '])

# ================= MAKASSAR =================
R('konro', 'Sop konro', 'U', 'makassar', 'ld', '', 1,
  [(UT, 'iga:180'), (BH, 'kluwek:8,bm:8,bp:5,kemiri:3,bkering:2,kelapa:10:sangrai'), (BU, 'serai:5,lengkuas:4,rempah:1,kayumanis:1,garam:2'), (LN, 'minyak:6,dbawang:5')],
  ['Rebus iga sampai empuk, buang air rebusan pertama ~ 90 ~ sedang',
   'Sangrai kelapa sampai cokelat, haluskan bersama kluwek dan bumbu lain ~ 12 ~ sedang',
   'Tumis bumbu halus bersama serai, lengkuas, daun salam dan kayu manis ~ 6 ~ sedang',
   'Masukkan ke rebusan iga, masak sampai kuah hitam pekat dan bumbu meresap ~ 20 ~ kecil'])
R('pallubasa', 'Pallubasa', 'U', 'makassar', 'ld', '', 1,
  [(UT, 'sapi:100'), (BH, 'bm:6,bp:5,bkering:2,kelapa:25:sangrai sampai cokelat'), (BU, 'serai:5,lengkuas:4,garam:2'), ('Pelengkap', 'telur:20:kuning telur mentah,jnipis:5')],
  ['Rebus daging sampai empuk, potong kecil ~ 60 ~ sedang',
   'Sangrai kelapa sampai cokelat keemasan, haluskan dengan bumbu ~ 12 ~ sedang',
   'Masukkan bumbu ke kaldu dengan serai dan lengkuas, masak sampai kental ~ 15 ~ kecil',
   'Sajikan panas; kuning telur dimasukkan di mangkuk lalu disiram kuah mendidih'])
R('supsaudara', 'Sup saudara', 'U', 'makassar', 'ld', '', 1,
  [(UT, 'sapi:80,soun:15,kentang:50:jadi perkedel,telur:30:rebus'), (BH, 'bm:6,bp:5,kemiri:3,bkering:1,jahe:2'), (BU, 'serai:4,lengkuas:3,rempah:1,garam:2'), (LN, 'minyak:10,dbawang:5,seledri:2')],
  ['Rebus daging sampai empuk, iris ~ 50 ~ sedang',
   'Goreng dan haluskan kentang, bentuk perkedel kecil ~ 15 ~ sedang',
   'Tumis bumbu halus dan bumbu cemplung, masukkan ke kaldu daging ~ 8 ~ sedang',
   'Seduh soun; tata soun, daging, perkedel dan telur di mangkuk, siram kuah'])
R('coto', 'Coto Makassar', 'U', 'makassar', 'ld', '', 1,
  [(UT, 'sapi:100'), (BH, 'kacang:20:sangrai, haluskan,bm:6,bp:5,bkering:2,jahe:2'), (BU, 'serai:5,lengkuas:4,rempah:1,garam:2'), (LN, 'beras:10:air cucian beras untuk kuah,minyak:6,dbawang:5,jnipis:5')],
  ['Rebus daging dengan air cucian beras sampai empuk, potong dadu ~ 60 ~ sedang',
   'Tumis bumbu halus termasuk kacang sangrai sampai harum ~ 6 ~ sedang',
   'Masukkan ke kuah dengan serai, lengkuas dan daun salam, masak sampai kental ~ 20 ~ kecil',
   'Sajikan dengan daun bawang, bawang goreng dan jeruk nipis'])
R('pisangepe', 'Pisang epe', 'U', 'makassar', 's', '', 0,
  [(UT, 'pisang:100:pisang kepok setengah matang'), ('Kinca', 'gmerah:25,rempah:1:daun pandan,garam:1')],
  ['Panggang pisang di teflon sampai layu ~ 6 ~ sedang',
   'Pipihkan pisang dengan ulekan atau papan ~ 2 ~ ',
   'Panggang lagi sebentar ~ 3 ~ sedang',
   'Rebus gula merah dengan pandan jadi kinca kental, siram di atas pisang ~ 6 ~ sedang'], 'Vegan.')

# ================= JAWA TENGAH =================
R('krecek', 'Sambal goreng krecek', 'L', 'jateng', '', '', 1,
  [(UT, 'krecek:20:rendam sampai lunak,tahu:40'), (BH, 'cmk:10,bm:6,bp:4,kemiri:2'), (BU, 'lengkuas:3,rempah:1,gmerah:5,garam:1'), (LN, 'santan:60,crw:4:utuh,minyak:6')],
  ['Rendam krecek di air panas sampai lunak, potong ~ 15 ~ ',
   'Tumis bumbu halus dengan lengkuas dan daun salam sampai harum ~ 5 ~ sedang',
   'Masukkan santan, krecek, tahu, cabai rawit utuh dan gula merah ~ 3 ~ sedang',
   'Masak sampai kuah menyusut dan krecek empuk ~ 20 ~ kecil'], 'Pasangan klasik gudeg.')
R('megono', 'Nasi megono', 'U', 'jateng', 'bld', 's', 1,
  [(UT, 'nangka:80:cincang halus,kelapa:30,teri:10'), (BH, 'bm:5,bp:3,cmb:4,bkering:1,kunyit:1'), (BU, 'rempah:1,kemangi:4,garam:1')],
  ['Rebus nangka muda cincang sebentar, tiriskan ~ 10 ~ besar',
   'Campur nangka, kelapa parut, teri, bumbu halus, daun jeruk dan kemangi ~ 5 ~ ',
   'Kukus sampai matang dan harum ~ 25 ~ sedang',
   'Sajikan di atas nasi hangat'], 'Khas Pekalongan.')
R('garangasem', 'Garang asem ayam', 'L', 'jateng', '', 's', 1,
  [(UT, 'ayam:150'), ('Bumbu', 'bm:6:iris,bp:4:iris,crw:5:utuh,tomat:40:potong,rempah:1,lengkuas:3,asam:3,gula:3,garam:2'), (LN, 'santan:60,dpisang:30')],
  ['Rebus ayam setengah matang ~ 15 ~ sedang',
   'Campur ayam dengan semua bumbu iris, tomat, asam dan santan ~ 4 ~ ',
   'Bungkus dengan daun pisang, kukus sampai matang ~ 30 ~ sedang'])
R('tongseng', 'Tongseng sapi', 'L', 'jateng', '', '', 1,
  [(UT, 'sapi:90:potong dadu'), (BH, 'bm:6,bp:4,kemiri:2,kunyit:2,jahe:2,bkering:1'), (BU, 'serai:4,lengkuas:3,rempah:1'), (SY, 'kol:50,tomat:30,crw:4'), (LN, 'kecap:15,santan:40,minyak:6')],
  ['Rebus daging sampai empuk ~ 50 ~ sedang',
   'Tumis bumbu halus dan bumbu cemplung sampai harum ~ 5 ~ sedang',
   'Masukkan daging, kaldu sedikit, kecap dan santan, masak sampai meresap ~ 12 ~ kecil',
   'Masukkan kol, tomat dan cabai rawit, masak 2 menit saja ~ 2 ~ sedang'])
V('tongseng', 'tongseng_kambing', 'Tongseng kambing', 'sapi>kambing', 'daging>daging kambing')
R('mangut', 'Mangut lele', 'L', 'jateng', '', '', 1,
  [(UT, 'lele:150:goreng atau bakar dulu'), (BH, 'cmk:10,bm:6,bp:4,kemiri:3,kunyit:3,jahe:2,bkering:1'), (BU, 'serai:4,lengkuas:3,rempah:1,crw:6:utuh,garam:2'), (LN, 'santan:80,minyak:15')],
  ['Goreng lele sampai kering ~ 12 ~ sedang',
   'Tumis bumbu halus dan bumbu cemplung sampai harum ~ 5 ~ sedang',
   'Tuang santan dan sedikit air, didihkan sambil diaduk ~ 5 ~ kecil',
   'Masukkan lele, masak sampai kuah menyusut dan meresap ~ 10 ~ kecil'])
R('sateayam', 'Sate ayam bumbu kacang', 'L', 'jatim|indo', '', '', 1,
  [(UT, 'dada:130:potong dadu, tusuk'), ('Marinasi', 'kecap:10,bp:3,jnipis:3'), (KC, 'kacang:30:goreng,bm:5,bp:3,cmb:4,gmerah:6,kecap:8,garam:1'), (LN, 'minyak:5,bm:3:iris untuk taburan')],
  ['Marinasi ayam 20 menit, tusuk 4–5 potong per tusuk ~ 25 ~ ',
   'Haluskan kacang goreng dengan bawang, cabai, gula merah dan garam; masak dengan air sampai kental, beri kecap ~ 10 ~ kecil',
   'Bakar sate di teflon atau grill, olesi bumbu kacang campur kecap, bolak-balik ~ 10 ~ sedang',
   'Sajikan dengan sisa bumbu kacang, kecap dan bawang merah iris'])
V('sateayam', 'satesapi', 'Sate sapi', 'dada>sapi:110', 'ayam>daging sapi')

# ================= JAWA TIMUR =================
R('krawu', 'Nasi krawu', 'U', 'jatim', 'ld', '', 1,
  [(UT, 'sapi:80:rebus lalu suwir'), ('Bumbu daging', 'bm:6,bp:4,bkering:1,gmerah:4,garam:1'), ('Serundeng', 'kelapa:30,kunyit:2,bkering:1,gula:2'), (SB, 'cmk:8,crw:4,bm:4,terasi:2:opsional,garam:1'), (LN, 'minyak:8')],
  ['Rebus daging sampai empuk, suwir halus ~ 50 ~ sedang',
   'Tumis bumbu halus, masukkan daging suwir dan sedikit kaldu sampai kering ~ 10 ~ sedang',
   'Sangrai kelapa dengan kunyit, ketumbar dan gula sampai kering keemasan jadi serundeng ~ 15 ~ kecil',
   'Ulek sambal; sajikan nasi dengan daging, serundeng dan sambal'], 'Khas Gresik.')
R('sotolamongan', 'Soto Lamongan', 'U', 'jatim', 'bld', '', 1,
  [(UT, 'ayam:100'), (BK, 'kunyit:4,bm:6,bp:5,kemiri:3,jahe:2,bkering:1'), (BU, 'serai:4,rempah:1,garam:2'), ('Koya', 'kerupuk:8,bp:3:goreng'), ('Isian', 'soun:15,kol:30,telur:30:opsional, rebus,seledri:3,jnipis:5')],
  ['Rebus ayam dengan 1,5 L air (untuk 4 porsi) sampai matang, suwir ~ 30 ~ sedang',
   'Tumis bumbu kuning dengan serai dan daun jeruk, masukkan ke kaldu ~ 8 ~ sedang',
   'Goreng bawang putih, haluskan dengan kerupuk udang jadi koya ~ 5 ~ ',
   'Tata soun, kol iris, ayam dan telur, siram kuah panas, taburi koya dan seledri'])
R('tahutek', 'Tahu tek', 'U', 'jatim', 'l', '', 1,
  [(UT, 'tahu:100,kentang:50,tauge:30,telur:30:opsional, dadar'), ('Bumbu petis', 'kacang:25:goreng,petis:10:opsional,bp:3,crw:4,kecap:8,gmerah:4'), (LN, 'minyak:10')],
  ['Goreng tahu dan kentang, potong-potong ("tek-tek") ~ 12 ~ sedang',
   'Seduh tauge; dadar telur bila dipakai ~ 4 ~ sedang',
   'Ulek kacang goreng, bawang putih, cabai, gula merah, kecap dan petis (bila dipakai), encerkan dengan air ~ 8 ~ ',
   'Tata nasi, tahu, kentang, tauge dan telur, siram bumbu'], 'Tanpa telur dan petis, tahu tek jadi vegan.')
R('bandengbk', 'Bandeng goreng bumbu kuning', 'L', 'jatim', '', '', 1,
  [(UT, 'bandeng:150'), (BK, 'kunyit:4,bm:5,bp:4,kemiri:2,bkering:1,garam:2'), (LN, 'minyak:15,jnipis:5')],
  ['Bersihkan bandeng, belah, lumuri jeruk nipis ~ 6 ~ ',
   'Lumuri bumbu kuning, diamkan 20 menit ~ 20 ~ ',
   'Goreng sampai kering kecokelatan; duri halus bandeng jadi renyah bila goreng lama ~ 15 ~ sedang'])

# ================= JAJANAN =================
R('siomay', 'Siomay ikan', 'U', 'jajanan', 'ls', 's', 0,
  [(UT, 'tenggiri:60,tapioka:25'), ('Pelengkap', 'kol:40:gulung,kentang:50,tahu:40,telur:30:opsional, rebus'), (KC, 'kacang:30:goreng,bp:3,crw:3,gmerah:6,garam:1'), (LN, 'kecap:8,jnipis:5,dbawang:4')],
  ['Campur ikan giling, tapioka, daun bawang, garam dan sedikit air es, uleni rata ~ 6 ~ ',
   'Bentuk bulat, isikan juga ke tahu dan gulungan kol ~ 12 ~ ',
   'Kukus bersama kentang dan telur sampai matang ~ 25 ~ besar',
   'Ulek bumbu kacang, encerkan dengan air panas ~ 8 ~ ',
   'Potong-potong, siram bumbu kacang, kecap dan jeruk nipis'])
V('siomay', 'siomay_ayam', 'Siomay ayam', 'tenggiri>dada', 'ikan giling>ayam cincang')
R('otakotak', 'Otak-otak bakar', 'U', 'jajanan', 's', '', 0,
  [(UT, 'tenggiri:60,tapioka:20,santan:15'), ('Bumbu', 'bp:3,bm:3,dbawang:4,gula:2,garam:1'), (LN, 'dpisang:20'), ('Saus', 'kacang:15,cmk:4,gmerah:4,asam:1')],
  ['Campur ikan giling, tapioka, santan dan bumbu halus jadi adonan ~ 6 ~ ',
   'Bungkus adonan pipih panjang dengan daun pisang, semat ~ 12 ~ ',
   'Kukus 10 menit, lalu bakar di teflon sampai daun kecokelatan ~ 18 ~ sedang',
   'Ulek kacang, cabai, gula merah dan asam jadi saus pedas manis'])
R('martabaktelur', 'Martabak telur', 'U', 'jajanan', 'ls', '', 0,
  [(UT, 'kulitlumpia:30:kulit lebar,telur:55,sapig:40'), ('Isian', 'dbawang:10,bombay:10,bkering:1,garam:1'), (LN, 'minyak:12,timun:20:acar,cuka:3')],
  ['Tumis daging giling dan bombay sampai matang ~ 5 ~ sedang',
   'Kocok telur dengan daun bawang, merica, garam dan daging ~ 2 ~ ',
   'Tuang di atas kulit, lipat jadi kotak ~ 4 ~ ',
   'Goreng di teflon berminyak sampai kedua sisi renyah ~ 8 ~ sedang',
   'Sajikan dengan acar timun (timun, cuka, sedikit gula)'])
V('martabaktelur', 'martabak_ayam', 'Martabak telur ayam', 'sapig>dada', 'daging giling>ayam cincang')
R('terangbulan', 'Martabak manis', 'U', 'jajanan', 's', '', 0,
  [('Adonan', 'tepung:50,telur:15,gula:10,susu:40,bakingsoda:2'), ('Topping', 'butter:8,meses:10,keju:10,kacang:8:sangrai, cincang')],
  ['Kocok telur dan gula, masukkan susu, tepung dan soda kue; diamkan 30 menit ~ 35 ~ ',
   'Tuang adonan tebal ke teflon panas, ratakan ke pinggir ~ 1 ~ sedang',
   'Saat berlubang-lubang, taburi sedikit gula, tutup, masak sampai matang ~ 8 ~ kecil',
   'Oles butter, taburi meses, keju dan kacang, lipat dua'])
R('lumpia', 'Lumpia goreng sayur', 'U', 'jajanan', 's', '', 0,
  [(UT, 'kulitlumpia:30'), ('Isian', 'rebung:40,wortel:30,tauge:20,telur:20:opsional,bp:3,bm:3,kecap:4'), (LN, 'minyak:12')],
  ['Tumis bawang, wortel dan rebung, lalu tauge dan kecap (dan orak-arik telur bila dipakai), dinginkan ~ 8 ~ sedang',
   'Isi kulit lumpia, gulung rapat, rekatkan dengan sedikit air tepung ~ 10 ~ ',
   'Goreng sampai kuning kecokelatan ~ 8 ~ sedang'], 'Tanpa telur, lumpia jadi vegan.')
V('lumpia', 'lumpia_semarang', 'Lumpia Semarang (udang)', '+udang:40;rebung>rebung:60', 'Tumis bawang, wortel dan rebung>Tumis bawang, udang cincang, wortel dan rebung')
R('risolmayo', 'Risol mayo', 'U', 'jajanan', 's', '', 0,
  [('Kulit', 'tepung:25,telur:10,susu:40,garam:1'), ('Isian', 'smokedbeef:20,telur:20:rebus, iris,mayo:15'), ('Pelapis', 'tproti:15,telur:10'), (LN, 'minyak:12')],
  ['Kocok tepung, telur, susu dan garam jadi adonan encer, buat dadar tipis ~ 15 ~ kecil',
   'Isi dengan smoked beef, telur rebus dan mayones, gulung ~ 10 ~ ',
   'Celup telur kocok, gulingkan di tepung roti ~ 5 ~ ',
   'Goreng sampai kuning keemasan ~ 6 ~ sedang'])
R('risolragout', 'Risol ragout ayam', 'U', 'jajanan', 's', '', 0,
  [('Kulit', 'tepung:25,telur:10,susu:40,garam:1'), ('Ragout', 'dada:30:dadu kecil,wortel:20,kentang:20,bombay:10,butter:5,tepung:5,susu:40'), ('Pelapis', 'tproti:15,telur:10'), (LN, 'minyak:12')],
  ['Tumis bombay dan ayam dengan butter, masukkan wortel dan kentang dadu ~ 6 ~ sedang',
   'Taburi tepung, tuang susu, masak sampai kental, dinginkan ~ 5 ~ kecil',
   'Buat kulit dadar tipis dari adonan tepung, telur dan susu ~ 15 ~ kecil',
   'Isi, gulung, celup telur, balur tepung roti, goreng ~ 15 ~ sedang'])

# extra variants on older recipes
V('ikgoreng', 'nila_goreng', 'Nila goreng sambal', 'kembung>nila', 'ikan>ikan nila')
V('pepes', 'pepes_kembung', 'Pepes ikan kembung', 'nila>kembung', '')
V('pecel', 'pecel_ayam', 'Pecel ayam', 'lele>ayam', 'lele>ayam|Goreng ayam dalam minyak panas sampai kering>Ungkep ayam 20 menit lalu goreng')
