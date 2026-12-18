import json,collections,datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
G='/usr/share/fonts/truetype/google-fonts/'
pdfmetrics.registerFont(TTFont('P',G+'Poppins-Regular.ttf'));pdfmetrics.registerFont(TTFont('PB',G+'Poppins-Bold.ttf'));pdfmetrics.registerFont(TTFont('PM',G+'Poppins-Medium.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily;registerFontFamily('P',normal='P',bold='PB',italic='P',boldItalic='PB')
d=json.load(open('/home/claude/santapan/data/seed.json'));M=[m for m in d['menu'] if m['id']!='nasi']
VAR=collections.defaultdict(list)
for v in d['varian']:VAR[v['resep_id']].append(v['nama'])
INK=colors.HexColor('#1d3b2c');PRI=colors.HexColor('#2f8a4f');S1=colors.HexColor('#eef6e9');MUT=colors.HexColor('#6b7a70');LINE=colors.HexColor('#e3e8df')
st=lambda n,**k:ParagraphStyle(n,fontName=k.pop('f','P'),fontSize=k.pop('s',9),leading=k.pop('l',12),textColor=k.pop('c',INK),**k)
H1=st('h1',f='PB',s=22,l=27);H2=st('h2',f='PB',s=14,l=18,spaceBefore=10,spaceAfter=4,c=PRI);B=st('b',s=9.5,l=14);SM=st('sm',s=8,l=10.5,c=MUT);TC=st('tc',s=8.5,l=11);TH=st('th',f='PB',s=8,l=10,c=colors.white)
CN={'indo':'Rumahan Indonesia','padang':'Padang / Minang','jateng':'Jawa Tengah','jatim':'Jawa Timur','sunda':'Sunda','manado':'Manado','makassar':'Makassar','chindo':'Chinese-Indo','jajanan':'Jajanan','western':'Western','italia':'Italia','jepang':'Jepang','korea':'Korea','thai':'Thailand','sehat':'Sehat / ringan','buah':'Buah','b6':'MPASI 6–8 bln','b9':'MPASI 9–11 bln','b12':'MPASI 12–23 bln'}
JN={'U':'Satu piring','L':'Lauk','V':'Sayur','B':'MPASI'}
WN={'b':'Sarapan','l':'Siang','d':'Malam','s':'Camilan','m':'Makan','f':'Buah'}
def wk(m):
  w=m['waktu_makan']
  if m['jenis']=='B':return 'Selingan' if w=='s' else 'Makan utama'
  if not w:return 'Siang / malam' if m['jenis'] in 'LV' else 'Semua'
  return ', '.join(WN[c] for c in w)
def kind(m):
  if m['jenis']=='B':return 'MPASI'
  if 'f' in m['waktu_makan']:return 'Buah'
  if m['waktu_makan'] in('s','bs','ls') and m['jenis']=='U':return 'Camilan' if m['waktu_makan']=='s' else JN['U']
  return JN[m['jenis']]
prim=lambda m:m['masakan'].split('|')[0]
ORDER=['indo','padang','jateng','jatim','sunda','manado','makassar','chindo','jajanan','western','italia','jepang','korea','thai','sehat','buah','b6','b9','b12']
by=collections.defaultdict(list)
for m in M:by[prim(m)].append(m)
story=[]
story+= [Image('/home/claude/santapan/assets/logo-full.png',width=38*mm,height=38*mm*1.0,kind='proportional'),Spacer(1,4),Paragraph('Database Menu Santapan',H1),Paragraph('Ringkasan per 13 Desember 2026',SM),Spacer(1,10)]
cnt=collections.Counter(kind(m) for m in M)
nb=sum(1 for m in M if m['jenis']!='B' and 'f' not in m['waktu_makan'])
summ=[['Total menu',str(len(M))],['Menu keluarga',str(nb)],['  · Satu piring (one-dish)',str(sum(1 for m in M if m['jenis']=='U' and kind(m)!='Camilan' and 'f' not in m['waktu_makan']))],['  · Lauk',str(cnt['Lauk'])],['  · Sayur',str(cnt['Sayur'])],['  · Camilan',str(cnt['Camilan'])],['Buah',str(cnt['Buah'])],['MPASI',str(cnt['MPASI'])],['Varian (tukar bahan)',str(len(d['varian']))],['Bahan di database',str(len(d['bahan']))],['Gaya masakan',str(len([c for c in ORDER if c in by]))]]
t=Table([[Paragraph(a,B),Paragraph(f'<b>{b}</b>',B)] for a,b in summ],colWidths=[70*mm,25*mm])
t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),.5,LINE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BOTTOMPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),3)]))
# per-cuisine counts (counting multi-tag)
tag=collections.Counter();bk=collections.Counter()
for m in M:
  for c in m['masakan'].split('|'):tag[c]+=1
meal=collections.Counter()
for m in M:
  if m['jenis']=='B' or 'f' in m['waktu_makan']:continue
  w=m['waktu_makan'] or ('ld' if m['jenis'] in 'LV' else 'bld')
  if m['waktu_makan']=='m':w='ld'
  for c in set(w):meal[c]+=1
rows=[[Paragraph('Gaya',TH),Paragraph('Menu',TH)]]+[[Paragraph(CN[c],TC),Paragraph(str(tag[c]),TC)] for c in ORDER if tag[c]]
t2=Table(rows,colWidths=[45*mm,18*mm])
t2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PRI),('LINEBELOW',(0,1),(-1,-1),.5,LINE),('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
story+=[Table([[[Paragraph('Ringkasan',H2),t,Spacer(1,8),Paragraph('Cocok untuk waktu makan',H2),Table([[Paragraph(WN[k] if k!='l' else 'Makan siang',TC),Paragraph(str(meal[k]),TC)] for k in 'bldsm' if meal[k]] if False else [[Paragraph(n,TC),Paragraph(str(meal[k]),TC)] for k,n in [('b','Sarapan'),('l','Makan siang'),('d','Makan malam'),('s','Camilan')]],colWidths=[45*mm,18*mm],style=[('LINEBELOW',(0,0),(-1,-1),.5,LINE)])],[Paragraph('Per gaya masakan',H2),Paragraph('Satu menu bisa masuk 2 gaya, jadi totalnya lebih dari jumlah menu.',SM),Spacer(1,3),t2]]],colWidths=[100*mm,75*mm],style=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0)])]
# gaps
low=[CN[c] for c in ORDER if tag[c] and tag[c]<8 and not c.startswith('b')]
story+=[Paragraph('Yang masih tipis',H2),Paragraph('• <b>Gaya dengan kurang dari 8 menu:</b> '+', '.join(f'{c} ({tag[k]})' for k,c in CN.items() if c in low)+'. Untuk rencana 7 hari, idealnya tiap gaya punya minimal 12–15 menu agar tidak terasa berulang.',B),
 Paragraph(f'• <b>Sarapan:</b> {meal["b"]} menu. Sarapan dipakai setiap hari, jadi variasinya paling cepat terasa kurang.',B),
 Paragraph('• <b>Ramadan:</b> belum ada kategori sahur dan takjil khusus. Takjil yang sudah ada: kolak pisang ubi, kolak labu, bubur sumsum, bubur kacang hijau, es buah, risol, martabak, lumpia.',B),
 Paragraph('• <b>Daerah belum ada:</b> Bali, Batak/Medan, Aceh, Palembang, Kalimantan (Banjar), Betawi, NTT/Maluku/Papua.',B),PageBreak()]
# full lists
for c in ORDER:
  L=sorted(by.get(c,[]),key=lambda m:(['U','L','V','B'].index(m['jenis']) if m['jenis'] in 'ULVB' else 9,m['nama']))
  if not L:continue
  rows=[[Paragraph(h,TH) for h in ['Menu','Jenis','Waktu makan','Menit','Juga gaya / varian']]]
  for m in L:
    other=[CN.get(x,x) for x in m['masakan'].split('|')[1:]]
    ex=', '.join(other)
    if VAR[m['id']]:ex=(ex+'; ' if ex else '')+'<font color="#2f8a4f">varian: '+', '.join(VAR[m['id']])+'</font>'
    al=' · oven' if 'oven' in (m['alat'] or '') else ''
    rows.append([Paragraph(f"<b>{m['nama']}</b>",TC),Paragraph(kind(m),TC),Paragraph(wk(m)+al,TC),Paragraph(str(m['menit']),TC),Paragraph(ex,SM)])
  t=Table(rows,colWidths=[52*mm,22*mm,30*mm,14*mm,57*mm],repeatRows=1)
  t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PRI),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,S1]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
  story+=[Paragraph(f'{CN[c]} <font size="10" color="#6b7a70">· {len(L)} menu</font>',H2),t,Spacer(1,6)]
def foot(cv,doc):
  cv.saveState();cv.setFont('P',7.5);cv.setFillColor(MUT);cv.drawString(18*mm,10*mm,'Santapan · Database menu');cv.drawRightString(A4[0]-18*mm,10*mm,f'{doc.page}');cv.restoreState()
SimpleDocTemplate('/home/claude/out/Santapan Database Menu.pdf',pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm,title='Database Menu Santapan').build(story,onFirstPage=foot,onLaterPages=foot)
print('ok',len(M),dict(tag),dict(meal))
