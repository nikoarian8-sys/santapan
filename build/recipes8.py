# Batch 8: Western, Italia, Jepang, Korea, Thailand
from recipes import R
UT='Bahan utama'; BH='Bumbu halus'; SY='Sayuran'; LN='Lainnya'; SA='Saus'; KU='Kuah'

# ================= WESTERN =================
R('frenchtoast','French toast','U','western','b','',0,
 [(UT,'roti:60,telur:40,susu:40,gula:4,kayumanis:0.2'),(LN,'mentega:6,madu:8:atau gula halus,pisang:40:opsional')],
 ['Kocok telur, susu, gula dan kayu manis ~ 2 ~ ',
  'Celup roti sebentar di kedua sisi ~ 2 ~ ',
  'Panggang di teflon dengan mentega sampai keemasan ~ 6 ~ sedang',
  'Sajikan dengan madu dan potongan pisang'])
R('scrambled','Scrambled egg & toast','U','western','b','',0,
 [(UT,'telur:70,susu:15,roti:40,mentega:6'),(LN,'garam:0.5,bkering:0.3,tomat:30,dbawang:2')],
 ['Kocok telur, susu, garam dan merica ~ 1 ~ ',
  'Masak di mentega dengan api kecil sambil terus diaduk pelan sampai lembut ~ 4 ~ kecil',
  'Panggang roti, sajikan dengan telur dan tomat'])
R('clubsandwich','Club sandwich','U','western','bl','',0,
 [(UT,'roti:75,dada:50:panggang iris,telur:50:dadar,kejuslice:20,smokedbeef:20'),(SY,'selada:15,tomat:25,timun:15'),(LN,'mayo:10,mentega:4,kentang:60:goreng (opsional)')],
 ['Panggang roti dengan sedikit mentega ~ 4 ~ sedang',
  'Panggang dada ayam berbumbu garam dan merica, iris ~ 12 ~ sedang',
  'Susun 3 lapis roti dengan mayones, ayam, telur, keju, smoked beef dan sayuran ~ 5 ~ ',
  'Potong segitiga, sematkan tusuk gigi'])
R('hotdog','Hot dog rumahan','U','western','ls','',0,
 [(UT,'rotiburger:60:roti hot dog,sosis:60'),(LN,'bombay:20:tumis,mentega:4,stomat:10,mayo:8,kejuslice:10:opsional')],
 ['Belah sosis, panggang atau goreng sebentar ~ 5 ~ sedang',
  'Tumis bombay iris dengan mentega sampai kecokelatan ~ 5 ~ sedang',
  'Hangatkan roti, isi sosis, bombay, saus dan mayones'])
R('macncheese','Mac and cheese','U','western','ld','',0,
 [(UT,'pasta:80:makaroni,keju:35,susu:100,mentega:10,tepung:8'),(LN,'garam:0.5,bkering:0.3,smokedbeef:20:opsional')],
 ['Rebus makaroni sampai al dente ~ 9 ~ besar',
  'Lelehkan mentega, masukkan tepung, aduk 1 menit, tuang susu sedikit-sedikit sambil diaduk ~ 5 ~ kecil',
  'Masukkan keju parut sampai leleh, bumbui garam dan merica ~ 3 ~ kecil',
  'Aduk makaroni dengan saus keju'])
R('pizzateflon','Pizza teflon','U','western','d','',0,
 [('Adonan','tepung:60,ragi:1,gula:2,garam:0.5,minyak:4'),('Topping','stomat:20,tomat:20,mozza:40,sosis:30,bombay:10,paprika:15')],
 ['Uleni tepung, ragi, gula, garam, minyak dan air hangat; diamkan 45 menit ~ 50 ~ ',
  'Pipihkan sesuai ukuran teflon, panggang satu sisi dengan api kecil ~ 5 ~ kecil',
  'Balik, oles saus, tata topping dan keju ~ 3 ~ ',
  'Tutup dan masak sampai keju leleh dan bawah renyah ~ 8 ~ kecil'],
 'Tanpa oven.')
R('shepherdpie','Shepherd\'s pie','U','western','d','o',0,
 [(UT,'sapig:80,wortel:25,polong:20,bombay:20'),('Kentang tumbuk','kentang:150,mentega:10,susu:30,keju:10'),(LN,'stomat:10,bp:3,garam:1,bkering:0.5,tepung:3')],
 ['Kukus kentang, haluskan dengan mentega, susu dan garam ~ 20 ~ sedang',
  'Tumis bombay, bawang putih dan daging, masukkan wortel, polong, saus tomat dan sedikit air, kentalkan dengan tepung ~ 12 ~ sedang',
  'Tata daging di pinggan, tutup kentang, beri keju ~ 5 ~ ',
  'Panggang di oven 200°C sampai kecokelatan ~ 20 ~ '])
R('creamsoup','Cream soup ayam jagung','U','western','ld','',0,
 [(UT,'dada:50:dadu,jagung:40,wortel:20,kentang:40'),(KU,'mentega:8,tepung:8,susu:100,bombay:15,bp:2,garam:1,bkering:0.3')],
 ['Tumis bombay dan bawang putih dengan mentega, masukkan tepung ~ 3 ~ sedang',
  'Tuang 150 ml air dan susu sedikit-sedikit sambil diaduk ~ 4 ~ kecil',
  'Masukkan ayam, kentang, wortel dan jagung, masak sampai empuk dan kental ~ 15 ~ kecil',
  'Bumbui garam dan merica'])
R('friedchicken','Fried chicken crispy','L','western','','a',0,
 [(UT,'ayam:130'),('Marinasi','bp:3,garam:1,bkering:0.5,susu:30'),('Tepung','tepung:35,maizena:8,garam:1,bkering:0.5,bakingsoda:0.5'),(LN,'minyak:40')],
 ['Marinasi ayam dengan susu, bawang putih, garam dan merica minimal 30 menit ~ 30 ~ ',
  'Gulingkan di campuran tepung, celup air es, gulingkan lagi sambil dicubit agar keriting ~ 5 ~ ',
  'Goreng terendam di api sedang sampai matang dan keemasan (atau air fryer 20 menit 190°C) ~ 15 ~ sedang'])
R('cordonbleu','Chicken cordon bleu','L','western','','a',0,
 [(UT,'dada:120:pipihkan,smokedbeef:20,kejuslice:20'),('Balutan','tepung:10,telur:20,tproti:20'),(SA,'susu:60,mentega:5,tepung:5,keju:10,garam:0.3'),(LN,'minyak:30')],
 ['Pipihkan dada ayam, bumbui garam merica, isi smoked beef dan keju, gulung ~ 8 ~ ',
  'Balur tepung, telur, lalu tepung roti ~ 5 ~ ',
  'Goreng di api sedang sampai matang (atau air fryer 18 menit) ~ 15 ~ sedang',
  'Buat saus keju dari mentega, tepung, susu dan keju ~ 5 ~ kecil'])
R('beefstew','Beef stew','L','western','','',0,
 [(UT,'sapi:90:dadu,kentang:60,wortel:40,bombay:25'),(LN,'stomat:15,tepung:5,bp:3,rempah:1:daun salam,bkering:1,garam:1,mentega:6')],
 ['Balur daging dengan tepung, garam dan merica, cokelatkan di mentega ~ 6 ~ besar',
  'Masukkan bombay dan bawang putih, lalu 400 ml air, saus tomat dan salam ~ 4 ~ ',
  'Masak sampai daging empuk ~ 60 ~ kecil',
  'Masukkan kentang dan wortel, masak sampai empuk dan kuah kental ~ 20 ~ kecil'])
R('swedishmeatball','Swedish meatball & mashed potato','L','western','','',0,
 [(UT,'sapig:90,tproti:8,telur:10,bombay:10:cincang,garam:1,bkering:0.5'),(SA,'mentega:6,tepung:5,susu:60,kecap:3,garam:0.3'),('Kentang tumbuk','kentang:120,mentega:8,susu:25,garam:0.5')],
 ['Campur daging, tepung roti, telur, bombay, garam dan merica, bentuk bola kecil ~ 10 ~ ',
  'Goreng bola daging di sedikit mentega sampai matang ~ 10 ~ sedang',
  'Di wajan yang sama, masukkan tepung lalu susu dan kecap jadi saus krim ~ 5 ~ kecil',
  'Kukus kentang, haluskan dengan mentega, susu dan garam ~ 20 ~ sedang'])
R('bbqwings','BBQ chicken wings','L','western','','o|a',0,
 [(UT,'ayam:140:sayap'),(SA,'stomat:15,kecap:10,madu:8,bp:3,cuka:2,bkering:0.5,garam:0.5')],
 ['Campur bahan saus, marinasi sayap minimal 30 menit ~ 30 ~ ',
  'Panggang di oven 200°C atau air fryer, balik dan oles saus di tengah waktu ~ 25 ~ '])
R('fishlemon','Fish fillet saus lemon butter','L','western','','',0,
 [(UT,'dori:120,tepung:10'),(SA,'butter:12,lemon:15:peras,bp:3,cream:20,garam:0.5,bkering:0.3,seledri:2'),(LN,'minyak:8')],
 ['Bumbui ikan dengan garam dan merica, balur tipis tepung ~ 3 ~ ',
  'Panggang di wajan berminyak sampai keemasan ~ 8 ~ sedang',
  'Lelehkan butter, tumis bawang putih, masukkan perasan lemon dan krim ~ 3 ~ kecil',
  'Siram saus ke ikan, beri seledri'])

# ================= ITALIA =================
R('arrabbiata','Penne arrabbiata','U','italia','ld','',0,
 [(UT,'pasta:85:penne'),(SA,'tomat:100:cincang,stomat:10,bp:5,cmk:5:atau cabai kering,minyak:10:zaitun bila ada,garam:1,gula:1,parmesan:5')],
 ['Rebus penne di air bergaram sampai al dente ~ 11 ~ besar',
  'Tumis bawang putih dan cabai di minyak, masukkan tomat, saus, garam dan gula ~ 12 ~ kecil',
  'Aduk penne dengan saus dan sedikit air rebusan, beri parmesan'])
R('marinaraseafood','Spageti marinara seafood','U','italia','ld','',0,
 [(UT,'pasta:80,udang:40,cumi:40,kerang:40'),(SA,'tomat:80,stomat:10,bp:5,bombay:15,minyak:10,garam:1,bkering:0.3,seledri:2')],
 ['Rebus spageti sampai al dente ~ 10 ~ besar',
  'Tumis bawang putih dan bombay, masukkan tomat dan saus, masak 8 menit ~ 8 ~ sedang',
  'Masukkan seafood, masak sampai matang ~ 5 ~ sedang',
  'Aduk dengan spageti, beri seledri'])
R('pastapesto','Pasta pesto','U','italia','ld','b',0,
 [(UT,'pasta:85'),('Pesto','kemangi:25:atau basil,kacang:10:atau kacang mete,parmesan:10,bp:3,minyak:20,garam:0.5'),(LN,'dada:50:opsional, panggang iris')],
 ['Blender kemangi, kacang, parmesan, bawang putih, minyak dan garam jadi pesto ~ 4 ~ ',
  'Rebus pasta sampai al dente ~ 10 ~ besar',
  'Aduk pasta panas dengan pesto dan sedikit air rebusan, beri ayam bila dipakai'],
 'Kemangi sebagai pengganti basil yang mudah didapat.')
R('pastatuna','Pasta tuna lemon','U','italia','ld','',0,
 [(UT,'pasta:85,tuna:50'),(LN,'bp:4,lemon:10:parut kulit & peras,cmk:2,minyak:10,garam:0.5,seledri:2,parmesan:5')],
 ['Rebus pasta sampai al dente ~ 10 ~ besar',
  'Tumis bawang putih dan cabai, masukkan tuna ~ 3 ~ sedang',
  'Masukkan pasta, perasan dan parutan lemon, garam dan sedikit air rebusan ~ 2 ~ ',
  'Taburi seledri dan parmesan'])
R('gnocchi','Gnocchi saus tomat','U','italia','ld','',0,
 [(UT,'kentang:150,tepung:45,telur:10,garam:1'),(SA,'tomat:80,stomat:10,bp:4,minyak:8,garam:0.5,keju:10,kemangi:2')],
 ['Kukus kentang, haluskan selagi panas, campur tepung, telur dan garam jadi adonan lembut ~ 25 ~ ',
  'Gulung memanjang, potong-potong, tekan dengan garpu ~ 10 ~ ',
  'Rebus sampai mengapung ~ 3 ~ besar',
  'Aduk dengan saus tomat bawang putih, beri keju dan kemangi ~ 8 ~ sedang'])
R('margherita','Pizza margherita','U','italia','d','o',0,
 [('Adonan','tepung:70,ragi:1,gula:2,garam:1,minyak:5'),('Topping','tomat:40,stomat:15,mozza:50,kemangi:3,minyak:3')],
 ['Uleni adonan dengan air hangat, diamkan sampai mengembang ~ 60 ~ ',
  'Pipihkan tipis, oles saus tomat, tata irisan tomat dan mozzarella ~ 5 ~ ',
  'Panggang di oven panas 230°C sampai pinggir kecokelatan ~ 12 ~ ',
  'Beri kemangi segar dan minyak'])
R('minestrone','Minestrone','U','italia','ld','',0,
 [(UT,'pasta:25:makaroni kecil,kacmerah:20:rebus,wortel:30,kentang:40,buncis:20,tomat:50,bombay:20'),(LN,'bp:3,stomat:8,minyak:6,garam:1,bkering:0.5,parmesan:5')],
 ['Tumis bombay dan bawang putih, masukkan wortel dan kentang ~ 5 ~ sedang',
  'Tuang 400 ml air, tomat dan saus, masak 15 menit ~ 15 ~ sedang',
  'Masukkan makaroni, buncis dan kacang merah, masak sampai matang ~ 10 ~ sedang',
  'Bumbui, taburi parmesan'])
R('frittata','Frittata sayur','U','italia|sehat','b','',0,
 [(UT,'telur:80,susu:15,kentang:40:rebus dadu,bayam:20,tomat:20,keju:10'),(LN,'bombay:10,garam:0.5,bkering:0.3,minyak:5')],
 ['Tumis bombay dan kentang, masukkan bayam ~ 4 ~ sedang',
  'Kocok telur, susu, garam dan merica, tuang ke wajan, tata tomat dan keju ~ 2 ~ ',
  'Tutup dan masak di api kecil sampai set ~ 10 ~ kecil'])
R('parmigiana','Chicken parmigiana','L','italia','','o',0,
 [(UT,'dada:120:pipihkan'),('Balutan','telur:15,tproti:20,parmesan:5'),(SA,'tomat:60,stomat:10,bp:3,garam:0.5,mozza:30'),(LN,'minyak:20')],
 ['Balut ayam dengan telur dan tepung roti campur parmesan, goreng sampai keemasan ~ 12 ~ sedang',
  'Masak saus tomat bawang putih ~ 8 ~ sedang',
  'Tata ayam di pinggan, siram saus, tutup mozzarella ~ 3 ~ ',
  'Panggang di oven 200°C sampai keju leleh ~ 10 ~ '])
R('bruschetta','Bruschetta tomat','U','italia','s','',0,
 [(UT,'roti:50:roti baguette atau roti tawar,tomat:50:dadu,bp:3,kemangi:3,minyak:6,garam:0.3')],
 ['Panggang roti sampai renyah, gosok dengan bawang putih ~ 5 ~ sedang',
  'Campur tomat, kemangi iris, minyak dan garam ~ 3 ~ ',
  'Tata di atas roti, sajikan segera'])
R('pannacotta','Panna cotta','U','italia','s','',0,
 [(UT,'cream:60,susu:40,gula:10,agar:0.5'),('Saus','mangga:40:blender atau stroberi')],
 ['Panaskan krim, susu dan gula sampai hampir mendidih, masukkan agar-agar dan aduk sampai larut ~ 6 ~ kecil',
  'Tuang ke gelas, dinginkan di kulkas sampai set ~ 120 ~ ',
  'Sajikan dengan saus mangga'])

# ================= JEPANG =================
R('gyudon','Gyudon','U','jepang','ld','',0,
 [(UT,'beras:75,sapi:90:slice tipis,bombay:40'),(SA,'kecapasin:12,mirin:10,gula:5,jahe:2'),(LN,'telur:50:opsional, onsen/ceplok,dbawang:3')],
 ['Masak 120 ml air dengan kecap asin, mirin, gula dan jahe ~ 3 ~ sedang',
  'Masukkan bombay iris, masak sampai layu ~ 5 ~ sedang',
  'Masukkan daging slice, masak sebentar sampai matang ~ 3 ~ sedang',
  'Sajikan di atas nasi dengan kuahnya, beri daun bawang'])
R('katsudon','Katsudon','U','jepang','ld','',0,
 [(UT,'beras:75,dada:100:pipihkan,telur:55,bombay:30'),('Balutan','tepung:10,telur:15,tproti:20'),(SA,'kecapasin:10,mirin:8,gula:4'),(LN,'minyak:25,dbawang:3')],
 ['Balut ayam dengan tepung, telur dan tepung roti, goreng sampai keemasan, potong ~ 12 ~ sedang',
  'Masak 100 ml air dengan kecap asin, mirin, gula dan bombay iris ~ 5 ~ sedang',
  'Taruh katsu, tuang telur kocok, tutup sampai setengah matang ~ 2 ~ kecil',
  'Sajikan di atas nasi'])
R('okonomiyaki','Okonomiyaki','U','jepang','ld','',0,
 [(UT,'tepung:35,telur:30,kol:80:iris halus,udang:30:atau ayam,dbawang:5'),(SA,'stomat:8,kecap:6,stiram:3:saus okonomi,mayo:8'),(LN,'minyak:6')],
 ['Campur tepung, telur dan 50 ml air, masukkan kol, udang dan daun bawang ~ 5 ~ ',
  'Tuang tebal ke wajan berminyak, tutup dan masak tiap sisi sampai matang ~ 12 ~ kecil',
  'Campur saus tomat, kecap dan saus tiram jadi saus okonomi ~ 1 ~ ',
  'Oles saus dan beri mayones di atasnya'])
R('onigiri','Onigiri tuna mayo','U','jepang','bs','',0,
 [(UT,'beras:70:nasi hangat,tuna:30,mayo:8,nori:2,garam:0.5'),(LN,'kecapasin:2:opsional')],
 ['Campur tuna dengan mayones ~ 2 ~ ',
  'Basahi tangan dengan air garam, ambil nasi, beri isi tuna, bentuk segitiga ~ 8 ~ ',
  'Balut dengan nori'])
R('tamagoyaki','Tamagoyaki','L','jepang','b','',0,
 [(UT,'telur:80,gula:4,kecapasin:2,mirin:3'),(LN,'minyak:4')],
 ['Kocok telur dengan gula, kecap asin dan mirin ~ 2 ~ ',
  'Tuang tipis ke wajan, gulung saat setengah matang, dorong ke ujung ~ 3 ~ kecil',
  'Ulangi lapis demi lapis sampai telur habis ~ 6 ~ kecil',
  'Potong setelah agak dingin'])
R('salmonteriyaki','Salmon teriyaki','L','jepang','','',0,
 [(UT,'salmon:110'),(SA,'kecapasin:10,mirin:10,gula:4,madu:3,jahe:2'),(LN,'minyak:4,wijen:1')],
 ['Panggang salmon di wajan berminyak, kulit di bawah, sampai hampir matang ~ 8 ~ sedang',
  'Tuang campuran saus, masak sambil disiram sampai mengental dan mengilap ~ 3 ~ sedang',
  'Taburi wijen'])
R('yakitori','Yakitori','L','jepang','','',0,
 [(UT,'ayam:110:paha fillet dadu,dbawang:10:potong'),(SA,'kecapasin:10,mirin:8,gula:5')],
 ['Tusuk ayam berselang daun bawang ~ 8 ~ ',
  'Masak saus sampai agak kental ~ 4 ~ kecil',
  'Bakar sate sambil dioles saus beberapa kali ~ 12 ~ sedang'])
R('ebifurai','Ebi furai','L','jepang','','a',0,
 [(UT,'udang:110:besar, kupas sisakan ekor'),('Balutan','tepung:10,telur:15,tproti:20'),(LN,'mayo:10,minyak:25,kol:30:iris halus')],
 ['Torehkan bagian perut udang agar lurus, bumbui garam ~ 5 ~ ',
  'Balut tepung, telur dan tepung roti ~ 5 ~ ',
  'Goreng sampai keemasan (atau air fryer 10 menit) ~ 6 ~ sedang',
  'Sajikan dengan kol iris dan mayones'])
R('hambagu','Hambagu (hamburg steak)','L','jepang','','',0,
 [(UT,'sapig:100,bombay:20:cincang tumis,tproti:8,susu:10,telur:10,garam:1,bkering:0.5'),(SA,'stomat:10,kecap:6,mentega:5,gula:1'),(LN,'minyak:5')],
 ['Campur daging, bombay tumis, tepung roti rendam susu, telur, garam dan merica, bentuk lonjong pipih ~ 10 ~ ',
  'Panggang di wajan sampai kedua sisi cokelat, tutup dan masak sampai matang ~ 12 ~ kecil',
  'Di wajan yang sama, masak saus tomat, kecap, mentega dan gula ~ 2 ~ ',
  'Siram saus ke steak'])
R('nikujaga','Nikujaga','L','jepang','','',0,
 [(UT,'sapi:70:slice tipis,kentang:100,wortel:40,bombay:30'),(SA,'kecapasin:12,mirin:10,gula:5'),(LN,'minyak:4')],
 ['Tumis daging dan bombay sebentar ~ 3 ~ sedang',
  'Masukkan kentang, wortel, 250 ml air dan bumbu ~ 2 ~ ',
  'Masak tertutup di api kecil sampai kentang empuk dan kuah menyusut ~ 20 ~ kecil'])
R('chawanmushi','Chawanmushi','L','jepang','','s',0,
 [(UT,'telur:60,udang:20,jamur:10'),(LN,'kecapasin:3,mirin:2,garam:0.3,dbawang:2')],
 ['Kocok telur dengan 120 ml kaldu atau air, kecap asin, mirin dan garam; saring ~ 4 ~ ',
  'Tata udang dan jamur di mangkuk, tuang telur ~ 2 ~ ',
  'Tutup dengan aluminium foil, kukus api kecil sampai set ~ 15 ~ kecil'],
 'Tekstur lembut; versi tanpa kecap cocok untuk anak 1 tahun ke atas.')
R('misosoup','Sup miso tahu','V','jepang','','',0,
 [(UT,'tahu:40:dadu,miso:15,dbawang:4'),(LN,'jamur:15,nori:1:opsional')],
 ['Didihkan 250 ml air per porsi, masukkan jamur dan tahu ~ 4 ~ sedang',
  'Matikan api, larutkan miso dengan sedikit kuah lalu tuang ke panci ~ 1 ~ ',
  'Taburi daun bawang; jangan dididihkan lagi setelah miso masuk'])
R('takoyaki','Takoyaki','U','jepang','s','',0,
 [(UT,'tepung:35,telur:20,cumi:30:potong kecil,kol:15:cincang,dbawang:3'),(SA,'stomat:6,kecap:5,stiram:2,mayo:8'),(LN,'minyak:5')],
 ['Kocok tepung, telur dan 100 ml air jadi adonan encer ~ 3 ~ ',
  'Tuang ke cetakan takoyaki berminyak, beri cumi, kol dan daun bawang ~ 3 ~ ',
  'Balik dengan tusuk sate saat bawahnya set sampai bulat matang ~ 10 ~ sedang',
  'Siram saus dan mayones'],
 'Butuh cetakan takoyaki.')

# ================= KOREA =================
R('kimbap','Kimbap','U','korea','bl','',0,
 [(UT,'beras:75:nasi,nori:3,telur:30:dadar iris,wortel:20:iris tumis,bayam:20:rebus,sosis:20:atau crab stick,timun:15'),(LN,'minyak:3:minyak wijen bila ada,garam:0.5,wijen:1')],
 ['Aduk nasi hangat dengan minyak wijen, garam dan wijen ~ 2 ~ ',
  'Siapkan isian: telur dadar, wortel tumis, bayam rebus, sosis dan timun panjang ~ 15 ~ sedang',
  'Ratakan nasi di atas nori, tata isian, gulung rapat ~ 8 ~ ',
  'Oles sedikit minyak, potong-potong'])
R('jjajangmyeon','Jjajangmyeon','U','korea','ld','',0,
 [(UT,'mie:80,ayam:50:dadu,kentang:40,bombay:30,timun:15:iris'),(SA,'kecap:10,kecapasin:6,stiram:5,gula:3,maizena:6,minyak:8:pengganti pasta chunjang')],
 ['Tumis bombay dan ayam, masukkan kentang ~ 6 ~ sedang',
  'Tuang 200 ml air, kecap, kecap asin, saus tiram dan gula, masak sampai kentang empuk ~ 12 ~ sedang',
  'Kentalkan dengan maizena ~ 1 ~ ',
  'Siram ke mi rebus, beri timun'],
 'Versi rumahan tanpa pasta kedelai hitam Korea.')
R('sundubu','Sundubu jjigae','U','korea','ld','',1,
 [(UT,'tahu:120:tahu sutra,telur:50,udang:30,jamur:20,dbawang:4'),(KU,'gochujang:10,bp:3,kecapasin:4,kimchi:20:opsional,minyak:4,garam:0.5')],
 ['Tumis bawang putih dan gochujang dengan minyak, masukkan kimchi bila dipakai ~ 3 ~ sedang',
  'Tuang 300 ml air, masukkan udang dan jamur ~ 5 ~ sedang',
  'Masukkan tahu sutra besar-besar, didihkan ~ 4 ~ sedang',
  'Pecahkan telur di atasnya, taburi daun bawang, sajikan mendidih'])
R('kimchijjigae','Kimchi jjigae','U','korea','ld','',1,
 [(UT,'kimchi:80,ayam:50:atau sapi slice,tahu:50,bombay:20,dbawang:4'),(KU,'gochujang:6,bp:3,kecapasin:3,gula:1,minyak:4')],
 ['Tumis kimchi, ayam dan bombay dengan minyak ~ 5 ~ sedang',
  'Tuang 300 ml air, gochujang, bawang putih, kecap asin dan gula ~ 3 ~ ',
  'Masak 15 menit, masukkan tahu dan daun bawang ~ 15 ~ sedang'])
R('eomuktang','Eomuk tang (sup odeng)','U','korea','d','',0,
 [(UT,'odeng:80,lobak:40,dbawang:5'),(KU,'kecapasin:6,bp:3,garam:0.5,cmk:2:opsional')],
 ['Rebus lobak dengan 350 ml air dan bawang putih sampai bening ~ 12 ~ sedang',
  'Masukkan odeng, kecap asin dan garam ~ 6 ~ sedang',
  'Taburi daun bawang'])
R('bulgogi','Bulgogi sapi','L','korea','','',0,
 [(UT,'sapi:100:slice tipis,bombay:25,wortel:15'),('Marinasi','kecapasin:10,kecap:6,gula:4,bp:4,pir:15:parut,minyak:4,wijen:1,dbawang:4')],
 ['Campur bahan marinasi, rendam daging minimal 30 menit ~ 30 ~ ',
  'Tumis daging dan sayuran di api besar sampai matang dan karamel ~ 6 ~ besar',
  'Taburi wijen dan daun bawang'])
R('dakgalbi','Dakgalbi','L','korea','','',0,
 [(UT,'ayam:110:paha fillet,kol:60,ubi:40,bombay:20,tteok:30:opsional'),(SA,'gochujang:12,kecapasin:5,gula:4,bp:4,jahe:2,minyak:5')],
 ['Marinasi ayam dengan saus minimal 20 menit ~ 20 ~ ',
  'Tumis ayam dengan ubi dan bombay sampai setengah matang ~ 8 ~ sedang',
  'Masukkan kol dan tteok, masak sampai semua matang ~ 8 ~ sedang'])
R('jjimdak','Jjimdak','L','korea','','',0,
 [(UT,'ayam:120,kentang:60,wortel:30,soun:15:rendam,bombay:20'),(SA,'kecapasin:12,kecap:8,gula:5,bp:5,jahe:3,cmk:3,minyak:4')],
 ['Tumis ayam sebentar, masukkan saus dan 300 ml air ~ 5 ~ sedang',
  'Masukkan kentang, wortel dan bombay, masak sampai empuk ~ 20 ~ sedang',
  'Masukkan soun, masak sampai menyerap kuah ~ 5 ~ sedang'])
R('gyeranmari','Gyeran-mari (telur gulung)','L','korea','b','',0,
 [(UT,'telur:80,wortel:10:cincang,dbawang:4,garam:0.5'),(LN,'minyak:4')],
 ['Kocok telur dengan sayuran cincang dan garam ~ 2 ~ ',
  'Tuang tipis, gulung saat setengah matang, ulangi lapis demi lapis ~ 8 ~ kecil',
  'Potong setelah agak dingin'])
R('kongnamul','Kongnamul muchim (tauge)','V','korea','','',0,
 [(SY,'tauge:90:tauge kedelai lebih baik'),(LN,'bp:2,minyak:3:minyak wijen,garam:0.5,wijen:1,dbawang:2,cmk:1:opsional')],
 ['Rebus tauge sebentar sampai matang tapi renyah, tiriskan ~ 4 ~ besar',
  'Aduk dengan bawang putih, minyak wijen, garam, wijen dan daun bawang'])
R('sigeumchi','Sigeumchi namul (bayam)','V','korea','','',0,
 [(SY,'bayam:100'),(LN,'bp:2,kecapasin:3,minyak:3:minyak wijen,wijen:1')],
 ['Rebus bayam 30 detik, siram air dingin, peras ~ 3 ~ besar',
  'Aduk dengan bawang putih, kecap asin, minyak wijen dan wijen'])
R('hotteok','Hotteok','U','korea','s','',0,
 [('Adonan','tepung:45,ragi:1,gula:4,susu:25,garam:0.3'),('Isi','gula:10:gula merah atau cokelat,kayumanis:0.3,kacang:5:cincang'),(LN,'minyak:8')],
 ['Uleni adonan dengan susu hangat, diamkan 1 jam ~ 60 ~ ',
  'Ambil adonan, isi campuran gula, kayu manis dan kacang, tutup rapat ~ 10 ~ ',
  'Goreng di wajan, tekan pipih, balik sampai kedua sisi renyah ~ 8 ~ kecil'])
R('corndog','Corn dog Korea','U','korea','s','',0,
 [(UT,'sosis:50,mozza:20'),('Adonan','tepung:35,telur:10,susu:25,gula:4,ragi:0.5,garam:0.3'),('Balutan','tproti:15'),(LN,'minyak:30,stomat:5,gula:2')],
 ['Kocok adonan kental, diamkan 30 menit ~ 30 ~ ',
  'Tusuk sosis dan keju bergantian, celup adonan, gulingkan di tepung roti ~ 8 ~ ',
  'Goreng terendam sampai keemasan ~ 6 ~ sedang',
  'Gulingkan di gula, beri saus tomat'])

# ================= THAILAND =================
R('khaopad','Khao pad (nasi goreng Thai)','U','thai','ld','',0,
 [(UT,'beras:80:nasi,udang:40:atau ayam,telur:30,tomat:20,bombay:15'),(LN,'bp:4,kecapikan:6,kecapasin:3,gula:2,jnipis:3,dbawang:4,timun:20,minyak:8')],
 ['Tumis bawang putih dan bombay, masukkan udang dan telur orak-arik ~ 5 ~ besar',
  'Masukkan nasi, kecap ikan, kecap asin dan gula, aduk di api besar ~ 4 ~ besar',
  'Masukkan tomat dan daun bawang, sajikan dengan timun dan jeruk nipis'])
R('padseeew','Pad see ew','U','thai','ld','',0,
 [(UT,'kwetiau:75,ayam:50:iris,telur:30,kailan:50:atau sawi'),(LN,'bp:4,kecap:10,kecapasin:5,stiram:5,gula:2,minyak:10')],
 ['Rendam kwetiau sampai lunak ~ 10 ~ ',
  'Tumis bawang putih dan ayam, masukkan telur orak-arik ~ 5 ~ besar',
  'Masukkan kwetiau, kecap dan saus, aduk sampai agak gosong di pinggir ~ 4 ~ besar',
  'Masukkan kailan, aduk sampai layu ~ 2 ~ besar'])
R('kuaytiew','Kuay tiew kuah','U','thai','ld','',0,
 [(UT,'kwetiau:60,ayam:50:iris,bakso:30,tauge:25,sawi:30'),(KU,'bp:4,kecapikan:6,gula:2,kayumanis:0.3,garam:1,dbawang:3,seledri:2'),('Pelengkap','jnipis:3,cmk:2,kacang:5:tumbuk')],
 ['Didihkan 400 ml air per porsi dengan bawang putih, kayu manis, kecap ikan, gula dan garam ~ 8 ~ sedang',
  'Masukkan ayam dan bakso sampai matang ~ 6 ~ sedang',
  'Seduh kwetiau, tauge dan sawi, siram kuah, beri daun bawang, kacang, cabai dan jeruk nipis'])
R('massaman','Massaman ayam','L','thai','','',0,
 [(UT,'ayam:110,kentang:60,bombay:25,kacang:10'),(BH,'bm:5,bp:4,cmk:4,serai:4,lengkuas:3,kari:3,kayumanis:0.3'),(LN,'santan:80,kecapikan:5,gmerah:5,asam:2,minyak:5')],
 ['Tumis bumbu halus dan kari bubuk sampai harum ~ 5 ~ sedang',
  'Masukkan ayam, lalu santan dan 150 ml air ~ 4 ~ ',
  'Masukkan kentang dan bombay, kecap ikan, gula merah dan asam, masak sampai empuk ~ 25 ~ kecil',
  'Taburi kacang'])
R('karimerah','Kari merah ayam','L','thai','','',0,
 [(UT,'ayam:100,terong:50,buncis:25'),(BH,'cmk:10,bm:5,bp:4,serai:4,lengkuas:3,terasi:1,kunyit:1'),(LN,'santan:80,kecapikan:5,gula:3,rempah:1:daun jeruk,kemangi:3,minyak:5')],
 ['Tumis pasta kari merah sampai berminyak ~ 5 ~ sedang',
  'Masukkan ayam dan santan, didihkan ~ 6 ~ sedang',
  'Masukkan terong dan buncis, kecap ikan, gula dan daun jeruk, masak sampai empuk ~ 10 ~ kecil',
  'Beri kemangi'])
R('panang','Panang sapi','L','thai','','',0,
 [(UT,'sapi:90:iris tipis'),(BH,'cmk:10,bm:5,bp:4,serai:4,lengkuas:3,kacang:10,terasi:1'),(LN,'santan:70,kecapikan:5,gula:3,rempah:1:daun jeruk iris halus,minyak:5')],
 ['Tumis pasta panang sampai harum dan berminyak ~ 5 ~ sedang',
  'Masukkan daging dan sebagian santan, masak sampai empuk ~ 20 ~ kecil',
  'Tambahkan sisa santan, kecap ikan dan gula, masak sampai kental ~ 5 ~ kecil',
  'Taburi daun jeruk iris'])
R('larb','Larb ayam','L','thai','','',0,
 [(UT,'dada:100:cincang'),(LN,'bm:8:iris,kemangi:4,dbawang:4,jnipis:8,kecapikan:6,cmk:3,beras:5:sangrai lalu tumbuk,gula:1'),('Lalapan','selada:20,timun:20')],
 ['Sangrai beras sampai kecokelatan, tumbuk kasar ~ 6 ~ kecil',
  'Masak ayam cincang dengan sedikit air sampai matang ~ 6 ~ sedang',
  'Aduk dengan bawang merah, cabai, jeruk nipis, kecap ikan, gula, kemangi, daun bawang dan beras sangrai',
  'Sajikan dengan selada dan timun'])
R('plaradprik','Pla rad prik (ikan saus cabai)','L','thai','','',0,
 [(UT,'nila:150:goreng kering'),(SA,'cmk:8,crw:2,bp:4,bm:4,asam:3,gmerah:8,kecapikan:5'),(LN,'minyak:25,kemangi:3')],
 ['Goreng ikan sampai sangat kering ~ 15 ~ sedang',
  'Tumis cabai dan bawang cincang, masukkan air asam, gula merah dan kecap ikan sampai kental ~ 6 ~ sedang',
  'Siram saus ke ikan, beri kemangi'])
R('todmunpla','Tod mun pla (perkedel ikan)','L','thai','','',0,
 [(UT,'tenggiri:100,telur:10,buncis:15:iris tipis'),(BH,'cmk:5,bp:3,bm:3,serai:2,rempah:1:daun jeruk'),(LN,'kecapikan:3,gula:1,minyak:20'),('Saus','cuka:5,gula:5,timun:15,kacang:5')],
 ['Campur ikan giling dengan bumbu halus, telur, kecap ikan dan gula, uleni sampai kenyal ~ 6 ~ ',
  'Masukkan buncis, bentuk pipih ~ 6 ~ ',
  'Goreng sampai kecokelatan ~ 8 ~ sedang',
  'Sajikan dengan saus cuka manis, timun dan kacang'])
R('khaijiao','Khai jiao (telur dadar Thai)','L','thai','b','',0,
 [(UT,'telur:80,kecapikan:3,jnipis:1'),(LN,'minyak:15,bm:3,crw:1:sambal sriracha opsional')],
 ['Kocok telur dengan kecap ikan dan sedikit jeruk nipis sampai berbusa ~ 2 ~ ',
  'Tuang ke minyak yang sangat panas dari ketinggian, telur akan mengembang ~ 2 ~ besar',
  'Balik sekali, angkat saat keemasan ~ 2 ~ besar'])
R('yumwoonsen','Yum woon sen (salad soun)','V','thai','','',0,
 [(SY,'soun:25,udang:30,tomat:25,bombay:15,seledri:4,dbawang:3'),('Saus','jnipis:8,kecapikan:5,gula:3,crw:2,bp:2')],
 ['Rendam soun di air panas, tiriskan ~ 5 ~ ',
  'Rebus udang sebentar ~ 3 ~ besar',
  'Aduk soun, udang dan sayuran dengan saus asam pedas manis'])
R('tubtimkrob','Tub tim krob','U','thai','sk','',0,
 [(UT,'bengkuang:50:dadu kecil,tapioka:15,santan:60,gula:10,pandan:1,garam:0.3')],
 ['Rendam bengkuang dadu di air pewarna merah (atau sirup), tiriskan, gulingkan di tapioka ~ 10 ~ ',
  'Rebus sampai bening dan mengapung, masukkan ke air dingin ~ 6 ~ besar',
  'Masak santan, gula, pandan dan garam sebentar, dinginkan ~ 5 ~ kecil',
  'Sajikan dengan santan manis dan es'])
