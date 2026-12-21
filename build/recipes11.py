# Batch 11 (usulan batch 2, part 2): Sunda, Manado, Makassar, Chinese-Indo, Jajanan.
from recipes import R
UT='Bahan utama'; BH='Bumbu halus'; BU='Bumbu cemplung'; SY='Sayuran'; LN='Lainnya'; SB='Sambal'; KU='Kuah'; TB='Taburan'; AD='Adonan'

# ================= SUNDA =================
PB='Bumbu pepes (haluskan)'
R('pepesikanmas','Pepes ikan mas','L','sunda','','s',1,
 [(UT,'ikanmas:170'),(PB,'bm:8,bp:5,cmk:6,kunyit:3,kemiri:2,jahe:2,garam:1.5'),(LN,'kemangi:5,tomat:25:iris,crw:3:utuh,serai:3,rempah:1,dpisang:30')],
 ['Bersihkan ikan, kerat, lumuri bumbu halus, diamkan 15 menit ~ 15 ~ ',
  'Letakkan ikan di daun pisang dengan kemangi, tomat, rawit, serai dan daun salam, bungkus rapat ~ 5 ~ ',
  'Kukus sampai matang dan duri sedikit lunak ~ 60 ~ sedang',
  'Bakar sebentar di teflon agar wangi daun keluar ~ 6 ~ sedang'],
 'Kukus lebih lama (2 jam) bila ingin duri lunak.')
R('pepestelurikan','Pepes telur ikan','L','sunda','','s',1,
 [(UT,'telurikan:90'),(PB,'bm:8,bp:4,cmk:6,kunyit:2,kemiri:2,garam:1'),(LN,'kemangi:5,tomat:20:iris,crw:2,rempah:1,dpisang:25')],
 ['Cuci telur ikan perlahan, tiriskan, campur dengan bumbu halus tanpa dihancurkan ~ 4 ~ ',
  'Bungkus dengan daun pisang bersama kemangi, tomat, rawit dan daun salam ~ 5 ~ ',
  'Kukus sampai padat dan matang ~ 30 ~ sedang',
  'Bakar sebentar di teflon ~ 5 ~ sedang'])
R('pepesoncom','Pepes oncom','L','sunda','','s',1,
 [(UT,'oncom:100'),(BH,'bm:6,bp:3,crw:4,kencur:2,garam:1'),(LN,'kemangi:5,dpisang:20,gula:1')],
 ['Hancurkan oncom, campur dengan bumbu halus, gula dan kemangi ~ 4 ~ ',
  'Bungkus dengan daun pisang ~ 4 ~ ',
  'Kukus sampai matang ~ 25 ~ sedang',
  'Bakar sebentar di teflon ~ 5 ~ sedang'],
 'Murah. Vegan.')
R('pepesudang','Pepes udang','L','sunda','','s',1,
 [(UT,'udang:110:kupas'),(PB,'bm:8,bp:4,cmk:6,kunyit:2,kemiri:2,garam:1'),(LN,'kemangi:5,tomat:20:iris,crw:2,serai:2,rempah:1,dpisang:25')],
 ['Campur udang dengan bumbu halus ~ 3 ~ ',
  'Bungkus dengan daun pisang bersama kemangi, tomat, rawit, serai dan daun salam ~ 5 ~ ',
  'Kukus sampai matang ~ 20 ~ sedang',
  'Bakar sebentar di teflon ~ 5 ~ sedang'])
R('pepestongkol','Pepes tongkol','L','sunda','','s',1,
 [(UT,'tongkol:110:potong'),(PB,'bm:8,bp:5,cmk:8,kunyit:3,kemiri:2,garam:1.2'),(LN,'kemangi:5,tomat:25:iris,crw:3,serai:2,rempah:1,dpisang:25')],
 ['Lumuri tongkol dengan bumbu halus ~ 10 ~ ',
  'Bungkus dengan daun pisang bersama kemangi, tomat, rawit, serai dan daun salam ~ 5 ~ ',
  'Kukus sampai matang ~ 30 ~ sedang',
  'Bakar sebentar di teflon ~ 5 ~ sedang'])
R('ayamkremes','Ayam goreng kremes','L','sunda','','',1,
 [(UT,'ayam:120'),(BH,'bm:6,bp:5,kunyit:3,lengkuas:4,kemiri:2,bkering:1,garam:1.5'),('Kremesan','tepbrs:15,tapioka:5,telur:10'),(LN,'rempah:1,serai:2,minyak:40')],
 ['Ungkep ayam dengan bumbu halus, daun salam, serai dan 350 ml air sampai empuk ~ 30 ~ sedang',
  'Ambil 150 ml air ungkepan, campur dengan tepung beras, tapioka dan telur jadi adonan encer ~ 3 ~ ',
  'Goreng ayam sampai kecokelatan ~ 8 ~ sedang',
  'Kucurkan adonan dari ketinggian ke minyak panas, goreng sampai renyah jadi kremesan ~ 5 ~ sedang'],
 'Disukai anak.')
R('guramebakar','Gurame bakar kecap','L','sunda','','',1,
 [(UT,'gurame:200'),(BH,'bm:8,bp:5,kemiri:2,kunyit:2,jahe:2,garam:1'),(LN,'kecap:18,mentega:6,jnipis:4,minyak:5')],
 ['Kerat gurame, lumuri jeruk nipis dan garam ~ 10 ~ ',
  'Tumis bumbu halus, beri kecap dan mentega untuk olesan ~ 4 ~ sedang',
  'Oles ikan, bakar sambil dibalik dan dioles berulang sampai matang ~ 22 ~ sedang'])
R('liwetayam','Nasi liwet ayam suwir','U','sunda','ld','r',0,
 [(UT,'beras:75,dada:60:suwir,teri:8'),(BU,'bm:6:iris,bp:3:iris,serai:3,rempah:2,garam:1,minyak:5'),(TB,'chj:5,kemangi:3,bm:4:goreng')],
 ['Tumis bawang merah, bawang putih, serai dan daun salam sampai harum ~ 3 ~ sedang',
  'Masukkan beras, air santan atau air biasa, garam dan tumisan ke rice cooker atau kastrol ~ 2 ~ ',
  'Masak nasi; masukkan ayam suwir dan teri saat nasi hampir matang ~ 30 ~ ',
  'Aduk, beri kemangi, irisan cabai hijau dan bawang goreng'])
R('empalgentong','Empal gentong','U','sunda','ld','',1,
 [(UT,'sapi:80:potong,kol:20'),(BH,'bm:8,bp:6,kemiri:3,kunyit:3,jahe:2,lengkuas:2,bkering:1'),(BU,'serai:2,rempah:1,santan:100,garam:1.5'),(TB,'dbawang:3,cmk:3:bubuk cabai kering,bm:4:goreng')],
 ['Rebus daging sampai empuk, simpan kaldunya ~ 60 ~ kecil',
  'Tumis bumbu halus, serai dan daun salam sampai matang ~ 5 ~ sedang',
  'Masukkan tumisan dan santan ke kaldu, masak 15 menit ~ 15 ~ kecil',
  'Sajikan dengan kol iris, daun bawang, bawang goreng dan cabai kering'],
 'Khas Cirebon.')
R('seblakseafood','Seblak seafood','U','sunda','ls','',0,
 [(UT,'kerupuk:30:kerupuk mentah direndam,udang:40,cumi:30,odeng:30,telur:30,sawi:25'),(BH,'bm:5,bp:5,crw:6,kencur:3'),(LN,'kaldu:1.5,garam:0.8,minyak:10')],
 ['Rendam kerupuk mentah di air panas sampai lunak ~ 15 ~ ',
  'Tumis bumbu halus sampai harum, masukkan telur dan orak-arik ~ 4 ~ sedang',
  'Tuang 250 ml air, masukkan kerupuk, udang, cumi dan odeng ~ 6 ~ sedang',
  'Masukkan sawi, bumbui kaldu dan garam ~ 2 ~ '])
R('batagorkuah','Batagor kuah','U','sunda','ls','',0,
 [(UT,'tenggiri:50,tapioka:25,tepung:10,tahu:50,kulitgyoza:20'),(KU,'bp:3,bm:3:goreng,kaldu:1,garam:1,dbawang:3,seledri:2'),(LN,'minyak:25,crw:3')],
 ['Campur ikan giling, tapioka, tepung, garam dan sedikit air ~ 4 ~ ',
  'Isi tahu dan kulit pangsit dengan adonan ~ 8 ~ ',
  'Goreng sampai kecokelatan ~ 8 ~ sedang',
  'Didihkan 300 ml air dengan bawang putih dan kaldu, siram ke batagor, beri daun bawang, seledri dan sambal ~ 5 ~ sedang'])
R('cimol','Cimol','U','sunda','sk','',0,
 [(AD,'tapioka:60,tepung:10,bp:3:haluskan,dbawang:3,garam:1,kaldu:0.5'),(TB,'keju:5:atau bumbu balado bubuk'),(LN,'minyak:30')],
 ['Didihkan 50 ml air dengan bawang putih dan garam, siram ke campuran tapioka sedikit demi sedikit ~ 3 ~ ',
  'Uleni sampai kalis, bentuk bulat kecil ~ 8 ~ ',
  'Masukkan ke minyak yang belum panas, nyalakan api, goreng sampai mengembang ~ 10 ~ kecil',
  'Taburi keju bubuk atau bumbu balado'],
 'Mulai dari minyak dingin agar cimol tidak meletup.')
R('misro','Misro','U','sunda|jajanan','sk','',0,
 [(AD,'singkong:150:parut peras,kelapa:15,garam:0.5'),('Isi','gmerah:20:sisir'),(LN,'minyak:30')],
 ['Campur singkong parut, kelapa dan garam ~ 3 ~ ',
  'Ambil adonan, isi gula merah, bentuk lonjong dan tutup rapat ~ 8 ~ ',
  'Goreng sampai kecokelatan ~ 8 ~ sedang'],
 'Kebalikan combro: isinya gula merah. Vegan.')

# ================= MANADO =================
RC='Bumbu rica (haluskan kasar)'
R('ayambakarrica','Ayam bakar rica','L','manado','','',1,
 [(UT,'ayam:120'),(RC,'crw:10,cmk:8,bm:8,bp:5,jahe:3,garam:1'),(LN,'serai:2,rempah:1,jnipis:3,kemangi:3,minyak:8')],
 ['Tumis bumbu rica, serai dan daun jeruk sampai matang ~ 5 ~ sedang',
  'Masukkan ayam dan 200 ml air, ungkep sampai air menyusut ~ 25 ~ sedang',
  'Bakar ayam di teflon atau panggangan sambil dioles sisa bumbu ~ 10 ~ sedang',
  'Beri perasan jeruk nipis dan kemangi'])
R('tunarica','Tuna rica-rica','L','manado','','',1,
 [(UT,'tongkol:110:atau tuna segar'),(RC,'crw:10,cmk:8,bm:8,bp:5,jahe:3,garam:1'),(LN,'serai:2,rempah:1,tomat:25,kemangi:4,jnipis:3,minyak:20')],
 ['Lumuri ikan dengan jeruk nipis dan garam, goreng sebentar ~ 10 ~ sedang',
  'Tumis bumbu rica, serai dan daun jeruk sampai matang ~ 5 ~ sedang',
  'Masukkan ikan, tomat dan 50 ml air, masak sampai bumbu meresap ~ 6 ~ sedang',
  'Masukkan kemangi, aduk sebentar ~ 1 ~ '])
R('telurrica','Telur rica-rica','L','manado','','',1,
 [(UT,'telur:110:rebus kupas lalu goreng'),(RC,'crw:8,cmk:8,bm:8,bp:4,jahe:2,garam:1'),(LN,'serai:2,rempah:1,tomat:25,kemangi:4,minyak:15')],
 ['Goreng telur rebus sampai kulitnya sedikit keriput ~ 5 ~ sedang',
  'Tumis bumbu rica, serai dan daun jeruk sampai matang ~ 5 ~ sedang',
  'Masukkan telur, tomat dan 40 ml air, masak sampai meresap ~ 5 ~ sedang',
  'Masukkan kemangi ~ 1 ~ '],
 'Murah.')
R('tahutemperica','Tahu tempe rica','L','manado','','',1,
 [(UT,'tahu:70,tempe:60'),(RC,'crw:8,cmk:8,bm:8,bp:4,jahe:2,garam:1'),(LN,'serai:2,rempah:1,tomat:25,kemangi:4,minyak:20')],
 ['Potong tahu dan tempe, goreng setengah kering ~ 8 ~ sedang',
  'Tumis bumbu rica, serai dan daun jeruk sampai matang ~ 5 ~ sedang',
  'Masukkan tahu, tempe, tomat dan 40 ml air, masak sampai meresap ~ 5 ~ sedang',
  'Masukkan kemangi ~ 1 ~ '],
 'Vegan.')
R('ikankuahasam','Ikan kuah asam Manado','L','manado','','',1,
 [(UT,'kakap:110:potong,tomat:40'),(BU,'crw:5:utuh,bm:6:iris,serai:3,jahe:3,kunyit:2,rempah:1,jnipis:8,kemangi:4,garam:1.5')],
 ['Didihkan 400 ml air dengan bawang merah, serai, jahe, kunyit dan daun jeruk ~ 6 ~ sedang',
  'Masukkan ikan dan cabai rawit utuh, masak sampai matang ~ 8 ~ sedang',
  'Masukkan tomat, garam, jeruk nipis dan kemangi, matikan api ~ 2 ~ '],
 'Kuah bening asam segar, tanpa minyak.')
R('midal','Midal (mi tinutuan)','U','manado','bl','',0,
 [(UT,'mie:40,labuk:60,jagung:30,ubi:30,bayam:25,kangkung:20,kemangi:4'),(BU,'bp:3,serai:2,garam:1.2'),(SB,'crw:4,tomat:15,garam:0.3')],
 ['Rebus labu, ubi dan jagung dengan 500 ml air dan serai sampai labu hancur ~ 20 ~ sedang',
  'Masukkan mi, masak sampai matang ~ 4 ~ sedang',
  'Masukkan bayam, kangkung dan kemangi, bumbui garam ~ 3 ~ sedang',
  'Ulek rawit dan tomat dengan garam jadi dabu-dabu sederhana'])

# ================= MAKASSAR =================
R('nasgormerah','Nasi goreng merah','U','makassar','bld','',0,
 [(UT,'beras:80:jadi nasi dingin,telur:55,ayam:40:suwir'),(BH,'bm:8,bp:5,cmk:8,tomat:20'),(LN,'stomat:15,kecap:3,minyak:12,garam:0.8,timun:20,kerupuk:5')],
 ['Masak beras jadi nasi dingin ~ 30 ~ ',
  'Tumis bumbu halus sampai harum dan merah pekat ~ 4 ~ sedang',
  'Masukkan ayam suwir dan saus tomat, aduk ~ 2 ~ sedang',
  'Masukkan nasi, garam dan sedikit kecap, aduk sampai merah merata ~ 5 ~ besar',
  'Goreng telur mata sapi, sajikan dengan timun dan kerupuk ~ 3 ~ sedang'])
R('cotoayam','Coto ayam','U','makassar','ld','',1,
 [(UT,'ayam:100,ati:20'),(BH,'bm:6,bp:6,kacang:20:sangrai,bkering:1.5,jahe:2,lengkuas:3'),(BU,'serai:2,rempah:1,garam:1.5'),(TB,'dbawang:3,bm:4:goreng,jnipis:3'),(LN,'minyak:8')],
 ['Rebus ayam dan ati sampai matang, potong kecil, simpan kaldunya ~ 25 ~ sedang',
  'Haluskan kacang sangrai bersama bumbu lain, tumis sampai harum ~ 5 ~ sedang',
  'Masukkan tumisan, serai dan daun salam ke kaldu, masak sampai kuah sedikit kental ~ 15 ~ kecil',
  'Sajikan dengan ayam, taburan dan ketupat atau nasi'])
R('pallubasaayam','Pallubasa ayam','U','makassar','ld','',1,
 [(UT,'ayam:100,telur:30:kuning telur mentah'),(BH,'bm:6,bp:6,bkering:1.5,jahe:2,lengkuas:3'),(BU,'kelapa:40:sangrai sampai cokelat lalu haluskan,serai:2,rempah:1,garam:1.5'),(TB,'dbawang:3,bm:4:goreng,jnipis:3'),(LN,'minyak:8')],
 ['Rebus ayam sampai matang, potong kecil, simpan kaldunya ~ 25 ~ sedang',
  'Sangrai kelapa sampai cokelat, haluskan ~ 10 ~ kecil',
  'Tumis bumbu halus, masukkan ke kaldu bersama kelapa sangrai, serai dan daun salam ~ 15 ~ kecil',
  'Siram kuah panas ke mangkuk berisi ayam dan kuning telur, aduk; beri taburan'])
R('mietitiseafood','Mie titi seafood','U','makassar','ld','',0,
 [(UT,'mie:60:goreng kering,udang:40,cumi:30,sawi:40,wortel:15'),(KU,'bp:4,stiram:6,kecapasin:3,maizena:8,telur:25,kaldu:1,garam:0.5'),(LN,'minyak:30')],
 ['Rebus mi sebentar, tiriskan, goreng sampai kering renyah ~ 10 ~ sedang',
  'Tumis bawang putih, masukkan udang dan cumi ~ 3 ~ sedang',
  'Tuang 250 ml air, saus tiram, kecap asin dan kaldu, masukkan sawi dan wortel ~ 4 ~ sedang',
  'Kentalkan dengan larutan maizena, masukkan telur kocok sambil diaduk, siram ke mi kering ~ 3 ~ sedang'])
R('pallukaloa','Pallu kaloa (sup ikan kluwek)','L','makassar','','',1,
 [(UT,'kakap:110:potong'),(BH,'kluwek:8:ambil isinya,bm:6,bp:4,kunyit:2,cmk:3,kemiri:2'),(BU,'serai:2,lengkuas:2,asam:4,rempah:1,garam:1.5,gmerah:3'),(LN,'minyak:5')],
 ['Tumis bumbu halus sampai harum dan matang ~ 5 ~ sedang',
  'Tuang 400 ml air, masukkan serai, lengkuas, daun salam, air asam dan gula merah ~ 5 ~ sedang',
  'Masukkan ikan, masak tanpa diaduk keras sampai matang ~ 10 ~ kecil'],
 'Kuah hitam asam dari kluwek.')
R('pisangepecoklat','Pisang epe cokelat keju','U','makassar|jajanan','sk','',0,
 [(UT,'pisang:120:pisang kepok setengah matang'),(LN,'meses:10,keju:10:parut,susu:10:kental manis,mentega:4')],
 ['Panggang pisang di teflon dengan sedikit mentega sampai layu ~ 6 ~ sedang',
  'Tekan pisang dengan talenan sampai pipih ~ 1 ~ ',
  'Panggang lagi sebentar, beri meses, keju dan susu kental manis ~ 3 ~ kecil'])

# ================= CHINESE-INDO =================
R('ayamsaustiram','Ayam saus tiram','L','chindo','','',1,
 [(UT,'dada:110:potong dadu,brokoli:40,paprika:20'),(LN,'stiram:12,kecapasin:3,bp:5,bombay:20,jahe:2,maizena:4,gula:1,minyak:10')],
 ['Lumuri ayam dengan sedikit maizena dan kecap asin, tumis sampai matang, sisihkan ~ 6 ~ besar',
  'Tumis bawang putih, jahe dan bombay ~ 2 ~ sedang',
  'Masukkan brokoli, paprika, saus tiram, gula dan 60 ml air ~ 3 ~ sedang',
  'Masukkan ayam, kentalkan dengan sisa maizena ~ 2 ~ sedang'])
R('ayamladahitam','Ayam lada hitam','L','chindo','','',1,
 [(UT,'dada:110:iris,paprika:25,bombay:30'),(LN,'bkering:2:merica hitam kasar,stiram:8,kecap:6,kecapasin:3,bp:5,mentega:5,maizena:4,minyak:8')],
 ['Lumuri ayam dengan kecap asin dan maizena, tumis sampai matang, sisihkan ~ 6 ~ besar',
  'Tumis bawang putih dan bombay dengan mentega ~ 2 ~ sedang',
  'Masukkan merica hitam, saus tiram, kecap dan 60 ml air ~ 2 ~ sedang',
  'Masukkan ayam dan paprika, aduk sampai saus mengental ~ 3 ~ besar'])
R('udangasammanis','Udang asam manis','L','chindo','','',1,
 [(UT,'udang:110,nanas:30,paprika:20,bombay:25'),('Saus','stomat:20,cuka:4,gula:6,garam:0.5,maizena:5,bp:4'),(LN,'tepung:15,minyak:25')],
 ['Gulingkan udang di tepung, goreng sampai renyah ~ 5 ~ sedang',
  'Tumis bawang putih, bombay, paprika dan nanas ~ 3 ~ sedang',
  'Masukkan saus tomat, cuka, gula, garam dan 80 ml air, kentalkan dengan maizena ~ 3 ~ sedang',
  'Masukkan udang, aduk cepat ~ 1 ~ '])
R('tahusaustiram','Tahu saus tiram','L','chindo','','',1,
 [(UT,'tahu:140:potong dadu,pakcoy:40'),(LN,'stiram:12,kecapasin:3,bp:5,bombay:15,maizena:4,gula:1,minyak:20')],
 ['Goreng tahu sampai kulitnya kecokelatan ~ 8 ~ sedang',
  'Tumis bawang putih dan bombay ~ 2 ~ sedang',
  'Masukkan saus tiram, kecap asin, gula dan 80 ml air, kentalkan dengan maizena ~ 3 ~ sedang',
  'Masukkan tahu dan pakcoy, aduk sampai pakcoy layu ~ 2 ~ sedang'],
 'Murah.')
R('saposeafood','Sapo tahu seafood','L','chindo','','',1,
 [(UT,'tahu:90,udang:40,cumi:30,sawi:30,wortel:15,jamur:25'),(LN,'stiram:10,kecapasin:3,bp:5,jahe:2,maizena:5,minyak:15')],
 ['Potong tahu, goreng sampai kecokelatan ~ 8 ~ sedang',
  'Tumis bawang putih dan jahe, masukkan udang dan cumi ~ 3 ~ sedang',
  'Masukkan wortel, jamur, saus tiram, kecap asin dan 150 ml air ~ 4 ~ sedang',
  'Masukkan tahu dan sawi, kentalkan dengan maizena ~ 3 ~ sedang'])
R('fuyunghaiudang','Fuyunghai udang','L','chindo','','',1,
 [(UT,'telur:80,udang:40:cincang kasar,kol:20,wortel:10,dbawang:4'),('Saus','stomat:15,gula:3,cuka:2,maizena:4,polong:10'),(LN,'tepung:8,garam:0.8,minyak:20')],
 ['Kocok telur dengan tepung dan garam, masukkan udang dan sayuran ~ 3 ~ ',
  'Goreng adonan di minyak cukup banyak sampai mengembang dan matang ~ 6 ~ sedang',
  'Didihkan 100 ml air dengan saus tomat, gula dan cuka, kentalkan dengan maizena, masukkan kacang polong ~ 4 ~ sedang',
  'Siram saus di atas fuyunghai'])
R('capcayseafood','Capcay seafood','V','chindo','','',0,
 [(SY,'kol:30,wortel:20,brokoli:30,sawi:30,jamur:20'),(UT,'udang:30,cumi:20,bakso:20'),(LN,'bp:4,stiram:8,kecapasin:2,maizena:4,garam:0.3,minyak:8')],
 ['Tumis bawang putih sampai harum ~ 2 ~ sedang',
  'Masukkan udang, cumi dan bakso ~ 3 ~ sedang',
  'Masukkan wortel, brokoli dan jamur, lalu 120 ml air ~ 4 ~ sedang',
  'Masukkan kol, sawi, saus tiram dan kecap asin, kentalkan dengan maizena ~ 3 ~ besar'])
R('kwetiausiramayam','Kwetiau siram ayam','U','chindo','ld','',0,
 [(UT,'kwetiau:70,dada:60:iris,sawi:40'),(KU,'bp:4,stiram:8,kecapasin:3,kecap:5,maizena:8,telur:25,garam:0.5'),(LN,'minyak:12')],
 ['Rendam kwetiau kering di air panas sampai lunak, tiriskan ~ 8 ~ ',
  'Goreng kwetiau dengan sedikit kecap dan minyak sampai sedikit gosong, tata di piring ~ 4 ~ besar',
  'Tumis bawang putih dan ayam, tuang 250 ml air, saus tiram dan kecap asin, masukkan sawi ~ 6 ~ sedang',
  'Kentalkan dengan maizena, masukkan telur kocok, siram ke kwetiau ~ 3 ~ sedang'])
R('bihunkuahayam','Bihun kuah ayam','U','chindo','bld','',0,
 [(UT,'bihun:50,dada:60:iris,sawi:30,wortel:15'),(KU,'bp:4:goreng,kaldu:1.5,kecapasin:2,garam:1,bkering:0.3'),(TB,'dbawang:3,seledri:2,bm:3:goreng')],
 ['Seduh bihun dengan air panas, tiriskan ~ 4 ~ ',
  'Didihkan 400 ml air dengan bawang putih goreng, masukkan ayam ~ 8 ~ sedang',
  'Masukkan wortel dan sawi, bumbui kaldu, kecap asin, garam dan merica ~ 4 ~ sedang',
  'Siram ke bihun, beri taburan'])
R('nasitimayam','Nasi tim ayam','U','chindo','bl','s',0,
 [(UT,'beras:70,ayam:70:potong kecil,jamur:20'),(LN,'kecap:8,kecapasin:3,stiram:4,bp:4,jahe:2,minyak:5'),(KU,'kaldu:1,sawi:20,garam:0.5,dbawang:3')],
 ['Tumis bawang putih dan jahe, masukkan ayam, jamur, kecap, kecap asin dan saus tiram ~ 6 ~ sedang',
  'Taruh tumisan di dasar mangkuk tahan panas, isi beras dan air secukupnya ~ 3 ~ ',
  'Kukus sampai nasi matang ~ 45 ~ sedang',
  'Balik ke piring, sajikan dengan kuah kaldu sawi ~ 5 ~ sedang'])
R('bakmipangsit','Bakmi ayam pangsit','U','chindo','ld','',0,
 [(UT,'mie:70,dada:60:dadu,sawi:30,kulitgyoza:20'),('Isi pangsit','udang:20:cincang,bp:2,garam:0.3'),(LN,'kecap:10,stiram:4,minyak:12,bp:4,jamur:15,dbawang:3,kaldu:1,garam:0.5')],
 ['Tumis bawang putih, ayam dan jamur dengan kecap dan saus tiram sampai matang ~ 8 ~ sedang',
  'Isi kulit pangsit dengan udang cincang, rebus sampai mengapung ~ 8 ~ sedang',
  'Rebus mi dan sawi, aduk mi dengan minyak bawang dan sedikit kecap ~ 5 ~ besar',
  'Sajikan mi dengan topping ayam, pangsit rebus dan kuah kaldu'])
R('pangsitgoreng','Pangsit goreng','U','chindo|jajanan','sk','',0,
 [(UT,'kulitgyoza:40,dada:40:cincang,udang:20:cincang'),(LN,'bp:3,dbawang:3,kecapasin:2,maizena:3,garam:0.5,minyak:30,stomat:10')],
 ['Campur ayam, udang, bawang putih, daun bawang, kecap asin, maizena dan garam ~ 4 ~ ',
  'Isi kulit pangsit, lipat dan rekatkan dengan air ~ 10 ~ ',
  'Goreng sampai renyah keemasan ~ 6 ~ sedang',
  'Sajikan dengan saus tomat atau saus sambal'])

# ================= JAJANAN =================
R('risolsayur','Risol sayur','U','jajanan','sk','',0,
 [('Kulit','tepung:30,telur:15,susu:40,garam:0.3'),('Isi','kentang:40:dadu,wortel:25:dadu,buncis:15,bp:3,bm:3,garam:0.5,bkering:0.3,tepung:5'),(LN,'tproti:15,telur:15,minyak:30')],
 ['Kocok tepung, telur, susu dan garam, buat dadar tipis di teflon ~ 10 ~ kecil',
  'Tumis bawang, kentang, wortel dan buncis, beri sedikit air dan tepung sampai mengental ~ 10 ~ sedang',
  'Isi kulit dengan tumisan, gulung, celup ke telur dan gulingkan di tepung roti ~ 8 ~ ',
  'Goreng sampai keemasan ~ 6 ~ sedang'])
R('martabakmi','Martabak mi','U','jajanan|indo','bsk','',0,
 [(UT,'mie:40:rebus,telur:60,kol:20:iris,dbawang:4'),(LN,'bm:4:iris,bp:2,cmk:2:iris,garam:0.6,bkering:0.3,minyak:10')],
 ['Rebus mi, tiriskan ~ 4 ~ besar',
  'Kocok telur dengan garam, merica, bawang, cabai, kol dan daun bawang ~ 2 ~ ',
  'Masukkan mi, aduk rata ~ 1 ~ ',
  'Goreng di teflon seperti dadar tebal, balik sampai kedua sisi matang ~ 8 ~ sedang'],
 'Murah dan cepat.')
R('lumpiaayam','Lumpia ayam','U','jajanan','sk','',0,
 [(UT,'kulitlumpia:30,dada:40:cincang,wortel:20:korek api,rebung:20:iris rebus,telur:15'),(LN,'bp:3,bm:3,kecapasin:2,stiram:3,garam:0.3,minyak:30')],
 ['Tumis bawang, ayam cincang, wortel dan rebung, bumbui saus tiram dan kecap asin ~ 8 ~ sedang',
  'Masukkan telur, aduk sampai matang dan kering, dinginkan ~ 3 ~ sedang',
  'Isi kulit lumpia, gulung rapat ~ 8 ~ ',
  'Goreng sampai renyah ~ 6 ~ sedang'])
R('tahuwalik','Tahu walik','U','jajanan|sunda','sk','',0,
 [(UT,'tahu:80:tahu pong segitiga,dada:30:cincang'),(AD,'tapioka:20,bp:3,dbawang:3,garam:0.6,bkering:0.3'),(LN,'minyak:30')],
 ['Belah tahu, balik bagian dalamnya ke luar ~ 5 ~ ',
  'Campur ayam cincang, tapioka, bawang putih, daun bawang, garam dan merica ~ 3 ~ ',
  'Isi tahu dengan adonan ~ 6 ~ ',
  'Goreng sampai isi matang dan kulit renyah ~ 8 ~ sedang'])
R('tahucrispy','Tahu crispy','U','jajanan','sk','',0,
 [(UT,'tahu:100:potong dadu'),(AD,'tepung:20,maizena:8,bp:2,bkering:0.4,garam:0.8,kaldu:0.5'),(LN,'minyak:30')],
 ['Celup tahu ke air dingin lalu gulingkan di campuran tepung, ulangi dua kali agar keriting ~ 6 ~ ',
  'Goreng di minyak panas sampai renyah ~ 6 ~ sedang'],
 'Disukai anak.')
R('otakgoreng','Otak-otak goreng','U','jajanan|palembang','sk','',0,
 [(AD,'tenggiri:60,tapioka:25,santan:15,telur:10,bp:2,dbawang:3,garam:1'),(SB,'kacang:20,crw:2,gula:3,cuka:2,garam:0.3'),(LN,'minyak:25')],
 ['Campur ikan giling, tapioka, santan, telur, bawang putih, daun bawang dan garam ~ 4 ~ ',
  'Bentuk lonjong, rebus sampai mengapung ~ 8 ~ sedang',
  'Iris, goreng sampai kecokelatan ~ 6 ~ sedang',
  'Ulek kacang goreng, cabai, gula, cuka dan air untuk saus ~ 5 ~ '])
R('pisgorpasir','Pisang goreng pasir','U','jajanan|indo','sk','',0,
 [(UT,'pisang:120:pisang kepok'),(AD,'tepung:20,tepbrs:5,gula:4,garam:0.2'),(LN,'tproti:20,minyak:30')],
 ['Kupas pisang, belah atau pipihkan ~ 3 ~ ',
  'Buat adonan kental dari tepung, gula, garam dan air ~ 3 ~ ',
  'Celup pisang ke adonan, gulingkan di tepung roti ~ 4 ~ ',
  'Goreng sampai keemasan renyah ~ 6 ~ sedang'])
R('pukiskeju','Kue pukis keju','U','jajanan','bsk','',0,
 [(AD,'tepung:40,telur:25,santan:30,gula:12,ragi:1,mentega:5,garam:0.2'),('Topping','keju:10:parut')],
 ['Kocok telur dan gula sampai mengembang, masukkan tepung, ragi dan santan ~ 8 ~ ',
  'Diamkan adonan tertutup sampai berbuih ~ 45 ~ ',
  'Panaskan cetakan pukis, oles mentega, tuang adonan ~ 3 ~ kecil',
  'Beri keju, tutup, masak sampai matang ~ 8 ~ kecil'],
 'Butuh cetakan pukis.')
R('bolukukus','Bolu kukus','U','jajanan','sk','s',0,
 [(AD,'tepung:35,telur:25,gula:20,susu:15,bakingsoda:1,mentega:5'),(LN,'coklat:2:untuk warna, opsional')],
 ['Kocok telur dan gula sampai putih kental ~ 8 ~ ',
  'Masukkan tepung dan soda kue bergantian dengan susu, aduk perlahan ~ 3 ~ ',
  'Masukkan mentega leleh; bagi dua dan beri cokelat bubuk pada satu bagian bila suka ~ 2 ~ ',
  'Tuang ke cetakan beralas kertas, kukus dengan api besar sampai merekah ~ 15 ~ besar'],
 'Jangan buka tutup kukusan di 10 menit pertama.')
R('pudingcoklat','Puding cokelat','U','jajanan','sk','',0,
 [(UT,'susu:150,agar:1,coklat:8,gula:15,maizena:3')],
 ['Campur susu, agar-agar, cokelat bubuk, gula dan maizena dalam panci ~ 2 ~ ',
  'Masak sambil diaduk terus sampai mendidih ~ 6 ~ sedang',
  'Tuang ke cetakan, dinginkan lalu simpan di kulkas ~ 60 ~ '])
R('getuklindri','Getuk lindri','U','jajanan|jateng','sk','s',0,
 [(UT,'singkong:150'),(LN,'gula:15,mentega:5,susu:10:kental manis,garam:0.3,kelapa:15:kukus dengan garam')],
 ['Kukus singkong sampai empuk, buang seratnya ~ 30 ~ sedang',
  'Haluskan selagi panas dengan gula, mentega, susu dan garam ~ 6 ~ ',
  'Bagi dan beri pewarna makanan bila suka, giling atau cetak memanjang ~ 8 ~ ',
  'Potong-potong, sajikan dengan kelapa parut kukus'],
 'Vegan bila tanpa mentega dan susu.')
R('cirengisi','Cireng isi ayam','U','sunda|jajanan','sk','',0,
 [(AD,'tapioka:60,tepung:10,bp:3,dbawang:3,garam:1'),('Isi','dada:30:cincang,cmk:3,bp:2,garam:0.3,stomat:5'),(LN,'minyak:30')],
 ['Tumis isi ayam dengan cabai, bawang putih, garam dan saus sampai kering ~ 6 ~ sedang',
  'Siram tapioka dengan 60 ml air mendidih berbumbu, uleni sampai bisa dibentuk ~ 4 ~ ',
  'Pipihkan adonan, isi ayam, tutup rapat ~ 8 ~ ',
  'Goreng sampai renyah ~ 7 ~ sedang'])
