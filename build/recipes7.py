# Batch 7: Sunda, Manado, Makassar, Chinese-Indo, Jajanan
from recipes import R
UT='Bahan utama'; BH='Bumbu halus'; BU='Bumbu cemplung'; SY='Sayuran'; LN='Lainnya'; SB='Sambal'; KU='Kuah'

# ================= SUNDA =================
R('sotobandung','Soto Bandung','U','sunda','bl','',1,
 [(UT,'sapi:70:rebus empuk, iris,lobak:40:iris tipis,kacang:10:kedelai/kacang goreng'),(BU,'bp:4,bm:3,jahe:2,serai:3,rempah:1,garam:2'),('Pelengkap','seledri:3,dbawang:4,jnipis:4')],
 ['Rebus daging sampai empuk, iris; simpan kaldunya ~ 50 ~ kecil',
  'Tumis bawang putih dan merah, masukkan ke kaldu dengan jahe, serai, daun dan garam ~ 8 ~ sedang',
  'Masukkan lobak, masak sampai bening ~ 8 ~ sedang',
  'Sajikan dengan daging, kacang goreng, seledri dan jeruk nipis'],
 'Kuah bening yang segar karena lobak.')
R('mikocok','Mi kocok Bandung','U','sunda','ld','',0,
 [(UT,'mie:70,sapi:50:tetelan/kikil rebus,tauge:30,bakso:30'),(KU,'bp:4,bm:3,jahe:2,bkering:1,garam:2,kaldu:1'),('Pelengkap','seledri:3,dbawang:4,jnipis:4,kecap:5')],
 ['Rebus tetelan sampai empuk, saring kaldunya ~ 50 ~ kecil',
  'Tumis bawang dan jahe, masukkan ke kaldu dengan merica dan garam ~ 6 ~ sedang',
  'Kocok mi dan tauge di air mendidih dengan saringan ~ 3 ~ besar',
  'Siram kuah panas, beri tetelan, bakso, seledri dan jeruk nipis'])
R('nastimbel','Nasi timbel komplit','U','sunda','ld','',0,
 [(UT,'beras:75,dpisang:15,ayam:80,tahu:40,tempe:40'),('Bumbu ungkep','bm:4,bp:4,kunyit:2,lengkuas:2,garam:1'),(SB,'cmk:5,crw:3,tomat:20,terasi:1,garam:0.5'),('Lalapan','timun:30,kemangi:3,kol:20'),(LN,'minyak:20')],
 ['Bungkus nasi panas dengan daun pisang, padatkan dan kukus 10 menit agar harum ~ 10 ~ sedang',
  'Ungkep ayam, tahu dan tempe dengan bumbu kuning lalu goreng ~ 35 ~ sedang',
  'Ulek sambal terasi ~ 5 ~ ',
  'Sajikan nasi timbel dengan lauk, sambal dan lalapan'])
R('batagor','Batagor','U','sunda|jajanan','ls','',0,
 [(UT,'tenggiri:50,tapioka:20,tepung:5,tahu:60:belah dua,kulitgyoza:15:kulit pangsit'),('Bumbu adonan','bp:3,dbawang:4,garam:1'),('Bumbu kacang','kacang:30:goreng,bp:2,cmk:3,gmerah:5,garam:0.5,jnipis:2,kecap:6'),(LN,'minyak:30')],
 ['Campur tenggiri giling, tapioka, terigu, bawang putih, daun bawang, garam dan sedikit air es ~ 6 ~ ',
  'Isikan ke tahu dan kulit pangsit ~ 10 ~ ',
  'Goreng sampai kering keemasan ~ 12 ~ sedang',
  'Ulek kacang goreng dengan bumbu, encerkan dengan air panas, siram batagor dan beri kecap'])
R('seblak','Seblak','U','sunda','ls','',0,
 [(UT,'kerupuk:30:kerupuk mentah rendam air panas,telur:50,sosis:25,bakso:30,sawi:30,mie:20:opsional'),(BH,'bp:4,bm:3,kencur:3,crw:5,cmk:5'),(LN,'garam:1,gula:1,kaldu:1,minyak:8,dbawang:3')],
 ['Rendam kerupuk mentah di air panas sampai lunak ~ 15 ~ ',
  'Tumis bumbu halus sampai harum, orak-arik telur di dalamnya ~ 5 ~ sedang',
  'Tuang 250 ml air, masukkan kerupuk, sosis, bakso dan mi ~ 6 ~ sedang',
  'Masukkan sawi, garam, gula dan kaldu, masak sampai kuah agak kental ~ 4 ~ sedang'],
 'Kencur adalah kuncinya; atur pedas sesuai selera.')
R('bakakak','Ayam bakakak','L','sunda','','',0,
 [(UT,'ayam:130:belah kupu-kupu'),(BH,'bm:6,bp:5,cmk:6,kemiri:2,kunyit:3,jahe:2,lengkuas:2'),(LN,'santan:40,kecap:10,gmerah:4,rempah:1,serai:3,garam:1')],
 ['Ungkep ayam dengan bumbu halus, santan, daun, serai, kecap, gula merah dan garam sampai kuah habis ~ 35 ~ kecil',
  'Bakar ayam sambil dioles sisa bumbu sampai kecokelatan ~ 12 ~ sedang'])
R('pepesayam','Pepes ayam kemangi','L','sunda','','s',0,
 [(UT,'ayam:110:potong kecil'),(BH,'bm:6,bp:4,cmk:5,kemiri:2,kunyit:2,jahe:1'),(LN,'kemangi:5,tomat:20,rempah:1,serai:3,garam:1,dpisang:20')],
 ['Lumuri ayam dengan bumbu halus dan garam, diamkan 15 menit ~ 15 ~ ',
  'Bungkus ayam dengan kemangi, tomat, daun salam dan serai dalam daun pisang ~ 8 ~ ',
  'Kukus sampai matang ~ 40 ~ sedang',
  'Bakar sebentar di teflon agar harum (opsional) ~ 5 ~ sedang'])
R('pepesteri','Pepes teri','L','sunda','','s',0,
 [(UT,'teri:25,tahu:40:hancurkan,telur:15'),(LN,'bm:5,bp:3,cmk:4,kemangi:4,tomat:15,garam:0.5,dpisang:15')],
 ['Cuci teri, campur dengan tahu hancur, telur, bawang dan cabai iris, kemangi dan tomat ~ 6 ~ ',
  'Bungkus daun pisang, kukus sampai padat ~ 25 ~ sedang'])
R('guramedadak','Gurame goreng sambal dadak','L','sunda','','',0,
 [(UT,'gurame:150:kerat'),('Marinasi','bp:3,kunyit:1,garam:1,jnipis:3'),(SB,'crw:5,cmk:5,bm:4,bp:2,tomat:25,terasi:1,kencur:2,garam:1,gula:1'),(LN,'minyak:25')],
 ['Lumuri gurame dengan marinasi, diamkan 15 menit ~ 15 ~ ',
  'Goreng sampai kering dan renyah ~ 15 ~ sedang',
  'Ulek mentah semua bahan sambal dadak tepat sebelum makan ~ 5 ~ '])
R('surabioncom','Surabi oncom','U','sunda|jajanan','bs','',0,
 [(UT,'tepbrs:40,tepung:10,santan:50,kelapa:10,garam:0.5,bakingsoda:0.5'),('Topping oncom','oncom:25,bm:3,bp:2,crw:1,kemangi:2,garam:0.3,minyak:3')],
 ['Campur tepung beras, terigu, kelapa, santan, garam, soda kue dan sedikit air, diamkan 20 menit ~ 20 ~ ',
  'Tumis oncom hancur dengan bawang, cabai dan kemangi ~ 5 ~ sedang',
  'Panaskan cetakan atau teflon kecil, tuang adonan, beri oncom di atasnya, tutup sampai matang ~ 12 ~ kecil'])
R('combro','Combro','U','sunda|jajanan','sk','',0,
 [(UT,'singkong:120:parut,kelapa:20,garam:1'),('Isi','oncom:30,bm:3,bp:2,crw:2,kencur:1,gula:1,minyak:3'),(LN,'minyak:20')],
 ['Peras singkong parut, campur kelapa dan garam ~ 5 ~ ',
  'Tumis oncom dengan bumbu jadi isian pedas ~ 6 ~ sedang',
  'Ambil adonan singkong, isi oncom, bentuk lonjong ~ 10 ~ ',
  'Goreng sampai kering kecokelatan ~ 10 ~ sedang'])
R('colenak','Colenak','U','sunda|jajanan','sk','',0,
 [(UT,'singkong:100:tape singkong atau singkong kukus'),('Kinca','kelapa:25,gmerah:20,pandan:1,garam:0.5')],
 ['Bakar atau panggang tape/singkong kukus sampai kecokelatan ~ 10 ~ sedang',
  'Masak kelapa parut dengan gula merah, pandan dan sedikit air sampai kental ~ 8 ~ kecil',
  'Siram kinca kelapa di atas singkong bakar'])

# ================= MANADO =================
R('naskuningmanado','Nasi kuning Manado','U','manado','b','r',0,
 [(UT,'beras:75,santan:40,kunyit:4,serai:3,rempah:1,garam:1'),('Lauk','tongkol:50:suwir lalu bumbu rica,telur:30:rebus,cmk:5,bm:3,minyak:5'),('Pelengkap','kelapa:10:abon kelapa sangrai')],
 ['Masak nasi kuning dengan santan, air kunyit, serai dan garam ~ 30 ~ ',
  'Tumis tongkol suwir dengan bawang dan cabai jadi cakalang rica ~ 8 ~ sedang',
  'Bungkus nasi kecil-kecil di daun, sajikan dengan ikan, telur dan abon kelapa'])
R('brenebon','Brenebon (sup kacang merah)','U','manado','ld','',1,
 [(UT,'kacmerah:40:rendam semalam,iga:60:atau tetelan sapi,wortel:30,kentang:40'),(BU,'bp:4,bm:3,bkering:1:pala & merica,dbawang:4,seledri:3,garam:2')],
 ['Rebus kacang merah dan iga sampai empuk ~ 60 ~ kecil',
  'Tumis bawang, masukkan ke rebusan dengan wortel, kentang, pala, merica dan garam ~ 15 ~ sedang',
  'Taburi daun bawang dan seledri'],
 'Asal-usulnya dari sup kacang merah Belanda.')
R('aywoku','Ayam woku belanga','L','manado','','',0,
 [(UT,'ayam:120'),(BH,'bm:6,bp:4,cmk:8,crw:3,kemiri:2,kunyit:3,jahe:2'),(LN,'kemangi:5,serai:3,rempah:1:daun jeruk & kunyit,tomat:25,dbawang:5,jnipis:3,garam:1,minyak:5')],
 ['Lumuri ayam dengan jeruk nipis dan garam ~ 10 ~ ',
  'Tumis bumbu halus, serai dan daun sampai harum ~ 5 ~ sedang',
  'Masukkan ayam dan 200 ml air, masak sampai empuk ~ 25 ~ kecil',
  'Masukkan tomat, daun bawang dan kemangi, aduk sampai layu ~ 3 ~ '])
R('ikandabu','Ikan bakar dabu-dabu','L','manado','','',0,
 [(UT,'nila:150:atau kembung/kakap'),('Olesan','bp:3,kunyit:1,jnipis:3,garam:1,minyak:5'),('Dabu-dabu','crw:4,bm:8,tomat:30,jnipis:4,garam:0.5,minyak:10:panas')],
 ['Lumuri ikan dengan olesan, diamkan 15 menit ~ 15 ~ ',
  'Bakar di panggangan atau teflon sampai matang kedua sisi ~ 15 ~ sedang',
  'Iris rawit, bawang merah dan tomat, beri jeruk nipis, garam dan siram minyak panas ~ 5 ~ ',
  'Siram dabu-dabu di atas ikan'])
R('cakalangrica','Cakalang fufu rica','L','manado','','',0,
 [(UT,'tongkol:100:tongkol/cakalang asap, suwir'),(BH,'cmk:10,crw:4,bm:6,bp:3,jahe:2'),(LN,'tomat:20,serai:3,rempah:1:daun jeruk,dbawang:4,garam:0.5,minyak:10')],
 ['Suwir ikan asap, buang duri ~ 8 ~ ',
  'Tumis bumbu halus, serai dan daun jeruk sampai matang ~ 6 ~ sedang',
  'Masukkan ikan, tomat dan daun bawang, masak sampai kering ~ 6 ~ sedang'])
R('udangrica','Udang rica-rica','L','manado','','',0,
 [(UT,'udang:110'),(BH,'cmk:10,crw:4,bm:6,bp:3,jahe:2'),(LN,'kemangi:4,serai:3,rempah:1,tomat:20,dbawang:4,jnipis:2,garam:1,minyak:6')],
 ['Tumis bumbu halus, serai dan daun sampai harum ~ 5 ~ sedang',
  'Masukkan udang, tomat dan sedikit air, masak sampai udang merah ~ 5 ~ sedang',
  'Masukkan kemangi, daun bawang dan jeruk nipis ~ 1 ~ '])
R('babirica','Babi rica','L','manado','','',0,
 [(UT,'babi:120:potong dadu'),(BH,'cmk:10,crw:5,bm:6,bp:4,jahe:3'),(LN,'serai:3,rempah:1:daun jeruk,kemangi:4,dbawang:5,jnipis:2,garam:1,minyak:6')],
 ['Tumis bumbu halus dengan serai dan daun jeruk sampai matang ~ 6 ~ sedang',
  'Masukkan daging dan 200 ml air, masak sampai empuk dan kuah menyusut ~ 40 ~ kecil',
  'Masukkan daun bawang, kemangi dan jeruk nipis ~ 2 ~ '],
 'Non-halal. Hanya muncul bila pilihan halal tidak dipilih.')
R('bungapepaya','Tumis bunga pepaya','V','manado','','',0,
 [(SY,'bpepaya:60:rebus lalu peras,dpepaya:30:rebus, peras'),(LN,'cmk:5,crw:2,bm:4,bp:3,serai:2,rempah:1,teri:8,garam:0.5,minyak:6')],
 ['Rebus bunga dan daun pepaya dengan sedikit garam, buang airnya, peras ~ 12 ~ besar',
  'Tumis bawang, cabai, serai, daun dan teri sampai harum ~ 4 ~ sedang',
  'Masukkan bunga dan daun pepaya, aduk rata ~ 4 ~ sedang'])
R('panada','Panada','U','manado|jajanan','sk','',0,
 [('Kulit','tepung:50,ragi:1,gula:4,telur:8,mentega:5,garam:0.5'),('Isi','tongkol:35:suwir,bm:3,bp:2,cmk:4,kemangi:2,minyak:3'),(LN,'minyak:20')],
 ['Uleni tepung, ragi, gula, telur, mentega, garam dan air hangat sampai kalis; diamkan 45 menit ~ 50 ~ ',
  'Tumis ikan suwir dengan bumbu dan kemangi jadi isian ~ 8 ~ sedang',
  'Pipihkan adonan, isi, lipat setengah lingkaran dan pilin pinggirnya ~ 15 ~ ',
  'Goreng sampai kecokelatan ~ 8 ~ sedang'])
R('lalampa','Lalampa (ketan isi ikan)','U','manado|jajanan','sk','s',0,
 [(UT,'ketan:60:rendam 2 jam,santan:40,garam:1'),('Isi','tongkol:30:suwir,bm:3,bp:2,cmk:3,minyak:3'),(LN,'dpisang:15')],
 ['Kukus ketan 20 menit, aron dengan santan dan garam, kukus lagi 20 menit ~ 45 ~ sedang',
  'Tumis ikan suwir dengan bumbu ~ 8 ~ sedang',
  'Pipihkan ketan di daun pisang, isi ikan, gulung ~ 10 ~ ',
  'Bakar di teflon sampai daun kecokelatan ~ 8 ~ sedang'])

# ================= MAKASSAR =================
R('konrobakar','Konro bakar','L','makassar','','',0,
 [(UT,'iga:180'),(BH,'bm:6,bp:5,kluwek:8,kemiri:2,bkering:1,jahe:2,lengkuas:2'),(LN,'kayumanis:0.5,serai:3,asam:3,kecap:15,gula:2,garam:1,minyak:5'),('Sambal kacang','kacang:15,crw:2,kecap:5')],
 ['Rebus iga sampai empuk (presto 35 menit) ~ 80 ~ kecil',
  'Tumis bumbu halus dengan kluwek, serai dan kayu manis, masukkan iga dan sedikit kaldu, masak sampai kering ~ 20 ~ kecil',
  'Bakar iga sambil dioles kecap dan sisa bumbu ~ 10 ~ sedang',
  'Sajikan dengan sambal kacang dan sisa kuah'])
R('pallumara','Pallu mara','L','makassar','','',0,
 [(UT,'bandeng:130:atau kakap/tongkol'),(BH,'bm:6,bp:4,kunyit:4,cmk:4,jahe:2,lengkuas:2'),(LN,'asam:6,serai:3,tomat:20,crw:3:utuh,garam:1,gula:1,minyak:4')],
 ['Tumis bumbu halus dan serai sampai harum ~ 5 ~ sedang',
  'Tuang 250 ml air dan air asam, didihkan ~ 4 ~ sedang',
  'Masukkan ikan, tomat dan rawit, masak sampai kuah kuning asam meresap ~ 15 ~ kecil'])
R('parape','Ikan bakar parape','L','makassar','','',0,
 [(UT,'kembung:150'),('Olesan','bp:3,jnipis:3,garam:1,minyak:5'),('Saus parape','kacang:15:goreng haluskan,cmk:5,bm:4,bp:2,kemiri:1,kecap:10,gula:2,minyak:5')],
 ['Lumuri ikan dengan olesan, bakar setengah matang ~ 10 ~ sedang',
  'Tumis bumbu halus, masukkan kacang, kecap, gula dan sedikit air sampai kental ~ 6 ~ sedang',
  'Oles saus parape ke ikan, bakar lagi sampai matang dan karamel ~ 8 ~ sedang'])
R('nasupalekko','Nasu palekko ayam','L','makassar','','',0,
 [(UT,'ayam:120:cincang kecil'),(BH,'bm:8,bp:5,cmk:10,crw:4,kunyit:2'),(LN,'serai:3,asam:3,rempah:1,garam:1,minyak:6')],
 ['Tumis bumbu halus dan serai sampai matang ~ 6 ~ sedang',
  'Masukkan ayam, air asam dan 150 ml air, masak sampai kuah habis dan bumbu meresap ~ 30 ~ kecil'],
 'Aslinya pakai bebek; sangat pedas.')
R('kapurung','Kapurung','U','makassar','ld','',0,
 [(UT,'sagu:50,tongkol:60:rebus suwir,kangkung:30,kcpj:20,jagung:25,terong:30'),(KU,'kacang:15:sangrai tumbuk,cmk:3,crw:2,bm:3,jnipis:5,garam:1,kunyit:1')],
 ['Seduh sagu dengan air mendidih sambil terus diaduk sampai bening dan lengket, bentuk bulatan dengan sumpit ~ 8 ~ ',
  'Rebus 350 ml air dengan bumbu, masukkan sayuran sampai matang ~ 10 ~ sedang',
  'Masukkan ikan suwir dan kacang tumbuk, beri jeruk nipis ~ 3 ~ ',
  'Masukkan bulatan sagu ke kuah, sajikan segera'])
R('mietiti','Mie titi','U','makassar','d','',0,
 [(UT,'mie:50:mi telur kering, goreng kering,udang:30,ayam:30:iris,sawi:30,bakso:20'),(KU,'bp:4,stiram:5,kecapasin:3,garam:1,maizena:6,telur:20,minyak:5')],
 ['Goreng mi kering sampai renyah, tata di piring ~ 6 ~ sedang',
  'Tumis bawang putih, masukkan ayam, udang dan bakso ~ 4 ~ sedang',
  'Tuang 250 ml air, saus tiram, kecap asin dan garam, masukkan sawi ~ 4 ~ sedang',
  'Kentalkan dengan maizena, masukkan telur kocok sambil diaduk, siram ke mi'])
R('jalangkote','Jalangkote','U','makassar|jajanan','sk','',0,
 [('Kulit','tepung:45,telur:8,mentega:5,garam:0.5'),('Isi','kentang:25:dadu,wortel:15:dadu,soun:5,telur:15:rebus,bm:3,bp:2,garam:0.5'),('Sambal','cmk:3,cuka:3,gula:2,garam:0.3'),(LN,'minyak:20')],
 ['Uleni kulit sampai kalis, istirahatkan 15 menit ~ 15 ~ ',
  'Tumis bawang, masukkan sayuran dan soun sampai matang ~ 10 ~ sedang',
  'Giling tipis kulit, isi dan potongan telur, lipat dan pilin ~ 15 ~ ',
  'Goreng sampai kering, sajikan dengan sambal cuka ~ 8 ~ sedang'])
R('barongko','Barongko','U','makassar|jajanan','sk','s',0,
 [(UT,'pisang:100:pisang kepok matang,telur:25,santan:40,gula:10,garam:0.3'),(LN,'dpisang:15')],
 ['Haluskan pisang dengan telur, santan, gula dan garam ~ 5 ~ ',
  'Tuang ke daun pisang, lipat rapi seperti tum ~ 8 ~ ',
  'Kukus sampai padat ~ 30 ~ sedang',
  'Dinginkan di kulkas sebelum disajikan'])

# ================= CHINESE-INDO =================
R('kwetiaugoreng','Kwetiau goreng','U','chindo','ld','',0,
 [(UT,'kwetiau:70:rendam air panas,telur:30,ayam:40:iris,sawi:30,tauge:20,bakso:20'),(LN,'bp:4,kecap:10,kecapasin:3,stiram:5,bkering:0.5,dbawang:4,minyak:10')],
 ['Rendam kwetiau kering di air panas sampai lunak, tiriskan ~ 10 ~ ',
  'Tumis bawang putih, masukkan ayam dan bakso, lalu telur orak-arik ~ 5 ~ besar',
  'Masukkan kwetiau, kecap, saus tiram dan merica, aduk di api besar ~ 4 ~ besar',
  'Masukkan sawi, tauge dan daun bawang, aduk sebentar ~ 2 ~ besar'])
R('kwetiausiram','Kwetiau siram sapi','U','chindo','ld','',0,
 [(UT,'kwetiau:70,sapi:60:iris tipis,sawi:40'),(KU,'bp:4,stiram:6,kecapasin:3,kecap:4,maizena:6,telur:25,bkering:0.5,minyak:8')],
 ['Rendam lalu goreng kwetiau dengan sedikit kecap sampai agak kering, tata di piring ~ 6 ~ besar',
  'Tumis bawang putih, masukkan daging sampai berubah warna ~ 3 ~ besar',
  'Tuang 250 ml air, bumbui saus, masukkan sawi ~ 4 ~ sedang',
  'Kentalkan dengan maizena, masukkan telur kocok sambil diaduk, siram ke kwetiau'])
R('ifumie','Ifu mie','U','chindo','ld','',0,
 [(UT,'mie:50:goreng kering,udang:30,ayam:30,bakso:20,sawi:30,wortel:15,kol:20'),(KU,'bp:4,stiram:6,kecapasin:3,garam:1,maizena:6,telur:20,minyak:5')],
 ['Rebus lalu goreng mi sampai kering dan renyah ~ 10 ~ sedang',
  'Tumis bawang putih, masukkan ayam, udang, bakso dan sayuran ~ 5 ~ besar',
  'Tuang 250 ml air dan bumbu, kentalkan dengan maizena dan telur kocok ~ 4 ~ sedang',
  'Siram ke mi kering'])
R('nashainan','Nasi hainan ayam','U','chindo','ld','r',0,
 [(UT,'beras:75,ayam:120,jahe:5,bp:3,serai:3,minyak:6:minyak ayam'),('Saus','cmk:5,bp:2,jahe:2,jnipis:3,gula:2,garam:0.5,kecapasin:4'),('Pelengkap','timun:25,dbawang:3')],
 ['Rebus ayam utuh dengan jahe dan sedikit garam di api kecil sampai matang; rendam air es agar kulit kenyal ~ 35 ~ kecil',
  'Tumis bawang putih dan jahe cincang, masukkan beras, lalu masak dengan kaldu ayam di rice cooker ~ 30 ~ ',
  'Haluskan bahan saus sambal jahe ~ 4 ~ ',
  'Potong ayam, sajikan dengan nasi, timun, saus dan kecap asin'])
R('supjagungkepiting','Sup jagung kepiting','U','chindo','ld','',0,
 [(UT,'jagung:60:pipil/creamed corn,crabstick:40:suwir,telur:25,wortel:15'),(KU,'bp:3,garam:1,bkering:0.5,maizena:8,dbawang:3,minyak:3')],
 ['Tumis bawang putih, tuang 300 ml air per porsi, masukkan jagung dan wortel ~ 10 ~ sedang',
  'Masukkan crab stick, garam dan merica ~ 3 ~ sedang',
  'Kentalkan dengan larutan maizena, tuang telur kocok perlahan sambil diaduk ~ 3 ~ kecil'])
R('ayasammanis','Ayam asam manis','L','chindo','','',0,
 [(UT,'dada:100:potong dadu,tepung:15,maizena:5,telur:10'),('Saus','stomat:20,nanas:30,paprika:20,bombay:20,bp:3,cuka:3,gula:6,garam:0.5,maizena:3'),(LN,'minyak:25')],
 ['Lumuri ayam dengan telur, garam, lalu gulingkan di tepung ~ 5 ~ ',
  'Goreng sampai kering ~ 10 ~ sedang',
  'Tumis bawang putih dan bombay, masukkan nanas, paprika, saus tomat, cuka, gula dan sedikit air, kentalkan ~ 6 ~ sedang',
  'Siram atau aduk ayam dengan saus'])
R('ikanasammanis','Ikan asam manis','L','chindo','','',0,
 [(UT,'dori:110:potong,tepung:15,maizena:5'),('Saus','stomat:20,nanas:25,timun:20,bombay:20,bp:3,cuka:3,gula:6,garam:0.5,maizena:3'),(LN,'minyak:25')],
 ['Lumuri ikan dengan garam dan tepung ~ 5 ~ ',
  'Goreng sampai kering keemasan ~ 8 ~ sedang',
  'Tumis bawang putih dan bombay, masukkan nanas, timun, saus tomat, cuka, gula dan air, kentalkan ~ 6 ~ sedang',
  'Siram saus ke ikan'])
R('udangmentega','Udang saus mentega','L','chindo','','',0,
 [(UT,'udang:110'),('Saus','mentega:12,bp:4,bombay:20,kecap:10,stiram:3,stomat:5,jnipis:2,gula:1')],
 ['Goreng atau tumis udang sebentar sampai merah ~ 4 ~ besar',
  'Lelehkan mentega, tumis bawang putih dan bombay ~ 3 ~ sedang',
  'Masukkan kecap, saus tiram, saus tomat, sedikit air dan udang, aduk sampai mengilap ~ 3 ~ sedang'])
R('kungpao','Ayam kungpao','L','chindo','','',0,
 [(UT,'dada:100:dadu,kacang:15:goreng'),('Saus','cmk:6:cabai kering lebih baik,bp:4,jahe:3,dbawang:5,kecapasin:6,kecap:5,cuka:3,gula:3,maizena:3,minyak:8')],
 ['Lumuri ayam dengan sedikit kecap asin dan maizena ~ 5 ~ ',
  'Tumis cabai, bawang putih dan jahe sampai harum ~ 2 ~ besar',
  'Masukkan ayam sampai matang ~ 5 ~ besar',
  'Tuang saus, aduk sampai mengental, masukkan kacang dan daun bawang ~ 2 ~ '])
R('mapotahu','Mapo tahu','L','chindo','','',0,
 [(UT,'tahu:120:tahu sutra potong dadu,sapig:40'),('Saus','bp:4,jahe:2,cmk:4,kecapasin:5,stiram:4,gula:1,maizena:4,dbawang:4,minyak:6')],
 ['Tumis bawang putih, jahe dan cabai, masukkan daging giling sampai matang ~ 5 ~ sedang',
  'Tuang 150 ml air dan bumbu saus, masukkan tahu, masak pelan tanpa banyak diaduk ~ 5 ~ kecil',
  'Kentalkan dengan maizena, taburi daun bawang ~ 2 ~ '])
R('pekcamkee','Ayam rebus jahe (pek cam kee)','L','chindo','','',0,
 [(UT,'ayam:130'),(LN,'jahe:8,dbawang:5,garam:1'),('Saus','jahe:4:parut,bp:2,minyak:6:panas,garam:0.5,kecapasin:4')],
 ['Rebus air dengan jahe dan garam, masukkan ayam; kecilkan api dan masak sampai matang tanpa mendidih kuat ~ 30 ~ kecil',
  'Rendam ayam di air es 5 menit agar kulit kenyal, potong ~ 6 ~ ',
  'Siram parutan jahe, bawang putih dan garam dengan minyak panas jadi saus ~ 2 ~ '])
R('babihong','Babi hong','L','chindo','','',0,
 [(UT,'babi:120:samcan potong dadu'),(LN,'bp:5,jahe:3,kecap:15,kecapasin:5,stiram:5,gmerah:4,kayumanis:0.5,minyak:5')],
 ['Tumis bawang putih dan jahe, masukkan daging sampai berubah warna ~ 6 ~ sedang',
  'Masukkan kecap, kecap asin, saus tiram, gula merah, kayu manis dan 250 ml air ~ 3 ~ ',
  'Masak sampai daging sangat empuk dan kuah mengental ~ 60 ~ kecil'],
 'Non-halal. Hanya muncul bila pilihan halal tidak dipilih.')
R('kailansapi','Cah kailan sapi','V','chindo','','',0,
 [(SY,'kailan:90:potong serong'),(LN,'sapi:30:iris tipis,bp:4,stiram:5,kecapasin:2,maizena:2,minyak:6')],
 ['Tumis bawang putih, masukkan daging sampai berubah warna ~ 3 ~ besar',
  'Masukkan kailan, saus tiram, kecap asin dan sedikit air, aduk cepat sampai layu tapi renyah ~ 3 ~ besar',
  'Kentalkan sedikit dengan maizena ~ 1 ~ '])
R('bakpao','Bakpao ayam','U','chindo|jajanan','bs','s',0,
 [('Kulit','tepung:50,ragi:1,gula:6,susu:15,mentega:4,bakingsoda:0.5'),('Isi','ayam:35:cincang,bp:2,kecap:5,stiram:3,maizena:2,minyak:3')],
 ['Uleni tepung, ragi, gula, susu, mentega dan air hangat sampai kalis; diamkan sampai mengembang ~ 60 ~ ',
  'Tumis isian ayam dengan bumbu sampai matang dan kental ~ 8 ~ sedang',
  'Bagi adonan, isi, bulatkan dan diamkan 15 menit ~ 20 ~ ',
  'Kukus di api sedang, lap tutup kukusan dengan kain ~ 15 ~ sedang'])

# ================= JAJANAN =================
R('klepon','Klepon','U','jajanan','sk','',0,
 [(UT,'tketan:50,pandan:1:jus pandan,gmerah:15:potong kecil,garam:0.3'),('Taburan','kelapa:20,garam:0.3')],
 ['Campur tepung ketan dengan jus pandan, garam dan air sampai bisa dibentuk ~ 6 ~ ',
  'Ambil adonan, isi gula merah, bulatkan ~ 12 ~ ',
  'Rebus sampai mengapung, angkat ~ 6 ~ sedang',
  'Gulingkan di kelapa parut kukus yang diberi garam'])
R('ondeonde','Onde-onde','U','jajanan','sk','',0,
 [(UT,'tketan:45,ubi:15:kukus haluskan,gula:6,garam:0.3'),('Isi','kcijo:25:kupas kukus,gula:6,garam:0.3'),(LN,'wijen:8,minyak:20')],
 ['Kukus kacang hijau kupas, haluskan dengan gula dan garam, bulatkan ~ 25 ~ sedang',
  'Uleni tepung ketan, ubi, gula, garam dan air ~ 6 ~ ',
  'Isi adonan dengan kacang hijau, bulatkan, gulingkan di wijen ~ 12 ~ ',
  'Goreng di api kecil sambil ditekan pelan sampai mengembang ~ 10 ~ kecil'])
R('nagasari','Nagasari','U','jajanan','sk','s',0,
 [(UT,'tepbrs:25,tapioka:5,santan:60,gula:8,garam:0.3,pandan:1,pisang:40:pisang raja'),(LN,'dpisang:15')],
 ['Masak santan, gula, garam dan pandan, masukkan tepung sambil diaduk sampai kental ~ 8 ~ kecil',
  'Ambil adonan di daun pisang, beri potongan pisang, tutup dengan adonan, bungkus ~ 10 ~ ',
  'Kukus sampai matang ~ 20 ~ sedang'])
R('kuelapis','Kue lapis','U','jajanan','sk','s',0,
 [(UT,'tepbrs:30,tapioka:15,santan:80,gula:15,garam:0.3,pandan:1')],
 ['Campur semua bahan, bagi dua; beri satu bagian air pandan ~ 5 ~ ',
  'Kukus selapis tipis 5 menit, tuang lapisan berikutnya berselang warna, ulangi ~ 35 ~ sedang',
  'Dinginkan sebelum dipotong'])
R('kuecucur','Kue cucur','U','jajanan','sk','',0,
 [(UT,'tepbrs:40,tepung:10,gmerah:25,pandan:1,garam:0.3'),(LN,'minyak:20')],
 ['Rebus gula merah dengan 60 ml air dan pandan, saring, biarkan hangat ~ 6 ~ sedang',
  'Tuang ke tepung sedikit-sedikit sambil diuleni, diamkan 1 jam ~ 60 ~ ',
  'Tuang sesendok sayur ke minyak panas, siram minyak ke tengahnya sampai bersarang ~ 10 ~ sedang'])
R('serabikinca','Serabi kuah kinca','U','jajanan','bk','',0,
 [(UT,'tepbrs:40,santan:50,gula:3,garam:0.3,ragi:0.5'),('Kinca','gmerah:20,santan:40,pandan:1,garam:0.3')],
 ['Campur tepung beras, santan, gula, garam, ragi dan air hangat, diamkan 1 jam ~ 60 ~ ',
  'Panggang di cetakan/teflon kecil tertutup sampai berlubang dan matang ~ 12 ~ kecil',
  'Masak gula merah, santan, pandan dan garam jadi kuah kinca ~ 6 ~ kecil',
  'Siram kinca ke serabi'])
R('kuecubit','Kue cubit','U','jajanan','s','',0,
 [(UT,'tepung:30,telur:20,gula:12,susu:25,mentega:6,bakingsoda:1'),(LN,'meses:5:opsional')],
 ['Kocok telur dan gula, masukkan tepung, soda kue, susu dan mentega cair ~ 6 ~ ',
  'Tuang ke cetakan kue cubit panas yang diolesi mentega ~ 2 ~ ',
  'Masak sampai bawahnya matang dan atasnya setengah matang, beri meses ~ 6 ~ kecil'],
 'Butuh cetakan kue cubit; bisa pakai teflon kecil.')
R('kuelumpur','Kue lumpur','U','jajanan','sk','',0,
 [(UT,'kentang:40:kukus haluskan,tepung:20,santan:50,telur:20,gula:15,mentega:6,garam:0.3'),(LN,'mentega:2')],
 ['Kocok telur dan gula, masukkan kentang, tepung, santan, mentega cair dan garam ~ 8 ~ ',
  'Tuang ke cetakan kue lumpur panas yang diolesi mentega ~ 2 ~ ',
  'Tutup dan masak sampai matang ~ 15 ~ kecil'],
 'Butuh cetakan kue lumpur (atau oven dengan cetakan muffin).')
R('pukis','Kue pukis','U','jajanan','bs','',0,
 [(UT,'tepung:35,telur:25,gula:12,santan:30,ragi:1,mentega:6'),(LN,'meses:5:opsional')],
 ['Kocok telur dan gula, masukkan tepung, ragi dan santan, diamkan 45 menit ~ 50 ~ ',
  'Tuang ke cetakan pukis yang diolesi mentega, tutup ~ 2 ~ ',
  'Masak sampai matang, beri meses ~ 10 ~ kecil'],
 'Butuh cetakan pukis.')
R('molen','Pisang molen','U','jajanan','sk','',0,
 [(UT,'pisang:60:pisang raja/kepok, potong'),('Kulit','tepung:35,mentega:5,gula:3,telur:5,ragi:0.5'),(LN,'minyak:20')],
 ['Uleni kulit sampai kalis, istirahatkan 30 menit ~ 30 ~ ',
  'Giling tipis, potong pita panjang, lilitkan ke pisang ~ 12 ~ ',
  'Goreng sampai keemasan ~ 8 ~ sedang'])
R('donatkentang','Donat kentang','U','jajanan','s','',0,
 [(UT,'tepung:45,kentang:20:kukus haluskan,telur:8,gula:6,susu:15,ragi:1,mentega:5'),('Taburan','gula:5:gula halus atau meses'),(LN,'minyak:25')],
 ['Uleni semua bahan sampai kalis, diamkan sampai mengembang 2 kali lipat ~ 60 ~ ',
  'Kempiskan, bentuk donat, diamkan 15 menit ~ 20 ~ ',
  'Goreng di api kecil, balik sekali ~ 8 ~ kecil',
  'Taburi gula halus atau meses'])
R('kroket','Kroket kentang ragout','U','jajanan','sk','',0,
 [(UT,'kentang:100:kukus haluskan,mentega:5,telur:10'),('Ragout','ayam:30:cincang,wortel:15,susu:25,tepung:5,bp:2,bombay:10,garam:0.5'),('Balutan','telur:15,tproti:15'),(LN,'minyak:25')],
 ['Haluskan kentang dengan mentega, telur dan sedikit garam ~ 6 ~ ',
  'Tumis bawang, ayam dan wortel, masukkan tepung lalu susu sampai jadi ragout kental ~ 10 ~ kecil',
  'Ambil kentang, isi ragout, bentuk lonjong, celup telur dan tepung roti ~ 15 ~ ',
  'Goreng sampai keemasan ~ 8 ~ sedang'])
R('sosissolo','Sosis Solo','U','jajanan|jateng','sk','',0,
 [('Kulit','tepung:25,telur:20,susu:40,garam:0.3,minyak:2'),('Isi','sapig:35,bp:2,bm:2,kecap:4,gula:1,bkering:0.5,minyak:3'),('Balutan','telur:15'),(LN,'minyak:20')],
 ['Tumis daging giling dengan bumbu sampai kering ~ 8 ~ sedang',
  'Buat dadar tipis dari tepung, telur, susu dan garam ~ 12 ~ kecil',
  'Isi dadar dengan daging, gulung ~ 8 ~ ',
  'Celup telur kocok, goreng sebentar sampai kecokelatan ~ 5 ~ sedang'])
R('tahubakso','Tahu bakso','U','jajanan|jateng','sk','s',0,
 [(UT,'tahu:80:tahu kotak potong segitiga, keruk sedikit,ayam:35:giling,tapioka:10,bp:2,garam:0.5,dbawang:2'),(LN,'minyak:15')],
 ['Campur ayam giling, tapioka, bawang putih, daun bawang, garam dan sedikit air es ~ 5 ~ ',
  'Isikan ke tahu, ratakan ~ 8 ~ ',
  'Kukus sampai matang, lalu goreng sebentar bila suka ~ 20 ~ sedang'])
R('cilok','Cilok bumbu kacang','U','jajanan|sunda','s','',0,
 [(UT,'tapioka:50,tepung:10,bp:3,dbawang:3,garam:1'),('Bumbu kacang','kacang:20:goreng,cmk:3,bp:1,gmerah:4,garam:0.3,kecap:5')],
 ['Seduh sebagian tapioka dengan air mendidih, campur sisa tepung, bawang putih, daun bawang dan garam, uleni ~ 8 ~ ',
  'Bentuk bulatan, rebus sampai mengapung ~ 12 ~ sedang',
  'Ulek bumbu kacang, encerkan dengan air panas ~ 5 ~ ',
  'Sajikan cilok dengan bumbu kacang dan kecap'])
R('baksobakar','Bakso bakar','U','jajanan','s','',0,
 [(UT,'bakso:100'),('Olesan','kecap:12,stomat:5,cmk:3,bp:2,mentega:4,gula:1')],
 ['Tusuk bakso, rebus sebentar ~ 4 ~ ',
  'Campur bahan olesan ~ 2 ~ ',
  'Bakar bakso sambil diolesi sampai karamel ~ 8 ~ sedang'])
