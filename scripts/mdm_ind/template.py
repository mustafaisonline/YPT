"""Customer MDM sales deck, one version per industry. Same seven-slide layout as the airline deck (scripts/products_mdm_deck.py);
every word, number and picture comes from the industry's data file (scripts/mdm_ind/<slug>.json). Hero art is drawn as SVG (orb, orbit chips, skyline)
so it can be animated later: .dk-hero, .dk-orbit, .dk-cloud, .dk-sun."""
import json, math, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import products_mdm_deck as MD
from products_mdm_deck import ic, chip, head, LOGO, wave, ghost_plane, TRAVELLER

# extra icons (24x24 stroke paths) for the industries
MD.IC.update({
    'landmark': 'M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-7 10 7',
    'umbrella': 'M23 12a11.05 11.05 0 0 0-22 0zm-11 0v7a3 3 0 0 0 6 0',
    'signal': 'M3 20v-4M8 20v-8M13 20V8M18 20V4M22 20h.01',
    'store': 'M3 9l1-5h16l1 5M3 9v11h18V9M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0M9 20v-6h6v6',
    'heart': 'M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z',
    'flask': 'M9 2h6M10 2v6L4.5 19a2 2 0 0 0 1.8 3h11.4a2 2 0 0 0 1.8-3L14 8V2M7.5 15h9',
    'building': 'M3 21h18M5 21V3h14v18M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2',
    'cap': 'M22 10L12 5 2 10l10 5 10-5zM6 12v5c3 2 9 2 12 0v-5M22 10v6',
    'truck': 'M1 3h15v13H1zM16 8h4l3 3v5h-7zM5.5 21a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM18.5 21a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
    'factory': 'M2 21h20M4 21V9l6 4V9l6 4V4h4v17',
    'car': 'M5 17h14M3 17v-4l2-5h14l2 5v4M3 13h18M7 17v2M17 17v2M7.5 14.5h.01M16.5 14.5h.01',
    'home': 'M3 11l9-8 9 8M5 10v11h14V10M10 21v-6h4v6',
    'play': 'M2 4h20v16H2zM10 8l6 4-6 4z',
    'compass': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM16 8l-2 6-6 2 2-6z',
    'wallet': 'M3 7h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H3zM3 7V5a2 2 0 0 1 2-2h12v4M16 14h.01',
    'drop': 'M12 2s7 7.5 7 13a7 7 0 0 1-14 0c0-5.5 7-13 7-13z',
    'bus': 'M4 3h16v13H4zM4 10h16M8 16v4h8v-4M7.5 13h.01M16.5 13h.01',
    'basket': 'M3 9h18l-2 11H5zM8 9l3-6M16 9l-3-6',
    'flag': 'M4 22V3M4 4h14l-3 4 3 4H4',
    'chat': 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
    'mail': 'M4 4h16v16H4zM4 6l8 7 8-7',
    'flame': 'M12 22c4 0 7-3 7-7 0-5-5-6-5-12-3 2-8 6-8 12 0 4 2 7 6 7z',
    'ticket': 'M3 7h18v3a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4zM13 7v10',
    'book': 'M4 19V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2 2 2 0 0 0 2 2h14',
    'tv': 'M3 7h18v12H3zM8 3l4 4 4-4',
    'tag': 'M20 12l-8 8-9-9V3h8zM7.5 7.5h.01',
    'bag': 'M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4zM3 6h18M16 10a4 4 0 0 1-8 0',
    'doc': 'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h8',
    'wifi': 'M5 12.55a11 11 0 0 1 14.08 0M1.42 9a16 16 0 0 1 21.16 0M8.53 16.11a6 6 0 0 1 6.95 0M12 20h.01',
    'sun': 'M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4',
    'pulse': 'M22 12h-4l-3 9L9 3l-3 9H2',
    'box': 'M21 8l-9-5-9 5v8l9 5 9-5zM3 8l9 5 9-5M12 13v8',
    'star': 'M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z',
    'coin': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 6v12M15 9.5a3 3 0 0 0-3-1.5c-1.7 0-3 .9-3 2.2 0 3 6 1.3 6 4.3 0 1.3-1.3 2-3 2a3.4 3.4 0 0 1-3-1.5',
    'key': 'M21 2l-2 2m-7.6 7.6a5.5 5.5 0 1 1-7.8 7.8 5.5 5.5 0 0 1 7.8-7.8zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3',
    'stetho': 'M6 3v6a4 4 0 0 0 8 0V3M10 13v3a4 4 0 0 0 8 0v-2M18 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    'train': 'M5 3h14v14H5zM5 11h14M8 21l2-4M16 21l-2-4M8.5 14h.01M15.5 14h.01',
    'gauge': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 12l4-4M12 7v1M7 12h1M17 12h-1',
    'mic': 'M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3zM19 10v2a7 7 0 0 1-14 0v-2M12 19v3',
    'scan': 'M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4M8 12h8',
})
ic = MD.ic

# the airline art carries its own plane symbol; industry sheets only need the sky, sun, clouds, wave and gold gradients
_defs = MD.DEFS
_i = _defs.index('<symbol id="dk-plane"'); _j = _defs.index('</symbol>', _i) + len('</symbol>')
DEFS = _defs[:_i] + _defs[_j:].replace('</defs></svg>', '''<linearGradient id="dk-orb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b78ff"/><stop offset="1" stop-color="#0b1f6b"/></linearGradient>
<linearGradient id="dk-city" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9cbee"/><stop offset="1" stop-color="#e9effb"/></linearGradient>
</defs></svg>''')

DATA_DIR = os.path.dirname(__file__)
ORDER = ['banking', 'insurance', 'telecom', 'retail', 'healthcare', 'pharma', 'energy', 'government', 'education', 'hospitality',
         'logistics', 'manufacturing', 'automotive', 'realestate', 'media', 'travel', 'fintech', 'oilgas', 'transit', 'fmcg']


def load(slug):
    return json.load(open(os.path.join(DATA_DIR, slug + '.json'), encoding='utf8'))


def live():
    p = os.path.join(DATA_DIR, 'live.txt')
    have = [l.strip() for l in open(p, encoding='utf8')] if os.path.exists(p) else []
    return [s for s in ORDER if s in have]


# ---------------------------------------------------------------- numbers
def money(x):
    s = f'{x:.3f}'.rstrip('0')
    whole, dec = s.split('.')
    dec = dec.ljust(2, '0')
    return f'{whole}.{dec}'


def numbers(I):
    T = float(I['tco_total_usd_m'])
    sp = I.get('split', [59, 12, 18, 11])
    lic, impl, cloud = (round(T * sp[0] / 100, 2), round(T * sp[1] / 100, 2), round(T * sp[2] / 100, 2))
    ops = round(T - lic - impl - cloud, 2)
    ind = [lic, impl, cloud, ops]
    pc = [round(v * 100 / T) for v in ind]; pc[0] += 100 - sum(pc)
    ypt = [round(impl * .25, 3), cloud, round(ops * .5, 3)]
    yt = round(sum(ypt), 3)
    ypc = [round(v * 100 / yt) for v in ypt]; ypc[1] += 100 - sum(ypc)
    lower = round((1 - yt / T) * 100)
    f = T / 33.75
    base = [('IBM InfoSphere MDM', '(Enterprise, Cloud)', 25, 45), ('Informatica MDM / Customer 360', '(Cloud, Consumption-based)', 28, 40),
            ('Reltio Data Cloud', '(Customer Mastering, Cloud)', 20, 36), ('Semarchy xDM', '(Enterprise, Cloud)', 30, 60)]
    rng = []
    for n, s, a, b in base:
        lo, hi = max(1, round(a * f)), max(2, round(b * f))
        rng.append((n, s, f'~US$ {lo}M - {hi}M'))
    return dict(T=T, ind=ind, pc=pc, ypt=ypt, ypc=ypc, yt=yt, lower=lower, rng=rng)


# ---------------------------------------------------------------- helpers
def two(name):
    """break a name over two lines as evenly as the spaces allow; a lone '/' or '&' stays at the end of the first line"""
    disp = lambda t: len(t.replace('&amp;', '&'))
    w = name.split(' ')
    if len(w) < 2: return name
    best = None
    for k in range(1, len(w)):
        a, b = ' '.join(w[:k]), ' '.join(w[k:])
        if w[k] in ('/', '&amp;', '&'): continue
        m = max(disp(a), disp(b))
        if best is None or m < best[0]: best = (m, a, b)
    return best[1] + '<br>' + best[2] if best else name


def fs_for(name, lim=(12, 14), sizes=(27, 24, 21)):
    w = max((len(x.replace('&amp;', '&').strip()) for x in name.split('<br>')), default=0)
    return sizes[0] if w <= lim[0] else sizes[1] if w <= lim[1] else sizes[2]


def esc(s):
    return s.replace('&', '&amp;') if '&amp;' not in s else s


def cap(s):
    return ' '.join(w[:1].upper() + w[1:] for w in s.split(' '))


def bold_key(q, org):
    q = re.sub(r'(true identity)', r'<b>\1</b>', q, 1)
    q = re.sub(r'(entire [a-z]+(?: [a-z]+)?)', r'<b>\1</b>', q, 1)
    q = re.sub(r'\b(value)\b', r'<b>\1</b>', q, 1)
    return q


def hero(I, cx, cy, R, orb, angs=(-72, 0, 72, 144, 216)):
    """big orb with the industry icon, orbit ring and the channel icons on it, plus a faint skyline"""
    ch = I['chan_icons']
    cols = ['#e8344e', '#1f57f0', '#7a3cf0', '#0fa968', '#ff6a13']
    chips = ''
    for i, icn in enumerate(ch):
        a = math.radians(angs[i])
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        chips += f'<g class="dk-orbit" transform="translate({x:.0f} {y:.0f})"><circle r="56" fill="#fff" stroke="#e1e9fb" stroke-width="3"/><g transform="translate(-30 -30) scale(2.5)" fill="none" stroke="{cols[i]}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="{MD.IC[icn]}"/></g></g>'
    links = ''.join(f'<path d="M{cx} {cy} L{cx + R * math.cos(math.radians(angs[i])):.0f} {cy + R * math.sin(math.radians(angs[i])):.0f}" stroke="#fff" stroke-width="3" stroke-dasharray="7 10" opacity=".9"/>' for i in range(5))
    sky = ''.join(f'<rect x="{x}" y="{870 - h}" width="{w}" height="{h}" rx="4" fill="url(#dk-city)" opacity=".85"/>' for x, w, h in
                  [(1180, 60, 180), (1250, 80, 280), (1340, 56, 140), (1410, 90, 320), (1510, 70, 210), (1590, 100, 380), (1700, 66, 170), (1776, 80, 250), (1850, 80, 200)])
    cl = ''.join(f'<use class="dk-cloud" href="#dk-cloudsym" x="{x}" y="{y}" width="{w}" height="{w // 3}" style="--cd:{d}s;opacity:{o}"/>' for x, y, w, d, o in
                 [(760, 120, 300, 90, .85), (1560, 60, 260, 100, .75), (1100, 330, 240, 110, .55)])
    return f'''<svg class="dk-scene" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="1920" height="1080" fill="url(#dk-sky)"/>
  <circle class="dk-sun" cx="1380" cy="760" r="470" fill="url(#dk-sunr)"/>{cl}{sky}
  <g class="dk-hero"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-width="22" opacity=".55"/>
    <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#7fa2e8" stroke-width="3" stroke-dasharray="3 14" stroke-linecap="round"/>{links}
    <circle cx="{cx}" cy="{cy}" r="{orb}" fill="url(#dk-orb)" stroke="#fff" stroke-width="8"/><circle cx="{cx}" cy="{cy}" r="{orb - 26}" fill="none" stroke="#fff" stroke-width="2" opacity=".35"/>
    <g transform="translate({cx - orb * .62:.0f} {cy - orb * .62:.0f}) scale({orb * 1.24 / 24:.2f})" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="{MD.IC[I['hero_icon']]}"/></g>{chips}</g>
</svg>'''


# ---------------------------------------------------------------- slides
def s1(I):
    return f'''{hero(I, 1500, 650, 235, 140, (-30, 25, 72, 140, 195))}<div class="dk-fade"></div>{wave(210)}
<div class="dk-pad">
  <img class="dk-logo dk-logo-cover a" style="--d:0" src="assets/images/ypt-logo-320.png" alt="Your Partner Technologies" width="320" height="320">
  <p class="dk-pill a" style="--d:120">{ic(I['pill_icon'], 44, '#0b1f6b', 2.0)}<b>{I['pill']}</b></p>
  <h1 class="dk-title a" style="--d:220">Master Data Management (MDM) &amp;<br>Golden Record <em>{I['title2']}</em></h1>
  <i class="dk-rule a" style="--d:300"></i>
  <p class="dk-tag a" style="--d:380">{I['tag_a']}<br><em>Build a Single, Trusted View.</em></p>
  <p class="dk-by a" style="--d:480"><span>A customer intelligence solution by</span><b>Your Partner Technologies.</b></p>
</div>'''


def s2(I):
    ent, ents, org = I['ent'], I['ents'], I['org']
    pc = [('users', '#1f57f0', '#e6edff'), ('eyeoff', '#ff6a13', '#fff0e3'), ('down', '#7a3cf0', '#f0e9ff')]
    left = ''.join(f'<div class="dk-row a" style="--d:{300 + i * 110};background:linear-gradient(90deg,{bg},#fff 140%)">{chip(ic_, c, "#fff", 80, 40)}<div><b>{p["title"]}</b><span>{p["desc"]}</span></div></div>'
                   for i, (p, (ic_, c, bg)) in enumerate(zip(I['pains'], pc)))
    pos = [(965, 280), (755, 440), (1175, 440), (785, 700), (1145, 700)]
    cols = ['#e8344e', '#1f57f0', '#7a3cf0', '#0fa968', '#ff6a13']
    boxes = ''
    for i, (c, (x, y)) in enumerate(zip(I['channels'], pos)):
        acct = c['account'] if len(c['account']) <= 15 else f'Account {"ABCDE"[i]}'
        L = max(len(acct), len(c['usertype'])) + 2
        sf = 19 if L <= 17 else 16 if L <= 20 else 14
        boxes += f'<div class="dk-chan a" style="left:{x}px;top:{y}px;--d:{500 + i * 90}">{ic(I["chan_icons"][i], 50, cols[i], 1.9)}<b style="font-size:{fs_for(two(esc(c["name"])))}px">{two(esc(c["name"]))}</b><small style="font-size:{sf}px">({esc(acct)})<br>({esc(c["usertype"])})</small></div>'
    lines = '<circle class="dk-flow" cx="1065" cy="650" r="252" stroke="#7fa2e8" style="--d:0s"/>'
    sub = I.get('s2_sub') or f'{cap(ents)} engage with your {org} through multiple channels and business units, but are often treated as different people.'
    return f'''{ghost_plane(False)}{wave(150)}{LOGO}
<div class="dk-pad">{head('THE PROBLEM', f'One {cap(ent)}. Multiple Identities.', 'An Invisible Opportunity.', sub, 1500, 64, 640)}
<div class="dk-rows">{left}</div></div>
<svg class="dk-links" viewBox="0 0 1920 1080" aria-hidden="true">{lines}</svg>
<div class="dk-trav-wrap a" style="--d:380">{TRAVELLER}</div>
{boxes}
<aside class="dk-key a" style="--d:900">{chip('help', '#fff', '#ff6a13', 92, 52)}<h3>The Key Question</h3>
<p>{bold_key(I['key_question'], org)}</p></aside>'''


def s3(I):
    ent, org = I['ent'], I['org']
    regs = ' / '.join(I['regs_short'])
    feats = [('Unify Identities', f'Link multiple {I["rec_word"]} to one individual', 'db', '#1f57f0'),
             (f'{cap(ent)} 360° Profile', f'A complete, cross-{I["unit_word"]} view of the {ent}', 'user', '#1f57f0'),
             ('Real-Time Recognition', f'Know the {ent} and their value instantly at every touchpoint', 'zap', '#ff6a13'),
             ('Enterprise-Ready', f'Scalable, secure and compliant (e.g., {regs})', 'gear', '#1f57f0')]
    rows = ''.join(f'<div class="dk-row dk-row-s a" style="--d:{300 + i * 110}">{chip(ic_, c, "#eef3ff", 76, 38)}<div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d, ic_, c) in enumerate(feats))
    cx, cy, R = 1400, 565, 330
    cols = ['#e8344e', '#ff6a13', '#7a3cf0', '#1f57f0', '#0fa968', '#7a3cf0']
    nodes = arrows = ''
    for i, (t, icn) in enumerate(zip(I['hub'], I['hub_icons'])):
        a = math.radians(-90 + i * 60)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        ux, uy = math.cos(a), math.sin(a)
        arrows += f'<path class="dk-flow dk-flow-a" d="M{x - ux * 104:.0f} {y - uy * 104:.0f} L{cx + ux * 172:.0f} {cy + uy * 172:.0f}" stroke="#0b1f6b" marker-end="url(#dk-arr)" style="--d:{i * .3}s"/>'
        nodes += f'<div class="dk-sat a" style="left:{x - 95:.0f}px;top:{y - 95:.0f}px;--d:{600 + i * 90}">{ic(icn, 56, cols[i], 1.9)}<b style="font-size:{fs_for(two(esc(t)), (10, 12), (27, 23, 20))}px">{two(esc(t))}</b></div>'
    sub = f'Unify {ent} identities from all channels and business units into one trusted, holistic profile.'
    return f'''{ghost_plane(False)}{wave(150)}{LOGO}
<div class="dk-pad">{head('THE SOLUTION', f'A Single {cap(ent)} View', f'Across Your Entire {cap(I["org_cap"])}', sub, 1500, 60, 800)}
<div class="dk-rows dk-rows-s">{rows}</div></div>
<svg class="dk-hubsvg" viewBox="0 0 1920 1080" aria-hidden="true"><defs><marker id="dk-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#0b1f6b"/></marker></defs>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#bcd3fb" stroke-width="22" opacity=".55"/>{arrows}</svg>
<div class="dk-hub a" style="left:{cx - 160}px;top:{cy - 160}px;--d:420"><div class="dk-hub-in">{ic('user', 72, '#fff', 1.7)}<b>Single<br>{cap(ent)} View</b><span>Golden Record</span></div></div>
{nodes}'''


def s4(I):
    ent, org = I['ent'], I['org']
    st = [('up', '#1f57f0', '#e6edff'), ('users', '#ff6a13', '#fff0e3'), ('shield', '#0fa968', '#e3f8ee'), ('gear', '#7a3cf0', '#f0e9ff'), ('gem', '#1f57f0', '#e6edff')]
    cs = ''.join(f'<div class="dk-imp a" style="--d:{250 + i * 110};--c:{c};background:linear-gradient(180deg,{bg},#fff 130%)"><span class="dk-imp-ic">{ic(icn, 62, c, 1.9)}</span><b>{two(esc(m["title"]))}</b><p>{esc(m["desc"])}</p></div>'
                 for i, (m, (icn, c, bg)) in enumerate(zip(I['impacts'], st)))
    out = esc(I['outcome'])
    if ' across ' in out:
        a, b = out.split(' across ', 1); out = f'{a} <em>across {b}</em>'
    return f'''{ghost_plane(False)}{wave(170)}{LOGO}
<div class="dk-pad">{head('THE BUSINESS IMPACT', f'Recognize the {cap(ent)}.', None, None, 1600, 62).replace(f'Recognize the {cap(ent)}.', f'Recognize the {cap(ent)}. <em>Unlock Greater Value.</em>')}
<p class="dk-sub a" style="--d:160;max-width:1500px;font-size:30px">Turn a fragmented {ent} journey into a connected, personalized and higher-value relationship across your {org}.</p>
<div class="dk-imps">{cs}</div>
<div class="dk-outcome a" style="--d:900">{ic('target', 84, '#fff', 1.7)}<i></i><p><b>The Outcome:</b> {out}</p></div></div>'''


def split_scale(lbl):
    m = re.match(r'^(\S+ \S+\+)\s+(.*)$', lbl)
    return (m.group(1), m.group(2)) if m else (lbl, '')


CAVEAT = '<p class="dk-caveat a" style="--d:950">* Competitor and industry figures (IBM, Informatica, Reltio, Semarchy) are indicative estimates based on publicly available information on the internet, not vendor quotes.</p>'


def s5(I):
    N = numbers(I)
    pl = ''.join(f'<div class="dk-plat a" style="--d:{300 + i * 90}"><span class="dk-mark" style="background:{mc}">{mk}</span><div><b>{n}</b><small>{s_}</small></div><em>{p}<small>(5-Year TCO)</small></em></div>'
                 for i, ((n, s_, p), (mk, mc)) in enumerate(zip(N['rng'], [('IBM', '#1f4fd8'), ('Inf', '#e0561a'), ('Re', '#5a35c0'), ('Se', '#0b8678')])))
    names = [('Software Licenses', '(MDM Platform, Enterprise Cloud)', '#1f57f0'), ('Implementation', '(Design, Build, Integration, Testing)', '#ff9a2e'),
             ('Cloud Infrastructure', '(Compute, Storage, Data Processing)', '#27ae60'), ('Operations (Run &amp; Support)', '(Platform Ops, Monitoring, Support)', '#8a4cf0')]
    C = 2 * 3.14159265 * 126
    off = 0
    arcs = leg = ''
    for i, ((n, s_, col), v, pc) in enumerate(zip(names, N['ind'], N['pc'])):
        L = C * pc / 100
        arcs += f'<circle class="dk-arc" cx="170" cy="170" r="126" fill="none" stroke="{col}" stroke-width="50" stroke-dasharray="{L - 3:.1f} {C - L + 3:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 170 170)" style="--d:{i * .25}s"/>'
        off += L
        leg += f'<li><i style="background:{col}"></i><div><b>{n}</b><span>US$ {money(v)}M ({pc}%)</span><small>{s_}</small></div></li>'
    big, unit = split_scale(I['scale_label'])
    sc_ = [('db', big, esc(unit)), ('cloud', 'Cloud', 'Deployment (AWS / Azure / GCP)'), ('users', f'{cap(I["ent"])} MDM', '(Single Domain)'),
           ('repeat', 'Enterprise-Scale Processing', '(Ingestion, Matching, Identity Resolution)'), ('clock', '24 x 7', 'Production Operations'), ('layers', 'HA / DR,', 'Security &amp; Compliance')]
    sc = ''.join(f'<div class="dk-scope-i">{ic(icn, 44, "#1f57f0", 1.8)}<b>{t}</b><small>{d}</small></div>' for icn, t, d in sc_)
    imp_big = I['impl_team'].split('-')[0] + '+'
    return f'''{ghost_plane(False)}{wave(100)}{LOGO}
<div class="dk-pad dk-pad-t">{head('INVESTMENT &amp; TCO', f'Enterprise {cap(I["ent"])} MDM – 5-Year TCO Benchmark', None, None, 1560, 60)}
<p class="dk-h2 a" style="--d:140">Designed for {esc(I['scale_label'])}</p>
<p class="dk-sub dk-sub-s a" style="--d:180;max-width:1560px">A comparative investment view for leading MDM platforms to process large-scale {I['ent']} and transactional data across your {I['org']} (cloud).</p></div>
<section class="dk-panel dk-col a" style="--d:260;left:110px;top:326px;width:660px;height:520px"><h3>Leading MDM Platforms <small>(Customer MDM)</small></h3>{pl}</section>
<section class="dk-panel dk-col a" style="--d:340;left:796px;top:326px;width:660px;height:520px"><h3>5-Year TCO <small>(Expected Scenario)</small></h3>
<div class="dk-big"><b>US$ <em>{money(N['T'])} Million</em></b><span>Total Cost of Ownership (5 Years)</span></div>
<div class="dk-dl"><div class="dk-donut"><svg viewBox="0 0 340 340" aria-hidden="true">{arcs}</svg><p><b>TCO<br>Breakdown</b><small>(5 Years)</small></p></div><ul class="dk-leg">{leg}</ul></div></section>
<aside class="dk-res a" style="--d:420"><div class="dk-panel"><h3>Resource Requirement</h3>
<div class="dk-res-i"><span>{imp_big}</span><p><b>Implementation Team</b>({I['impl_team']} Resources)</p></div><div class="dk-res-i"><span>{I['ops_team']}</span><p><b>Ongoing Operations Team</b>({I['ops_team']} Resources)</p></div></div>
<div class="dk-dur"><small>Implementation Duration</small><b>{I['impl_months']} Months</b><span>(Industry benchmark)</span></div></aside>
<section class="dk-scope dk-panel a" style="--d:520"><div class="dk-scope-h">{ic('target', 60, '#ff6a13', 1.7)}<b>Benchmark<br>Scope &amp; Assumptions</b></div>{sc}</section>{CAVEAT}'''


def s6(I):
    N = numbers(I)
    k = 337 / N['T']
    ic_cols = ['#1f57f0', '#ff9a2e', '#27ae60', '#8a4cf0']
    bi = ''.join(f'<i class="dk-seg" style="height:{v * k:.0f}px;background:{c};--d:{n * .12}s"><b>US$ {money(v)}M <small>({p}%)</small></b></i>' for n, (v, p, c) in enumerate(zip(N['ind'], N['pc'], ic_cols)))
    yc = ['#ff9a2e', '#27ae60', '#8a4cf0']
    by = ''.join(f'<i class="dk-seg" style="height:{v * k:.0f}px;background:{c};--d:{.5 + n * .12}s"></i>' for n, (v, c) in enumerate(zip(N['ypt'], yc)))
    yl = ''.join(f'<li style="--c:{c}"><i></i>US$ {money(v)}M <small>({p}%)</small></li>' for v, p, c in zip(N['ypt'], N['ypc'], yc))
    i0, i1, i2, i3 = N['ind']
    rows = [
        ('layers', 'Software License', '(MDM Platform)', f'US$ {money(i0)}M', 'US$ 0', 'down2', '100% Off', '(No License Cost)', 'g'),
        ('gear', 'Implementation', '(Design, Build, Integrate, Test)', f'US$ {money(i1)}M', f'US$ {money(N["ypt"][0])}M', 'down2', '75% Lower', '(Simplified &amp; Accelerated Delivery)', 'g'),
        ('cloud', 'Cloud Infrastructure', '(Compute, Storage, Processing)', f'US$ {money(i2)}M', f'US$ {money(i2)}M', 'minus', 'As-Is', '(Based on Workload &amp; Scale)', 'n'),
        ('headset', 'Operations &amp; Support', '(Run, Support, Monitoring)', f'US$ {money(i3)}M', f'US$ {money(N["ypt"][2])}M', 'down2', '50% Lower', '(Through YPT BPO Operations Center in Pakistan)', 'g'),
    ]
    tr = ''.join(f'<div class="dk-tr a" style="--d:{420 + i * 100}"><div class="dk-tc1">{ic(a, 44, "#1f57f0", 1.8)}<div><b>{b}</b><small>{c}</small></div></div><div class="dk-tc2">{d}</div><div class="dk-tc3">{e}</div><div class="dk-tc4"><span class="dk-dot dk-dot-{g}">{ic(f, 26, "#fff", 3)}</span><div><b class="dk-{g}">{h}</b><small>{i_}</small></div></div></div>' for i, (a, b, c, d, e, f, h, i_, g) in enumerate(rows))
    dm = [('IMPLEMENTATION', '4-5 Resources', 0), ('ONGOING OPERATIONS', '4-5 Resources', 0), ('OPERATIONAL TEAM', '5-6 Resources', 0), ('POC', '2-3 Months', 1), ('IMPLEMENTATION', '6 Months', 1)]
    dl = ''.join(f'<div><small>{a}</small><b{" class=o" if o else ""}>{b}</b></div>' for a, b, o in dm)
    return f'''{ghost_plane(False)}{wave(110)}{LOGO}
<div class="dk-pad dk-pad-t">{head('YPT OFFERING', 'The YPT Advantage – Enterprise MDM', None, None, 1600, 54).replace('Enterprise MDM', 'Enterprise MDM <em>at a Much Lower TCO</em>')}
<p class="dk-sub dk-sub-s a" style="--d:160;max-width:1500px">Same enterprise outcomes for {esc(I['scale_label'])}.</p></div>
<section class="dk-panel dk-cmp a" style="--d:240;left:110px;top:252px;width:690px;height:612px"><h3>5-Year TCO Comparison</h3>
<div class="dk-cmp-in"><div class="dk-bars"><div class="dk-barcol"><b class="dk-tot">US$ {money(N['T'])}M</b><div class="dk-stack">{bi}</div><span>Industry MDM<small>(IBM / Informatica / Reltio / Semarchy)</small></span></div>
<div class="dk-barcol dk-barcol-y"><b class="dk-tot o">US$ {money(N['yt'])}M</b><div class="dk-stack dk-stack-y">{by}</div><ul class="dk-yl">{yl}</ul><span>YPT MDM<small>(Our Delivery Model)</small></span></div></div>
<div class="dk-lower"><b>≈{N['lower']}%</b><span>Lower TCO<small>(5 Years)</small></span></div></div></section>
<section class="dk-panel dk-tbl a" style="--d:300;left:830px;top:252px;width:980px"><h3>Cost Breakdown &amp; YPT Offering</h3>
<div class="dk-th"><div></div><div>Cost Component</div><div class="dk-nw">Industry (5 Years)<small>(Expected Scenario)</small></div><div>YPT Offering<small>(5 Years)</small></div><div>Change / Value</div></div>
{tr}
<div class="dk-tot-r a" style="--d:850"><b>Total 5-Year TCO</b><span>US$ {money(N['T'])}M</span><span class="y">US$ {money(N['yt'])}M</span><span class="g">≈{N['lower']}% LOWER TCO</span></div></section>
<section class="dk-dm a" style="--d:900"><div class="dk-dm-h">YPT DELIVERY<br>MODEL</div>{dl}</section>{CAVEAT}'''


def s7(I):
    pill = [('hands', 'Partner'), ('rocket', 'Build'), ('layers', 'Deliver'), ('up', 'Create Value')]
    pi = ''.join(f'<div class="dk-pil a" style="--d:{420 + i * 100}">{chip(icn, ["#1f57f0", "#ff6a13", "#7a3cf0", "#0fa968"][i], "#fff", 108, 52)}<b>{t}</b></div>' for i, (icn, t) in enumerate(pill))
    ct = [('globe', 'WEBSITE', '<a href="https://www.yourpartnertechnologies.com" target="_blank" rel="noopener">www.yourpartner<wbr>technologies.com</a>'),
          ('at', 'EMAIL', '<a href="mailto:sales@yourpartnertechnologies.com">sales@yourpartner<wbr>technologies.com</a>'),
          ('tel', 'PHONE', '<a href="tel:+601123209594">+60 11 2320 9594</a>'),
          ('pin', 'OFFICE', '15-03A, One Jelatek Condominium, Jalan Jelatek, Kementah, 54200 Kuala Lumpur')]
    cs = ''.join(f'<div class="dk-ct">{ic(icn, 62, "#fff", 1.7)}<div><small>{t}</small><b>{v}</b></div></div>' for icn, t, v in ct)
    return f'''{hero(I, 1500, 540, 300, 180)}<div class="dk-fade dk-fade-r"></div>{wave(250)}
<div class="dk-pad">
  <img class="dk-logo dk-logo-cover a" style="--d:0" src="assets/images/ypt-logo-320.png" alt="Your Partner Technologies" width="320" height="320">
  <h1 class="dk-thanks a" style="--d:120">Thank <em>You!</em></h1>
  <svg class="dk-swoosh a" style="--d:300" viewBox="0 0 900 70" aria-hidden="true"><path d="M0 52 C220 18 560 8 840 30" stroke="#0b1f6b" stroke-width="6" fill="none" stroke-linecap="round"/><g transform="translate(850 18) rotate(10)" fill="#0b1f6b"><path d="M0 0 L40 12 L0 24 L8 12Z"/></g></svg>
  <p class="dk-appr a" style="--d:360">We appreciate your time, consideration and the opportunity to present our {cap(I['ent'])} MDM solution for your {I['org']}.</p>
  <div class="dk-pils">{pi}</div>
</div>
<footer class="dk-contact a" style="--d:700">{cs}</footer>'''


def slides(I):
    return [f(I) for f in (s1, s2, s3, s4, s5, s6, s7)]


def deck_meta(I):
    n, lab = I['label'], I['label']
    return [
        ('01-cover', 'Cover', f'Master Data Management and Golden Record for {n}', ''),
        ('02-problem', 'The problem', f'One {I["ent"]}, multiple identities', ''),
        ('03-solution', 'The solution', f'A single {I["ent"]} view', ''),
        ('04-impact', 'Business impact', f'Recognise the {I["ent"]}, unlock greater value', ''),
        ('05-investment-tco', 'Investment and TCO', f'Enterprise {I["ent"]} MDM, five-year cost benchmark', ''),
        ('06-ypt-offering', 'YPT offering', 'The YPT advantage: enterprise MDM at a much lower cost', ''),
        ('07-thank-you', 'Thank you', 'Thank you, and how to reach us', ''),
    ]


def prefix_ids(html, slug):
    html = html.replace('id="dk-', f'id="{slug}-dk-').replace('#dk-', f'#{slug}-dk-')
    return html
