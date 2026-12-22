#!/usr/bin/env python3
"""Generate static recipe pages for santapan.id from the recipe database.

Usage:
  python3 build/gen_pages.py                 # uses data/seed.json
  python3 build/gen_pages.py --api URL       # uses the live Apps Script database (?action=db), falls back to seed

Writes: resep/index.html, resep/gaya/<style>/index.html, resep/<slug>/index.html, sitemap.xml, robots.txt
Only the Python standard library is used, so it also runs on GitHub Actions.
"""
import json, os, re, sys, html, datetime, urllib.request, shutil, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://santapan.id'
PORSI = 4

CU = [('indo', 'Rumahan Indonesia'), ('padang', 'Padang / Minang'), ('jateng', 'Jawa Tengah'), ('jatim', 'Jawa Timur'),
      ('sunda', 'Sunda'), ('betawi', 'Betawi'), ('manado', 'Manado'), ('makassar', 'Makassar'), ('bali', 'Bali / Lombok'),
      ('medan', 'Medan / Batak'), ('palembang', 'Palembang'), ('aceh', 'Aceh'), ('banjar', 'Banjar'), ('chindo', 'Chinese-Indo'),
      ('jajanan', 'Jajanan'), ('western', 'Western'), ('italia', 'Italia'), ('jepang', 'Jepang'), ('korea', 'Korea'),
      ('thai', 'Thailand'), ('sehat', 'Sehat / ringan'), ('buah', 'Buah'), ('b6', 'MPASI 6–8 bulan'), ('b9', 'MPASI 9–11 bulan'),
      ('b12', 'MPASI 12–23 bulan')]
CUN = dict(CU)
CU_DESC = {'indo': 'masakan rumahan Indonesia sehari-hari', 'padang': 'masakan Padang dan Minang', 'jateng': 'masakan Jawa Tengah dan Yogyakarta',
           'jatim': 'masakan Jawa Timur', 'sunda': 'masakan Sunda', 'betawi': 'masakan Betawi', 'manado': 'masakan Manado',
           'makassar': 'masakan Makassar dan Bugis', 'bali': 'masakan Bali dan Lombok', 'medan': 'masakan Medan dan Batak',
           'palembang': 'masakan Palembang', 'aceh': 'masakan Aceh', 'banjar': 'masakan Banjar', 'chindo': 'masakan Chinese-Indonesia',
           'jajanan': 'jajanan dan kue tradisional', 'western': 'masakan Western yang mudah', 'italia': 'masakan Italia rumahan',
           'jepang': 'masakan Jepang rumahan', 'korea': 'masakan Korea rumahan', 'thai': 'masakan Thailand', 'sehat': 'menu sehat dan ringan',
           'buah': 'olahan buah, jus dan rujak', 'b6': 'MPASI bayi 6–8 bulan', 'b9': 'MPASI bayi 9–11 bulan', 'b12': 'MPASI anak 12–23 bulan'}
JENIS = {'U': 'Satu piring', 'L': 'Lauk', 'V': 'Sayur', 'N': 'Nasi', 'B': 'MPASI'}
WAKTU = {'b': 'Sarapan', 'l': 'Makan siang', 'd': 'Makan malam', 's': 'Camilan', 'k': 'Takjil', 'f': 'Buah'}
ALAT = {'o': 'oven', 'a': 'air fryer', 's': 'kukusan', 'b': 'blender', 'm': 'microwave', 'r': 'rice cooker'}
API = {'kecil': 'api kecil', 'sedang': 'api sedang', 'besar': 'api besar'}


def load(api_url=None):
    seed = json.load(open(os.path.join(ROOT, 'data', 'seed.json'), encoding='utf-8'))
    if not api_url:
        return seed
    try:
        if os.path.exists(api_url):
            live = json.load(open(api_url, encoding='utf-8'))
        else:
            with urllib.request.urlopen(api_url, timeout=60) as r:
                live = json.loads(r.read().decode('utf-8'))
        if not live.get('menu'):
            raise ValueError('empty')
    except Exception as e:
        print('API unavailable, using seed:', e)
        return seed
    # live first, anything not yet synced from seed
    out = dict(live)
    for key, k in [('bahan', 'id'), ('harga', 'bahan_id'), ('menu', 'id'), ('varian', 'varian_id')]:
        have = {str(x[k]) for x in live.get(key, [])}
        out[key] = live.get(key, []) + [x for x in seed.get(key, []) if str(x[k]) not in have]
    mids = {str(m['id']) for m in live.get('menu', [])}
    for key in ('resep_bahan', 'resep_langkah'):
        out[key] = live.get(key, []) + [x for x in seed.get(key, []) if str(x['resep_id']) not in mids]
    return out


def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r"[’']", '', s.lower())
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s


def rp(x):
    return 'Rp ' + f'{int(round(x)):,}'.replace(',', '.')


def qty(g, unit, nama):
    if nama.lower().startswith('telur ayam') and g >= 40:
        n = g / 55
        return f'{round(n * 2) / 2:g} butir'.replace('.5', '½').replace('0½', '½')
    if g >= 1000:
        return f'{g / 1000:.2f}'.rstrip('0').rstrip('.').replace('.', ',') + (' l' if unit == 'ml' else ' kg')
    if g < 1:
        return 'secukupnya'
    if g < 10:
        return f'{g:.1f}'.rstrip('0').rstrip('.').replace('.', ',') + ' ' + unit
    return f'{int(round(g / 5) * 5) if g > 50 else int(round(g))} {unit}'


def esc(s):
    return html.escape(str(s or ''), quote=True)


def build(db):
    B = {b['id']: b for b in db['bahan']}
    H = {h['bahan_id']: h for h in db['harga']}
    lines, steps, var = {}, {}, {}
    for l in db['resep_bahan']:
        lines.setdefault(l['resep_id'], []).append(l)
    for s in db['resep_langkah']:
        steps.setdefault(s['resep_id'], []).append(s)
    for v in db.get('varian', []):
        if str(v.get('aktif', 1)) not in ('0', 'False', 'false'):
            var.setdefault(v['resep_id'], []).append(v)
    menus = [m for m in db['menu'] if str(m.get('aktif', 1)) not in ('0', 'False', 'false') and len(lines.get(m['id']) or []) >= 2 and steps.get(m['id'])]
    price_date = max((h.get('tanggal') or '' for h in db['harga']), default='')
    slugs, used = {}, set()
    for m in menus:
        s = slugify(m['nama']) or m['id']
        if s in used:
            s = s + '-' + slugify(m['id'])
        used.add(s); slugs[m['id']] = s

    def info(m):
        L = sorted(lines[m['id']], key=lambda x: int(x['urut']))
        cost = kcal = 0
        for l in L:
            g = float(l['gram_per_porsi']); b = B.get(l['bahan_id']); h = H.get(l['bahan_id'])
            if not b:
                continue
            if h and not l.get('opsional'):
                cost += g * float(h['harga_per_kg']) / 1000
            kcal += g * float(b.get('kkal_100g') or 0) / 100
        S = sorted(steps[m['id']], key=lambda x: int(x['urut']))
        mins = int(m.get('menit') or sum(int(s.get('menit') or 0) for s in S))
        cus = [c for c in str(m['masakan']).split('|') if c]
        return L, S, cost, kcal, mins, cus

    out_dir = os.path.join(ROOT, 'resep')
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)
    by_cu = {}
    for m in menus:
        for c in str(m['masakan']).split('|'):
            by_cu.setdefault(c, []).append(m)
    today = datetime.date.today().isoformat()
    urls = []

    for m in menus:
        L, S, cost, kcal, mins, cus = info(m)
        slug = slugs[m['id']]; url = f'{SITE}/resep/{slug}/'
        is_b = m['jenis'] == 'B'
        nonhalal = any('P' in (B.get(l['bahan_id'], {}).get('tag') or '') for l in L)
        cu0 = cus[0] if cus else 'indo'
        waktu = ', '.join(WAKTU[c] for c in str(m.get('waktu_makan') or '') if c in WAKTU) or ('Makan siang, makan malam' if m['jenis'] in 'LV' else '')
        alat = ', '.join(ALAT[c] for c in re.split(r'[|,]', str(m.get('alat') or '')) if c in ALAT)
        porsi = 1 if is_b else PORSI
        # ingredients grouped
        groups, order = {}, []
        for l in L:
            b = B.get(l['bahan_id'])
            if not b:
                continue
            k = l.get('kelompok') or 'Bahan'
            if k not in groups:
                groups[k] = []; order.append(k)
            note = l.get('catatan') or ''
            opt = bool(l.get('opsional')) or note.startswith('opsional')
            g = float(l['gram_per_porsi']) * porsi
            note = re.sub(r'^opsional[,:]?\s*', '', note)
            if note and set(re.findall(r'\w+', note.lower())) <= set(re.findall(r'\w+', b['nama'].lower())) | {'dan'}:
                note = ''
            groups[k].append((qty(g, b.get('satuan') or 'g', b['nama']), b['nama'], note, opt))
        ing_html = ''.join(
            f'<h3>{esc(k)}</h3><ul class="ing">' + ''.join(
                f'<li><b>{esc(q)}</b> {esc(n)}{f" <span>({esc(nt)})</span>" if nt else ""}{" <em>opsional</em>" if o else ""}</li>'
                for q, n, nt, o in groups[k]) + '</ul>' for k in order)
        step_html = '<ol class="steps">' + ''.join(
            f'<li><p>{esc(s["langkah"])}</p>' + (
                f'<span class="tm">{int(s["menit"])} menit{" · " + API[s["api"]] if s.get("api") in API else ""}</span>' if int(s.get('menit') or 0) else '')
            + '</li>' for s in S) + '</ol>'
        V = var.get(m['id'], [])
        var_html = ('<div class="box"><b>Bisa juga dibuat jadi:</b> ' + ', '.join(esc(v['nama']) for v in V) + '</div>') if V else ''
        note_html = f'<div class="box">{esc(m["catatan"])}</div>' if m.get('catatan') else ''
        if is_b:
            note_html += ('<div class="box warn"><b>Catatan MPASI:</b> tanpa garam, gula dan madu untuk bayi di bawah 1 tahun. '
                          'Sesuaikan tekstur dengan usia dan konsultasikan dengan dokter anak bila ada alergi.</div>')
        rel = [x for x in by_cu.get(cu0, []) if x['id'] != m['id']]
        rel = sorted(rel, key=lambda x: (x['jenis'] != m['jenis'], slugs[x['id']]))[:8]
        rel_html = ''.join(f'<a href="/resep/{slugs[x["id"]]}/">{esc(x["nama"])}</a>' for x in rel)
        tags = [JENIS.get(m['jenis'], '')] + ([waktu] if waktu else []) + (['Non-halal'] if nonhalal else []) + ([f'Perlu {alat}'] if alat and alat != 'rice cooker' else [])
        desc_bits = f'{mins} menit, ±{int(round(kcal / 10) * 10)} kkal per porsi'
        if not is_b:
            desc_bits += f', perkiraan {rp(cost)} per porsi'
        title = f'Resep {m["nama"]}' + (f' ({CUN[cu0]})' if cu0 in CUN and cu0 not in ('indo',) and not is_b else '') + ' — Santapan'
        desc = f'Resep {m["nama"]} lengkap dengan bumbu dan cara masak langkah demi langkah: {desc_bits}. Masukkan ke rencana masak seminggu sesuai budget di Santapan.'
        ld = {
            '@context': 'https://schema.org', '@type': 'Recipe', 'name': m['nama'], 'description': desc,
            'image': [f'{SITE}/assets/logo-full.png'], 'author': {'@type': 'Organization', 'name': 'Santapan'},
            'recipeCuisine': CUN.get(cu0, 'Indonesia'), 'recipeCategory': JENIS.get(m['jenis'], 'Makanan'),
            'recipeYield': f'{porsi} porsi', 'totalTime': f'PT{mins}M', 'keywords': ', '.join([m['nama'], CUN.get(cu0, ''), 'resep', 'menu seminggu']),
            'nutrition': {'@type': 'NutritionInformation', 'calories': f'{int(round(kcal))} kcal'},
            'recipeIngredient': [f'{q} {n}' + (f' ({nt})' if nt else '') for k in order for q, n, nt, o in groups[k]],
            'recipeInstructions': [{'@type': 'HowToStep', 'text': s['langkah']} for s in S],
        }
        crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Resep', 'item': f'{SITE}/resep/'},
            {'@type': 'ListItem', 'position': 2, 'name': CUN.get(cu0, 'Lainnya'), 'item': f'{SITE}/resep/gaya/{cu0}/'},
            {'@type': 'ListItem', 'position': 3, 'name': m['nama'], 'item': url}]}
        body = f'''<nav class="crumb"><a href="/resep/">Resep</a> › <a href="/resep/gaya/{cu0}/">{esc(CUN.get(cu0, 'Lainnya'))}</a></nav>
<h1>{esc(m['nama'])}</h1>
<div class="tags">{''.join(f'<span>{esc(t)}</span>' for t in tags if t)}</div>
<div class="facts{' f3' if is_b else ''}"><div><b>{mins}</b><small>menit</small></div><div><b>±{int(round(kcal / 10) * 10)}</b><small>kkal/porsi</small></div>{'' if is_b else f'<div><b>{rp(cost)}</b><small>per porsi*</small></div>'}<div><b>{porsi}</b><small>porsi</small></div></div>
<a class="cta" href="/?utm_source=resep&amp;utm_medium=web&amp;utm_campaign={esc(m['id'])}">Susun menu seminggu sesuai budget →</a>
{note_html}{var_html}
<section><h2>Bahan untuk {porsi} porsi</h2>{ing_html}</section>
<section><h2>Cara memasak</h2>{step_html}</section>
{'' if is_b else f'<p class="fine">*Perkiraan biaya bahan berdasarkan harga pasar Jakarta{(", update " + esc(price_date)) if price_date else ""}. Bahan opsional dan bumbu dapur yang sudah ada tidak dihitung.</p>'}
<section class="cta2"><h2>Bingung masak apa minggu ini?</h2><p>Ceritakan rencana kamu dan Santapan buatkan rencana masak seminggu, lengkap dengan daftar belanja, yang sesuai budget dan selera.</p><a class="cta" href="/?utm_source=resep&amp;utm_medium=web&amp;utm_campaign={esc(m['id'])}">Buat rencana masak gratis</a></section>
<section><h2>Resep {esc(CUN.get(cu0, ''))} lainnya</h2><div class="rel">{rel_html}</div></section>'''
        write(os.path.join(out_dir, slug, 'index.html'), page(title, desc, url, body, [ld, crumbs]))
        urls.append(url)

    # style pages + index
    def card(x):
        L, S, cost, kcal, mins, cus = info(x)
        meta = f'{mins} mnt · ±{int(round(kcal / 10) * 10)} kkal' + ('' if x['jenis'] == 'B' else f' · {rp(cost)}/porsi')
        return f'<a class="card" href="/resep/{slugs[x["id"]]}/"><b>{esc(x["nama"])}</b><small>{esc(JENIS.get(x["jenis"], ""))} · {meta}</small></a>'
    idx = []
    for c, nm in CU:
        M = sorted(by_cu.get(c, []), key=lambda x: ('ULVNB'.find(x['jenis']), x['nama']))
        if not M:
            continue
        url = f'{SITE}/resep/gaya/{c}/'
        title = f'Resep {CU_DESC[c][0].upper() + CU_DESC[c][1:]} — Santapan'
        desc = f'Kumpulan resep {CU_DESC[c]} dengan bahan, bumbu, waktu masak dan perkiraan biaya. Susun jadi menu seminggu sesuai budget di Santapan.'
        body = (f'<nav class="crumb"><a href="/resep/">Resep</a></nav><h1>Resep {esc(nm)}</h1><p class="lead">{esc(desc)}</p>'
                f'<a class="cta" href="/?utm_source=resep&amp;utm_medium=web&amp;utm_campaign=gaya-{c}">Susun menu seminggu {esc(nm)} →</a>'
                f'<div class="grid">{"".join(card(x) for x in M)}</div>')
        write(os.path.join(out_dir, 'gaya', c, 'index.html'), page(title, desc, url, body, []))
        urls.append(url)
        idx.append(f'<section><h2><a href="/resep/gaya/{c}/">{esc(nm)}</a></h2><div class="rel">'
                   + ''.join(f'<a href="/resep/{slugs[x["id"]]}/">{esc(x["nama"])}</a>' for x in M) + '</div></section>')
    n = len(menus)
    desc = f'Resep masakan rumahan Indonesia dan dunia, MPASI dan jajanan, lengkap dengan bumbu, cara masak dan perkiraan biaya. Susun jadi menu seminggu sesuai budget di Santapan.'
    body = (f'<h1>Kumpulan resep</h1><p class="lead">{esc(desc)}</p>'
            f'<a class="cta" href="/?utm_source=resep&amp;utm_medium=web&amp;utm_campaign=index">Susun menu seminggu →</a>' + ''.join(idx))
    write(os.path.join(out_dir, 'index.html'), page('Kumpulan Resep Masakan Rumahan — Santapan', desc, f'{SITE}/resep/', body, []))
    urls.insert(0, f'{SITE}/resep/')
    urls.insert(0, f'{SITE}/')
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    write(os.path.join(ROOT, 'sitemap.xml'), sm)
    write(os.path.join(ROOT, 'robots.txt'), f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    write(os.path.join(out_dir, 'resep.css'), CSS)
    print(f'{n} recipe pages, {len(idx)} style pages, {len(urls)} urls in sitemap')


CSS = '''*{box-sizing:border-box}body{margin:0;background:#faf8f2;color:#1d3b2c;font:16px/1.6 "Plus Jakarta Sans",system-ui,sans-serif}
a{color:#2f8a4f}header{display:flex;align-items:center;gap:10px;padding:14px 20px;border-bottom:1px solid #ebe8de;background:#fff}
header a{display:flex;align-items:center;gap:10px;text-decoration:none;color:#1d3b2c;font:700 20px Poppins,sans-serif}header img{width:34px;height:34px}
main{max-width:760px;margin:0 auto;padding:18px 20px 60px}h1{font:800 clamp(28px,6vw,40px)/1.15 Poppins,sans-serif;margin:8px 0 12px}
h2{font:700 22px/1.3 Poppins,sans-serif;margin:30px 0 10px}h2 small{font:500 14px "Plus Jakarta Sans";color:#6b7a70}h3{font-size:15px;color:#2f8a4f;margin:18px 0 6px}
.crumb{font-size:14px;color:#6b7a70}.crumb a{color:#6b7a70}.lead{color:#5f6f65}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}.tags span{background:#e3f1dc;border-radius:999px;padding:3px 12px;font-size:13px;font-weight:600}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5px;background:#ebe8de;border:1.5px solid #ebe8de;border-radius:18px;overflow:hidden;margin:14px 0}.facts.f3{grid-template-columns:repeat(3,1fr)}
@media(max-width:520px){.facts{grid-template-columns:repeat(2,1fr)}.facts.f3{grid-template-columns:repeat(3,1fr)}}
.facts div{padding:12px;text-align:center;background:#fff}.facts b{display:block;font:700 20px Poppins}.facts small{color:#6b7a70}
.cta{display:inline-block;background:#2f8a4f;color:#fff;text-decoration:none;font:700 16px Poppins,sans-serif;padding:13px 22px;border-radius:999px;margin:6px 0}
.ing{list-style:none;padding:0;margin:0}.ing li{padding:8px 0;border-bottom:1px solid #ebe8de}.ing li b{display:inline-block;min-width:96px}.ing span{color:#6b7a70}.ing em{font-size:12px;color:#a0702a;font-style:normal;background:#fdf4df;border-radius:6px;padding:1px 6px}
.steps{padding-left:22px}.steps li{margin:0 0 14px}.steps p{margin:0}.tm{font-size:13px;color:#2f8a4f;font-weight:600}
.box{background:#fdf4df;border-radius:14px;padding:12px 16px;margin:12px 0}.box.warn{background:#fdeae5}
.fine{font-size:13px;color:#6b7a70}.cta2{background:#eef6e9;border-radius:22px;padding:6px 22px 20px;margin-top:34px}
.rel{display:flex;flex-wrap:wrap;gap:8px}.rel a{background:#fff;border:1.5px solid #ebe8de;border-radius:999px;padding:6px 14px;text-decoration:none;color:#1d3b2c;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin-top:18px}.card{background:#fff;border:1.5px solid #ebe8de;border-radius:16px;padding:12px 14px;text-decoration:none;color:#1d3b2c}.card b{display:block}.card small{color:#6b7a70}
footer{text-align:center;color:#6b7a70;font-size:13px;padding:30px 20px;border-top:1px solid #ebe8de}'''


BEACON = r'''<script>(function(){try{var A='https://script.google.com/macros/s/AKfycbzkv5zwUNzeZP6-2rgd0_x5YyeIw0UitTmViOcqDrfm6tNndUSO-JQeCVoiHSRWP69v/exec';if(!/santapan\.id$/.test(location.hostname))return;
var u=localStorage.getItem('santapan.uid');if(!u){u=Math.random().toString(36).slice(2,10);localStorage.setItem('santapan.uid',u)}var q=new URLSearchParams(location.search);
var b=JSON.stringify({type:'ev',ev:'halaman_resep',uid:u,sid:'web',t:new Date().toISOString(),ua:/iPhone|iPad/.test(navigator.userAgent)?'ios':/Android/.test(navigator.userAgent)?'android':'desktop',ref:document.referrer.slice(0,80),data:JSON.stringify({halaman:location.pathname,sumber:q.get('utm_source')||''})});
navigator.sendBeacon&&navigator.sendBeacon(A,new Blob([b],{type:'text/plain'}));
var on=Date.now(),acc=0;document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden'){acc+=Date.now()-on;if(acc>=3000){var k=JSON.parse(b);k.ev='keluar';k.data=JSON.stringify({detik:Math.round(acc/1000),layar:location.pathname});navigator.sendBeacon(A,new Blob([JSON.stringify(k)],{type:'text/plain'}))}acc=0}else on=Date.now()})}catch(e){}})()</script>'''


def page(title, desc, url, body, ld):
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/logo-full.png"><meta property="og:site_name" content="Santapan">
<link rel="icon" href="/assets/favicon.png"><meta name="theme-color" content="#faf8f2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600&family=Poppins:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/resep/resep.css?v=1">{lds}</head><body><header><a href="/"><img src="/assets/logo-mark.png" alt="">Santapan</a></header><main>{body}</main>
{BEACON}<footer>Santapan · rencana masak seminggu sesuai budget dan selera · <a href="/">santapan.id</a> · <a href="/resep/">Semua resep</a><br>Untuk pertanyaan, kirim ke <a href="mailto:hello@santapan.id">hello@santapan.id</a></footer></body></html>'''


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)


if __name__ == '__main__':
    api = sys.argv[sys.argv.index('--api') + 1] if '--api' in sys.argv else None
    build(load(api))
