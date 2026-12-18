# Batch 9: Sehat, Buah, MPASI, new regional styles (Betawi, Bali/Lombok, Medan/Batak, Palembang, Aceh, Banjar)
from recipes import R
from recipes4 import B, TX69
UT='Bahan utama'; BH='Bumbu halus'; BU='Bumbu cemplung'; SY='Sayuran'; LN='Lainnya'; SB='Sambal'; KU='Kuah'; LMK='Lemak tambahan'

# ================= SEHAT / RINGAN =================
R('overnightoats','Overnight oats','U','sehat','b','',0,
 [(UT,'oat:45,susu:120,yogurt:40,madu:6'),('Topping','pisang:50,kacang:5:atau chia')],
 ['Campur oat, susu, yogurt dan madu dalam wadah tertutup ~ 3 ~ ',
  'Simpan di kulkas semalaman (minimal 4 jam) ~ 240 ~ ',
  'Beri potongan pisang dan kacang sebelum disajikan'])
R('oatgurih','Oat gurih ayam','U','sehat','b','',0,
 [(UT,'oat:40,dada:40:cincang,telur:30,wortel:15,dbawang:3'),(LN,'bp:2,jahe:1,garam:0.5,kecapasin:2,minyak:3')],
 ['Tumis bawang putih dan jahe, masukkan ayam cincang ~ 4 ~ sedang',
  'Tuang 250 ml air, masukkan oat dan wortel, masak sambil diaduk sampai kental ~ 6 ~ kecil',
  'Masukkan telur kocok sambil diaduk, bumbui, taburi daun bawang ~ 2 ~ '])
R('yogurtgranola','Yogurt granola buah','U','sehat','b','',0,
 [(UT,'yogurt:120,granola:30,mangga:40,pisang:40,madu:5')],
 ['Tuang yogurt ke mangkuk, beri granola, potongan buah dan madu'])
R('smoothiebowl','Smoothie bowl','U','sehat','b','b',0,
 [(UT,'pisang:80:bekukan dulu,mangga:60,yogurt:60,susu:40'),('Topping','granola:15,buahnaga:30')],
 ['Blender pisang beku, mangga, yogurt dan susu sampai kental ~ 3 ~ ',
  'Tuang ke mangkuk, beri granola dan potongan buah'])
R('saladayam','Salad ayam panggang','U','sehat','l','',0,
 [(UT,'dada:100,selada:50,tomat:40,timun:40,jagung:30:rebus,telur:30:rebus'),('Dressing','jnipis:5:atau lemon,madu:4,minyak:6,garam:0.5,bkering:0.3')],
 ['Bumbui dada ayam dengan garam dan merica, panggang sampai matang, iris ~ 15 ~ sedang',
  'Potong sayuran, campur jagung dan telur ~ 6 ~ ',
  'Kocok dressing, aduk dengan salad, tata ayam di atasnya'])
R('chickenwrap','Chicken wrap gandum','U','sehat|western','l','',0,
 [(UT,'tortila:60,dada:80:panggang iris,selada:25,tomat:25,timun:20'),(LN,'yogurt:15:atau mayones,bkering:0.3,garam:0.5,minyak:3')],
 ['Panggang ayam berbumbu garam dan merica, iris memanjang ~ 12 ~ sedang',
  'Hangatkan tortila di teflon ~ 1 ~ ',
  'Oles yogurt, tata sayuran dan ayam, gulung rapat dan potong dua'])
R('sandwichtuna','Sandwich tuna gandum','U','sehat','bl','',0,
 [(UT,'roti:60:roti gandum,tuna:50,yogurt:15:atau mayones,timun:20,selada:15,tomat:20,bombay:5')],
 ['Campur tuna, yogurt dan bombay cincang ~ 3 ~ ',
  'Tata di antara roti bersama selada, tomat dan timun, potong'])
R('ricebowlayam','Rice bowl nasi merah ayam','U','sehat','ld','r',0,
 [(UT,'berasmerah:60,dada:90,brokoli:50,wortel:30,telur:50:rebus'),(LN,'kecapasin:4,bp:2,jahe:1,madu:3,wijen:1,minyak:3')],
 ['Masak beras merah dengan air sedikit lebih banyak dari beras putih ~ 40 ~ ',
  'Panggang ayam yang dibumbui kecap asin, bawang putih, jahe dan madu ~ 15 ~ sedang',
  'Kukus brokoli dan wortel ~ 6 ~ sedang',
  'Tata nasi, ayam iris, sayur dan telur, taburi wijen'])
R('suplabukuning','Sup labu kuning','U','sehat','ld','b',0,
 [(UT,'labuk:150,kentang:40,bombay:20'),(LN,'bp:3,susu:50,mentega:5,garam:1,bkering:0.3')],
 ['Tumis bombay dan bawang putih dengan mentega ~ 3 ~ sedang',
  'Masukkan labu, kentang dan 250 ml air, masak sampai empuk ~ 15 ~ sedang',
  'Blender sampai halus, kembalikan ke panci, tambahkan susu, garam dan merica ~ 5 ~ kecil'])
R('supbeningayam','Sup sayur bening ayam','U','sehat','ld','',1,
 [(UT,'dada:60:dadu,wortel:30,brokoli:40,jagung:30,tomat:20'),(LN,'bp:3,jahe:2,garam:1,bkering:0.3,dbawang:3')],
 ['Didihkan 350 ml air dengan bawang putih geprek dan jahe ~ 4 ~ sedang',
  'Masukkan ayam, wortel dan jagung, masak 10 menit ~ 10 ~ sedang',
  'Masukkan brokoli dan tomat, bumbui garam dan merica ~ 4 ~ sedang'])
R('salmonlemon','Salmon panggang lemon','L','sehat','','o|a',0,
 [(UT,'salmon:110'),(LN,'lemon:10:iris & peras,bp:2,garam:0.5,bkering:0.3,minyak:4,seledri:2')],
 ['Lumuri salmon dengan minyak, bawang putih, garam, merica dan perasan lemon ~ 5 ~ ',
  'Panggang di oven/air fryer 200°C atau wajan sampai matang ~ 12 ~ '])
R('kembungpanggang','Ikan kembung panggang','L','sehat','','',0,
 [(UT,'kembung:140'),(LN,'bp:3,kunyit:2,jnipis:4,garam:1,minyak:4'),(SB,'tomat:25,crw:2,bm:3,jnipis:2')],
 ['Lumuri ikan dengan bawang putih, kunyit, jeruk nipis dan garam ~ 10 ~ ',
  'Panggang di teflon atau panggangan sampai matang ~ 14 ~ sedang',
  'Sajikan dengan sambal tomat segar'],
 'Murah dan tinggi omega-3.')
R('aykukusjahe','Ayam kukus jahe','L','sehat','','s',0,
 [(UT,'dada:110'),(LN,'jahe:6:iris korek,bp:3,kecapasin:5,dbawang:4,minyak:3,jamur:20')],
 ['Lumuri ayam dengan kecap asin, bawang putih dan minyak ~ 10 ~ ',
  'Tata di piring tahan panas dengan jahe dan jamur ~ 3 ~ ',
  'Kukus sampai matang ~ 25 ~ sedang',
  'Taburi daun bawang'])
R('tahukukus','Tahu kukus sayur','L','sehat','','s',0,
 [(UT,'tahu:100:hancurkan,telur:30,wortel:20:parut,dbawang:4'),(LN,'bp:2,garam:0.5,bkering:0.3,kecapasin:2')],
 ['Campur tahu hancur, telur, wortel, daun bawang dan bumbu ~ 5 ~ ',
  'Tuang ke wadah tahan panas, ratakan ~ 2 ~ ',
  'Kukus sampai padat ~ 20 ~ sedang'])
R('telursayurkukus','Telur rebus & sayur kukus','L','sehat','b','',0,
 [(UT,'telur:100,brokoli:50,wortel:40,jagung:40'),(LN,'garam:0.5,bkering:0.3,minyak:3')],
 ['Rebus telur 9 menit, rendam air dingin dan kupas ~ 12 ~ sedang',
  'Kukus brokoli, wortel dan jagung sampai empuk tapi renyah ~ 8 ~ sedang',
  'Beri sedikit garam, merica dan minyak'])
R('tumistahubrokoli','Tumis tahu brokoli','V','sehat|chindo','','',0,
 [(SY,'brokoli:80,tahu:50:dadu,wortel:20'),(LN,'bp:3,stiram:4,garam:0.3,maizena:2,minyak:4')],
 ['Tumis bawang putih, masukkan wortel dan tahu ~ 3 ~ sedang',
  'Masukkan brokoli, saus tiram dan sedikit air, aduk sampai brokoli hijau cerah ~ 4 ~ besar',
  'Kentalkan dengan maizena ~ 1 ~ '])

# ================= BUAH =================
R('jusjambu','Jus jambu','U','buah','fk','b',0,[(UT,'jambu:120,gula:5')],['Blender jambu dengan 100 ml air dan gula, saring bila suka, beri es'])
R('jusmangga','Jus mangga','U','buah','fk','b',0,[(UT,'mangga:130,susu:30:opsional,gula:3')],['Blender mangga dengan air, susu dan gula sampai halus, beri es'])
R('jussemangka','Jus semangka','U','buah','fk','b',0,[(UT,'semangka:200,jnipis:2')],['Blender semangka tanpa air, beri sedikit perasan jeruk nipis dan es'])
R('rujakserut','Rujak serut','U','buah|indo','fs','',0,
 [(UT,'bengkuang:50,mangga:40:mangga muda,nanas:40,timun:30,jambu:30'),('Kuah','gmerah:15,asam:2,crw:1,garam:0.5')],
 ['Serut semua buah ~ 8 ~ ','Ulek gula merah, asam, rawit dan garam dengan sedikit air ~ 4 ~ ','Aduk buah dengan kuah, dinginkan'])
R('asinanbuah','Asinan buah','U','buah|sunda','fk','',0,
 [(UT,'bengkuang:50,nanas:40,mangga:40,jambu:30,salak:30'),('Kuah','gula:15,cuka:5,cmk:3,garam:0.5')],
 ['Potong buah kecil-kecil ~ 8 ~ ','Rebus 150 ml air dengan gula, cabai halus dan garam, dinginkan, beri cuka ~ 6 ~ sedang','Rendam buah di kuah, dinginkan di kulkas minimal 1 jam ~ 60 ~ '])

# ================= MPASI =================
B('mp_ayambrokoli','Bubur ayam brokoli','b6|b9','m',
  [('Bahan','beras:15,dada:30:cincang,brokoli:20'),(LMK,'butter:4')],
  ['Masak beras dengan 200 ml air sampai jadi bubur ~ 25 ~ kecil','Masukkan ayam dan brokoli, masak sampai empuk ~ 10 ~ kecil',TX69+' ~ 3 ~ ','Tambahkan butter'],
  'Tanpa garam dan gula.')
B('mp_kakapbayam','Bubur ikan kakap bayam','b6|b9','m',
  [('Bahan','beras:15,kakap:30,bayam:15'),(LMK,'santan:10')],
  ['Kukus kakap, periksa dan buang duri ~ 10 ~ sedang','Masak beras jadi bubur, masukkan ikan dan bayam ~ 25 ~ kecil',TX69+' ~ 3 ~ ','Tambahkan santan, didihkan sebentar'],
  'Tanpa garam dan gula.')
B('mp_kentangtelur','Bubur kentang telur','b6','m',
  [('Bahan','kentang:50,telur:25:kuning telur matang,susu:20:ASI atau susu formula'),(LMK,'butter:4')],
  ['Kukus kentang sampai sangat empuk ~ 15 ~ sedang','Rebus telur sampai matang sempurna, ambil kuningnya ~ 10 ~ sedang','Haluskan kentang dan kuning telur dengan ASI/susu formula dan butter ~ 3 ~ '],
  'Beri telur sejak awal MPASI untuk mengenalkan alergen, perhatikan reaksi.')
B('mp_hatisapi','Bubur hati sapi wortel','b6|b9','m',
  [('Bahan','beras:15,hatisapi:25,wortel:25'),(LMK,'minyak:4')],
  ['Rebus hati sapi sampai matang sempurna, cincang ~ 15 ~ sedang','Masak beras jadi bubur bersama wortel ~ 25 ~ kecil','Masukkan hati. '+TX69+' ~ 4 ~ ','Tambahkan minyak'],
  'Hati sapi sangat tinggi zat besi; cukup 1–2 kali seminggu.')
B('mp_ubioranye','Puree ubi oranye','b6|b9','s',
  [('Bahan','ubi:60:ubi oranye/cilembu'),(LMK,'butter:3')],
  ['Kukus ubi sampai sangat lembut ~ 20 ~ sedang','Haluskan dengan sedikit air atau ASI, tambahkan butter ~ 3 ~ '])
B('mp_timkembung','Nasi tim ikan kembung sayur','b9','m',
  [('Bahan','beras:20,kembung:30,wortel:20,bayam:10'),(LMK,'minyak:4')],
  ['Kukus kembung, buang semua duri dengan teliti, suwir ~ 12 ~ sedang','Tim beras dengan 150 ml air sampai lembek ~ 30 ~ kecil','Masukkan ikan dan sayuran cincang, masak 5 menit ~ 5 ~ kecil','Lumat kasar, tambahkan minyak'],
  'Kembung tinggi omega-3 dan murah.')
B('mp_timhatilabu','Nasi tim hati ayam labu','b9','m',
  [('Bahan','beras:20,ati:25,labuk:30'),(LMK,'santan:10')],
  ['Rebus hati ayam sampai matang, cincang halus ~ 12 ~ sedang','Tim beras dengan labu sampai lembek ~ 30 ~ kecil','Masukkan hati dan santan, aduk, lumat kasar ~ 3 ~ kecil'])
B('mp_bolanasi','Bola-bola nasi ayam','b9|b12','m',
  [('Bahan','beras:20:nasi lembek,dada:25:cincang,wortel:15:parut,keju:5'),(LMK,'butter:3')],
  ['Masak ayam cincang dan wortel sampai matang ~ 8 ~ sedang','Campur dengan nasi lembek, keju dan butter ~ 3 ~ ','Bulatkan kecil seukuran genggaman bayi, kukus 5 menit ~ 8 ~ sedang'],
  'Finger food untuk latihan makan sendiri.')
B('mp_omeletbayi','Omelet sayur bayi','b9|b12','m',
  [('Bahan','telur:40,bayam:10:cincang,wortel:10:parut,keju:5'),(LMK,'butter:3')],
  ['Kocok telur dengan sayuran dan keju ~ 2 ~ ','Masak di teflon dengan butter, api kecil, sampai matang sempurna ~ 6 ~ kecil','Potong stik untuk finger food'])
B('mp_tahuisiayam','Tahu kukus isi ayam','b9|b12','m',
  [('Bahan','tahu:40,dada:20:cincang halus,wortel:10:parut'),(LMK,'minyak:3')],
  ['Keruk sedikit tengah tahu, campur kerukan dengan ayam dan wortel ~ 5 ~ ','Isikan kembali ke tahu ~ 3 ~ ','Kukus sampai ayam matang ~ 15 ~ sedang','Potong kecil, beri sedikit minyak'])
B('mp_nuggetkukus','Nugget ayam kukus','b9|b12','s',
  [('Bahan','dada:40,wortel:15,tepung:8,telur:10,keju:5')],
  ['Haluskan ayam dengan wortel, telur, tepung dan keju ~ 5 ~ ','Ratakan di loyang kecil, kukus sampai matang ~ 20 ~ sedang','Dinginkan, potong stik; bisa dipanggang sebentar tanpa minyak banyak ~ 5 ~ '],
  'Tanpa garam untuk di bawah 1 tahun. Simpan beku, kukus ulang saat akan diberikan.')
B('mp_pudinglabu','Puding labu','b9|b12','s',
  [('Bahan','labuk:50,susu:60:ASI atau susu formula/UHT 1 th+,agar:0.5')],
  ['Kukus labu, haluskan dengan susu ~ 15 ~ sedang','Masak bersama agar-agar sambil diaduk sampai mendidih ~ 5 ~ kecil','Tuang ke cetakan, dinginkan ~ 60 ~ '])
B('mp_baksosayur','Bakso ayam sayur kuah','b12','m',
  [('Bahan','dada:35:giling,tapioka:5,wortel:20,sawi:15,beras:20:nasi lembek'),(LMK,'minyak:3')],
  ['Campur ayam giling dan tapioka, bentuk bulatan kecil ~ 6 ~ ','Rebus di 250 ml air sampai mengapung, masukkan wortel dan sawi ~ 12 ~ sedang','Potong bakso kecil-kecil, sajikan dengan nasi lembek'],
  'Ambil sebelum dibumbui untuk keluarga; garam sangat sedikit untuk 1 th+.')
B('mp_supjagung','Sup jagung ayam','b12','m',
  [('Bahan','jagung:40:pipil, blender kasar,dada:25:cincang,wortel:15,telur:15,beras:20:nasi lembek'),(LMK,'butter:3')],
  ['Rebus jagung, ayam dan wortel sampai empuk ~ 15 ~ sedang','Masukkan telur kocok sambil diaduk ~ 2 ~ kecil','Sajikan dengan nasi lembek, tambahkan butter'])
B('mp_migoreng','Mi goreng sayur lembut','b12','m',
  [('Bahan','mie:25:rebus sampai sangat lembut, potong pendek,dada:20:cincang,wortel:15,sawi:15,telur:15'),(LMK,'butter:4')],
  ['Rebus mi sampai lembut, potong pendek ~ 6 ~ sedang','Tumis ayam dan sayuran dengan butter, masukkan telur orak-arik ~ 6 ~ kecil','Aduk dengan mi, beri sedikit kecap manis untuk 1 th+ (opsional) ~ 2 ~ '])
B('mp_sotobening','Nasi soto ayam bening','b12','m',
  [('Bahan','beras:25:nasi lembek,dada:30:suwir,tauge:10:cincang,wortel:15,kentang:20'),(LMK,'minyak:3')],
  ['Ambil kuah dan ayam soto keluarga sebelum diberi garam dan sambal ~ 2 ~ ','Rebus kentang, wortel dan tauge cincang di kuah sampai empuk ~ 10 ~ sedang','Sajikan dengan nasi lembek dan ayam suwir'],
  'Berbagi dengan menu soto keluarga.')
B('mp_pepesikan','Pepes ikan lembut','b12','m',
  [('Bahan','dori:40,tahu:20,telur:10,kemangi:1,tomat:10'),(LMK,'santan:10')],
  ['Hancurkan ikan dan tahu, campur telur, santan, tomat dan kemangi ~ 5 ~ ','Bungkus daun pisang, kukus sampai padat ~ 20 ~ sedang','Periksa duri sekali lagi sebelum diberikan'])
B('mp_telurkukus','Telur kukus','b12','m',
  [('Bahan','telur:50,susu:30,wortel:10:parut halus'),(LMK,'butter:2')],
  ['Kocok telur dengan susu dan wortel, saring ~ 3 ~ ','Kukus api kecil dalam mangkuk tertutup sampai set lembut ~ 12 ~ kecil'])
B('mp_pancakelabu','Pancake labu','b9|b12','s',
  [('Bahan','labuk:40:kukus haluskan,tepung:15,telur:20,susu:15'),(LMK,'butter:3')],
  ['Campur labu, tepung, telur dan susu jadi adonan kental ~ 3 ~ ','Masak sesendok demi sesendok di teflon dengan butter, api kecil ~ 8 ~ kecil','Potong stik untuk finger food'])

# ================= BETAWI =================
R('sotobetawi','Soto Betawi','U','betawi','ld','',1,
 [(UT,'sapi:70,kentang:40:goreng,tomat:20'),(BH,'bm:5,bp:4,kemiri:2,jahe:2,bkering:1'),(KU,'santan:50,susu:50,serai:3,rempah:1,kayumanis:0.3,garam:2'),('Pelengkap','dbawang:4,emping:5,jnipis:4,crw:2')],
 ['Rebus daging sampai empuk, potong; saring kaldunya ~ 50 ~ kecil',
  'Tumis bumbu halus, serai, salam dan kayu manis sampai harum ~ 5 ~ sedang',
  'Masukkan ke kaldu, tambahkan santan dan susu, aduk sampai mendidih ~ 8 ~ kecil',
  'Sajikan dengan daging, kentang, tomat, daun bawang, emping dan jeruk nipis'])
R('ketupatbetawi','Ketupat sayur Betawi','U','betawi','b','',0,
 [(UT,'lontong:150:ketupat,labu:50,kcpj:20,tahu:30'),(BH,'bm:5,bp:4,kemiri:2,kunyit:1,cmk:4'),(KU,'santan:70,rempah:1,lengkuas:2,garam:2'),('Pelengkap','telur:50:semur atau rebus,kerupuk:5,bm:2:goreng')],
 ['Tumis bumbu halus dengan salam dan lengkuas ~ 5 ~ sedang',
  'Tuang air, masukkan labu, kacang panjang dan tahu, masak sampai empuk ~ 10 ~ sedang',
  'Masukkan santan dan garam, aduk sampai mendidih ~ 5 ~ kecil',
  'Siramkan ke ketupat, beri telur, bawang goreng dan kerupuk'])
R('laksabetawi','Laksa Betawi','U','betawi','ld','',0,
 [(UT,'bihun:30,ayam:60:rebus suwir,udang:20:ebi atau udang,tauge:30,telur:50:rebus,lontong:80'),(BH,'bm:5,bp:4,kemiri:2,kunyit:2,jahe:1,bkering:1'),(KU,'santan:80,serai:3,rempah:1,garam:2'),('Pelengkap','kemangi:3,dbawang:3,bm:2:goreng')],
 ['Rebus ayam, suwir, simpan kaldunya ~ 30 ~ sedang',
  'Tumis bumbu halus, serai dan salam, masukkan udang/ebi ~ 6 ~ sedang',
  'Tuang kaldu dan santan, beri garam, aduk sampai mendidih ~ 8 ~ kecil',
  'Tata lontong, bihun, tauge, ayam dan telur, siram kuah, beri kemangi'])
R('gabuspucung','Gabus pucung','L','betawi','','',0,
 [(UT,'gabus:130:atau lele/nila, goreng sebentar'),(BH,'kluwek:12,bm:5,bp:4,kemiri:2,kunyit:2,jahe:2,lengkuas:2,cmk:4'),(LN,'serai:3,rempah:1,asam:2,garam:1,gula:2,minyak:5')],
 ['Goreng ikan setengah kering ~ 10 ~ sedang',
  'Tumis bumbu halus berkluwek, serai dan daun sampai harum ~ 6 ~ sedang',
  'Tuang 250 ml air, asam, garam dan gula, didihkan ~ 5 ~ sedang',
  'Masukkan ikan, masak sampai kuah hitam meresap ~ 10 ~ kecil'])
R('semurjengkol','Semur jengkol','L','betawi','','',0,
 [(UT,'jengkol:100:rebus 2–3 kali buang air,tahu:30'),(BH,'bm:6,bp:4,kemiri:2,bkering:1'),(LN,'kecap:15,gmerah:5,rempah:1,lengkuas:2,kayumanis:0.3,garam:1,minyak:5')],
 ['Rebus jengkol beberapa kali dengan air baru sampai empuk dan baunya berkurang, geprek ~ 60 ~ sedang',
  'Tumis bumbu halus, salam, lengkuas dan kayu manis ~ 5 ~ sedang',
  'Masukkan jengkol, tahu, kecap, gula merah, garam dan 200 ml air, masak sampai kental ~ 25 ~ kecil'],
 'Jangan terlalu sering; minum air yang cukup.')
R('sayurbesan','Sayur besan','V','betawi','','',0,
 [(SY,'rebung:60:rebus buang airnya,kentang:30'),(BH,'bm:4,bp:3,kemiri:1,kunyit:1,cmk:3'),(LN,'santan:60,udang:15:ebi atau udang kecil,rempah:1,lengkuas:2,garam:1,gula:1')],
 ['Tumis bumbu halus, salam, lengkuas dan ebi ~ 5 ~ sedang',
  'Masukkan rebung, kentang dan 150 ml air, masak sampai empuk ~ 12 ~ sedang',
  'Tuang santan, garam dan gula, aduk sampai mendidih ~ 5 ~ kecil'])
R('asinanbetawi','Asinan Betawi','V','betawi','','',0,
 [(SY,'kol:30,tauge:30,timun:30,selada:15,tahu:30:potong'),('Kuah','kacang:20:goreng,cmk:4,cuka:5,gmerah:8,garam:0.5'),('Pelengkap','kerupuk:5,kacang:10:goreng')],
 ['Potong sayuran dan tahu ~ 8 ~ ',
  'Ulek kacang, cabai, gula merah dan garam, encerkan dengan air dan cuka ~ 6 ~ ',
  'Siram sayuran dengan kuah, beri kerupuk dan kacang'])
R('keraktelor','Kerak telor','U','betawi','s','',0,
 [(UT,'ketan:40:rendam 4 jam,telur:55,kelapa:15:sangrai,udang:5:ebi sangrai'),(LN,'bm:4:goreng,bkering:0.5,garam:0.5,gula:1')],
 ['Masak ketan dengan sedikit air di wajan kecil sampai setengah matang ~ 10 ~ kecil',
  'Tuang telur kocok dan sebagian kelapa sangrai, ratakan ~ 2 ~ ',
  'Tutup, lalu balik wajan menghadap api sampai kering dan kerak ~ 6 ~ sedang',
  'Taburi sisa kelapa sangrai, ebi, bawang goreng, garam dan gula'])

# ================= BALI / LOMBOK =================
R('aybetutu','Ayam betutu','L','bali','','',0,
 [(UT,'ayam:130'),(BH,'bm:8,bp:6,cmk:6,crw:3,kunyit:4,jahe:3,lengkuas:4,kencur:3,kemiri:3,bkering:1,terasi:1'),(LN,'serai:4,rempah:1:daun jeruk & salam,garam:1,minyak:8')],
 ['Tumis base genep (bumbu halus) sampai matang ~ 8 ~ sedang',
  'Lumuri ayam dengan sebagian bumbu, isi sisanya ke dalam ayam ~ 5 ~ ',
  'Masak ayam dengan 300 ml air, serai dan daun sampai empuk dan kuah kental ~ 45 ~ kecil',
  'Panggang sebentar agar harum (opsional) ~ 10 ~ sedang'])
R('satelilit','Sate lilit ikan','L','bali','','',0,
 [(UT,'tenggiri:100,kelapa:20'),(BH,'bm:5,bp:3,cmk:4,kunyit:2,jahe:1,lengkuas:2,kencur:1,terasi:1'),(LN,'rempah:1:daun jeruk iris,gmerah:3,garam:1,serai:15:batang untuk tusuk')],
 ['Campur ikan giling, kelapa parut, bumbu halus, daun jeruk, gula merah dan garam ~ 6 ~ ',
  'Lilitkan pada batang serai atau tusuk sate pipih ~ 10 ~ ',
  'Bakar sambil dibolak-balik sampai matang ~ 12 ~ sedang'])
R('ikanmatah','Ikan bakar sambal matah','L','bali','','',0,
 [(UT,'kakap:130:atau nila'),('Olesan','bp:2,kunyit:1,jnipis:3,garam:1,minyak:4'),('Sambal matah','bm:12,crw:4,serai:6:iris tipis,rempah:1:daun jeruk iris,jnipis:4,terasi:0.5:bakar,garam:0.5,minyak:12:panas')],
 ['Lumuri ikan dengan olesan, diamkan 15 menit ~ 15 ~ ',
  'Bakar sampai matang ~ 15 ~ sedang',
  'Iris tipis bawang merah, rawit, serai dan daun jeruk, aduk dengan terasi, garam, jeruk nipis dan siram minyak panas ~ 8 ~ ',
  'Siram sambal matah ke ikan'])
R('aytaliwang','Ayam taliwang','L','bali','','',0,
 [(UT,'ayam:130:ayam kampung muda, bakar'),(BH,'cmk:12,crw:4,bm:6,bp:4,kencur:2,terasi:1,tomat:20'),(LN,'gmerah:4,garam:1,minyak:10,jnipis:3')],
 ['Bakar ayam setengah matang ~ 15 ~ sedang',
  'Tumis bumbu halus dengan gula merah dan garam sampai matang ~ 8 ~ sedang',
  'Lumuri ayam dengan bumbu, bakar lagi sampai matang dan bumbu meresap ~ 12 ~ sedang'],
 'Dari Lombok; sangat pedas.')
R('lawar','Lawar sayur ayam','V','bali','','',0,
 [(SY,'kcpj:60:rebus iris halus,kelapa:30:sangrai,dada:30:rebus cincang'),(BH,'bm:5,bp:3,cmk:3,crw:2,kencur:2,kunyit:1,terasi:1,lengkuas:2'),(LN,'jnipis:3,garam:1,minyak:5,bm:3:goreng')],
 ['Rebus kacang panjang, iris halus ~ 6 ~ besar',
  'Tumis bumbu halus sampai matang ~ 6 ~ sedang',
  'Aduk kacang panjang, kelapa sangrai, ayam dan bumbu, beri jeruk nipis dan bawang goreng'])
R('plecing','Plecing kangkung','V','bali','','',0,
 [(SY,'kangkung:100,tauge:20,kcpj:20'),(SB,'tomat:30,crw:4,cmk:3,terasi:1,jnipis:3,garam:0.5,gula:1'),(LN,'kacang:10:goreng')],
 ['Rebus kangkung, tauge dan kacang panjang sebentar, tiriskan ~ 4 ~ besar',
  'Ulek tomat, cabai, terasi bakar, garam, gula dan jeruk nipis ~ 5 ~ ',
  'Siram sambal ke sayuran, taburi kacang goreng'])

# ================= MEDAN / BATAK =================
R('sotomedan','Soto Medan','U','medan','bl','',1,
 [(UT,'ayam:80,kentang:40:perkedel atau goreng,tauge:20'),(BH,'bm:5,bp:4,kunyit:2,jahe:2,lengkuas:2,kemiri:2,bkering:1'),(KU,'santan:70,serai:3,rempah:1,kayumanis:0.3,garam:2'),('Pelengkap','dbawang:3,seledri:3,jnipis:3,kerupuk:5')],
 ['Rebus ayam, suwir, simpan kaldunya ~ 30 ~ sedang',
  'Tumis bumbu halus dengan serai, daun dan kayu manis sampai harum ~ 6 ~ sedang',
  'Masukkan ke kaldu, tuang santan, beri garam, aduk sampai mendidih ~ 8 ~ kecil',
  'Sajikan dengan ayam, tauge, kentang, daun bawang dan jeruk nipis'])
R('lontongmedan','Lontong Medan','U','medan','b','',0,
 [(UT,'lontong:130,labu:40,kcpj:20,telur:50:balado,teri:10:kacang teri goreng'),(BH,'bm:5,bp:4,cmk:5,kunyit:2,kemiri:2'),(KU,'santan:70,rempah:1,lengkuas:2,garam:2'),('Pelengkap','kerupuk:5,kelapa:8:serundeng')],
 ['Masak sayur labu dan kacang panjang dengan bumbu halus dan santan ~ 15 ~ kecil',
  'Siapkan telur balado dan teri goreng ~ 12 ~ sedang',
  'Sajikan lontong dengan sayur, telur, teri, serundeng dan kerupuk'])
R('miegomak','Mie gomak','U','medan','ld','',0,
 [(UT,'pasta:70:mi lidi atau spageti,sawi:30,telur:30'),(BH,'bm:5,bp:4,cmk:4,kunyit:2,jahe:1,kemiri:2,andaliman:1'),(KU,'santan:60,serai:3,rempah:1,garam:1,minyak:5')],
 ['Rebus mi atau spageti sampai matang ~ 10 ~ besar',
  'Tumis bumbu halus berandaliman sampai harum ~ 6 ~ sedang',
  'Tuang 200 ml air dan santan, masukkan sawi dan garam ~ 6 ~ kecil',
  'Siram ke mi, beri telur rebus'],
 'Andaliman memberi rasa getir khas Batak; bisa diganti merica.')
R('arsik','Arsik ikan mas','L','medan','','',0,
 [(UT,'ikanmas:150,kcpj:20'),(BH,'bm:6,bp:4,kunyit:4,jahe:2,lengkuas:2,kemiri:2,cmk:3,andaliman:2'),(LN,'asam:3,serai:3,garam:1,dbawang:4')],
 ['Tata ikan di panci, lumuri bumbu halus ~ 5 ~ ',
  'Tambahkan 200 ml air, serai, asam dan garam ~ 2 ~ ',
  'Masak tertutup di api kecil tanpa diaduk sampai kuah hampir kering, tambahkan kacang panjang ~ 30 ~ kecil'])
R('kariayammedan','Kari ayam Medan','L','medan','','',0,
 [(UT,'ayam:120,kentang:50'),(BH,'bm:6,bp:4,cmk:5,kunyit:3,jahe:2,kemiri:2,kari:3'),(LN,'santan:80,serai:3,rempah:1,kayumanis:0.3,garam:1,minyak:5')],
 ['Tumis bumbu halus dan kari bubuk dengan serai, daun dan kayu manis ~ 6 ~ sedang',
  'Masukkan ayam, aduk sampai berubah warna ~ 4 ~ sedang',
  'Tuang santan dan 150 ml air, masukkan kentang dan garam, masak sampai empuk ~ 25 ~ kecil'])
R('bikaambon','Bika ambon','U','medan|jajanan','s','o',0,
 [(UT,'tapioka:40,santan:60,telur:30,gula:20,ragi:1,pandan:1,serai:2,garam:0.3')],
 ['Rebus santan dengan pandan, serai dan garam, dinginkan sampai hangat ~ 8 ~ kecil',
  'Campur ragi dengan sedikit tepung dan air hangat, diamkan 15 menit ~ 15 ~ ',
  'Kocok telur dan gula, masukkan tepung, biang ragi dan santan, diamkan 2 jam ~ 120 ~ ',
  'Panggang di oven 170°C api bawah sampai berserat dan kecokelatan ~ 45 ~ '],
 'Butuh oven dan waktu fermentasi.')

# ================= PALEMBANG =================
R('pempek','Pempek kapal selam','U','palembang','ls','',0,
 [(UT,'tenggiri:80,tapioka:45,telur:50:untuk isi,garam:1'),('Cuko','gmerah:25,bp:4,crw:3,asam:3,cuka:3,garam:0.5'),('Pelengkap','timun:20,mie:15:opsional'),(LN,'minyak:20')],
 ['Uleni ikan giling dengan garam dan 50 ml air es, masukkan tapioka sedikit-sedikit sampai bisa dibentuk ~ 10 ~ ',
  'Bentuk mangkuk, isi telur kocok, rapatkan ~ 10 ~ ',
  'Rebus sampai mengapung, lalu goreng sampai kulitnya kering ~ 20 ~ sedang',
  'Rebus gula merah dengan bawang putih, rawit, asam dan cuka jadi cuko ~ 10 ~ sedang'])
R('tekwan','Tekwan','U','palembang','ld','',0,
 [(UT,'tenggiri:60,tapioka:30,bengkuang:30:iris korek,jamur:15,soun:10'),(KU,'udang:15:ebi atau kepala udang,bp:4,bm:3,garam:1,dbawang:3,seledri:2')],
 ['Uleni ikan, tapioka, garam dan air es, cubit-cubit kecil dan rebus sampai mengapung ~ 15 ~ sedang',
  'Tumis bawang dan ebi, tuang 350 ml air, didihkan jadi kaldu ~ 10 ~ sedang',
  'Masukkan bengkuang, jamur dan soun ~ 5 ~ sedang',
  'Masukkan tekwan, taburi daun bawang dan seledri'])
R('modelikan','Model ikan','U','palembang','ld','',0,
 [(UT,'tenggiri:60,tapioka:30,tahu:40:isi adonan'),(KU,'udang:15:ebi,bengkuang:30,bp:4,bm:3,garam:1,soun:10,dbawang:3')],
 ['Uleni adonan ikan, isikan ke tahu dan bungkus ~ 10 ~ ',
  'Rebus lalu goreng sebentar, potong ~ 15 ~ sedang',
  'Buat kuah udang seperti tekwan dengan bengkuang dan soun ~ 12 ~ sedang',
  'Siram kuah panas ke model'])
R('miecelor','Mie celor','U','palembang','b','',0,
 [(UT,'mie:70,udang:40,tauge:25,telur:50:rebus'),(KU,'santan:70,tepung:5,udang:10:ebi haluskan,bp:3,bm:3,garam:1'),('Pelengkap','dbawang:3,seledri:2,bm:2:goreng')],
 ['Rebus udang, simpan kaldunya ~ 6 ~ sedang',
  'Tumis bawang dan ebi halus, tuang kaldu dan santan, kentalkan dengan tepung ~ 10 ~ kecil',
  'Seduh mi dan tauge, siram kuah kental, beri udang, telur dan taburan'])
R('pindangpatin','Pindang patin','L','palembang','','',0,
 [(UT,'patin:140,tomat:25,nanas:30'),(BH,'bm:6,bp:4,cmk:5,kunyit:3,jahe:2,lengkuas:3'),(LN,'asam:4,serai:3,rempah:1,kemangi:4,crw:3:utuh,garam:1,gula:2,kecap:4')],
 ['Didihkan 400 ml air dengan bumbu halus, serai, daun dan asam ~ 8 ~ sedang',
  'Masukkan ikan patin, masak tanpa banyak diaduk ~ 10 ~ kecil',
  'Masukkan tomat, nanas, rawit, gula, garam dan kecap ~ 5 ~ kecil',
  'Matikan api, masukkan kemangi'])

# ================= ACEH =================
R('mieaceh','Mie Aceh','U','aceh','d','',0,
 [(UT,'mibasah:90:mi kuning tebal,sapi:50:rebus potong,kol:30,tauge:20,tomat:20'),(BH,'bm:6,bp:4,cmk:6,kunyit:1,jahe:1,kari:2,kemiri:1'),(LN,'kecap:6,garam:1,minyak:8,dbawang:3'),('Pelengkap','timun:20,bm:3:acar bawang,jnipis:3,emping:5')],
 ['Tumis bumbu halus dan kari sampai harum ~ 6 ~ sedang',
  'Masukkan daging, tomat, kol dan sedikit kaldu ~ 5 ~ sedang',
  'Masukkan mi, tauge, kecap dan garam; goreng kering atau beri kuah sesuai selera ~ 5 ~ besar',
  'Sajikan dengan acar bawang, timun, jeruk nipis dan emping'])
R('aytangkap','Ayam tangkap','L','aceh','','',0,
 [(UT,'ayam:120:potong kecil'),(BH,'bm:5,bp:4,kunyit:3,jahe:2,garam:1'),(LN,'dkari:3:daun kari / temurui,pandan:3,chj:15,bm:5:iris,minyak:30')],
 ['Lumuri ayam dengan bumbu halus, ungkep dengan sedikit air sampai kering ~ 25 ~ sedang',
  'Goreng ayam bersama daun kari, daun pandan, cabai hijau dan bawang iris sampai kering dan harum ~ 12 ~ sedang',
  'Sajikan ayam tertutup daun goreng yang renyah'])
R('karikambing','Kari kambing Aceh','L','aceh','','',0,
 [(UT,'kambing:120'),(BH,'bm:6,bp:5,cmk:6,kunyit:3,jahe:3,lengkuas:2,kemiri:2,kari:4,kelapa:10:sangrai tumbuk'),(LN,'santan:80,kayumanis:0.5,serai:3,rempah:1,garam:1,minyak:6')],
 ['Rebus kambing, buang air pertama ~ 10 ~ besar',
  'Tumis bumbu halus berkelapa sangrai dan kari dengan kayu manis dan serai sampai berminyak ~ 8 ~ sedang',
  'Masukkan daging, santan dan 300 ml air, masak sampai empuk dan kuah kental ~ 60 ~ kecil'])
R('asamkeueung','Asam keueung ikan','L','aceh','','',0,
 [(UT,'tongkol:120,tomat:25'),(BH,'cmk:8,crw:3,bm:5,bp:3,kunyit:2,jahe:1,lengkuas:2'),(LN,'asam:5:asam sunti atau belimbing wuluh,serai:3,rempah:1,garam:1')],
 ['Didihkan 300 ml air dengan bumbu halus, serai, daun dan asam ~ 8 ~ sedang',
  'Masukkan ikan dan tomat, masak sampai matang dan kuah asam pedas meresap ~ 15 ~ kecil'])

# ================= BANJAR =================
R('sotobanjar','Soto Banjar','U','banjar','bl','',0,
 [(UT,'ayam:80,lontong:100,telur:50:rebus,kentang:30:perkedel,soun:10'),(BU,'bm:5,bp:4,kayumanis:0.5,bkering:1:pala, cengkih & merica,garam:2,susu:20'),('Pelengkap','dbawang:3,seledri:3,jnipis:3,bm:3:goreng')],
 ['Rebus ayam dengan kayu manis, cengkih dan pala sampai matang, suwir ~ 30 ~ sedang',
  'Tumis bawang, masukkan ke kaldu, beri garam dan susu ~ 8 ~ kecil',
  'Tata lontong, soun, ayam, telur dan perkedel, siram kuah, beri taburan'],
 'Kuah bening harum rempah, khas pakai susu.')
R('ketupatkandangan','Ketupat kandangan','U','banjar','ld','',0,
 [(UT,'lontong:140:ketupat,gabus:100:atau patin/nila, panggang'),(BH,'bm:6,bp:4,kunyit:3,jahe:2,lengkuas:2,kemiri:2,bkering:1'),(KU,'santan:90,serai:3,rempah:1,garam:2,gula:2')],
 ['Panggang ikan sampai matang ~ 15 ~ sedang',
  'Tumis bumbu halus dengan serai dan daun, tuang santan dan 150 ml air ~ 8 ~ kecil',
  'Masukkan ikan, garam dan gula, masak sampai meresap ~ 8 ~ kecil',
  'Siramkan ke ketupat'])
R('ayhabang','Ayam masak habang','L','banjar','','',0,
 [(UT,'ayam:120'),(BH,'cmb:15:cabai merah besar kering lebih baik,bm:6,bp:4,kemiri:2,jahe:2'),(LN,'kecap:8,gmerah:6,asam:2,serai:3,kayumanis:0.3,garam:1,minyak:6')],
 ['Tumis bumbu halus dengan serai dan kayu manis sampai matang dan merah ~ 8 ~ sedang',
  'Masukkan ayam, kecap, gula merah, asam, garam dan 200 ml air ~ 3 ~ ',
  'Masak sampai empuk dan kuah merah mengental ~ 30 ~ kecil'])
R('bingkakentang','Bingka kentang','U','banjar|jajanan','sk','o',0,
 [(UT,'kentang:60:kukus haluskan,tepung:20,santan:60,telur:30,gula:20,mentega:6,pandan:1,garam:0.3')],
 ['Kocok telur dan gula, masukkan kentang, tepung, santan, mentega cair, garam dan air pandan ~ 8 ~ ',
  'Tuang ke loyang/cetakan bunga yang diolesi mentega ~ 2 ~ ',
  'Panggang di oven 180°C sampai permukaan kecokelatan ~ 40 ~ '],
 'Butuh oven.')
