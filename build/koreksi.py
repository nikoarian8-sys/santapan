"""Koreksi bahan gabungan: tiap daun/bumbu punya bahan sendiri (dulu 'rempah' = salam+jeruk, 'bkering' = ketumbar+merica)."""
import re
NEW = [['dsalam','Daun salam','R',50000,20,0,'',0],['djeruk','Daun jeruk','R',60000,20,0,'',0],['dkunyit','Daun kunyit','R',40000,20,0,'',0],
 ['ketumbar','Ketumbar bubuk','P',80000,25,0,'',0],['merica','Merica bubuk','P',200000,25,0,'',0],['pala','Pala bubuk','P',300000,20,0,'',0],['cengkih','Cengkih','P',250000,10,0,'',0],
 ['ebi','Ebi (udang kering)','I',200000,50,290,'S',0],['mwijen','Minyak wijen','P',180000,100,884,'',0],['skm','Susu kental manis','T',35000,370,320,'D',0],
 ['cumiasinan','Cumi asin','I',160000,100,190,'S',0],['bubukcabai','Cabai bubuk','P',120000,25,0,'',0]]
LEAF = {'dsalam':'salam','djeruk':'jeruk','dkunyit':'kunyit','pandan':'pandan'}
# hanya untuk resep yang langkah & catatannya tidak menyebut daun apa
L_MANUAL = {k:v.split() for k,v in dict(tahukuning='dsalam',pepesjamur='dsalam',bandeng='dsalam',gulainangka='dsalam djeruk',supsaudara='dsalam djeruk',
 garangasem='dsalam',tongseng='dsalam djeruk',mangut='dsalam djeruk',ayrujak='dsalam djeruk',pepayamudasantan='dsalam',sotopadang='djeruk dkunyit',
 lontongpadang='djeruk dkunyit',gulaikakap='djeruk dkunyit',asampadeh='djeruk dkunyit',aybakarpadang='djeruk dkunyit',gulaipakis='djeruk dkunyit',
 sotokudus='dsalam',nasgandul='dsalam',brongkos='dsalam djeruk',aykalasan='dsalam',osengmercon='dsalam djeruk',tengkleng='dsalam djeruk',sayurasemjawa='dsalam',
 sotomadura='dsalam djeruk',krengsengan='dsalam',bebekhitam='dsalam djeruk',aylodho='dsalam djeruk',sotobandung='dsalam',bakakak='dsalam',naskuningmanado='djeruk',
 udangrica='djeruk',bungapepaya='djeruk',nasupalekko='dsalam',sotobetawi='dsalam',ketupatbetawi='dsalam',laksabetawi='dsalam',gabuspucung='dsalam djeruk',
 semurjengkol='dsalam',sayurbesan='dsalam',sotomedan='dsalam djeruk',lontongmedan='dsalam',miegomak='dsalam',kariayammedan='dsalam',pindangpatin='dsalam',
 karikambing='dsalam',asamkeueung='djeruk',ketupatkandangan='dsalam',ayampenyetijo='dsalam',kariayamaceh='').items()}
WEST = {'western','italia','jepang','korea','sehat','chindo','jajanan'}
S_MANUAL = {k:v.split() for v,ks in {
 'ketumbar':'bacem ayambacem bandengbacem empal gudeg gudegayam aykalasan aygoreng tahukuning aylengkuas ayamgorengbp ayamkremes ayamgorengpadang ikangorengkuning megono dendenghijau boborlabu bobor sateponorogo aypandan sateklopo dadakuning ayambakarmadu',
 'merica':'perkedeltahu sopiga bakwanudang mirebus bakmigodhog bakmigorengjawa sosissolo risolsayur tahucrispy tumisjagung keraktelor ayamkorek tahutepung oyongsoun bandengbk'}.items() for k in ks.split()}
GANTI = {('ebi','udang'):'ebi',('minyak wijen','minyak'):'mwijen',('kental manis','susu'):'skm',('cabai rawit','cmb'):'crw',('cumi asin','cumi'):'cumiasinan',('bubuk cabai','cmk'):'bubukcabai'}
TAMBAH = {'katsu':'merica:0.3','clubsandwich':'merica:0.3','cordonbleu':'merica:0.3','bibimbap':'kecapasin:3','mp_pepesikan':'dpisang:15','aygoreng':'jnipis:3','pepes':'kemangi:5'}
LANGKAH = {'sumsum':[('Masak sambil terus diaduk','Masukkan daun pandan, masak sambil terus diaduk')],
 'pepes':[('dengan tomat, daun salam dan serai','dengan tomat, kemangi, daun salam dan serai')],
 'pepesjamur':[('Bungkus dengan daun pisang','Bungkus dengan daun pisang bersama daun salam')],
 'soto':[('serai dan daun salam sampai','serai, daun salam dan daun jeruk sampai')],
 'aygulai':[('daun salam/jeruk','daun salam dan daun jeruk')],
 'naskuning':[('serai, daun salam dan garam','serai, daun salam, daun jeruk dan garam')],
 'garangasem':[('Bungkus dengan daun pisang','Bungkus dengan daun pisang bersama daun salam')],
 'dpepayateri':[('tumis bawang dan cabai iris','tumis bawang, cabai iris dan daun salam')],
 'sotopadang':[('dengan serai, kayu manis','dengan serai, daun jeruk, daun kunyit, kayu manis')],
 'lontongpadang':[('Tumis bumbu halus sampai matang','Tumis bumbu halus, daun jeruk dan daun kunyit sampai matang')],
 'bebekhitam':[('Ungkep bebek dengan bumbu dan','Ungkep bebek dengan bumbu, daun salam, daun jeruk dan')],
 'nasupalekko':[('Tumis bumbu halus dan serai','Tumis bumbu halus, daun salam dan serai')],
 'lontongmedan':[('dengan bumbu halus dan santan','dengan bumbu halus, daun salam dan santan')],
 'miegomak':[('bumbu halus berandaliman','bumbu halus berandaliman dan daun salam')],
 'karikambing':[('dengan kayu manis dan serai','dengan kayu manis, daun salam dan serai')],
 'ayampenyetijo':[('Ungkep ayam dengan bumbu dan','Ungkep ayam dengan bumbu, daun salam dan')],
 'liwetayam':[('air santan atau air biasa','air secukupnya')]}

def leaves(t):
    out=[]
    if re.search(r'\bsalam\b',t): out.append('dsalam')
    if re.search(r'daun jeruk|& jeruk|, jeruk &',t): out.append('djeruk')
    if re.search(r'daun kunyit|& kunyit',t): out.append('dkunyit')
    if 'pandan' in t: out.append('pandan')
    return out

def koreksi(RECIPES):
    lap=[]
    for R in RECIPES:
        rid=R['id']; R['steps']=list(R['steps'])
        for a,b in LANGKAH.get(rid,[]):
            assert any(a in s for s in R['steps']),(rid,a); R['steps']=[s.replace(a,b) for s in R['steps']]
        st=' '.join(R['steps']).lower(); alls=' '.join(i for _,i in R['groups']); G=[]
        for grp,items in R['groups']:
            out=[]
            for it in re.split(r',\s*(?=[a-z]+:\d)',items):
                b=it.split(':'); bid=b[0].strip(); g=b[1]; note=':'.join(b[2:]).strip()
                if bid=='rempah':
                    nl=leaves(note.lower()); use=list(dict.fromkeys(nl+leaves(st)))
                    if 'pandan' in nl: use=['pandan']
                    if not use: use=L_MANUAL[rid]
                    if re.search(r'\bpandan:',alls) and 'pandan' in use and 'pandan' not in nl: use.remove('pandan')
                    tail='iris halus' if 'iris halus' in note else 'iris' if 'iris' in note else ''
                    gg=float(g)/(2 if float(g)>1 and len(use)>1 else 1)
                    out+=[f'{u}:{gg:g}'+(f':{tail}' if tail else '') for u in use]
                    nm='daun '+' & '.join(LEAF[u] for u in use)
                    R['steps']=[re.sub(r'\bdaun(?=(?: sampai| dan |,| lalu| sambil))',nm,s) for s in R['steps']]
                    lap.append((rid,use))
                elif bid=='bkering':
                    t=note.lower()+' '+st; use=[k for k,p in (('ketumbar','ketumbar'),('merica','merica|lada'),('pala',r'\bpala\b'),('cengkih','cengkih')) if re.search(p,t)]
                    if rid=='gaitod' : use=['ketumbar','merica']
                    if not use: use=S_MANUAL.get(rid) or (['merica'] if set(R['masakan'].split('|'))&WEST and not set(R['masakan'].split('|'))-WEST else ['ketumbar','merica'])
                    tail='hitam, tumbuk kasar' if 'hitam' in note or rid=='sapilada' else ''
                    out+=[f'{u}:{max(0.1,round(float(g)/len(use),2)):g}'+(f':{tail}' if tail and u=='merica' else '') for u in use]
                    lap.append((rid,use))
                else:
                    for (n,o),k in GANTI.items():
                        if bid==o and note.lower().startswith(n):
                            note=re.sub('^(sangrai|haluskan)$',r'\1',re.sub(r'^'+n+r'( bila ada| kering)?[, ]*','',note)).strip(); bid=k; lap.append((rid,[k]))
                    out.append(f'{bid}:{g}'+(f':{note}' if note else ''))
            G.append((grp,','.join(out)))
        if rid in TAMBAH: G[-1]=(G[-1][0],G[-1][1]+','+TAMBAH[rid])
        R['groups']=G
    return lap

# --- Hasil banding resep terbitan (22 Des 2026): daun dipilih menurut mayoritas. (daun, [(teks lama, teks baru) di langkah])
SJ='dsalam djeruk'; SJK='dsalam djeruk dkunyit'
MAYORITAS = {
 'brongkos':(SJ,[('lengkuas dan salam','lengkuas, daun salam dan daun jeruk')]),
 'osengmercon':('dsalam',[('daun salam & jeruk','daun salam')]),
 'garangasem':(SJ,[('bersama daun salam','bersama daun salam dan daun jeruk')]),
 'sotokudus':(SJ,[('daun salam,','daun salam, daun jeruk,')]),
 'sotopadang':(SJ,[('daun jeruk, daun kunyit','daun salam, daun jeruk')]),
 'lontongpadang':(SJK,[('daun jeruk dan daun kunyit','daun salam, daun jeruk dan daun kunyit')]),
 'gulaikakap':(SJK,[(' dan daun jeruk & kunyit',', daun salam, daun jeruk dan daun kunyit')]),
 'asampadeh':(SJK,[(' dan daun jeruk & kunyit',', daun salam, daun jeruk dan daun kunyit')]),
 'aybakarpadang':(SJK,[('daun jeruk & kunyit','daun salam, daun jeruk, daun kunyit')]),
 'gulainangka':('djeruk dkunyit',[]),
 'naskuningmanado':('djeruk pandan',[('air kunyit, serai','air kunyit, serai, daun jeruk, daun pandan'),('di daun jeruk','dengan daun pisang')]),
 'ayrujak':(SJ,[('dengan salam','dengan daun salam dan daun jeruk')]),
 'sotobandung':(SJ,[('daun salam','daun salam, daun jeruk')]),
 'gabuspucung':('dsalam',[('daun salam & jeruk','daun salam')]),
 'ketupatbetawi':(SJ,[('salam','salam, daun jeruk')]),
 'lontongmedan':(SJ,[('daun salam','daun salam, daun jeruk')]),
 'karikambing':('dkari '+SJ,[('daun salam dan serai','daun kari, daun salam, daun jeruk dan serai')]),
 'kariayamaceh':('dkari '+SJ,[('daun kari,','daun kari, daun salam, daun jeruk,')]),
 'asamkeueung':('dkari dkunyit',[('daun jeruk dan asam','daun kari, daun kunyit dan asam')]),
 'pindangpatin':(SJ,[('daun salam','daun salam, daun jeruk')]),
}
_koreksi = koreksi
def koreksi(RECIPES):
    lap=_koreksi(RECIPES); D={'dsalam','djeruk','dkunyit','dkari','pandan'}; seen=set()
    for R in RECIPES:
        if R['id'] not in MAYORITAS: continue
        seen.add(R['id']); use,ed=MAYORITAS[R['id']]; new=[f'{u}:1' for u in use.split()]; G=[]; done=False
        for grp,items in R['groups']:
            its=re.split(r',\s*(?=[a-z]+:\d)',items); keep=[]
            for it in its:
                if it.split(':')[0].strip() in D:
                    if not done: keep+=new; done=True
                elif it: keep.append(it)
            G.append((grp,','.join(keep)))
        assert done,R['id']; R['groups']=G
        for a,b in ed:
            assert sum(a in s for s in R['steps'])==1,(R['id'],a,R['steps'])
            R['steps']=[s.replace(a,b) for s in R['steps']]
    assert seen==set(MAYORITAS), set(MAYORITAS)-seen
    return lap
