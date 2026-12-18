# Batch 6 (expansion to 500): Rumahan, Padang, Jawa Tengah, Jawa Timur
from recipes import R
UT='Bahan utama'; BH='Bumbu halus'; BU='Bumbu cemplung'; SY='Sayuran'; LN='Lainnya'; SB='Sambal'; KU='Kuah'

# ================= RUMAHAN INDONESIA =================
R('naskuning','Nasi kuning ayam suwir','U','indo','b','r',0,
 [(UT,'beras:75,santan:40,kunyit:4:parut ambil airnya,serai:3,rempah:1:daun salam & daun jeruk,garam:2'),
  ('Lauk','dada:40:rebus lalu suwir,telur:30:dadar tipis iris,kecap:5,bm:4,bp:3,minyak:6'),('Pelengkap','timun:20,kerupuk:5,teri:8:opsional, goreng kering')],
 ['Cuci beras, masak dengan santan, air kunyit, serai, daun salam dan garam (air secukupnya seperti biasa) sampai matang ~ 30 ~ ',
  'Tumis bawang iris, masukkan ayam suwir dan kecap, masak sampai kering ~ 8 ~ sedang',
  'Buat telur dadar tipis, gulung dan iris ~ 5 ~ sedang',
  'Sajikan nasi kuning dengan ayam suwir, telur, timun, kerupuk dan teri bila dipakai'])
R('lontongsayur','Lontong sayur labu siam','U','indo','b','',0,
 [(UT,'lontong:150,labu:80:potong korek api,tempe:30:dadu kecil,kcpj:20'),(BH,'bm:6,bp:4,kemiri:3,kunyit:2,cmk:5'),(KU,'santan:70,rempah:1:daun salam,lengkuas:3,garam:2,gula:2'),('Pelengkap','telur:50:rebus,kerupuk:5')],
 ['Tumis bumbu halus dengan salam dan lengkuas sampai harum ~ 5 ~ sedang',
  'Tuang 250 ml air per porsi, masukkan labu siam, tempe dan kacang panjang, masak sampai layu ~ 10 ~ sedang',
  'Masukkan santan, garam dan gula, aduk terus sampai mendidih agar santan tidak pecah ~ 5 ~ kecil',
  'Potong lontong, siram sayur, beri telur rebus dan kerupuk'])
R('mirebus','Mi rebus telur sawi','U','indo','bd','',0,
 [(UT,'mie:70,telur:55,sawi:40,kol:20'),(BH,'bm:5,bp:4,kemiri:2,bkering:1'),(LN,'kecap:8,garam:1,dbawang:4,minyak:5')],
 ['Rebus mi setengah matang, tiriskan ~ 4 ~ besar',
  'Tumis bumbu halus sampai harum, tuang 300 ml air per porsi, didihkan ~ 6 ~ sedang',
  'Masukkan telur, aduk pelan, lalu sawi, kol dan mi, beri kecap dan garam ~ 4 ~ sedang',
  'Taburi daun bawang, sajikan panas'])
R('omeletmi','Omelet mi','U','indo','b','',0,
 [(UT,'mie:40,telur:60,wortel:15:parut,dbawang:5'),(LN,'garam:1,bkering:0.5,minyak:6,stomat:5')],
 ['Rebus mi sampai matang, tiriskan dan potong pendek ~ 4 ~ besar',
  'Kocok telur dengan garam dan merica, campur mi, wortel dan daun bawang ~ 2 ~ ',
  'Goreng di wajan berminyak sampai bawahnya kecokelatan, balik, masak sampai matang ~ 6 ~ sedang',
  'Potong dan sajikan dengan saus tomat'])
R('dadarkornet','Telur dadar kornet','L','indo','b','',0,
 [(UT,'telur:60,kornet:30,dbawang:5,bm:3'),(LN,'garam:0.5,bkering:0.5,minyak:6')],
 ['Kocok telur, campur kornet, daun bawang, bawang merah iris, garam dan merica ~ 3 ~ ',
  'Goreng di wajan panas berminyak sampai kedua sisi matang ~ 6 ~ sedang'])
R('nasgorasin','Nasi goreng ikan asin','U','indo','bd','',0,
 [(UT,'beras:80:masak jadi nasi, lebih baik nasi semalam,teri:15:atau ikan asin jambal potong kecil,telur:30'),(BH,'bm:8,bp:5,crw:2'),(LN,'kecap:6,dbawang:5,minyak:10,garam:0.5')],
 ['Goreng teri sampai kering, sisihkan ~ 4 ~ sedang',
  'Tumis bumbu halus, masukkan telur dan orak-arik ~ 4 ~ sedang',
  'Masukkan nasi, kecap dan garam, aduk rata di api besar ~ 5 ~ besar',
  'Masukkan teri dan daun bawang, aduk sebentar'])
R('nasbakar','Nasi bakar ayam kemangi','U','indo','ld','',0,
 [(UT,'beras:75:masak jadi nasi gurih dengan santan 20 ml,dada:50:rebus suwir,kemangi:4'),(BH,'bm:6,bp:4,cmk:6,kemiri:2,kunyit:1'),(LN,'santan:20,rempah:1:daun salam,garam:1,gula:1,minyak:6,dpisang:15')],
 ['Masak nasi dengan santan, salam dan sedikit garam ~ 30 ~ ',
  'Tumis bumbu halus, masukkan ayam suwir, garam dan gula, masak sampai kering, beri kemangi ~ 10 ~ sedang',
  'Ambil nasi di atas daun pisang, isi ayam di tengah, gulung dan sematkan ~ 10 ~ ',
  'Bakar di teflon atau panggangan sampai daun kecokelatan dan harum ~ 10 ~ sedang'])
R('baksokuah','Bakso kuah sayur','U','indo','ld','',0,
 [(UT,'bakso:100,mie:30:atau bihun,sawi:30,tauge:20'),(KU,'bp:5:geprek goreng,bkering:1,garam:2,kaldu:1,seledri:3,dbawang:4'),('Pelengkap','kecap:5,crw:2:sambal')],
 ['Didihkan 400 ml air per porsi dengan bawang putih goreng, merica, garam dan kaldu ~ 6 ~ sedang',
  'Masukkan bakso, masak sampai mengapung ~ 6 ~ sedang',
  'Seduh mi, sawi dan tauge sebentar di air mendidih terpisah ~ 4 ~ ',
  'Tata di mangkuk, siram kuah dan bakso, taburi daun bawang dan seledri'])
R('miayam','Mi ayam','U','indo','ld','',0,
 [(UT,'mie:80,dada:60:dadu kecil,sawi:40'),('Bumbu ayam','bp:4,bm:4,kunyit:1,jahe:2,kecap:10,stiram:4,minyak:8'),('Minyak bawang','bp:3,minyak:6'),(KU,'garam:1,kaldu:1,dbawang:4')],
 ['Tumis bumbu halus, masukkan ayam, kecap, saus tiram dan sedikit air, masak sampai kental ~ 12 ~ sedang',
  'Buat minyak bawang: goreng bawang putih cincang di minyak sampai keemasan ~ 3 ~ kecil',
  'Rebus mi dan sawi, tiriskan ~ 4 ~ besar',
  'Aduk mi dengan minyak bawang dan sedikit kecap, beri ayam di atasnya, sajikan dengan kuah kaldu'])
R('sopbuntut','Sop buntut','U','indo','ld','',1,
 [(UT,'buntut:150,wortel:40,kentang:50'),(BU,'bp:4:geprek,bm:4,jahe:2,kayumanis:0.5,bkering:1:pala & merica,garam:2'),('Taburan','dbawang:4,seledri:3,tomat:20')],
 ['Rebus buntut sampai mendidih, buang air pertama agar kuah bening ~ 10 ~ besar',
  'Rebus lagi dengan air baru, jahe dan kayu manis sampai empuk (presto 35 menit) ~ 90 ~ kecil',
  'Tumis bawang, masukkan ke kuah dengan wortel, kentang, garam dan merica ~ 15 ~ sedang',
  'Sajikan dengan tomat, daun bawang, seledri dan sambal'],
 'Masakan akhir pekan: lama dan agak mahal.')
R('sopbakso','Sop bakso sayur','U','indo','ld','',1,
 [(UT,'bakso:60,wortel:30,kol:30,soun:10'),(KU,'bp:4,bm:3,bkering:1,garam:2,seledri:3')],
 ['Tumis bawang sampai harum, tuang 350 ml air per porsi ~ 5 ~ sedang',
  'Masukkan wortel dan bakso, masak 8 menit ~ 8 ~ sedang',
  'Masukkan kol dan soun, bumbui garam dan merica, masak sebentar ~ 3 ~ sedang'])
R('ayserundeng','Ayam goreng serundeng','L','indo','','',0,
 [(UT,'ayam:110'),(BH,'bm:5,bp:4,kunyit:3,lengkuas:3,kemiri:2'),('Serundeng','kelapa:25,gula:2,garam:1'),(LN,'rempah:1:daun salam,minyak:15')],
 ['Ungkep ayam dengan bumbu halus, salam dan 150 ml air sampai bumbu meresap ~ 25 ~ sedang',
  'Ambil ayam; masak kelapa parut di sisa bumbu sampai kering kecokelatan jadi serundeng ~ 12 ~ kecil',
  'Goreng ayam sampai kecokelatan ~ 8 ~ sedang',
  'Taburi ayam dengan serundeng'])
R('ayrujak','Ayam bumbu rujak','L','indo','','',0,
 [(UT,'ayam:110'),(BH,'bm:6,bp:4,cmk:8,kemiri:2,terasi:1,kunyit:1'),(LN,'santan:40,asam:3,gmerah:4,garam:1,rempah:1,minyak:5')],
 ['Tumis bumbu halus dengan salam sampai matang ~ 5 ~ sedang',
  'Masukkan ayam, aduk sampai berubah warna ~ 5 ~ sedang',
  'Tuang santan, air asam, gula merah dan garam, masak sampai kuah menyusut dan mengental ~ 25 ~ kecil'])
R('aysuwirpedas','Ayam suwir pedas','L','indo','','',0,
 [(UT,'dada:90:rebus lalu suwir'),(BH,'bm:6,bp:4,cmk:8,crw:2'),(LN,'rempah:1:daun jeruk,gula:2,garam:1,minyak:8')],
 ['Rebus dada ayam sampai matang, suwir ~ 20 ~ sedang',
  'Tumis bumbu halus dan daun jeruk sampai harum dan matang ~ 6 ~ sedang',
  'Masukkan ayam suwir, gula dan garam, aduk sampai bumbu meresap dan agak kering ~ 6 ~ sedang'],
 'Tahan 2 hari di kulkas, cocok untuk sahur.')
R('bawalkecap','Bawal goreng sambal kecap','L','indo','','',0,
 [(UT,'bawal:150:bersihkan, kerat'),('Marinasi','bp:3,kunyit:1,garam:1,jnipis:3'),(SB,'kecap:15,bm:5,crw:2,tomat:15,jnipis:2'),(LN,'minyak:20')],
 ['Lumuri ikan dengan bumbu marinasi, diamkan 15 menit ~ 15 ~ ',
  'Goreng sampai kering kedua sisi ~ 12 ~ sedang',
  'Iris bawang merah, rawit dan tomat, campur kecap dan perasan jeruk nipis',
  'Siram sambal kecap di atas ikan'])
R('tongkolsuwir','Tongkol suwir pedas','L','indo','','',0,
 [(UT,'tongkol:90:kukus lalu suwir'),(BH,'bm:6,bp:4,cmk:8,crw:2'),(LN,'rempah:1:daun jeruk,serai:3,gula:2,garam:1,minyak:10')],
 ['Kukus atau goreng tongkol, buang duri dan suwir ~ 15 ~ sedang',
  'Tumis bumbu halus, daun jeruk dan serai sampai harum ~ 6 ~ sedang',
  'Masukkan tongkol, gula dan garam, masak sampai kering ~ 8 ~ sedang'])
R('cumiasin','Cumi asin cabai hijau','L','indo','','',0,
 [(UT,'cumi:60:cumi asin, rendam air panas 10 menit'),(LN,'chj:30:iris serong,bm:6,bp:4,tomat:20,gula:2,minyak:8')],
 ['Rendam cumi asin di air panas untuk mengurangi asin, tiriskan ~ 10 ~ ',
  'Tumis bawang sampai harum, masukkan cabai hijau ~ 4 ~ sedang',
  'Masukkan cumi, tomat dan gula, masak sampai cabai layu ~ 5 ~ sedang'])
R('udangtepung','Udang goreng tepung','L','indo','','a',0,
 [(UT,'udang:100:kupas, sisakan ekor'),('Adonan','tepung:20,tepbrs:10,bp:2:haluskan,garam:1,bkering:0.5'),(LN,'minyak:20,stomat:10')],
 ['Lumuri udang dengan bawang putih, garam dan merica ~ 5 ~ ',
  'Campur tepung terigu dan tepung beras dengan air dingin jadi adonan kental ~ 3 ~ ',
  'Celup udang ke adonan, goreng sampai kuning keemasan (atau air fryer 12 menit 180°C) ~ 8 ~ sedang',
  'Sajikan dengan saus sambal atau saus tomat'])
R('semurpuyuh','Semur telur puyuh','L','indo','','',0,
 [(UT,'puyuh:70:rebus, kupas,kentang:40:dadu goreng'),(BH,'bm:5,bp:4,kemiri:2,bkering:1'),(LN,'kecap:15,kayumanis:0.5,rempah:1:daun salam,garam:1,minyak:5')],
 ['Rebus telur puyuh 8 menit, kupas ~ 12 ~ sedang',
  'Tumis bumbu halus, salam dan kayu manis sampai harum ~ 5 ~ sedang',
  'Masukkan telur, kentang, kecap dan 150 ml air, masak sampai kuah mengental ~ 15 ~ kecil'])
R('tahukecap','Tahu kecap','L','indo','','',0,
 [(UT,'tahu:120:potong dadu, goreng'),(LN,'bm:5,bp:4,crw:1,kecap:12,tomat:15,dbawang:4,minyak:8')],
 ['Goreng tahu sampai kulitnya kering ~ 8 ~ sedang',
  'Tumis bawang iris dan rawit, masukkan kecap, tomat dan sedikit air ~ 4 ~ sedang',
  'Masukkan tahu, aduk sampai kuah meresap, taburi daun bawang ~ 3 ~ sedang'])
R('tempetepung','Tempe goreng tepung','L','indo','','',0,
 [(UT,'tempe:80:iris tipis'),('Adonan','tepung:20,tepbrs:5,bp:2,kemiri:1,bkering:1:ketumbar,kunyit:1,garam:1,dbawang:3'),(LN,'minyak:20')],
 ['Haluskan bawang putih, kemiri, ketumbar dan kunyit, campur tepung, garam, daun bawang dan air jadi adonan kental ~ 5 ~ ',
  'Celup tempe ke adonan, goreng sampai kering ~ 10 ~ sedang'])
R('perkedeljagung','Perkedel jagung','L','indo','ks','',0,
 [(UT,'jagung:70:pipil,tepung:15,telur:15'),(LN,'bm:3,bp:2,dbawang:3,seledri:2,garam:1,minyak:15')],
 ['Tumbuk kasar sebagian jagung, campur dengan tepung, telur, bawang halus, daun bawang, seledri dan garam ~ 6 ~ ',
  'Goreng sesendok demi sesendok sampai kering keemasan ~ 10 ~ sedang'])
R('bolasaus','Bola-bola daging saus tomat','L','indo','','',0,
 [(UT,'sapig:80,tproti:8,telur:10,bp:2,garam:1,bkering:0.5'),('Saus','stomat:20,tomat:30,bombay:15,bp:2,gula:2,maizena:2,minyak:5')],
 ['Campur daging giling, tepung roti, telur, bawang putih, garam dan merica, bentuk bulatan ~ 10 ~ ',
  'Rebus atau goreng bola daging sampai matang ~ 10 ~ sedang',
  'Tumis bombay dan bawang putih, masukkan tomat, saus tomat, gula dan sedikit air ~ 6 ~ sedang',
  'Masukkan bola daging, kentalkan dengan larutan maizena ~ 3 ~ kecil'])
R('oyongsoun','Sayur oyong soun','V','indo','','',0,
 [(SY,'oyong:80:kupas, potong,soun:10,wortel:20'),(LN,'bm:3,bp:3,garam:1,bkering:0.5,dbawang:3')],
 ['Tumis bawang sampai harum, tuang 250 ml air per porsi ~ 4 ~ sedang',
  'Masukkan wortel, lalu oyong dan soun, bumbui garam dan merica ~ 6 ~ sedang'])
R('sawiputihbakso','Tumis sawi putih bakso','V','indo','','',0,
 [(SY,'sawip:100:potong,bakso:30:iris,wortel:15'),(LN,'bp:3,stiram:4,garam:0.5,maizena:1,minyak:5')],
 ['Tumis bawang putih, masukkan bakso iris dan wortel ~ 3 ~ sedang',
  'Masukkan sawi putih, saus tiram, garam dan sedikit air ~ 4 ~ besar',
  'Kentalkan dengan larutan maizena ~ 1 ~ '])
R('dpepayateri','Tumis daun pepaya teri','V','indo','','',0,
 [(SY,'dpepaya:70:rebus 2 kali buang airnya agar tidak pahit,teri:10'),(LN,'bm:4,bp:3,cmk:4,rempah:1:daun salam,gula:1,garam:0.5,minyak:6')],
 ['Rebus daun pepaya, buang air, rebus lagi sampai pahitnya berkurang, peras dan potong ~ 15 ~ besar',
  'Goreng teri sebentar, lalu tumis bawang dan cabai iris ~ 4 ~ sedang',
  'Masukkan daun pepaya, gula dan garam, aduk rata ~ 3 ~ sedang'])
R('tumissawi','Tumis sawi hijau','V','indo','','',0,
 [(SY,'sawi:100'),(LN,'bp:3,bm:2,cmk:3,stiram:3,garam:0.5,minyak:5')],
 ['Tumis bawang dan cabai sampai harum ~ 2 ~ sedang',
  'Masukkan sawi dan saus tiram, aduk cepat di api besar sampai layu ~ 3 ~ besar'])
R('pepayamudasantan','Sayur pepaya muda santan','V','indo','','',0,
 [(SY,'pepayamuda:90:serut korek api'),(BH,'bm:4,bp:3,kemiri:1,kunyit:1'),(LN,'santan:40,rempah:1,lengkuas:2,garam:1,gula:1,minyak:4')],
 ['Tumis bumbu halus, salam dan lengkuas sampai harum ~ 4 ~ sedang',
  'Masukkan pepaya muda dan 150 ml air, masak sampai layu ~ 8 ~ sedang',
  'Tuang santan, garam dan gula, aduk sampai mendidih ~ 4 ~ kecil'])
R('ubigoreng','Ubi goreng','U','indo','sk','',0,
 [(UT,'ubi:120:potong,tepung:10,garam:0.5,minyak:15')],
 ['Kupas dan potong ubi, celup ke adonan encer tepung, garam dan air ~ 5 ~ ',
  'Goreng sampai matang dan kering ~ 12 ~ sedang'])
R('rotisosis','Roti goreng isi sosis','U','indo','bs','',0,
 [(UT,'roti:50,sosis:30,telur:15,tproti:10'),(LN,'mayo:5,stomat:5,minyak:15')],
 ['Pipihkan roti tawar, isi sosis, gulung ~ 5 ~ ',
  'Celup ke telur kocok, gulingkan di tepung roti ~ 3 ~ ',
  'Goreng sampai keemasan, sajikan dengan saus ~ 5 ~ sedang'])

# ================= PADANG =================
R('satepadang','Sate Padang','U','padang','ld','',0,
 [(UT,'sapi:90:rebus empuk, potong dadu,lontong:120'),(BH,'bm:5,bp:4,cmk:8,kunyit:3,jahe:2,lengkuas:3,bkering:1'),('Kuah','tepbrs:12,serai:3,rempah:1:daun kunyit & jeruk,garam:1,minyak:5')],
 ['Rebus daging dengan sebagian bumbu sampai empuk, simpan kaldunya ~ 60 ~ kecil',
  'Tusuk daging, bakar sebentar sambil dioles minyak ~ 10 ~ sedang',
  'Tumis sisa bumbu, serai dan daun, tuang kaldu, kentalkan dengan tepung beras sambil diaduk ~ 10 ~ kecil',
  'Sajikan sate dengan lontong dan siraman kuah kuning kental'])
R('sotopadang','Soto Padang','U','padang','bl','',1,
 [(UT,'sapi:70:rebus lalu iris tipis dan goreng kering,bihun:15,kentang:40:perkedel atau goreng'),(BH,'bm:5,bp:4,jahe:2,lengkuas:2,bkering:1'),(BU,'serai:3,kayumanis:0.5,rempah:1,garam:2'),('Pelengkap','dbawang:4,seledri:3,kerupuk:5')],
 ['Rebus daging sampai empuk, ambil dagingnya, saring kaldunya ~ 50 ~ kecil',
  'Iris tipis daging, goreng sampai kering ~ 8 ~ sedang',
  'Tumis bumbu, masukkan ke kaldu dengan serai, kayu manis dan garam ~ 10 ~ sedang',
  'Tata bihun, daging goreng dan kentang, siram kuah, beri daun bawang dan kerupuk'])
R('lontongpadang','Lontong sayur Padang','U','padang','b','',0,
 [(UT,'lontong:150,nangka:60:potong kecil,kol:30,kcpj:20'),(BH,'bm:6,bp:4,cmk:8,kunyit:2,jahe:2,lengkuas:2'),(KU,'santan:80,rempah:1,garam:2'),('Pelengkap','telur:50:balado atau rebus,kerupuk:5')],
 ['Tumis bumbu halus sampai matang, tuang air dan masukkan nangka muda, masak sampai empuk ~ 20 ~ sedang',
  'Masukkan kol dan kacang panjang, lalu santan dan garam, aduk sampai mendidih ~ 8 ~ kecil',
  'Sajikan dengan lontong, telur dan kerupuk'])
R('gulaikakap','Gulai ikan kakap','L','padang','','',0,
 [(UT,'kakap:120'),(BH,'bm:6,bp:4,cmk:8,kunyit:3,jahe:2,lengkuas:2,kemiri:2'),(KU,'santan:70,asam:3:asam kandis atau asam jawa,serai:3,rempah:1,garam:1,minyak:5')],
 ['Tumis bumbu halus dengan serai dan daun sampai matang ~ 6 ~ sedang',
  'Tuang santan dan 100 ml air, beri asam dan garam, didihkan sambil diaduk ~ 6 ~ kecil',
  'Masukkan ikan, masak tanpa banyak diaduk sampai matang ~ 10 ~ kecil'])
R('asampadeh','Asam padeh tongkol','L','padang','','',0,
 [(UT,'tongkol:120'),(BH,'bm:5,bp:4,cmk:10,kunyit:2,jahe:2,lengkuas:2'),(LN,'asam:5,serai:3,rempah:1,garam:1,minyak:4')],
 ['Tumis bumbu halus dengan serai dan daun sampai harum ~ 5 ~ sedang',
  'Tuang 200 ml air dan air asam, didihkan ~ 4 ~ sedang',
  'Masukkan tongkol, masak sampai kuah menyusut dan bumbu meresap ~ 15 ~ kecil'])
R('aybakarpadang','Ayam bakar Padang','L','padang','','',0,
 [(UT,'ayam:120'),(BH,'bm:6,bp:4,cmk:6,kunyit:3,jahe:2,lengkuas:3,kemiri:2'),(LN,'santan:50,serai:3,rempah:1,garam:1')],
 ['Masak ayam dengan bumbu halus, santan, serai, daun dan garam sampai kuah habis dan kental ~ 35 ~ kecil',
  'Bakar ayam di teflon atau panggangan sambil dioles sisa bumbu ~ 10 ~ sedang'])
R('laldomudo','Ayam lado mudo (cabai hijau)','L','padang','','',0,
 [(UT,'ayam:110:goreng setengah kering'),(LN,'chj:40:tumbuk kasar,crw:3,bm:8,bp:4,tomat:20:hijau bila ada,garam:1,minyak:15')],
 ['Goreng ayam sampai matang dan agak kering ~ 15 ~ sedang',
  'Tumbuk kasar cabai hijau, rawit, bawang dan tomat ~ 5 ~ ',
  'Tumis sambal hijau sampai matang dan tidak langu ~ 8 ~ sedang',
  'Masukkan ayam, aduk sampai terbalut sambal ~ 3 ~ '])
R('rendangayam','Rendang ayam','L','padang','','',0,
 [(UT,'ayam:120'),(BH,'bm:8,bp:5,cmk:10,jahe:3,lengkuas:4,kunyit:2,kemiri:2'),(LN,'santan:90,serai:3,rempah:1:daun salam, jeruk & kunyit,kelapa:10:sangrai lalu tumbuk (opsional),garam:1')],
 ['Masak santan dengan bumbu halus, serai dan daun sambil terus diaduk sampai berminyak ~ 20 ~ sedang',
  'Masukkan ayam dan garam, masak sampai kuah menyusut dan mengental ~ 30 ~ kecil',
  'Tambahkan kelapa sangrai bila dipakai, masak sampai bumbu kering dan kecokelatan ~ 15 ~ kecil'],
 'Lebih cepat dari rendang sapi; tahan 3 hari di kulkas.')
R('dendengbatokok','Dendeng batokok','L','padang','','',0,
 [(UT,'sapi:90:rebus empuk, iris tebal'),(SB,'chj:25,cmb:10,bm:8,tomat:15,jnipis:3,garam:1,minyak:15')],
 ['Rebus daging sampai empuk, iris setebal 1 cm ~ 50 ~ kecil',
  'Pukul-pukul daging sampai pipih, goreng sebentar ~ 8 ~ sedang',
  'Tumis cabai dan bawang tumbuk kasar dengan tomat dan garam sampai matang ~ 6 ~ sedang',
  'Siram sambal ke daging, beri perasan jeruk nipis'])
R('terikacang','Teri kacang balado','L','padang','','',0,
 [(UT,'teri:30,kacang:20'),(LN,'cmk:15,bm:6,bp:3,gula:3,garam:0.5,asam:1,minyak:20')],
 ['Goreng kacang tanah dan teri terpisah sampai kering ~ 10 ~ sedang',
  'Tumis cabai dan bawang halus sampai matang, beri gula, garam dan air asam ~ 8 ~ sedang',
  'Masukkan teri dan kacang, aduk sampai terbalut dan kering ~ 4 ~ kecil'],
 'Tahan lama, cocok sebagai lauk sahur.')
R('kentangbalado','Kentang balado','L','padang','','',0,
 [(UT,'kentang:120:dadu, goreng kering'),(LN,'cmk:15,bm:6,bp:3,tomat:20,gula:2,garam:1,minyak:15')],
 ['Goreng kentang dadu sampai kering ~ 12 ~ sedang',
  'Tumis cabai, bawang dan tomat tumbuk kasar dengan gula dan garam sampai matang ~ 8 ~ sedang',
  'Masukkan kentang, aduk rata ~ 2 ~ '])
R('gulaipakis','Gulai pakis','V','padang','','',0,
 [(SY,'pakis:90:siangi pucuknya'),(BH,'bm:5,bp:3,cmk:5,kunyit:2,jahe:1,lengkuas:2'),(LN,'santan:60,teri:8:opsional,rempah:1,serai:3,garam:1')],
 ['Rebus santan dengan bumbu halus, serai dan daun sambil diaduk ~ 8 ~ kecil',
  'Masukkan pakis dan teri bila dipakai, masak sampai layu ~ 6 ~ kecil'])

# ================= JAWA TENGAH =================
R('sotokudus','Soto Kudus','U','jateng','bl','',1,
 [(UT,'ayam:80:aslinya kerbau atau ayam,tauge:25,kol:20'),(BH,'bm:5,bp:5,kunyit:2,jahe:2,kemiri:2,bkering:1'),(BU,'serai:3,rempah:1,gmerah:2,garam:2'),('Pelengkap','bp:3:goreng,seledri:3,kecap:4')],
 ['Rebus ayam sampai matang, suwir dan saring kaldunya ~ 30 ~ sedang',
  'Tumis bumbu halus, masukkan ke kaldu dengan serai, daun, gula merah dan garam ~ 10 ~ sedang',
  'Tata nasi, tauge, kol dan ayam di mangkuk kecil, siram kuah, beri bawang putih goreng dan seledri'])
R('tahugimbal','Tahu gimbal Semarang','U','jateng','ld','',0,
 [(UT,'tahu:80:goreng,lontong:100,kol:30:iris,tauge:25'),('Gimbal udang','udang:30:cincang kasar,tepung:20,telur:10,bp:2,garam:1'),('Bumbu kacang','kacang:30:goreng,bp:2,crw:2,petis:6,kecap:10,gmerah:5'),(LN,'minyak:20')],
 ['Campur udang dengan tepung, telur, bawang putih, garam dan air, goreng sesendok-sesendok jadi gimbal ~ 12 ~ sedang',
  'Ulek kacang goreng, bawang putih dan rawit, tambahkan petis, kecap, gula merah dan air hangat ~ 8 ~ ',
  'Tata lontong, tahu, kol, tauge dan gimbal, siram bumbu kacang'])
R('nasgandul','Nasi gandul','U','jateng','ld','',1,
 [(UT,'sapi:80:rebus empuk, iris'),(BH,'bm:5,bp:4,kemiri:2,bkering:1,kunyit:1,jahe:1,lengkuas:2'),(KU,'santan:60,kecap:10,gmerah:4,rempah:1,serai:3,garam:1,minyak:4'),(LN,'dpisang:10:alas piring')],
 ['Rebus daging sampai empuk, iris; simpan kaldunya ~ 60 ~ kecil',
  'Tumis bumbu halus, serai dan daun, tuang kaldu dan santan, beri kecap, gula merah dan garam ~ 12 ~ kecil',
  'Masukkan irisan daging, masak sampai kuah agak manis gurih ~ 8 ~ kecil',
  'Sajikan nasi di atas daun pisang, siram kuah dan daging'])
R('nasliwetsolo','Nasi liwet Solo','U','jateng','bl','r',0,
 [(UT,'beras:75,santan:40,rempah:1:daun salam,serai:3,garam:1'),('Sayur labu','labu:50,santan:30,bm:3,bp:2,cmk:3,garam:1'),('Lauk','ayam:60:opor suwir,telur:50:pindang/rebus')],
 ['Masak beras dengan santan, salam, serai dan garam sampai pulen ~ 30 ~ ',
  'Masak labu siam bersama bumbu iris dan santan ~ 12 ~ kecil',
  'Rebus ayam dengan sedikit bumbu, suwir ~ 25 ~ sedang',
  'Sajikan nasi dengan sayur labu, ayam suwir dan telur'])
R('bakmigodhog','Bakmi Jawa godhog','U','jateng','d','',0,
 [(UT,'mie:70,ayam:40:rebus suwir,telur:50,kol:30,sawi:20'),(BH,'bm:5,bp:5,kemiri:3,bkering:1'),(LN,'kecap:8,garam:1,dbawang:4,seledri:3,minyak:6')],
 ['Tumis bumbu halus sampai harum, masukkan telur dan orak-arik ~ 4 ~ sedang',
  'Tuang 350 ml kaldu ayam per porsi, didihkan ~ 5 ~ sedang',
  'Masukkan mi, ayam suwir, kol, sawi, kecap dan garam ~ 5 ~ sedang',
  'Taburi daun bawang dan seledri'])
R('bakmigorengjawa','Bakmi goreng Jawa','U','jateng','d','',0,
 [(UT,'mie:80,ayam:40:rebus suwir,telur:50,kol:30,sawi:20'),(BH,'bm:5,bp:5,kemiri:3,bkering:1'),(LN,'kecap:12,garam:1,dbawang:4,minyak:10')],
 ['Rebus mi setengah matang, tiriskan ~ 4 ~ besar',
  'Tumis bumbu halus, masukkan telur dan orak-arik ~ 4 ~ sedang',
  'Masukkan ayam, sayuran, mi dan kecap, aduk di api besar sampai rata ~ 6 ~ besar'])
R('selatsolo','Selat Solo','U','jateng|western','ld','',0,
 [(UT,'sapi:90:rebus empuk, iris tebal,kentang:60:goreng,buncis:30:rebus,wortel:30:rebus,telur:50:rebus'),('Kuah','kecap:15,bp:3,bombay:15,cuka:3,bkering:1:pala & merica,mentega:5,garam:1,gula:2'),('Pelengkap','selada:15,timun:15,mayo:8:atau mustard')],
 ['Rebus daging sampai empuk, iris; simpan 250 ml kaldunya ~ 60 ~ kecil',
  'Tumis bawang putih dan bombay dengan mentega, tuang kaldu, kecap, cuka, pala, merica, garam dan gula ~ 8 ~ sedang',
  'Masukkan daging, masak sebentar ~ 5 ~ kecil',
  'Tata daging, kentang, sayur rebus dan telur, siram kuah encer, beri selada dan mayones'])
R('brongkos','Brongkos daging','L','jateng','','',0,
 [(UT,'sapi:80:potong dadu,tahu:40,kacmerah:15:rebus'),(BH,'bm:6,bp:4,cmk:4,kemiri:2,kluwek:8:ambil isinya,bkering:1'),(LN,'santan:70,lengkuas:3,rempah:1,gmerah:4,garam:1,minyak:5')],
 ['Rebus daging sampai empuk ~ 50 ~ kecil',
  'Tumis bumbu halus dengan kluwek, lengkuas dan salam sampai harum ~ 6 ~ sedang',
  'Masukkan ke rebusan daging bersama tahu, kacang merah, santan, gula merah dan garam ~ 15 ~ kecil'],
 'Pilih kluwek yang isinya hitam dan tidak pahit.')
R('aykalasan','Ayam goreng Kalasan','L','jateng','','',0,
 [(UT,'ayam:120'),(BH,'bm:5,bp:4,kemiri:2,bkering:1'),(LN,'gmerah:12,rempah:1,lengkuas:3,garam:1,minyak:15')],
 ['Masak ayam dengan bumbu, gula merah, salam, lengkuas, garam dan 250 ml air (atau air kelapa) sampai air habis ~ 35 ~ kecil',
  'Goreng sebentar sampai kulitnya kecokelatan dan manis legit ~ 5 ~ sedang'])
R('osengmercon','Oseng mercon','L','jateng','','',0,
 [(UT,'sapi:90:tetelan atau daging, rebus empuk lalu potong'),(LN,'crw:10,cmk:8,bm:6,bp:4,lengkuas:3,rempah:1,kecap:10,gula:2,garam:1,minyak:8')],
 ['Rebus daging sampai empuk, potong kecil ~ 50 ~ kecil',
  'Tumis bawang, cabai iris, lengkuas dan daun sampai harum ~ 5 ~ sedang',
  'Masukkan daging, kecap, gula dan garam, masak sampai kering ~ 8 ~ sedang'],
 'Sangat pedas; kurangi rawit untuk anak.')
R('tengkleng','Tengkleng kambing','L','jateng','','',0,
 [(UT,'kambing:120:bagian tulang/iga'),(BH,'bm:6,bp:5,kemiri:2,kunyit:2,jahe:2,bkering:1'),(LN,'serai:3,lengkuas:3,rempah:1,santan:30:encer,garam:2,kecap:5,crw:2')],
 ['Rebus kambing, buang air pertama, rebus lagi sampai empuk ~ 60 ~ kecil',
  'Tumis bumbu halus, serai, lengkuas dan daun, masukkan ke rebusan ~ 6 ~ sedang',
  'Tambahkan santan encer, garam, kecap dan rawit, masak 15 menit ~ 15 ~ kecil'])
R('sayurasemjawa','Sayur asem Jawa','V','jateng','','',0,
 [(SY,'kcpj:20,labu:40,jagung:30,kacang:10,nangka:20'),(BH,'bm:4,bp:3,cmk:3,terasi:1'),(LN,'asam:5,gmerah:4,lengkuas:2,rempah:1,garam:1')],
 ['Rebus 300 ml air per porsi dengan bumbu halus, lengkuas dan salam ~ 5 ~ sedang',
  'Masukkan kacang tanah, jagung dan nangka muda, masak sampai empuk ~ 12 ~ sedang',
  'Masukkan labu dan kacang panjang, beri asam, gula merah dan garam ~ 5 ~ sedang'],
 'Versi Jawa lebih manis dan berbumbu halus dibanding sayur asem Sunda.')

# ================= JAWA TIMUR =================
R('rujakcingur','Rujak cingur','U','jatim','l','',0,
 [(UT,'tahu:50:goreng,tempe:40:goreng,lontong:100,kangkung:30:rebus,tauge:25,timun:20,bengkuang:30,nanas:20'),('Bumbu','petis:15,kacang:25:goreng,crw:2,gmerah:6,pisang:15:pisang batu muda (opsional),asam:2,garam:0.5')],
 ['Ulek kacang goreng, rawit, gula merah, garam dan asam, tambahkan petis dan sedikit air ~ 8 ~ ',
  'Potong lontong, tahu, tempe, buah dan sayur rebus ~ 8 ~ ',
  'Aduk semuanya dengan bumbu petis'],
 'Aslinya pakai cingur (moncong sapi); versi rumahan memakai tahu tempe.')
R('lontongbalap','Lontong balap','U','jatim','bl','',0,
 [(UT,'lontong:120,tauge:60,tahu:40:goreng'),('Lentho','kacmerah:20:tumbuk,kelapa:10,bp:2,tepung:5,garam:0.5'),(KU,'bm:4,bp:3,garam:1,kecap:6,petis:6,crw:2'),(LN,'minyak:15')],
 ['Campur kacang merah tumbuk, kelapa, bawang putih, tepung dan garam, goreng pipih jadi lentho ~ 12 ~ sedang',
  'Tumis bawang, tuang 250 ml air per porsi, didihkan, masukkan tauge sebentar ~ 5 ~ sedang',
  'Tata lontong, tahu, lentho, siram kuah dan tauge; beri sambal petis dan kecap'])
R('lontongmie','Lontong mie','U','jatim','b','',0,
 [(UT,'lontong:100,mie:40:mi kuning,tauge:30,tahu:30:goreng'),('Bumbu','petis:12,bp:3,crw:2,gmerah:4,garam:0.5'),(LN,'bm:3:goreng,kecap:5')],
 ['Seduh mi dan tauge di air mendidih ~ 3 ~ besar',
  'Ulek bawang putih dan rawit, campur petis, gula merah dan air panas jadi kuah kental ~ 5 ~ ',
  'Tata lontong, mi, tauge dan tahu, siram kuah petis, beri bawang goreng'])
R('sotomadura','Soto daging Madura','U','jatim','bl','',1,
 [(UT,'sapi:70,tauge:20,telur:30:rebus,kentang:30:goreng'),(BH,'bm:5,bp:5,kunyit:3,jahe:2,kemiri:2,bkering:1'),(BU,'serai:3,lengkuas:2,rempah:1,garam:2'),('Pelengkap','seledri:3,dbawang:4,jnipis:4,crw:2')],
 ['Rebus daging sampai empuk, potong kecil, saring kaldunya ~ 50 ~ kecil',
  'Tumis bumbu kuning dengan serai, lengkuas dan daun sampai harum ~ 6 ~ sedang',
  'Masukkan ke kaldu, beri garam, didihkan ~ 8 ~ sedang',
  'Tata tauge, daging, kentang dan telur, siram kuah, beri seledri dan jeruk nipis'])
R('tahucampur','Tahu campur','U','jatim','ld','',0,
 [(UT,'tahu:60:goreng,lontong:80,mie:25,tauge:25,selada:15,sapi:40:tetelan, rebus'),('Perkedel singkong','singkong:40:parut,bp:1,garam:0.5'),(KU,'bp:3,bm:3,kunyit:1,serai:2,garam:1'),('Bumbu','petis:12,crw:2,jnipis:3'),(LN,'minyak:15')],
 ['Rebus tetelan sampai empuk, bumbui jadi kuah kuning ~ 40 ~ kecil',
  'Campur singkong parut dengan bawang putih dan garam, goreng jadi perkedel ~ 10 ~ sedang',
  'Ulek rawit dan petis di piring, encerkan sedikit kuah ~ 2 ~ ',
  'Tata lontong, tahu, perkedel, mi, tauge dan selada di atas petis, siram kuah panas'])
R('tahutelor','Tahu telor Surabaya','U','jatim','ld','',0,
 [(UT,'tahu:80:potong dadu,telur:60,tauge:25,lontong:80'),('Bumbu','kacang:25:goreng,petis:10,bp:2,crw:2,kecap:8'),(LN,'minyak:15,dbawang:4')],
 ['Kocok telur dengan tahu dadu dan daun bawang, goreng seperti dadar tebal ~ 8 ~ sedang',
  'Ulek kacang, bawang putih dan rawit, tambah petis, kecap dan air hangat ~ 6 ~ ',
  'Sajikan tahu telor dengan lontong dan tauge, siram bumbu kacang'])
R('segosambel','Sego sambel teri','U','jatim','ld','',1,
 [(UT,'teri:20,telur:50:dadar atau ceplok,tempe:30:goreng'),(SB,'cmk:10,crw:4,tomat:30,bm:5,bp:2,terasi:1,gula:2,garam:1'),(LN,'minyak:15')],
 ['Goreng teri, tempe dan telur ~ 12 ~ sedang',
  'Goreng sebentar cabai, tomat dan bawang, ulek dengan terasi, gula dan garam ~ 8 ~ sedang',
  'Sajikan nasi panas dengan sambal pedas, teri, tempe dan telur'])
R('krengsengan','Krengsengan daging','L','jatim','','',0,
 [(UT,'sapi:90:iris tipis'),(BH,'bm:6,bp:4,cmk:5,kemiri:1'),(LN,'petis:8,kecap:12,tomat:20,lengkuas:2,rempah:1,gula:2,garam:1,minyak:6')],
 ['Tumis bumbu halus, lengkuas dan salam sampai harum ~ 5 ~ sedang',
  'Masukkan daging, aduk sampai berubah warna ~ 4 ~ sedang',
  'Tambahkan petis, kecap, tomat, gula, garam dan 200 ml air, masak sampai empuk dan kuah mengental ~ 35 ~ kecil'])
R('bebekhitam','Bebek goreng bumbu hitam','L','jatim','','',0,
 [(UT,'bebek:140'),('Bumbu ungkep','bm:5,bp:4,kunyit:2,jahe:2,lengkuas:3,serai:3,rempah:1,garam:2'),('Bumbu hitam','bm:8,bp:4,cmk:3,minyak:15')],
 ['Ungkep bebek dengan bumbu dan 400 ml air sampai empuk (presto 30 menit) ~ 60 ~ kecil',
  'Goreng bebek sampai kering ~ 12 ~ sedang',
  'Goreng bawang merah dan putih sampai sangat gelap, ulek dengan cabai jadi bumbu hitam berminyak ~ 8 ~ sedang',
  'Sajikan bebek dengan bumbu hitam dan sambal'],
 'Bisa diganti ayam kampung.')
R('aygeprek','Ayam geprek sambal bawang','L','jatim|indo','','a',0,
 [(UT,'dada:110'),('Tepung','tepung:30,maizena:5,bp:2,garam:1,bkering:0.5'),(SB,'crw:6,bp:6,garam:1,minyak:15:panas'),(LN,'minyak:30')],
 ['Lumuri ayam dengan bawang putih, garam dan merica, celup air es lalu gulingkan di tepung ~ 10 ~ ',
  'Goreng sampai kering keemasan (atau air fryer 18 menit 190°C) ~ 15 ~ sedang',
  'Ulek kasar rawit, bawang putih dan garam, siram minyak panas ~ 4 ~ ',
  'Geprek ayam dengan ulekan di atas sambal'])
R('aylodho','Ayam lodho','L','jatim','','',0,
 [(UT,'ayam:120:bakar sebentar'),(BH,'bm:6,bp:4,cmk:6,kemiri:2,kunyit:3,jahe:2,lengkuas:3,bkering:1'),(LN,'santan:80,serai:3,rempah:1,crw:5:utuh,garam:1,gula:1,minyak:5')],
 ['Bakar ayam sebentar sampai harum ~ 10 ~ sedang',
  'Tumis bumbu halus, serai dan daun sampai matang ~ 6 ~ sedang',
  'Masukkan ayam, santan, rawit utuh, garam dan gula, masak sampai ayam empuk dan kuah kental ~ 30 ~ kecil'])
R('sateklopo','Sate klopo','L','jatim','','',0,
 [(UT,'sapi:90:potong dadu'),('Bumbu','bm:5,bp:4,bkering:1,gmerah:5,garam:1,kecap:5'),('Balutan','kelapa:30:parut kasar'),(SB,'kacang:20,crw:2,kecap:6')],
 ['Haluskan bumbu, lumuri daging, diamkan 30 menit ~ 30 ~ ',
  'Tusuk daging, gulingkan di kelapa parut sampai tertutup ~ 8 ~ ',
  'Bakar sampai kelapa kecokelatan dan daging matang ~ 12 ~ sedang',
  'Sajikan dengan bumbu kacang'])
