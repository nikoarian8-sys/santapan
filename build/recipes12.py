# Batch 12 (usulan batch 2, part 3): Western, Italia, Jepang, Korea, Thai, Sehat, Buah, MPASI, gaya daerah.
from recipes import R
from recipes4 import B, TX69
UT='Bahan utama'; BH='Bumbu halus'; BU='Bumbu cemplung'; SY='Sayuran'; LN='Lainnya'; SB='Sambal'; KU='Kuah'; TB='Taburan'; AD='Adonan'; LMK='Lemak tambahan'

# ================= WESTERN =================
R('nuggetrumahan','Chicken nugget rumahan','L','western','','',1,
 [(UT,'dada:100:giling,wortel:15:parut,telur:15'),(AD,'tepung:10,bp:3,bkering:0.4,garam:1,kaldu:0.5'),(LN,'tproti:25,telur:15,minyak:30')],
 ['Campur ayam giling, wortel, telur, tepung dan bumbu ~ 4 ~ ',
  'Ratakan di loyang, kukus sampai padat, dinginkan ~ 25 ~ sedang',
  'Potong-potong, celup telur dan gulingkan di tepung roti ~ 8 ~ ',
  'Goreng atau air fryer sampai keemasan ~ 8 ~ sedang'],
 'Bisa dibekukan sampai 1 bulan setelah dibalut tepung roti.')
R('chickenpopcorn','Chicken popcorn','U','western|jajanan','sk','',0,
 [(UT,'dada:90:dadu kecil'),(AD,'tepung:25,maizena:5,bp:2,bkering:0.5,garam:1,kaldu:0.5,susu:30'),(LN,'minyak:30,stomat:10')],
 ['Rendam ayam dalam susu dengan bawang putih dan garam ~ 15 ~ ',
  'Gulingkan di campuran tepung dan bumbu sambil ditekan agar keriting ~ 4 ~ ',
  'Goreng sampai renyah ~ 6 ~ sedang',
  'Sajikan dengan saus tomat'])
R('steakbbq','Chicken steak saus BBQ','L','western','','',0,
 [(UT,'dada:130:pipihkan,kentang:80:potong wedges,buncis:30,wortel:30'),('Saus BBQ','stomat:15,kecap:10,madu:5,bp:3,bombay:15,mentega:5,bkering:0.5'),(LN,'garam:1,minyak:10')],
 ['Bumbui ayam dengan garam dan merica, panggang di teflon sampai matang ~ 12 ~ sedang',
  'Rebus atau goreng kentang wedges, rebus buncis dan wortel ~ 15 ~ sedang',
  'Tumis bawang putih dan bombay dengan mentega, masukkan saus tomat, kecap, madu dan 40 ml air ~ 5 ~ kecil',
  'Siram saus di atas steak, sajikan dengan kentang dan sayur'])
R('chiliconcarne','Chili con carne','L','western','','',1,
 [(UT,'sapig:80,kacmerah:40:rebus empuk,tomat:80'),(LN,'bombay:30,bp:5,cmk:5,paprika:20,stomat:10,bkering:1,gula:2,garam:1,minyak:6')],
 ['Tumis bombay, bawang putih dan paprika ~ 3 ~ sedang',
  'Masukkan daging giling, masak sampai berubah warna ~ 5 ~ sedang',
  'Masukkan tomat, cabai, saus tomat, kacang merah dan 150 ml air ~ 2 ~ ',
  'Masak sampai kental, bumbui ~ 25 ~ kecil'],
 'Enak dengan nasi atau tortila.')
R('spagetibakso','Spageti saus tomat bakso','U','western|italia','ld','',0,
 [(UT,'pasta:80,bakso:60:belah'),('Saus','tomat:100,stomat:15,bombay:20,bp:5,gula:2,garam:1,minyak:8'),(TB,'keju:10:parut')],
 ['Rebus spageti sampai al dente ~ 10 ~ besar',
  'Tumis bombay dan bawang putih, masukkan tomat cincang dan saus tomat ~ 8 ~ sedang',
  'Masukkan bakso, gula dan garam, masak sampai saus mengental ~ 6 ~ kecil',
  'Aduk dengan spageti, taburi keju'],
 'Disukai anak.')
R('supkrimjamur','Sup krim jamur','U','western','ld','',0,
 [(UT,'jamur:100,bombay:25,kentang:30'),(LN,'butter:8,tepung:10,susu:120,bp:3,garam:1,bkering:0.5,roti:30')],
 ['Tumis bombay, bawang putih dan jamur dengan butter ~ 5 ~ sedang',
  'Masukkan tepung, aduk 1 menit, tuang 200 ml air dan kentang dadu ~ 2 ~ sedang',
  'Masak sampai kentang empuk, blender sebagian agar kental ~ 12 ~ sedang',
  'Tuang susu, bumbui, didihkan perlahan; sajikan dengan roti ~ 4 ~ kecil'])
R('quesadilla','Chicken quesadilla','U','western','ls','',0,
 [(UT,'tortila:60,dada:70:panggang suwir,keju:25,mozza:15'),(LN,'bombay:15,paprika:15,tomat:20,bkering:0.5,garam:0.5,minyak:4')],
 ['Tumis bombay, paprika dan ayam suwir dengan garam dan merica ~ 5 ~ sedang',
  'Taburi setengah tortila dengan keju, ayam dan tomat, lipat ~ 2 ~ ',
  'Panggang di teflon sampai keju meleleh dan kulit renyah ~ 5 ~ kecil'])
R('grilledcheese','Grilled cheese sandwich','U','western','bs','',0,
 [(UT,'roti:70,kejuslice:25,keju:10'),(LN,'butter:8,tomat:20')],
 ['Oles roti dengan butter di sisi luar ~ 2 ~ ',
  'Isi keju slice, keju parut dan irisan tomat ~ 1 ~ ',
  'Panggang di teflon dengan api kecil sampai keemasan dan keju meleleh ~ 6 ~ kecil'])
R('eggmuffin','Egg muffin panggang','U','western|sehat','bs','o|a',0,
 [(UT,'telur:80,sosis:20:dadu,paprika:15,bayam:15,keju:10'),(LN,'susu:15,garam:0.5,bkering:0.3,mentega:3')],
 ['Kocok telur dengan susu, garam dan merica ~ 2 ~ ',
  'Oles cetakan muffin, isi sosis, paprika dan bayam, tuang telur, beri keju ~ 4 ~ ',
  'Panggang di oven atau air fryer 170°C sampai mengembang dan matang ~ 15 ~ '],
 'Bisa dibuat untuk 3 hari dan disimpan di kulkas.')
R('potatosalad','Potato salad','V','western','','',0,
 [(SY,'kentang:100,telur:25:rebus,timun:20,wortel:15:rebus'),(LN,'mayo:15,susu:5,bombay:5,garam:0.5,bkering:0.3,dbawang:2')],
 ['Rebus kentang sampai empuk, potong dadu, dinginkan ~ 18 ~ sedang',
  'Campur mayones, susu, bombay cincang, garam dan merica ~ 2 ~ ',
  'Aduk dengan kentang, telur, timun dan wortel, beri daun bawang'])

# ================= ITALIA =================
R('alfredoudang','Pasta alfredo udang','U','italia','ld','',0,
 [(UT,'pasta:90:fettuccine,udang:70'),('Saus','cream:80,butter:10,parmesan:12,bp:4,bkering:0.8,garam:1')],
 ['Rebus pasta sampai al dente ~ 11 ~ besar',
  'Lelehkan butter, tumis bawang putih dan udang sampai berubah warna ~ 4 ~ sedang',
  'Tuang krim, masukkan parmesan, merica dan garam ~ 4 ~ kecil',
  'Masukkan pasta, aduk sampai saus melapisi ~ 2 ~ kecil'])
R('pestoudang','Spageti pesto udang','U','italia','ld','b',0,
 [(UT,'pasta:90,udang:70'),('Pesto','kemangi:20:pengganti basil,kacang:12:sangrai,parmesan:10,bp:3,minyak:15,garam:0.8'),(LN,'tomat:20')],
 ['Blender kemangi, kacang, parmesan, bawang putih, minyak dan garam jadi pesto ~ 3 ~ ',
  'Rebus spageti sampai al dente ~ 10 ~ besar',
  'Tumis udang dengan sedikit minyak sampai matang ~ 4 ~ sedang',
  'Matikan api, aduk spageti, udang dan pesto, beri tomat ~ 2 ~ '],
 'Pesto daun kemangi dan kacang tanah, lebih murah dari basil dan pine nut.')
R('bakedpenne','Baked penne bolognese','U','italia','ld','o|a',0,
 [(UT,'pasta:80:penne,sapig:60'),('Saus','tomat:90,stomat:10,bombay:20,bp:4,gula:2,garam:1,minyak:6'),(TB,'mozza:30,keju:10')],
 ['Rebus penne sampai hampir matang ~ 9 ~ besar',
  'Tumis bombay, bawang putih dan daging, masukkan tomat dan saus, masak sampai kental ~ 15 ~ kecil',
  'Aduk penne dengan saus, tuang ke pinggan tahan panas, taburi keju ~ 3 ~ ',
  'Panggang 200°C sampai keju meleleh kecokelatan ~ 15 ~ '])
R('risottolabu','Risotto labu','U','italia','ld','',0,
 [(UT,'arborio:80,labuk:100:dadu kecil'),('Bumbu','bombay:25,bp:4,butter:10,parmesan:12,kaldu:3,garam:0.8')],
 ['Kukus separuh labu lalu haluskan; sisanya dadu kecil ~ 12 ~ sedang',
  'Didihkan 400 ml air dengan kaldu, jaga tetap panas ~ 5 ~ kecil',
  'Tumis bombay dan bawang putih dengan butter, masukkan beras dan labu dadu ~ 3 ~ sedang',
  'Tuang kaldu sesendok sayur demi sesendok sambil diaduk sampai beras al dente ~ 20 ~ kecil',
  'Masukkan labu halus dan parmesan, aduk sampai creamy ~ 2 ~ '])
R('pizzasosis','Pizza sosis jamur','U','italia','ld','o',0,
 [(AD,'tepung:80,ragi:1.5,gula:2,garam:1,minyak:5'),('Topping','stomat:20,tomat:30,sosis:35:iris,jamur:30,mozza:40,bombay:10')],
 ['Uleni tepung, ragi, gula, garam, minyak dan 50 ml air hangat sampai kalis ~ 10 ~ ',
  'Diamkan tertutup sampai mengembang dua kali lipat ~ 60 ~ ',
  'Pipihkan, oles saus tomat, tata tomat, sosis, jamur, bombay dan mozzarella ~ 5 ~ ',
  'Panggang 220°C sampai pinggiran kecokelatan ~ 15 ~ '])
R('calzoneayam','Calzone ayam','U','italia','ld','o',0,
 [(AD,'tepung:80,ragi:1.5,gula:2,garam:1,minyak:5'),('Isi','dada:60:dadu tumis,jamur:20,bayam:20,mozza:35,stomat:15,bp:3')],
 ['Uleni adonan dengan 50 ml air hangat sampai kalis, diamkan sampai mengembang ~ 70 ~ ',
  'Tumis bawang putih, ayam, jamur dan bayam ~ 6 ~ sedang',
  'Pipihkan adonan bulat, isi setengah bagian dengan saus, tumisan dan mozzarella, lipat dan rapatkan ~ 5 ~ ',
  'Panggang 210°C sampai kecokelatan ~ 18 ~ '])

# ================= JEPANG =================
R('kareudon','Kare udon','U','jepang','ld','',0,
 [(UT,'udon:120,dada:50:iris,bombay:30,wortel:20'),(LN,'karejp:20,kecapasin:3,dbawang:4,minyak:5')],
 ['Tumis bombay dan ayam sampai matang ~ 5 ~ sedang',
  'Tuang 350 ml air dan wortel, didihkan ~ 6 ~ sedang',
  'Matikan api, larutkan bumbu kare blok, nyalakan lagi sampai kuah mengental ~ 4 ~ kecil',
  'Masukkan udon, masak 2 menit, beri daun bawang ~ 2 ~ sedang'])
R('yakisoba','Yakisoba','U','jepang','ld','',0,
 [(UT,'mie:70,dada:50:iris,kol:50,wortel:20,bombay:20'),('Saus','stomat:10,kecap:8,kecapasin:4,gula:2'),(LN,'minyak:8,nori:0.5:serpih')],
 ['Rebus mi setengah matang, tiriskan ~ 4 ~ besar',
  'Tumis ayam, bombay, wortel dan kol sampai layu ~ 5 ~ besar',
  'Masukkan mi dan saus, aduk cepat sampai rata ~ 3 ~ besar',
  'Taburi serpihan nori'],
 'Saus campuran saus tomat dan kecap menggantikan saus yakisoba botolan.')
R('ramenmiso','Ramen miso','U','jepang','ld','',0,
 [(UT,'ramen:70,dada:60,telur:55:rebus 7 menit,jagung:25,tauge:20'),(KU,'miso:20,bp:4,jahe:2,kecapasin:4,kaldu:1.5,wijen:2,minyak:5'),(TB,'dbawang:4,nori:0.5')],
 ['Rebus ayam sampai matang, iris, simpan 400 ml kaldunya ~ 20 ~ sedang',
  'Tumis bawang putih dan jahe, masukkan kaldu, larutkan miso dan kecap asin; jangan sampai mendidih keras ~ 5 ~ kecil',
  'Rebus ramen terpisah sampai matang ~ 4 ~ besar',
  'Tata ramen, ayam, telur belah, jagung dan tauge, siram kuah, beri daun bawang dan nori'])
R('katsukare','Katsu kare','U','jepang','ld','',0,
 [(UT,'beras:75,dada:100:pipihkan'),('Kare','karejp:20,bombay:30,kentang:40,wortel:25,minyak:4'),(LN,'tepung:10,telur:20,tproti:25,garam:0.5,minyak:30')],
 ['Tumis bombay, masukkan kentang, wortel dan 300 ml air, rebus sampai empuk ~ 15 ~ sedang',
  'Matikan api, larutkan kare blok, masak lagi sampai mengental ~ 4 ~ kecil',
  'Bumbui ayam, balur tepung, telur dan tepung roti, goreng sampai renyah ~ 10 ~ sedang',
  'Sajikan nasi, katsu iris dan siram kare'])
R('chahan','Chahan (nasi goreng Jepang)','U','jepang','bld','',0,
 [(UT,'beras:80:jadi nasi dingin,telur:55,dada:40:dadu,dbawang:6'),(LN,'kecapasin:6,bp:3,minyak:10,garam:0.5,bkering:0.4')],
 ['Masak beras jadi nasi dingin ~ 30 ~ ',
  'Tumis ayam dan bawang putih sampai matang ~ 4 ~ besar',
  'Masukkan telur kocok, langsung masukkan nasi, aduk cepat agar nasi terbalut telur ~ 3 ~ besar',
  'Bumbui kecap asin, garam dan merica, masukkan daun bawang ~ 2 ~ besar'],
 'Lebih ringan dari nasi goreng biasa, tanpa kecap manis.')
R('tamagosando','Tamago sando','U','jepang','bs','',0,
 [(UT,'roti:70,telur:110:rebus'),(LN,'mayo:20,susu:5,gula:1,garam:0.5,bkering:0.2')],
 ['Rebus telur 10 menit, kupas, cincang kasar ~ 12 ~ sedang',
  'Campur telur dengan mayones, susu, gula, garam dan merica ~ 2 ~ ',
  'Isi tebal di antara roti, potong pinggiran, belah dua'])
R('agedashi','Agedashi tofu','L','jepang','','',1,
 [(UT,'tahu:150:tahu sutra atau tahu putih'),(KU,'kecapasin:8,gula:3,kaldu:1,jahe:2:parut'),(LN,'maizena:15,dbawang:3,lobak:20:parut,minyak:30')],
 ['Tiriskan tahu, potong, gulingkan di maizena ~ 5 ~ ',
  'Goreng sampai kulitnya renyah tipis ~ 6 ~ sedang',
  'Didihkan 120 ml air dengan kecap asin, gula dan kaldu ~ 3 ~ sedang',
  'Tuang kuah di mangkuk, letakkan tahu, beri lobak parut, jahe dan daun bawang'])
R('tsukune','Tsukune (sate bola ayam)','L','jepang','','',1,
 [(UT,'dada:110:giling,dbawang:5,telur:10'),(LN,'jahe:2,tproti:8,garam:0.5,kecapasin:8,madu:6,gula:2,wijen:1,minyak:5')],
 ['Campur ayam giling, daun bawang, jahe, telur, tepung roti dan garam ~ 4 ~ ',
  'Bentuk lonjong di tusuk sate ~ 6 ~ ',
  'Panggang di teflon sampai matang semua sisi ~ 10 ~ sedang',
  'Oles dengan campuran kecap asin, madu dan gula, panggang sampai mengilap, taburi wijen ~ 3 ~ kecil'])

# ================= KOREA =================
R('bibimguksu','Bibim guksu','U','korea','ls','',0,
 [(UT,'mie:70:mi tipis,timun:30,telur:30:rebus,kimchi:30'),('Saus','gochujang:15,cuka:5,gula:5,kecapasin:3,wijen:2,bp:2')],
 ['Rebus mi, bilas dengan air dingin sampai benar-benar dingin ~ 6 ~ besar',
  'Campur gochujang, cuka, gula, kecap asin, wijen dan bawang putih ~ 2 ~ ',
  'Aduk mi dengan saus, beri timun iris, kimchi dan telur'],
 'Mi dingin pedas manis, cocok untuk siang yang panas.')
R('rabokki','Rabokki','U','korea','ls','',0,
 [(UT,'tteok:80,ramyun:40:mi saja,odeng:30,telur:55:rebus,kol:30'),('Saus','gochujang:20,kecap:5,kecapasin:3,gula:6,bp:3,dbawang:4')],
 ['Didihkan 350 ml air dengan gochujang, kecap, kecap asin, gula dan bawang putih ~ 4 ~ sedang',
  'Masukkan tteok, odeng dan kol, masak sampai tteok lunak ~ 8 ~ sedang',
  'Masukkan mi dan telur, masak sampai mi matang dan saus mengental ~ 4 ~ sedang',
  'Beri daun bawang'])
R('kimchijeon','Kimchijeon','U','korea','sk','',0,
 [(AD,'kimchi:60:cincang,tepung:40,tepbrs:5,dbawang:4,garam:0.3'),(LN,'minyak:12'),('Cocolan','kecapasin:6,cuka:3,gula:1,wijen:1')],
 ['Campur kimchi dan sedikit airnya dengan tepung, daun bawang dan 50 ml air dingin ~ 3 ~ ',
  'Tuang tipis ke wajan berminyak, ratakan ~ 1 ~ ',
  'Goreng sampai bawah renyah, balik, masak sisi lain ~ 8 ~ sedang',
  'Potong, sajikan dengan cocolan kecap asin dan cuka'])
R('dakbulgogi','Dak bulgogi','L','korea','','',1,
 [(UT,'ayam:110:paha tanpa tulang iris,bombay:30'),('Bumbu rendam','kecapasin:10,gula:6,madu:4,bp:5,jahe:2,wijen:1,bkering:0.3'),(LN,'dbawang:4,minyak:6')],
 ['Rendam ayam dan bombay dalam bumbu minimal 30 menit ~ 30 ~ ',
  'Panaskan wajan, masak ayam bersama bumbunya sampai matang dan berkaramel ~ 10 ~ besar',
  'Taburi daun bawang dan wijen'])
R('gyeranjjim','Gyeran jjim (telur kukus Korea)','L','korea','b','',0,
 [(UT,'telur:110,dbawang:4,wortel:10:cincang halus'),(LN,'kaldu:0.5,garam:0.5,wijen:1')],
 ['Kocok telur dengan 120 ml air, kaldu dan garam ~ 2 ~ ',
  'Tuang ke mangkuk tanah liat atau panci kecil, masak dengan api kecil sambil diaduk dari dasar ~ 4 ~ kecil',
  'Masukkan wortel dan daun bawang, tutup, masak sampai mengembang seperti awan ~ 5 ~ kecil',
  'Taburi wijen'])
R('jeyukbokkeum','Jeyuk bokkeum (babi pedas)','L','korea','','',1,
 [(UT,'babi:110:iris tipis,bombay:30,kol:30'),('Bumbu','gochujang:15,kecapasin:5,gula:5,bp:5,jahe:2,cmk:3:bubuk cabai,wijen:1'),(LN,'dbawang:4,minyak:6')],
 ['Campur daging dengan bumbu, diamkan 20 menit ~ 20 ~ ',
  'Tumis daging di api besar sampai matang ~ 7 ~ besar',
  'Masukkan bombay dan kol, aduk sampai layu ~ 3 ~ besar',
  'Taburi daun bawang dan wijen'],
 'Mengandung babi.')

# ================= THAILAND =================
R('karikuning','Kari kuning ayam','L','thai','','',1,
 [(UT,'ayam:100,kentang:60,bombay:20'),(BH,'bm:6,bp:4,kunyit:3,serai:3,jahe:2,cmk:3,kari:2'),(BU,'santan:120,kecapikan:4,gula:3,garam:0.5'),(LN,'minyak:6')],
 ['Tumis bumbu halus dan kari bubuk sampai harum ~ 4 ~ sedang',
  'Masukkan ayam, aduk sampai berubah warna ~ 4 ~ sedang',
  'Tuang santan dan 150 ml air, masukkan kentang dan bombay ~ 2 ~ ',
  'Masak sampai kentang empuk, bumbui kecap ikan dan gula ~ 18 ~ kecil'])
R('gaitod','Gai tod (ayam goreng Thai)','L','thai','','',1,
 [(UT,'ayam:120'),('Bumbu rendam','bp:6,bkering:1.2,kecapikan:5,kecapasin:3,gula:2'),(LN,'tepbrs:20,tepung:5,minyak:35,bm:5:iris goreng')],
 ['Haluskan bawang putih dan ketumbar, campur kecap ikan, kecap asin dan gula, lumuri ayam minimal 1 jam ~ 60 ~ ',
  'Balur ayam tipis dengan tepung beras ~ 3 ~ ',
  'Goreng sampai renyah dan matang ~ 15 ~ sedang',
  'Taburi bawang merah goreng'])
R('krapaotahu','Pad kra pao tahu','L','thai','','',1,
 [(UT,'tahu:120:hancurkan kasar,buncis:30'),(LN,'kemangi:8,crw:5,bp:5,kecapasin:6,kecap:5,gula:2,minyak:10')],
 ['Goreng tahu hancur sampai sedikit kering ~ 6 ~ sedang',
  'Tumis bawang putih dan rawit ulek kasar sampai harum ~ 2 ~ besar',
  'Masukkan tahu, buncis, kecap asin, kecap dan gula ~ 3 ~ besar',
  'Masukkan kemangi, aduk sampai layu ~ 1 ~ '],
 'Vegan. Enak dengan telur ceplok di atasnya.')
R('planeung','Pla nueng manao (ikan kukus jeruk nipis)','L','thai|sehat','','s',1,
 [(UT,'kakap:120'),('Kuah','jnipis:12,bp:6,crw:4,kecapikan:6,gula:4,kaldu:0.5'),(LN,'serai:3,kemangi:3,seledri:2')],
 ['Kukus ikan di atas serai sampai matang ~ 12 ~ besar',
  'Ulek bawang putih dan rawit, campur dengan jeruk nipis, kecap ikan, gula, kaldu dan 60 ml air panas ~ 4 ~ ',
  'Siram kuah ke ikan, beri seledri dan kemangi'])
R('padpakruam','Pad pak ruam (tumis sayur Thai)','V','thai','','',0,
 [(SY,'brokoli:30,kol:30,wortel:20,jamur:30,sawi:25'),(LN,'bp:5,stiram:8,kecapikan:3,gula:1,minyak:8')],
 ['Tumis bawang putih di api besar sampai harum ~ 1 ~ besar',
  'Masukkan wortel dan brokoli, beri 40 ml air ~ 3 ~ besar',
  'Masukkan jamur, kol, sawi, saus tiram, kecap ikan dan gula, aduk cepat ~ 3 ~ besar'])
R('tomsaap','Tom saap (sup iga asam pedas)','U','thai','ld','',1,
 [(UT,'iga:150,jamur:30,tomat:30'),(BU,'serai:5,lengkuas:5,rempah:2,crw:5,bm:6,jnipis:10,kecapikan:6,gula:2,garam:0.5'),(TB,'kemangi:4,seledri:2')],
 ['Rebus iga sebentar, buang airnya ~ 8 ~ besar',
  'Rebus kembali dengan air baru, serai, lengkuas dan daun jeruk sampai empuk ~ 75 ~ kecil',
  'Masukkan bawang merah bakar, rawit memar, jamur dan tomat ~ 5 ~ sedang',
  'Matikan api, bumbui jeruk nipis, kecap ikan dan gula; beri kemangi'])

# ================= SEHAT / RINGAN =================
R('oatselai','Oat pisang selai kacang','U','sehat','b','',0,
 [(UT,'oat:45,susu:150,pisang:70,selaikacang:15'),(LN,'madu:5,kayumanis:0.3')],
 ['Masak oat dengan susu sambil diaduk sampai kental ~ 5 ~ kecil',
  'Tuang ke mangkuk, beri irisan pisang dan selai kacang ~ 1 ~ ',
  'Beri madu dan kayu manis'])
R('smoothiehijau','Smoothie hijau bayam pisang','U','sehat','bs','b',0,
 [(UT,'bayam:30:daun muda,pisang:100,susu:150,yogurt:40,madu:5')],
 ['Cuci bayam, masukkan semua bahan ke blender ~ 2 ~ ',
  'Blender sampai halus, minum segera ~ 2 ~ '],
 'Bisa pakai susu nabati.')
R('wraptelur','Wrap telur sayur','U','sehat','bl','',0,
 [(UT,'tortila:60,telur:60,bayam:20,tomat:25,selada:15'),(LN,'bombay:10,keju:8,garam:0.4,bkering:0.2,minyak:3')],
 ['Kocok telur dengan garam, merica, bombay dan bayam ~ 2 ~ ',
  'Tuang ke teflon tipis, letakkan tortila di atas telur yang belum set ~ 2 ~ kecil',
  'Balik, beri keju, tomat dan selada, gulung ~ 2 ~ kecil'])
R('saladtuna','Salad tuna telur','U','sehat','l','',0,
 [(UT,'tuna:60,telur:50:rebus,selada:50,tomat:40,timun:40,jagung:30:rebus'),('Dressing','jnipis:5,minyak:8,madu:3,garam:0.4,bkering:0.3')],
 ['Tiriskan tuna, belah telur rebus ~ 2 ~ ',
  'Potong sayuran, tata di mangkuk dengan jagung ~ 6 ~ ',
  'Kocok dressing, siramkan, beri tuna dan telur di atasnya'])
R('buddhabowl','Buddha bowl tahu tempe','U','sehat','ld','r',0,
 [(UT,'berasmerah:60,tahu:60,tempe:50,brokoli:40,wortel:30,timun:25'),('Saus','kacang:15:atau selai kacang,kecapasin:5,jnipis:4,gula:2,bp:2'),(LN,'minyak:6,wijen:1')],
 ['Masak beras merah ~ 40 ~ ',
  'Panggang tahu dan tempe di teflon sampai kecokelatan ~ 10 ~ sedang',
  'Kukus brokoli dan wortel ~ 6 ~ sedang',
  'Haluskan saus kacang dengan sedikit air panas, tata semua di mangkuk, siram saus dan wijen ~ 4 ~ '],
 'Vegan.')
R('suptahubening','Sup tahu sayur bening','U','sehat','ld','',1,
 [(UT,'tahu:80,wortel:30,sawi:40,jamur:30,tomat:20'),(BU,'bp:4,bm:3,jahe:2,garam:1.2,bkering:0.3'),(TB,'dbawang:3,seledri:2')],
 ['Tumis bawang putih, bawang merah dan jahe dengan sedikit air ~ 2 ~ sedang',
  'Tuang 400 ml air, masukkan wortel dan jamur, didihkan ~ 6 ~ sedang',
  'Masukkan tahu, sawi dan tomat, bumbui garam dan merica ~ 4 ~ sedang',
  'Beri daun bawang dan seledri'],
 'Vegan, tanpa kaldu bubuk.')
R('dadakuning','Dada ayam panggang bumbu kuning','L','sehat|indo','','',1,
 [(UT,'dada:130'),(BH,'bm:5,bp:4,kunyit:3,jahe:2,lengkuas:2,bkering:0.5,garam:1'),(LN,'jnipis:3,minyak:4')],
 ['Lumuri dada ayam dengan bumbu halus dan jeruk nipis, diamkan 30 menit ~ 30 ~ ',
  'Panggang di teflon berminyak tipis dengan api sedang, balik sekali ~ 14 ~ sedang',
  'Diamkan 3 menit sebelum diiris agar tetap juicy ~ 3 ~ '])
R('ayamlemon','Ayam panggang lemon','L','sehat|western','','o|a',1,
 [(UT,'ayam:130,kentang:60,wortel:30'),(LN,'lemon:15:peras dan iris,bp:5,madu:4,minyak:6,garam:1,bkering:0.5,seledri:2')],
 ['Lumuri ayam dengan perasan lemon, bawang putih, madu, minyak, garam dan merica ~ 20 ~ ',
  'Tata ayam, kentang, wortel dan irisan lemon di loyang ~ 3 ~ ',
  'Panggang 200°C sampai matang kecokelatan ~ 35 ~ '])
R('dorikukus','Dori kukus kecap asin','L','sehat|chindo','','s',1,
 [(UT,'dori:120'),(LN,'jahe:5:iris korek api,dbawang:5,kecapasin:6,gula:1,minyak:4,bp:2')],
 ['Letakkan dori di piring tahan panas, beri jahe di atasnya ~ 2 ~ ',
  'Kukus sampai matang ~ 10 ~ besar',
  'Buang air kukusan, siram kecap asin dan gula ~ 1 ~ ',
  'Taburi daun bawang, siram minyak panas berbawang putih ~ 2 ~ '])
R('brokoliudang','Tumis brokoli udang','V','sehat|chindo','','',0,
 [(SY,'brokoli:90'),(UT,'udang:40'),(LN,'bp:5,stiram:6,maizena:3,garam:0.3,minyak:6')],
 ['Tumis bawang putih sampai harum ~ 1 ~ sedang',
  'Masukkan udang sampai berubah warna ~ 2 ~ sedang',
  'Masukkan brokoli, saus tiram dan 60 ml air, masak sampai brokoli hijau cerah ~ 3 ~ besar',
  'Kentalkan dengan maizena ~ 1 ~ '])

# ================= BUAH =================
R('jusjeruk','Jus jeruk','U','buah','sfk','',0,
 [(UT,'jeruk:250'),(LN,'gula:5:opsional')],
 ['Belah jeruk, peras dengan alat peras ~ 5 ~ ',
  'Saring bila suka, beri es batu; tambahkan gula hanya bila jeruk asam'])
R('pudingbuah','Puding buah','U','buah|jajanan','sfk','',0,
 [(UT,'susu:120,agar:1,gula:12,mangga:40:dadu,melon:30:dadu')],
 ['Masak susu, agar-agar dan gula sambil diaduk sampai mendidih ~ 6 ~ sedang',
  'Tata buah dadu di cetakan ~ 3 ~ ',
  'Tuang adonan agar di atas buah, dinginkan dan simpan di kulkas ~ 60 ~ '])

# ================= MPASI =================
B('mp_kembungwortel','Bubur ikan kembung wortel','b6|b9','m',
  [('Bahan','beras:15,kembung:30:fillet tanpa duri,wortel:25'),(LMK,'minyak:4')],
  ['Masak beras dengan 200 ml air sampai jadi bubur ~ 25 ~ kecil',
   'Kukus ikan dan wortel sampai matang, periksa duri dengan teliti ~ 12 ~ sedang',
   'Campur ke bubur. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan minyak, aduk'],
  'Kembung kaya omega-3 dan murah. Tanpa garam dan gula.')
B('mp_ayamubi','Bubur ayam ubi','b6|b9','m',
  [('Bahan','beras:10,ubi:40,dada:30:cincang'),(LMK,'butter:4')],
  ['Kukus ubi sampai empuk ~ 15 ~ sedang',
   'Masak beras dan ayam cincang dengan 200 ml air sampai lembut ~ 25 ~ kecil',
   'Campur dengan ubi. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan butter, aduk'],
  'Ubi memberi rasa manis alami. Tanpa garam dan gula.')
B('mp_hatilabu','Bubur hati ayam labu kuning','b6|b9','m',
  [('Bahan','beras:15,ati:25,labuk:30'),(LMK,'santan:10')],
  ['Rebus hati ayam sampai matang sempurna ~ 12 ~ sedang',
   'Masak beras dan labu dengan 200 ml air sampai lembut ~ 25 ~ kecil',
   'Masukkan hati cincang. ' + TX69 + ' ~ 4 ~ ', 'Tambahkan santan, didihkan sebentar ~ 2 ~ kecil'],
  'Tinggi zat besi. Tanpa garam dan gula.')
B('mp_sapibayam','Bubur daging sapi bayam','b6|b9','m',
  [('Bahan','beras:15,sapig:30,bayam:20'),(LMK,'butter:4')],
  ['Masak beras dan daging giling dengan 220 ml air sampai lembut ~ 30 ~ kecil',
   'Masukkan bayam, masak 3 menit ~ 3 ~ kecil',
   TX69 + ' ~ 4 ~ ', 'Tambahkan butter, aduk'],
  'Tanpa garam dan gula.')
B('mp_pir','Puree pir kukus','b6|b9','s',
  [('Bahan','pir:80')],
  ['Kupas pir, buang biji, potong ~ 3 ~ ',
   'Kukus sampai lembut ~ 8 ~ sedang',
   'Haluskan atau lumat kasar sesuai tahap ~ 2 ~ '],
  'Selingan. Tanpa gula.')
B('mp_timsapiwortel','Nasi tim daging sapi wortel','b9|b12','m',
  [('Bahan','beras:25,sapig:35,wortel:25,tomat:15'),(LMK,'butter:4')],
  ['Tumis daging giling dengan butter sebentar ~ 3 ~ kecil',
   'Masukkan beras, wortel, tomat dan 200 ml air ke mangkuk tahan panas ~ 2 ~ ',
   'Kukus sampai nasi lembut ~ 40 ~ sedang', 'Cincang atau lumat kasar sesuai tahap ~ 2 ~ '],
  'Tanpa garam dan gula di bawah 1 tahun.')
B('mp_timsalmon','Nasi tim salmon brokoli','b9|b12','m',
  [('Bahan','beras:25,salmon:30,brokoli:20'),(LMK,'butter:3')],
  ['Masak beras dengan 200 ml air di mangkuk tahan panas, kukus 25 menit ~ 25 ~ sedang',
   'Masukkan salmon dan brokoli di atas nasi, kukus lagi sampai matang ~ 12 ~ sedang',
   'Buang kulit dan duri, cincang sesuai tahap ~ 3 ~ ', 'Tambahkan butter, aduk'],
  'Bisa diganti ikan kembung agar lebih murah.')
B('mp_bolaikan','Bola-bola ikan kukus','b9|b12','m',
  [('Bahan','dori:40,beras:20:nasi lembek,wortel:15:parut halus,telur:10'),(LMK,'minyak:3')],
  ['Haluskan dori, campur dengan nasi lembek, wortel dan telur ~ 4 ~ ',
   'Bentuk bola kecil seukuran genggaman bayi ~ 5 ~ ',
   'Kukus sampai matang ~ 15 ~ sedang'],
  'Finger food. Potong kecil untuk bayi yang baru belajar.')
B('mp_perkedelkukus','Perkedel kentang ayam kukus','b9|b12','m',
  [('Bahan','kentang:60,dada:30:cincang,telur:10,dbawang:2'),(LMK,'butter:4')],
  ['Kukus kentang dan ayam cincang sampai matang ~ 15 ~ sedang',
   'Haluskan kentang dengan butter, campur ayam, telur dan daun bawang ~ 4 ~ ',
   'Bentuk pipih kecil, kukus lagi sampai padat ~ 10 ~ sedang'],
  'Finger food, tanpa digoreng.')
B('mp_omelettahu','Omelet tahu bayam','b9|b12','m',
  [('Bahan','telur:40,tahu:30,bayam:15'),(LMK,'butter:4')],
  ['Hancurkan tahu, campur telur kocok dan bayam cincang halus ~ 3 ~ ',
   'Masak di teflon dengan butter sampai matang sempurna ~ 6 ~ kecil',
   'Potong panjang seukuran jari ~ 1 ~ '],
  'Pastikan telur matang sempurna.')
B('mp_pancakeubi','Pancake ubi','b9|b12','s',
  [('Bahan','ubi:50:kukus haluskan,tepung:15,telur:20,susu:20'),(LMK,'butter:3')],
  ['Campur ubi halus, tepung, telur dan susu ~ 3 ~ ',
   'Tuang sesendok di teflon berlapis butter, masak kedua sisi ~ 6 ~ kecil',
   'Potong seukuran jari ~ 1 ~ '],
  'Finger food. Tanpa gula.')
B('mp_nasisopdaging','Nasi sop daging lembut','b12','m',
  [('Bahan','beras:35,sapi:30:dadu kecil,kentang:30,wortel:20'),('Bumbu','bp:2,garam:0.2')],
  ['Rebus daging sampai sangat empuk ~ 50 ~ kecil',
   'Masukkan kentang, wortel dan bawang putih, masak sampai lembut ~ 15 ~ kecil',
   'Masak nasi agak lembek, sajikan dengan sop, cincang daging kecil ~ 3 ~ '],
  'Bisa diambil dari sop keluarga sebelum diberi banyak garam.')
B('mp_nasiopor','Nasi opor ayam lembut','b12','m',
  [('Bahan','beras:35,dada:35,tahu:20'),('Bumbu','bm:3,bp:2,kemiri:1,santan:30,rempah:0.5,garam:0.2')],
  ['Haluskan bawang dan kemiri, rebus dengan santan, daun salam dan 150 ml air ~ 4 ~ kecil',
   'Masukkan ayam dan tahu, masak sampai empuk ~ 20 ~ kecil',
   'Masak nasi agak lembek, suwir ayam halus, sajikan dengan kuah opor'],
  'Ambil dari opor keluarga sebelum diberi cabai dan banyak garam.')
B('mp_mibaksoikan','Mi kuah bakso ikan','b12','m',
  [('Bahan','mie:25,tenggiri:30,tapioka:5,sawi:15,wortel:10'),('Bumbu','bp:2,dbawang:2,garam:0.2')],
  ['Campur ikan giling dan tapioka, bentuk bola kecil, rebus sampai mengapung ~ 8 ~ sedang',
   'Masukkan mi, wortel dan sawi ke kuah, masak sampai lembut ~ 6 ~ sedang',
   'Potong mi pendek-pendek agar mudah dikunyah ~ 1 ~ '])
B('mp_pastatomat','Pasta saus tomat daging','b12','m',
  [('Bahan','pasta:30:makaroni,sapig:30,tomat:50,wortel:15:parut'),('Bumbu','bombay:8,bp:2,butter:4,keju:5')],
  ['Rebus makaroni sampai sangat empuk ~ 12 ~ sedang',
   'Tumis bombay dan daging dengan butter, masukkan tomat dan wortel, masak sampai jadi saus ~ 12 ~ kecil',
   'Aduk dengan makaroni, beri keju parut'])
B('mp_timpuyuh','Nasi tim telur puyuh','b12','m',
  [('Bahan','beras:30,puyuh:40,wortel:15,buncis:10'),('Bumbu','kecapasin:1,bp:2,butter:4')],
  ['Rebus telur puyuh sampai matang, kupas, belah ~ 8 ~ sedang',
   'Tumis bawang putih dengan butter, masukkan sayur cincang ~ 3 ~ kecil',
   'Masukkan beras, telur, tumisan dan 180 ml air ke mangkuk tahan panas, kukus sampai lembut ~ 40 ~ sedang'],
  'Belah telur puyuh agar tidak tersedak.')
B('mp_timayamkecap','Nasi tim ayam kecap','b12','m',
  [('Bahan','beras:30,dada:35,jamur:10,wortel:10'),('Bumbu','kecap:3,bp:2,butter:4')],
  ['Tumis bawang putih, ayam, jamur dan wortel cincang dengan butter dan kecap ~ 5 ~ kecil',
   'Masukkan beras, tumisan dan 180 ml air ke mangkuk tahan panas ~ 2 ~ ',
   'Kukus sampai nasi lembut ~ 40 ~ sedang'],
  'Kecap sedikit saja.')

# ================= BETAWI =================
R('sotobetawiayam','Soto Betawi ayam','U','betawi','ld','',1,
 [(UT,'ayam:100,kentang:40:goreng,tomat:20'),(BH,'bm:8,bp:5,kemiri:2,jahe:2,bkering:1'),(BU,'serai:2,rempah:1,santan:60,susu:60,garam:1.5'),(TB,'dbawang:3,bm:4:goreng,emping:10,jnipis:3'),(LN,'minyak:6')],
 ['Rebus ayam sampai matang, potong, simpan kaldunya ~ 25 ~ sedang',
  'Tumis bumbu halus, serai dan daun salam sampai harum ~ 4 ~ sedang',
  'Masukkan tumisan ke kaldu, tuang santan dan susu, didihkan perlahan sambil diaduk ~ 10 ~ kecil',
  'Sajikan dengan ayam, kentang goreng, tomat, emping dan taburan'])
R('nasiulam','Nasi ulam Betawi','U','betawi','bl','',0,
 [(UT,'beras:75,tahu:40,telur:40:dadar iris,kelapa:20'),(LN,'kemangi:5,kcpj:15:iris halus,timun:20,bm:5:goreng,kacang:10:goreng,gmerah:4,garam:1,minyak:8'),(SB,'cmk:5,crw:2,bp:2,garam:0.3')],
 ['Masak nasi ~ 30 ~ ',
  'Sangrai kelapa dengan gula merah dan garam jadi serundeng ~ 10 ~ kecil',
  'Aduk nasi hangat dengan kemangi, kacang panjang iris dan bawang goreng ~ 2 ~ ',
  'Sajikan dengan serundeng, tahu goreng, telur dadar iris, kacang, timun dan sambal'])
R('semurbetawi','Semur Betawi daging tahu','L','betawi','','',1,
 [(UT,'sapi:70,tahu:50,kentang:40'),(BH,'bm:8,bp:5,kemiri:2,bkering:1'),(BU,'kecap:22,kayumanis:0.5,rempah:1,gula:2,garam:1'),(LN,'minyak:8')],
 ['Rebus daging sampai empuk ~ 45 ~ sedang',
  'Tumis bumbu halus, kayu manis dan daun salam ~ 4 ~ sedang',
  'Masukkan daging, 250 ml kaldu, kecap, gula dan garam ~ 2 ~ ',
  'Masukkan kentang dan tahu goreng, masak sampai kuah kental mengilap ~ 20 ~ kecil'],
 'Versi tanpa jengkol.')
R('sayurasembetawi','Sayur asem Betawi','V','betawi','','',0,
 [(SY,'labu:40,kcpj:25,jagung:30,kacang:10,dsingkong:15'),(BH,'bm:5,bp:3,cmk:3,kemiri:1,terasi:1'),(BU,'asam:8,gmerah:8,rempah:1,lengkuas:2,garam:1.2')],
 ['Didihkan 400 ml air dengan bumbu halus, daun salam dan lengkuas ~ 4 ~ sedang',
  'Masukkan kacang tanah dan jagung, masak 8 menit ~ 8 ~ sedang',
  'Masukkan labu siam, kacang panjang dan daun singkong ~ 6 ~ sedang',
  'Bumbui air asam, gula merah dan garam sampai asam segar ~ 2 ~ '],
 'Versi Betawi pakai daun singkong dan kuah lebih keruh.')

# ================= BALI / LOMBOK =================
BG='Base genep (haluskan)'
R('ayamsisit','Ayam sisit (ayam suwir Bali)','L','bali','','',1,
 [(UT,'dada:110'),(BG,'bm:8,bp:5,cmk:6,crw:3,kunyit:2,jahe:2,kencur:2,lengkuas:2,kemiri:2,terasi:1,garam:1'),(LN,'serai:2,rempah:1,jnipis:3,minyak:10')],
 ['Rebus atau panggang dada ayam sampai matang, suwir halus ~ 20 ~ sedang',
  'Tumis base genep, serai dan daun jeruk sampai matang dan harum ~ 6 ~ sedang',
  'Masukkan ayam suwir, aduk sampai bumbu meresap dan agak kering ~ 6 ~ sedang',
  'Beri perasan jeruk nipis'])
R('telurbali','Telur bumbu Bali','L','bali','','',1,
 [(UT,'telur:110:rebus kupas goreng'),(BG,'bm:8,bp:4,cmk:8,kemiri:2,kencur:2,terasi:1'),(LN,'tomat:25,kecap:8,gula:3,garam:0.8,serai:2,rempah:1,minyak:15')],
 ['Goreng telur rebus sampai kulitnya sedikit keriput ~ 5 ~ sedang',
  'Tumis base genep, serai dan daun jeruk sampai matang ~ 6 ~ sedang',
  'Masukkan tomat, kecap, gula, garam dan 60 ml air ~ 3 ~ sedang',
  'Masukkan telur, masak sampai bumbu mengental ~ 4 ~ sedang'],
 'Murah.')
R('tahutempebali','Tahu tempe bumbu Bali','L','bali','','',1,
 [(UT,'tahu:70,tempe:60'),(BG,'bm:8,bp:4,cmk:8,kemiri:2,kencur:2'),(LN,'tomat:25,kecap:8,gula:3,garam:0.8,serai:2,rempah:1,minyak:20')],
 ['Potong dan goreng tahu dan tempe ~ 8 ~ sedang',
  'Tumis bumbu, serai dan daun jeruk sampai matang ~ 6 ~ sedang',
  'Masukkan tomat, kecap, gula, garam dan 60 ml air ~ 3 ~ sedang',
  'Masukkan tahu dan tempe, aduk sampai bumbu melapisi ~ 4 ~ sedang'],
 'Vegan (tanpa terasi).')

# ================= MEDAN / BATAK =================
R('miesopmedan','Mie sop Medan','U','medan','ld','',0,
 [(UT,'bihun:30,mie:30,ayam:70,kol:25,tauge:20'),(BU,'bp:4,bm:4,jahe:2,bkering:0.5,kaldu:1,garam:1.5'),(TB,'dbawang:3,seledri:2,bm:4:goreng,kerupuk:5')],
 ['Rebus ayam dengan jahe, bawang putih dan bawang merah, suwir, simpan kaldunya ~ 25 ~ sedang',
  'Bumbui kaldu dengan garam, merica dan kaldu bubuk ~ 2 ~ ',
  'Seduh bihun, mi, kol dan tauge sebentar ~ 4 ~ ',
  'Tata di mangkuk, beri ayam suwir, siram kuah panas dan taburan'])
R('bihunbebek','Bihun bebek Medan','U','medan|chindo','ld','',0,
 [(UT,'bihun:60,bebek:120,sawi:30'),(BU,'bp:5,jahe:4,kecapasin:5,kayumanis:0.3,garam:1,gula:1'),(TB,'dbawang:3,bp:3:goreng')],
 ['Rebus bebek dengan jahe, bawang putih, kayu manis dan kecap asin sampai empuk ~ 70 ~ kecil',
  'Angkat bebek, potong-potong; bumbui kuah ~ 3 ~ ',
  'Seduh bihun dan sawi ~ 4 ~ ',
  'Sajikan bihun dengan bebek, siram kuah, beri bawang putih goreng'])
R('nilaandaliman','Nila goreng sambal andaliman','L','medan','','',1,
 [(UT,'nila:160'),(BU,'bp:3,kunyit:2,jnipis:3,garam:1.2'),(SB,'andaliman:3,cmk:10,crw:3,bm:8,bp:3,tomat:20,garam:0.5'),(LN,'minyak:35')],
 ['Lumuri nila dengan bawang putih, kunyit, jeruk nipis dan garam, diamkan ~ 15 ~ ',
  'Goreng sampai kering ~ 14 ~ sedang',
  'Sangrai andaliman, ulek kasar bersama cabai, bawang dan tomat ~ 6 ~ ',
  'Tumis sambal sebentar, siram ke ikan ~ 4 ~ sedang'],
 'Andaliman memberi rasa getir khas Batak.')

# ================= PALEMBANG =================
CK='Cuko'
R('pempeklenjer','Pempek lenjer','U','palembang','ls','',0,
 [(UT,'tenggiri:80,sagu:50,garam:1'),(CK,'gmerah:30,asam:3,bp:4,crw:4,garam:0.5'),(LN,'timun:20,mie:15,minyak:20')],
 ['Campur ikan giling, garam dan 50 ml air es, masukkan sagu sedikit demi sedikit sampai bisa dibentuk ~ 8 ~ ',
  'Bentuk memanjang, rebus sampai mengapung ~ 15 ~ sedang',
  'Rebus gula merah, air asam, bawang putih dan rawit ulek dengan 150 ml air jadi cuko ~ 10 ~ kecil',
  'Potong dan goreng lenjer sebentar, sajikan dengan cuko, timun dan mi ~ 6 ~ sedang'])
R('pempekadaan','Pempek adaan','U','palembang','ls','',0,
 [(UT,'tenggiri:80,sagu:45,santan:20,telur:15,bm:6:iris,garam:1'),(CK,'gmerah:30,asam:3,bp:4,crw:4,garam:0.5'),(LN,'timun:20,minyak:35')],
 ['Campur ikan, santan, telur, bawang merah iris dan garam, masukkan sagu sampai bisa dibentuk ~ 8 ~ ',
  'Bentuk bulat, goreng langsung sampai kecokelatan dan matang ~ 12 ~ sedang',
  'Rebus bahan cuko dengan 150 ml air ~ 10 ~ kecil',
  'Sajikan dengan cuko dan timun'],
 'Adaan digoreng langsung tanpa direbus dulu.')
R('celimpungan','Celimpungan','U','palembang','ld','',0,
 [(UT,'tenggiri:70,sagu:40,garam:0.8'),(BH,'bm:6,bp:4,kunyit:2,kemiri:2,bkering:0.8'),(BU,'santan:120,serai:2,rempah:1,garam:1,gula:1'),(LN,'minyak:5,bm:3:goreng')],
 ['Buat adonan ikan dan sagu seperti pempek, bentuk bulat pipih, rebus sampai mengapung ~ 15 ~ sedang',
  'Tumis bumbu halus, serai dan daun salam sampai harum ~ 4 ~ sedang',
  'Tuang santan dan 200 ml air, didihkan sambil diaduk, bumbui ~ 6 ~ kecil',
  'Masukkan celimpungan, masak 5 menit; beri bawang goreng ~ 5 ~ kecil'],
 'Pempek dalam kuah santan kuning.')

# ================= ACEH =================
R('mieacehseafood','Mie Aceh seafood','U','aceh','ld','',0,
 [(UT,'mibasah:120,udang:40,cumi:30,kol:25,tauge:20,tomat:20'),(BH,'bm:8,bp:5,cmk:10,kemiri:2,kunyit:1,jahe:1,kari:2'),(LN,'kecap:10,dbawang:3,garam:1,minyak:10,jnipis:3,bm:4:iris')],
 ['Tumis bumbu halus dan kari bubuk sampai matang ~ 5 ~ sedang',
  'Masukkan udang, cumi dan tomat ~ 3 ~ sedang',
  'Masukkan kol, tauge, kecap, garam dan 60 ml air ~ 2 ~ sedang',
  'Masukkan mi, aduk sampai bumbu meresap dan agak nyemek ~ 4 ~ besar',
  'Sajikan dengan bawang merah iris dan jeruk nipis'])
R('kariayamaceh','Kari ayam Aceh','L','aceh','','',1,
 [(UT,'ayam:120,kentang:40'),(BH,'bm:8,bp:5,cmk:10,kemiri:3,kunyit:3,jahe:3,kari:3,kelapa:15:sangrai'),(BU,'dkari:1,serai:3,rempah:1,kayumanis:0.5,santan:120,garam:1.5'),(LN,'minyak:8')],
 ['Tumis bumbu halus, daun kari, serai dan kayu manis sampai matang ~ 6 ~ sedang',
  'Masukkan ayam, aduk sampai berubah warna ~ 4 ~ sedang',
  'Tuang santan dan 200 ml air, masukkan kentang ~ 2 ~ ',
  'Masak sampai ayam empuk dan kuah berminyak di permukaan ~ 30 ~ kecil'])

# ================= BANJAR =================
R('nasikuningbanjar','Nasi kuning Banjar','U','banjar','bl','r',0,
 [(UT,'beras:75,telur:55:rebus,ayam:50:suwir'),(BU,'kunyit:4,santan:50,serai:2,rempah:1,garam:1.2,pandan:1'),(LN,'cmb:6,bm:6,gmerah:5,kecap:3,garam:0.3,minyak:8')],
 ['Masak beras dengan santan, air kunyit, serai, daun salam, pandan dan garam ~ 30 ~ ',
  'Haluskan cabai merah dan bawang, tumis dengan gula merah dan kecap jadi bumbu habang ~ 6 ~ sedang',
  'Masukkan ayam suwir dan telur ke bumbu habang, masak sampai meresap ~ 6 ~ kecil',
  'Sajikan nasi kuning dengan ayam dan telur habang'])
R('telurhabang','Telur masak habang','L','banjar','','',1,
 [(UT,'telur:110:rebus kupas'),(BH,'cmb:12:cabai merah besar kering bila ada,bm:8,bp:4'),(LN,'gmerah:10,kecap:5,asam:2,kayumanis:0.3,garam:0.8,minyak:10')],
 ['Tumis bumbu halus dan kayu manis sampai matang dan berminyak ~ 6 ~ sedang',
  'Masukkan gula merah, kecap, air asam, garam dan 80 ml air ~ 2 ~ ',
  'Masukkan telur, masak sampai kuah merah kental melapisi telur ~ 8 ~ kecil'],
 'Murah. Habang artinya merah.')
