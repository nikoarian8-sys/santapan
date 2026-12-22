"""Builds data/seed.json (the three databases) from recipes.py + ingredient list."""
import json, sys, datetime, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from recipes import RECIPES
import recipes2
import recipes3
import recipes4
import recipes5
import recipes6
import recipes7
import recipes8
import recipes9
import recipes10
import recipes11
import recipes12
TAKJIL={'kolak','kolaklabu','sumsum','bubkh','esbuah','saladbuah','risolmayo','risolragout','martabaktelur','lumpia','pisgor','bakwan','tahuisi','mendoan','cireng','getuk','terangbulan','otakotak','bakjagung','klapertart','rujak','jusalpukat'}
for _r in RECIPES:
    if _r['id'] in TAKJIL and 'k' not in _r['waktu']: _r['waktu']+='k'

CAT = {'K': 'Beras & karbohidrat', 'D': 'Daging & unggas', 'I': 'Ikan & seafood', 'T': 'Telur, susu & olahan',
       'N': 'Tahu, tempe & kacang', 'S': 'Sayur', 'B': 'Buah', 'R': 'Bumbu segar', 'P': 'Bumbu kering & sembako'}
raw = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ing_raw.json')))
raw.append(['dpisang', 'Daun pisang', 'S', 10000, 100, 0, '', 0])
raw += [['chj','Cabai hijau besar','R',46000,100,40,'',0],['kemangi','Daun kemangi','R',30000,50,40,'',0],
 ['oncom','Oncom','N',16000,250,187,'N',0],['tapioka','Tepung tapioka','K',14000,500,358,'',0],
 ['bandeng','Ikan bandeng','I',49119,500,129,'F',0],['kluwek','Kluwek','P',80000,50,0,'',0],
 ['nanas','Nanas','B',15000,1000,50,'',0],['bengkuang','Bengkuang','B',12000,500,38,'',0],['labuk','Labu kuning','S',12000,500,51,'',0],
 ['arborio','Beras arborio','K',75000,500,350,'',0],['cream','Krim masak (cooking cream)','T',70000,200,300,'DL',0],['parmesan','Keju parmesan','T',300000,100,431,'D',0],
 ['mozza','Keju mozzarella','T',130000,250,280,'D',0],['kejuslice','Keju slice','T',110000,170,300,'D',0],['creamcheese','Cream cheese','T',140000,250,342,'D',0],
 ['butter','Butter (mentega tawar)','T',150000,200,717,'D',0],['smokedbeef','Smoked beef','D',160000,250,200,'MR',0],['mayo','Mayones','P',50000,200,680,'E',0],
 ['savoiardi','Biskuit ladyfinger','K',120000,200,390,'GE',0],['biskuitmarie','Biskuit Marie / graham','K',45000,250,430,'G',0],['kopi','Kopi bubuk','P',120000,100,0,'',0],
 ['coklat','Cokelat bubuk','P',110000,100,230,'',0],['maizena','Tepung maizena','K',25000,150,381,'',0],['rotiburger','Roti burger (bun)','K',50000,300,280,'G',0],
 ['dori','Ikan dori fillet','I',55000,500,90,'F',0],['kakap','Ikan kakap fillet','I',120000,500,100,'F',0],['nilafil','Ikan nila fillet','I',75000,500,96,'F',0],
 ['kerang','Kerang hijau','I',30000,500,40,'S',0],['paprika','Paprika','S',60000,250,26,'',0],['polong','Kacang polong beku','S',50000,250,81,'',0],
 ['ramen','Mi ramen','K',60000,200,360,'G',0],['udon','Udon','K',50000,200,120,'G',0],['kecapasin','Kecap asin','P',40000,140,60,'KGL',0],
 ['mirin','Mirin','P',90000,150,240,'AL',0],['karejp','Bumbu kare Jepang (blok)','P',220000,100,500,'G',0],['kulitgyoza','Kulit gyoza / pangsit','K',50000,200,290,'G',0],
 ['cuka','Cuka','P',15000,150,18,'L',0],['madu','Madu','P',120000,250,304,'',0],['kacmerah','Kacang merah','N',40000,250,333,'',0],
 ['tteok','Tteok (kue beras Korea)','K',70000,500,230,'',0],['gochujang','Gochujang','P',150000,200,200,'GK',0],['ramyun','Mi instan Korea (ramyun)','K',100000,120,450,'G',0],
 ['kimchi','Kimchi','S',100000,250,15,'S',0],['soun','Soun','K',40000,100,350,'',0],['kecapikan','Kecap ikan (fish sauce)','P',60000,150,35,'FL',0],
 ['kwetiau','Kwetiau kering','K',45000,200,360,'',0],['pandan','Daun pandan','R',30000,50,0,'',0],['ketan','Beras ketan','K',22000,500,360,'',0],
 ['mangga','Mangga','B',30000,1000,60,'',0],['pepayamuda','Pepaya muda','S',10000,500,30,'',0],['kelapamuda','Kelapa muda (daging)','B',40000,250,100,'',0],
 ['kayumanis','Kayu manis','P',150000,50,0,'',0],['iga','Iga sapi','D',120000,500,290,'MR',0],['krecek','Krecek (kerupuk kulit sapi)','D',150000,100,400,'MR',0],
 ['kerupuk','Kerupuk udang','P',80000,100,500,'S',0],['petis','Petis udang','P',60000,100,150,'S',0],['kambing','Daging kambing','D',153000,250,216,'MR',0],
 ['tenggiri','Ikan tenggiri giling','I',110000,250,110,'F',0],['kulitlumpia','Kulit lumpia','K',40000,250,300,'G',0],['rebung','Rebung','S',20000,250,27,'',0],
 ['semangka','Semangka','B',14100,1500,30,'',0],['melon','Melon','B',18000,1000,34,'',0],['jeruk','Jeruk','B',32267,1000,45,'',0],['apel','Apel','B',45000,500,52,'',0],
 ['alpukat','Alpukat','B',35000,500,160,'',0],['jambu','Jambu biji','B',20000,500,68,'',0],['salak','Salak','B',20000,500,82,'',0],['buahnaga','Buah naga','B',35000,500,60,'',0],
 ['pir','Pir','B',40000,500,57,'',0],['anggur','Anggur','B',70000,500,69,'',0],
 ['meses','Meses cokelat','P',80000,100,480,'D',0],['bakingsoda','Soda kue / baking powder','P',60000,50,0,'',0]]
raw += [['agar','Agar-agar bubuk','P',715000,7,0,'',0],['andaliman','Andaliman','R',400000,50,0,'',0],['bakso','Bakso sapi','D',90000,500,190,'MR',0],
 ['bawal','Ikan bawal','I',55000,1000,96,'F',0],['bebek','Daging bebek','D',80000,1000,337,'M',0],['berasmerah','Beras merah','K',25000,1000,352,'',0],
 ['bpepaya','Bunga pepaya','S',40000,250,40,'',0],['buntut','Buntut sapi','D',140000,1000,250,'MR',0],['crabstick','Crab stick','I',70000,250,95,'FG',0],
 ['dkari','Daun kari (temurui)','R',60000,50,0,'',0],['dpepaya','Daun pepaya','S',20000,250,79,'',0],['emping','Emping melinjo','P',120000,250,350,'',0],
 ['gabus','Ikan gabus','I',90000,1000,80,'F',0],['granola','Granola','K',120000,250,470,'G',0],['gurame','Ikan gurame','I',60000,1000,89,'F',0],
 ['hatisapi','Hati sapi','D',90000,250,135,'MR',0],['ikanmas','Ikan mas','I',40000,1000,86,'F',0],['jengkol','Jengkol','S',40000,250,133,'',0],
 ['kailan','Kailan','S',30000,250,26,'',0],['kari','Kari bubuk','P',200000,50,0,'',0],['kencur','Kencur','R',40000,100,0,'',0],
 ['kornet','Kornet sapi','D',150000,200,210,'MR',0],['lemon','Lemon','B',60000,250,29,'',0],['lobak','Lobak','S',15000,500,18,'',0],
 ['lontong','Lontong / ketupat jadi','K',16000,500,140,'',0],['mibasah','Mi kuning basah','K',20000,500,140,'G',0],['miso','Miso','P',150000,200,200,'K',0],
 ['nori','Nori','P',1000000,25,0,'',0],['odeng','Odeng / fish cake','I',100000,250,140,'FG',0],['oyong','Oyong','S',15000,500,20,'',0],
 ['pakis','Daun pakis','S',20000,250,34,'',0],['patin','Ikan patin','I',35000,1000,132,'F',0],['puyuh','Telur puyuh','T',50000,250,158,'E',0],
 ['ragi','Ragi instan','P',200000,11,0,'',0],['sagu','Tepung sagu','K',15000,500,355,'',0],['salmon','Salmon fillet','I',300000,250,208,'F',0],
 ['sawip','Sawi putih','S',15000,500,16,'',0],['tketan','Tepung ketan','K',24000,500,361,'',0],['tortila','Tortila','K',90000,250,300,'G',0],
 ['tuna','Tuna kaleng','I',130000,150,116,'F',0],['wijen','Wijen','P',80000,100,573,'',0],['yogurt','Yogurt plain','T',50000,500,61,'D',0]]
raw += [['kikil','Kikil sapi','D',45000,500,150,'MR',0],['telurikan','Telur ikan tenggiri','I',80000,250,140,'F',0],['selaikacang','Selai kacang','N',130000,500,590,'N',0]]
import koreksi
raw += koreksi.NEW
raw = [r for r in raw if r[0] not in ('rempah','bkering')]
LAPORAN = koreksi.koreksi(RECIPES)
SRC_OLD = {1: 'SP2KP Kemendag (DKI) 9 Des 2026', 2: 'SP2KP Kemendag (DKI) Sep 2026', 0: 'Estimasi manual'}

# --- weekly price source mapping (verified endpoints, Dec 2026) ---
# bapanas: api-panelhargav2.badanpangan.go.id front/harga-pangan-informasi, province_id=11 (DKI), level_harga_id=3 (konsumen)
# ipj: infopangan.jakarta.go.id api2/v1/public/master-data/commodities (44 pasar Jakarta)
# faktor converts the source unit price into Rp per kg (or per L) of our ingredient.
MAP = [
 ('beras','ipj',2,'Beras IR. II (IR 64) Ramos',1),
 ('bm','bapanas',30,'Bawang Merah',1),('bm','ipj',12,'Bawang Merah',1),
 ('bp','bapanas',31,'Bawang Putih Bonggol',1),('bp','ipj',13,'Bawang Putih',1),
 ('cmk','bapanas',32,'Cabai Merah Keriting',1),('cmk','ipj',8,'Cabe Merah Keriting',1),
 ('cmb','bapanas',126,'Cabai Merah Besar',1),('cmb','ipj',9,'Cabe Merah Besar (TW)',1),
 ('crw','bapanas',33,'Cabai Rawit Merah',1),('crw','ipj',10,'Cabe Rawit Merah',1),
 ('sapi','bapanas',34,'Daging Sapi Murni',1),('sapi','ipj',14,'Daging Sapi Has (Paha Belakang)',1),
 ('ayam','bapanas',35,'Daging Ayam Ras',1),
 ('telur','bapanas',36,'Telur Ayam Ras',1),('telur','ipj',17,'Telur Ayam Ras',1),
 ('gula','bapanas',37,'Gula Konsumsi',1),('gula','ipj',18,'Gula Pasir',1),
 ('minyak','bapanas',38,'Minyak Goreng Kemasan',1),('minyak','ipj',116,'Minyak Goreng Kemasan Premium',1),
 ('tepung','bapanas',108,'Tepung Terigu Kemasan',1),('tepung','ipj',19,'Tepung Terigu',1),
 ('kembung','bapanas',104,'Ikan Kembung',1),('kembung','ipj',120,'Ikan Kembung',1),
 ('tongkol','turunan','kembung','Turunan: 0,95 × ikan kembung (Bapanas tidak bisa diakses)',0.95),('tongkol','bapanas',105,'Ikan Tongkol',1),
 ('ikanmas','ipj',29,'Ikan Mas',1),
 ('garam','bapanas',107,'Garam Konsumsi',1),('garam','ipj',20,'Garam Dapur (per 250 g)',4),
 ('kentang','ipj',21,'Kentang (sedang)',1),('tomat','ipj',22,'Tomat Buah',1),
 ('kelapa','ipj',23,'Kelapa Kupas (per butir, ±400 g parut)',2.5),
 ('lele','ipj',30,'Ikan Lele',1),('babi','ipj',27,'Daging Babi Berlemak',1),
 ('mentega','ipj',36,'Margarin Blueband Cup (200 g)',5),
 ('ayam','ipj',16,'Ayam Broiler/Ras (per ekor, ±1 kg)',1),
 ('chj','ipj',119,'Cabe Rawit Ijo Besar',1),
 ('bandeng','ipj',28,'Ikan Bandeng (sedang)',1),('bandeng','bapanas',106,'Ikan Bandeng',1),
 ('semangka','ipj',24,'Semangka',1),('jeruk','ipj',25,'Jeruk Medan',1),
 ('kambing','ipj',26,'Daging Kambing',1),
 ('sapig','turunan','sapi','Turunan: 0,88 × daging sapi',0.88),
 ('dada','turunan','ayam','Turunan: 1,5 × daging ayam ras',1.5),
]
today = '2026-12-11'
bahan, harga = [], []
for row in raw:
    id_, n, c, p, st, k, t = row[:7]; s = row[7] if len(row) > 7 else 0
    bahan.append(dict(id=id_, nama=n, kategori=c, kategori_nama=CAT[c], satuan_beli=st,
                      satuan='ml' if 'L' in t else 'g', kkal_100g=k, tag=t, aktif=1))
    auto = any(m[0] == id_ for m in MAP)
    harga.append(dict(bahan_id=id_, harga_per_kg=p, tanggal='2026-12-09' if s else '2026-12-11',
                      sumber=SRC_OLD[s], metode='otomatis' if auto else 'manual'))
VER = {'beras':(14625,'i'),'bm':(41133,'b'),'bp':(39467,'b'),'cmk':(75267,'b'),'cmb':(65000,'b'),'crw':(87733,'b'),'sapi':(147600,'b'),
 'ayam':(42462,'b'),'telur':(27206,'b'),'gula':(18781,'b'),'minyak':(22125,'b'),'tepung':(12594,'b'),'kembung':(51462,'b'),'tongkol':(49846,'b'),
 'garam':(10844,'b'),'kentang':(19891,'i'),'tomat':(20312,'i'),'kelapa':(36668,'i'),'lele':(31533,'i'),'babi':(100333,'i'),'mentega':(87085,'i'),
 'sapig':(129888,'t'),'dada':(63693,'t'),'chj':(46000,'i'),'bandeng':(49119,'i'),'kambing':(153000,'i'),'semangka':(14100,'i'),'jeruk':(32267,'i')}
LBL = {'b':'Panel Harga Bapanas (DKI, konsumen)','i':'Info Pangan Jakarta','t':'Turunan'}
for h in harga:
    if h['bahan_id'] in VER:
        v, k = VER[h['bahan_id']]; h.update(harga_per_kg=v, tanggal='2026-12-11', sumber=LBL[k], metode='otomatis')
    else:
        h.update(sumber='Estimasi manual', metode='manual', tanggal='2026-12-11')
for h in harga:
    if h['bahan_id'] == 'beras': h['tanggal'] = '2026-12-22'
sumber = [dict(bahan_id=a, sumber=b, kode=str(c), nama_di_sumber=d, faktor=e, prioritas=i + 1)
          for i, (a, b, c, d, e) in enumerate(MAP)]
# prioritas per bahan: order in MAP
seen = {}
for r in sumber:
    seen[r['bahan_id']] = seen.get(r['bahan_id'], 0) + 1
    r['prioritas'] = seen[r['bahan_id']]
# tongkol: turunan dicoba lebih dulu daripada baris Bapanas yang sudah ada di Sheet (Bapanas memblokir server Google)
for r in sumber:
    # beras: acuan beras biasa (Ramos) didahulukan dari baris premium lama di Sheet
    if (r['bahan_id'] == 'tongkol' and r['sumber'] == 'turunan') or r['bahan_id'] == 'beras':
        r['prioritas'] = 0

ids = {b['id'] for b in bahan}
JATIM = {'pecel','pecelsy','rawon','tempenyet','tahunyet'}
for R_ in RECIPES:
    cu = R_['masakan'].split('|')
    cu = [('jatim' if R_['id'] in JATIM else 'jateng') if c == 'jawa' else ('jepang' if c == 'asia' else c) for c in cu]
    if R_['id'] == 'botok': cu = ['jatim', 'jateng']
    R_['masakan'] = '|'.join(dict.fromkeys(cu))
for b in bahan:
    if b['id'] == 'pasta': b['nama'] = 'Pasta kering (spageti, fettuccine, makaroni)'
menu, rb, rl = [], [], []
for R in RECIPES:
    tot = 0
    for i, s in enumerate(R['steps']):
        parts = [x.strip() for x in s.split('~')]
        txt = parts[0]; mn = int(parts[1]) if len(parts) > 1 and parts[1] else 0; api = parts[2] if len(parts) > 2 else ''
        tot += mn
        rl.append(dict(resep_id=R['id'], urut=i + 1, langkah=txt, menit=mn, api=api))
    u = 0
    for grp, items in R['groups']:
        for it in re.split(r',\s*(?=[a-z]+:\d)', items):
            bits = it.split(':')
            bid, g = bits[0].strip(), float(bits[1])
            note = ':'.join(bits[2:]).strip() if len(bits) > 2 else ''
            opt = 1 if note.startswith('opsional') else 0
            if opt: note = note[len('opsional'):].lstrip(' ,')
            assert bid in ids, (R['id'], bid)
            u += 1
            rb.append(dict(resep_id=R['id'], urut=u, kelompok=grp, bahan_id=bid, gram_per_porsi=g, catatan=note, opsional=opt))
    menu.append(dict(id=R['id'], nama=R['nama'], jenis=R['jenis'], masakan=R['masakan'], waktu_makan=R['waktu'],
                     alat=R['alat'], menit=tot, pakai_nasi=R['nasi'], catatan=R['catatan'], aktif=1))
rids = {R_['id'] for R_ in RECIPES}
for v in recipes3.VARIANTS:
    assert v['resep_id'] in rids, v
    for part in [x.strip() for x in v['ganti'].split(';') if x.strip()]:
        for t in re.split('[>+:-]', part):
            if t and not t.isdigit(): assert t in ids, (v['varian_id'], t)
assert len({v['varian_id'] for v in recipes3.VARIANTS} | rids) == len(rids) + len(recipes3.VARIANTS), 'duplicate id'
seed = dict(meta=dict(versi='2026-12-11', dibuat=datetime.datetime.now().isoformat(timespec='seconds'),
                      wilayah='DKI Jakarta', catatan='Seed awal Menu Seminggu'),
            bahan=bahan, harga=harga, sumber_harga=sumber, menu=menu, resep_bahan=rb, resep_langkah=rl, varian=recipes3.VARIANTS)
json.dump(seed, open('/home/claude/santapan/data/seed.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(bahan), 'bahan', len(menu), 'menu', len(rb), 'baris bahan', len(rl), 'langkah', len(sumber), 'pemetaan')
print(len(recipes3.VARIANTS), 'varian');print('auto-priced:', len({m[0] for m in MAP}))
