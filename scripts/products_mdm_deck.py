"""The seven slides of the Customer MDM for Airlines sales deck, redrawn as HTML/SVG.

Each slide is a fixed 1920x1080 stage (class .dk-s). products.js scales the stage to whatever space the sheet has, and to full screen,
so text stays real text (crisp, selectable, translatable) at any size. All wording follows the original deck.
Decorative art (sky, plane, airport, traveller) is drawn here as SVG so it can be animated later: .dk-plane, .dk-plane-far, .dk-cloud, .dk-sun.
"""

IC = {
    'plane': 'M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z',
    'users': 'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75',
    'eyeoff': 'M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24M1 1l22 22',
    'down': 'M23 18l-9.5-9.5-5 5L1 6M17 18h6v-6',
    'up': 'M23 6l-9.5 9.5-5-5L1 18M17 6h6v6',
    'db': 'M12 8c4.97 0 9-1.34 9-3s-4.03-3-9-3-9 1.34-9 3 4.03 3 9 3zM21 12c0 1.66-4 3-9 3s-9-1.34-9-3M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5',
    'user': 'M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z',
    'zap': 'M13 2L3 14h9l-1 8 10-12h-9l1-8z',
    'gear': 'M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1',
    'phone': 'M7 2h10a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM12 18h.01',
    'gift': 'M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z',
    'laptop': 'M2 4h20v12H2zM8 20h8M12 16v4',
    'bed': 'M2 4v16M2 8h18a2 2 0 0 1 2 2v10M2 17h20M6 8v9',
    'cart': 'M9 22a1 1 0 1 0 0-2 1 1 0 0 0 0 2zM20 22a1 1 0 1 0 0-2 1 1 0 0 0 0 2zM1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6',
    'fork': 'M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3zm0 0v7',
    'card': 'M3 5h18a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM1 10h22',
    'shield': 'M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10zM9 12l2 2 4-4',
    'gem': 'M6 3h12l4 6-10 13L2 9zM2 9h20M12 22L8 9l4-6 4 6z',
    'target': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12zM12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    'rocket': 'M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09zM12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2zM9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5',
    'layers': 'M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5',
    'hands': 'M11 17l2 2a1 1 0 1 0 3-3M14 14l2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4M21 3l1 11h-2M3 3L2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8',
    'headset': 'M3 18v-6a9 9 0 0 1 18 0v6M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z',
    'cloud': 'M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z',
    'repeat': 'M23 4v6h-6M1 20v-6h6M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15',
    'globe': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z',
    'at': 'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM16 8v5a3 3 0 0 0 6 0v-1a10 10 0 1 0-3.92 7.94',
    'tel': 'M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z',
    'pin': 'M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0zM12 13a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
    'help': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3M12 17h.01',
    'clock': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 6v6l4 2',
    'server': 'M2 3h20v7H2zM2 14h20v7H2zM6 7h.01M6 17h.01',
    'lock': 'M5 11h14v10H5zM7 11V7a5 5 0 0 1 10 0v4',
    'check': 'M5 13l4 4L19 7',
    'down2': 'M12 5v14M19 12l-7 7-7-7',
    'minus': 'M5 12h14',
}


def ic(name, size=40, col='currentColor', sw=1.9):
    return f'<svg class="dk-ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IC[name]}"/></svg>'


def chip(name, col, bg, size=84, isz=42):
    return f'<span class="dk-chip" style="width:{size}px;height:{size}px;background:{bg};color:{col}">{ic(name, isz, col)}</span>'


# ---------------------------------------------------------------- shared art (defined once per sheet)
DEFS = '''<svg class="dk-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>
<linearGradient id="dk-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb8f5"/><stop offset=".55" stop-color="#cfe6fb"/><stop offset="1" stop-color="#fff4e6"/></linearGradient>
<linearGradient id="dk-fus" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#eef2fb"/><stop offset="1" stop-color="#c9d4ee"/></linearGradient>
<linearGradient id="dk-wing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e9f7"/><stop offset="1" stop-color="#9eb0d6"/></linearGradient>
<linearGradient id="dk-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#f5b82e"/><stop offset="1" stop-color="#d98a0b"/></linearGradient>
<radialGradient id="dk-sunr" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d8" stop-opacity=".95"/><stop offset=".45" stop-color="#ffd9a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient>
<symbol id="dk-plane" viewBox="0 0 640 230">
  <ellipse cx="330" cy="214" rx="250" ry="9" fill="#0b1f6b" opacity=".16"/>
  <path d="M300 118 L196 200 L262 204 L452 130Z" fill="url(#dk-wing)"/>
  <path d="M62 104 C60 82 104 70 168 68 L440 66 C508 66 566 84 600 108 C566 130 508 138 440 138 L168 138 C104 138 64 128 62 104Z" fill="url(#dk-fus)"/>
  <path d="M70 120 C130 132 300 138 440 138 C508 138 566 130 600 108 C560 124 500 126 440 126 L130 124Z" fill="#c9d4ee" opacity=".55"/>
  <path d="M82 124 C220 134 420 134 590 112" stroke="#1f57f0" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M104 74 L52 6 L108 6 L170 68Z" fill="#0b1f6b"/><path d="M52 6 L108 6 L100 22 L62 22Z" fill="#ff6a13"/>
  <path d="M96 104 L30 124 L72 130 L146 112Z" fill="#9eb0d6"/>
  <g fill="#6f8ed8">__WINDOWS__</g>
  <path d="M520 86 C540 86 556 92 570 102 L524 102Z" fill="#1c2a66"/><path d="M505 86 L518 86 L518 102 L500 102Z" fill="#1c2a66"/>
  <ellipse cx="376" cy="150" rx="46" ry="22" fill="#dfe6f6"/><ellipse cx="338" cy="150" rx="12" ry="19" fill="#27356f"/><ellipse cx="338" cy="150" rx="5" ry="10" fill="#4c63b8"/>
  <path d="M420 138 L420 164 M492 138 L496 190" stroke="#55627f" stroke-width="7" stroke-linecap="round"/><circle cx="496" cy="198" r="11" fill="#2b3550"/><circle cx="496" cy="198" r="4.5" fill="#8d97b3"/>
  <path d="M190 138 L194 192" stroke="#55627f" stroke-width="7" stroke-linecap="round"/><circle cx="194" cy="200" r="12" fill="#2b3550"/><circle cx="194" cy="200" r="5" fill="#8d97b3"/>
</symbol>
<symbol id="dk-cloudsym" viewBox="0 0 300 100"><path d="M40 90 C10 90 4 58 32 52 C30 24 66 14 86 34 C98 6 148 6 160 36 C184 22 222 34 218 62 C250 60 270 90 236 90Z" fill="#fff"/></symbol>
<symbol id="dk-wave" viewBox="0 0 1920 200" preserveAspectRatio="none">
  <path d="M0 70 C260 20 520 70 820 120 C1180 180 1500 150 1920 40 L1920 200 L0 200Z" fill="#ff7a1a"/>
  <path d="M0 120 C300 80 560 120 900 150 C1260 182 1580 160 1920 90 L1920 200 L0 200Z" fill="#1f57f0"/>
  <path d="M0 160 C320 130 620 160 960 178 C1300 196 1620 180 1920 140 L1920 200 L0 200Z" fill="#0b1f6b"/>
</symbol>
</defs></svg>'''.replace('__WINDOWS__', ''.join(f'<circle cx="{x}" cy="96" r="5.5"/>' for x in range(168, 480, 26)))


def scene(big=True):
    """sky, sun, clouds, far plane with contrail, jet bridge, runway, big plane. Layers carry classes so they can be animated."""
    cl = ''.join(f'<use class="dk-cloud" href="#dk-cloudsym" x="{x}" y="{y}" width="{w}" height="{w // 3}" style="--cd:{d}s;opacity:{o}"/>' for x, y, w, d, o in
                 [(760, 120, 300, 90, .85), (1180, 250, 380, 120, .7), (1540, 60, 260, 100, .75), (880, 380, 240, 110, .55)])
    s = f'''<svg class="dk-scene" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="1920" height="1080" fill="url(#dk-sky)"/>
  <circle class="dk-sun" cx="1380" cy="760" r="470" fill="url(#dk-sunr)"/>
  {cl}
  <g class="dk-plane-far"><path d="M1330 250 C1500 214 1640 176 1790 150" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".75"/><path d="M1380 238 C1520 204 1650 170 1790 150" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>
    <use href="#dk-plane" x="1720" y="108" width="210" height="77" transform="rotate(-12 1820 146)"/></g>
  <g class="dk-airport">
    <rect x="1500" y="640" width="420" height="330" fill="#dbe4f4"/><rect x="1500" y="640" width="420" height="22" fill="#c4d0e8"/>
    <g fill="#a9bde3" opacity=".8">''' + ''.join(f'<rect x="{1520 + i * 52}" y="{690 + (i % 2) * 6}" width="38" height="26" rx="3"/>' for i in range(8)) + '''</g>
    <path d="M1580 660 L1730 660 L1730 820 L1580 800Z" fill="#b6c6e6"/><path d="M1600 676 h110 v90 h-110z" fill="#8fb3ea" opacity=".7"/>
  </g>
  <path d="M0 880 L1920 840 L1920 1080 L0 1080Z" fill="#c6cde0"/>
  <path d="M0 880 L1920 840 L1920 856 L0 898Z" fill="#aab3cc"/>
  <path d="M0 990 L1920 930" stroke="#ffd25e" stroke-width="7" stroke-dasharray="90 60" opacity=".95"/>
  <g fill="#ff6a13"><path d="M1260 892 l12 -34 l12 34z"/><path d="M1318 884 l10 -28 l10 28z"/><path d="M1032 910 l10 -28 l10 28z"/></g>
  <g class="dk-bigplane"><use class="dk-plane" href="#dk-plane" x="1060" y="596" width="880" height="316"/></g>
</svg>'''
    return s


def wave(h=190):
    return f'<svg class="dk-wave" style="height:{h}px" viewBox="0 0 1920 200" preserveAspectRatio="none" aria-hidden="true"><use href="#dk-wave"/></svg>'


def ghost_plane(plane=True):
    """a quiet airport glow for the content slides"""
    return '''<svg class="dk-ghost" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<rect width="1920" height="1080" fill="url(#dk-sky)" opacity=".9"/><circle cx="1500" cy="900" r="520" fill="url(#dk-sunr)"/>
<use class="dk-cloud" href="#dk-cloudsym" x="1420" y="130" width="340" height="113" style="opacity:.6;--cd:100s"/><use class="dk-cloud" href="#dk-cloudsym" x="120" y="520" width="280" height="93" style="opacity:.4;--cd:130s"/>
''' + ('<use href="#dk-plane" x="1330" y="800" width="620" height="222" opacity=".9"/>' if plane else '') + '</svg>'


LOGO = '<img class="dk-logo" src="assets/images/ypt-logo-320.png" alt="Your Partner Technologies" width="320" height="320">'


def head(kicker, line1, line2=None, sub=None, w=1380, fs=66, subw=None):
    h = f'<p class="dk-kick a" style="--d:0"><i></i>{kicker}</p>'
    h += f'<h2 class="dk-h a" style="--d:80;max-width:{w}px;font-size:{fs}px">{line1}'
    if line2: h += f'<br><em>{line2}</em>'
    h += '</h2>'
    if sub: h += f'<p class="dk-sub a" style="--d:160{";max-width:" + str(subw) + "px" if subw else ""}">{sub}</p>'
    return h


# ---------------------------------------------------------------- traveller (flat vector person)
TRAVELLER = '''<svg class="dk-trav" viewBox="0 0 380 540" aria-hidden="true">
<path d="M104 330 L90 540 H130 L142 322Z M276 330 L290 540 H250 L238 322Z" fill="#3b3a33"/>
<path d="M36 540 V420 C36 356 92 318 148 306 L232 306 C288 318 344 356 344 420 V540Z" fill="#7c6a45"/>
<path d="M36 540 V420 C36 392 48 370 66 354 L72 540Z" fill="#6a5a3a"/>
<path d="M150 306 L190 372 L230 306Z" fill="#fff"/>
<path d="M164 262 h52 v44 q-26 26 -52 0z" fill="#dca57d"/>
<ellipse cx="190" cy="196" rx="66" ry="80" fill="#efbf98"/><ellipse cx="124" cy="206" rx="9" ry="17" fill="#e5ae86"/><ellipse cx="256" cy="206" rx="9" ry="17" fill="#e5ae86"/>
<path d="M122 190 C112 118 156 92 196 98 C244 94 268 140 258 192 C248 160 226 148 190 150 C156 150 132 164 122 190Z" fill="#1c1822"/>
<path d="M150 112 C170 86 214 84 236 108 C206 98 178 100 150 112Z" fill="#1c1822"/>
<path d="M146 194 q14 -9 28 -2 M206 192 q14 -7 28 2" stroke="#1c1822" stroke-width="5" fill="none" stroke-linecap="round"/>
<ellipse cx="160" cy="210" rx="7" ry="9" fill="#2a1f1a"/><ellipse cx="220" cy="210" rx="7" ry="9" fill="#2a1f1a"/>
<path d="M158 240 Q190 276 222 240Z" fill="#fff" stroke="#8a4a38" stroke-width="3" stroke-linejoin="round"/>
<path d="M300 336 C336 372 332 424 292 448 L268 420 C292 400 292 376 278 356Z" fill="#7c6a45"/>
<rect x="262" y="364" width="52" height="96" rx="10" fill="#0e1220" transform="rotate(14 288 412)"/><rect x="268" y="372" width="40" height="78" rx="6" fill="#2d6bf0" transform="rotate(14 288 412)"/>
<ellipse cx="270" cy="446" rx="20" ry="15" fill="#efbf98" transform="rotate(-20 270 446)"/>
</svg>'''


# ---------------------------------------------------------------- slides
def s1():
    return f'''{scene()}<div class="dk-fade"></div>{wave(210)}
<div class="dk-pad">
  <img class="dk-logo dk-logo-cover a" style="--d:0" src="assets/images/ypt-logo-320.png" alt="Your Partner Technologies" width="320" height="320">
  <p class="dk-pill a" style="--d:120">{ic('plane', 44, '#0b1f6b', 2.2)}<b>AVIATION / AIRLINES</b></p>
  <h1 class="dk-title a" style="--d:220">Master Data Management (MDM) &amp;<br>Golden Record <em>for Airlines</em></h1>
  <i class="dk-rule a" style="--d:300"></i>
  <p class="dk-tag a" style="--d:380">Find Your Customer.<br><em>Build a Single, Trusted View.</em></p>
  <p class="dk-by a" style="--d:480"><span>A customer intelligence solution by</span><b>Your Partner Technologies.</b></p>
</div>
<svg class="dk-net" viewBox="0 0 520 300" aria-hidden="true"><g stroke="#ffffff" stroke-width="2.5" stroke-dasharray="7 9" opacity=".95" fill="none"><path d="M20 250 C120 230 200 150 280 110"/><path d="M60 90 C140 90 220 100 280 110"/><path d="M200 280 C230 220 260 160 280 110"/><path d="M500 230 C440 210 340 160 280 110"/><path d="M440 40 C380 60 320 90 280 110"/></g>
<g fill="#1f57f0"><circle cx="20" cy="250" r="9"/><circle cx="60" cy="90" r="9" fill="#ff6a13"/><circle cx="200" cy="280" r="9" fill="#7a3cf0"/><circle cx="500" cy="230" r="9" fill="#0fa968"/><circle cx="440" cy="40" r="9" fill="#ff6a13"/></g>
<circle cx="280" cy="110" r="30" fill="url(#dk-gold)" stroke="#fff" stroke-width="5"/><circle cx="280" cy="110" r="12" fill="#fff"/></svg>'''


def s2():
    cards = [
        ('Fragmented Identity', 'Multiple accounts, one person', 'users', '#1f57f0', '#e6edff'),
        ('Limited Visibility', 'No complete customer context', 'eyeoff', '#ff6a13', '#fff0e3'),
        ('Missed Value', 'Lost personalization, cross-sell and loyalty opportunities', 'down', '#7a3cf0', '#f0e9ff'),
    ]
    left = ''.join(f'<div class="dk-row a" style="--d:{300 + i * 110};background:linear-gradient(90deg,{bg},#fff 140%)">{chip(ic_, c, "#fff", 80, 40)}<div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d, ic_, c, bg) in enumerate(cards))
    ch = [  # name, account, user type, icon, colour, x, y
        ('Flights', 'Account A', 'Standard User', 'plane', '#e8344e', 970, 290),
        ('Mobile App', 'Account B', 'Registered User', 'phone', '#1f57f0', 770, 470),
        ('Loyalty', 'Account C', 'Premium Member', 'gift', '#7a3cf0', 1170, 470),
        ('Website', 'Account D', 'Guest Bookings', 'laptop', '#0fa968', 790, 720),
        ('Hotels / Holidays', 'Account E', 'Travel Customer', 'bed', '#ff6a13', 1150, 720),
    ]
    cx, cy = 1070, 660
    lines = ''.join(f'<path class="dk-flow" d="M{x + 100} {y + 88} L{cx} {cy}" stroke="{c}" style="--d:{i * 0.4}s"/>' for i, (_, _, _, _, c, x, y) in enumerate(ch))
    boxes = ''.join(f'<div class="dk-chan a" style="left:{x}px;top:{y}px;--d:{500 + i * 90}">{ic(icn, 50, c, 1.9)}<b>{n}</b><small>({a}<br>({u})</small></div>' for i, (n, a, u, icn, c, x, y) in enumerate(ch))
    return f'''{ghost_plane()}{wave(150)}{LOGO}
<div class="dk-pad">{head('THE PROBLEM', 'One Customer. Multiple Identities.', 'An Invisible Opportunity.', 'Customers engage with your airline through multiple channels and business entities, but are often treated as different people.', 1500, 64, 640)}
<div class="dk-rows">{left}</div></div>
<svg class="dk-links" viewBox="0 0 1920 1080" aria-hidden="true">{lines}</svg>
<div class="dk-trav-wrap a" style="--d:380"><i class="dk-halo"></i>{TRAVELLER}</div>
{boxes}
<aside class="dk-key a" style="--d:900">{chip('help', '#fff', '#ff6a13', 92, 52)}<h3>The Key Question</h3>
<p>When a customer interacts at any entity or channel, do you know their <b>true identity,</b> relationship and <b>value</b> across your <b>entire airline</b> business?</p></aside>'''


def s3():
    feats = [
        ('Unify Identities', 'Link multiple accounts to one individual', 'db', '#1f57f0'),
        ('Customer 360° Profile', 'A complete, cross-entity view of the customer', 'user', '#1f57f0'),
        ('Real-Time Recognition', 'Know the customer and their value instantly at every touchpoint', 'zap', '#ff6a13'),
        ('Enterprise-Ready', 'Scalable, secure and compliant (e.g., PDPA / GDPR)', 'gear', '#1f57f0'),
    ]
    rows = ''.join(f'<div class="dk-row dk-row-s a" style="--d:{300 + i * 110}">{chip(ic_, c, "#eef3ff", 76, 38)}<div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d, ic_, c) in enumerate(feats))
    import math
    cx, cy, R = 1400, 640, 300
    sat = [('Airline /<br>Flights', 'plane', '#e8344e'), ('Hotels /<br>Holidays', 'bed', '#ff6a13'), ('Retail /<br>Lifestyle', 'cart', '#7a3cf0'),
           ('Fintech /<br>Payments', 'card', '#1f57f0'), ('Food /<br>Onboard', 'fork', '#0fa968'), ('Loyalty /<br>Rewards', 'gift', '#7a3cf0')]
    nodes = arrows = ''
    for i, (t, icn, c) in enumerate(sat):
        a = math.radians(-90 + i * 60)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        ux, uy = math.cos(a), math.sin(a)
        arrows += f'<path class="dk-flow dk-flow-a" d="M{x - ux * 105:.0f} {y - uy * 105:.0f} L{cx + ux * 178:.0f} {cy + uy * 178:.0f}" stroke="#0b1f6b" marker-end="url(#dk-arr)" style="--d:{i * .3}s"/>'
        nodes += f'<div class="dk-sat a" style="left:{x - 104:.0f}px;top:{y - 104:.0f}px;--d:{600 + i * 90}">{ic(icn, 62, c, 1.9)}<b>{t}</b></div>'
    return f'''{ghost_plane(False)}{wave(150)}{LOGO}
<div class="dk-pad">{head('THE SOLUTION', 'A Single Customer View (SCV)', 'Across Your Entire Airline Business', 'Unify customer identities from all channels and business entities into one trusted, holistic profile.', 1500, 60, 800)}
<div class="dk-rows dk-rows-s">{rows}</div></div>
<svg class="dk-hubsvg" viewBox="0 0 1920 1080" aria-hidden="true"><defs><marker id="dk-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#0b1f6b"/></marker></defs>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#bcd3fb" stroke-width="22" opacity=".55"/>{arrows}</svg>
<div class="dk-hub a" style="left:{cx - 178}px;top:{cy - 178}px;--d:420"><div class="dk-hub-in">{ic('user', 84, '#fff', 1.7)}<b>Single<br>Customer View</b><span>Golden Record</span></div></div>
{nodes}'''


def s4():
    cards = [
        ('Grow<br>Revenue', 'More cross-sell, up-sell and ancillary sales.', 'up', '#1f57f0', '#e6edff'),
        ('Increase<br>Loyalty', 'Personalized and consistent experiences across all touchpoints.', 'users', '#ff6a13', '#fff0e3'),
        ('Reduce<br>Churn', 'Proactive engagement and service recovery for high-value customers.', 'shield', '#0fa968', '#e3f8ee'),
        ('Improve<br>Operations', 'A unified, trusted customer profile for faster and better decisions.', 'gear', '#7a3cf0', '#f0e9ff'),
        ('Maximize<br>Customer Value', 'Recognize and treat customers based on their total relationship and LTV.', 'gem', '#1f57f0', '#e6edff'),
    ]
    cs = ''.join(f'<div class="dk-imp a" style="--d:{250 + i * 110};--c:{c};background:linear-gradient(180deg,{bg},#fff 130%)"><span class="dk-imp-ic">{ic(icn, 62, c, 1.9)}</span><b>{t}</b><p>{d}</p></div>' for i, (t, d, icn, c, bg) in enumerate(cards))
    return f'''{ghost_plane()}{wave(170)}{LOGO}
<div class="dk-pad">{head('THE BUSINESS IMPACT', 'Recognize the Customer.', None, None, 1600, 62).replace('Recognize the Customer.', 'Recognize the Customer. <em>Unlock Greater Value.</em>')}
<p class="dk-sub a" style="--d:160;max-width:1500px;font-size:30px">Turn a fragmented customer journey into a connected, personalized and higher-value relationship across your airline business.</p>
<div class="dk-imps">{cs}</div>
<div class="dk-outcome a" style="--d:900">{ic('target', 84, '#fff', 1.7)}<i></i><p><b>The Outcome:</b> A known, valued and consistently recognized customer <em>across your entire airline business.</em></p></div></div>'''


def s5():
    plats = [('IBM InfoSphere MDM', '(Enterprise, Cloud)', '~US$ 25M - 45M'), ('Informatica MDM / Customer 360', '(Cloud, Consumption-based)', '~US$ 28M - 40M'),
             ('Reltio Data Cloud', '(Customer Mastering, Cloud)', '~US$ 20M - 36M'), ('Semarchy xDM', '(Enterprise, Cloud)', '~US$ 30M - 60M')]
    pl = ''.join(f'<div class="dk-plat a" style="--d:{300 + i * 90}"><span class="dk-mark">{n.split()[0][:1]}</span><div><b>{n}</b><small>{s_}</small></div><em>{p}<small>(5-Year TCO)</small></em></div>' for i, (n, s_, p) in enumerate(plats))
    seg = [('Software Licenses', 'US$ 20.00M (59%)', '(MDM Platform, Enterprise Cloud)', 59, '#1f57f0'), ('Implementation', 'US$ 4.00M (12%)', '(Design, Build, Integration, Testing)', 12, '#ff9a2e'),
           ('Cloud Infrastructure', 'US$ 6.00M (18%)', '(Compute, Storage, Data Processing)', 18, '#27ae60'), ('Operations (Run &amp; Support)', 'US$ 3.75M (11%)', '(Platform Ops, Monitoring, Support)', 11, '#8a4cf0')]
    C = 2 * 3.14159265 * 120
    off = 0
    arcs = ''
    for i, (_, _, _, pc, col) in enumerate(seg):
        L = C * pc / 100
        arcs += f'<circle class="dk-arc" cx="170" cy="170" r="120" fill="none" stroke="{col}" stroke-width="64" stroke-dasharray="{L - 3:.1f} {C - L + 3:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 170 170)" style="--d:{i * .25}s"/>'
        off += L
    leg = ''.join(f'<li><i style="background:{col}"></i><div><b>{n}</b><span>{v}</span><small>{s_}</small></div></li>' for n, v, s_, _, col in seg)
    scope = [('db', '1 Billion+', 'Transactions &amp; Customer Records Processed'), ('cloud', 'Cloud', 'Deployment (AWS / Azure / GCP)'), ('users', 'Customer MDM', '(Single Domain)'),
             ('repeat', 'High-Volume Processing', '(Ingestion, Matching, Identity Resolution)'), ('clock', '24 x 7', 'Production Operations'), ('layers', 'HA / DR,', 'Security &amp; Compliance')]
    sc = ''.join(f'<div class="dk-scope-i">{ic(icn, 44, "#1f57f0", 1.8)}<b>{t}</b><small>{d}</small></div>' for icn, t, d in scope)
    return f'''{ghost_plane(False)}{wave(100)}{LOGO}
<div class="dk-pad dk-pad-t">{head('INVESTMENT &amp; TCO', 'Enterprise Customer MDM – 5-Year TCO Benchmark', None, None, 1560, 60)}
<p class="dk-h2 a" style="--d:140">Designed for 1 Billion+ Customer Transactions &amp; Records Processed</p>
<p class="dk-sub dk-sub-s a" style="--d:180;max-width:1560px">A comparative investment view for leading MDM platforms to process large-scale customer and transactional data across your airline business (cloud).</p></div>
<section class="dk-panel dk-col a" style="--d:260;left:110px;top:326px;width:660px;height:520px"><h3>Leading MDM Platforms <small>(Customer MDM)</small></h3>{pl}</section>
<section class="dk-panel dk-col a" style="--d:340;left:796px;top:326px;width:660px;height:520px"><h3>5-Year TCO <small>(Expected Scenario)</small></h3>
<div class="dk-big"><b>US$ <em>33.75 Million</em></b><span>Total Cost of Ownership (5 Years)</span></div>
<div class="dk-dl"><div class="dk-donut"><svg viewBox="0 0 340 340" aria-hidden="true">{arcs}</svg><p><b>TCO<br>Breakdown</b><small>(5 Years)</small></p></div><ul class="dk-leg">{leg}</ul></div></section>
<aside class="dk-res a" style="--d:420"><div class="dk-panel"><h3>Resource Requirement</h3>
<div class="dk-res-i"><span>15+</span><p><b>Implementation Team</b>(15-20 Resources)</p></div><div class="dk-res-i"><span>5-6</span><p><b>Ongoing Operations Team</b>(5-6 Resources)</p></div></div>
<div class="dk-dur"><small>Implementation Duration</small><b>18-24 Months</b><span>(Industry benchmark)</span></div></aside>
<section class="dk-scope dk-panel a" style="--d:520"><div class="dk-scope-h">{ic('target', 60, '#ff6a13', 1.7)}<b>Benchmark<br>Scope &amp; Assumptions</b></div>{sc}</section>'''


def s6():
    k = 11   # px per US$ million: both bars drawn to the same scale
    ind = [('20.00M', 59, '#1f57f0', 20), ('4.00M', 12, '#ff9a2e', 4), ('6.00M', 18, '#27ae60', 6), ('3.75M', 11, '#8a4cf0', 3.75)]
    ypt = [('1.00M', 11, '#ff9a2e', 1), ('6.00M', 68, '#27ae60', 6), ('1.875M', 21, '#8a4cf0', 1.875)]
    bi = ''.join(f'<i class="dk-seg" style="height:{v * k:.0f}px;background:{c};--d:{n * .12}s"><b>US$ {a} <small>({p}%)</small></b></i>' for n, (a, p, c, v) in enumerate(ind))
    by = ''.join(f'<i class="dk-seg" style="height:{v * k:.0f}px;background:{c};--d:{.5 + n * .12}s"></i>' for n, (a, p, c, v) in enumerate(ypt))
    yl = ''.join(f'<li style="--c:{c}"><i></i>US$ {a} <small>({p}%)</small></li>' for a, p, c, v in ypt)
    rows = [
        ('layers', 'Software License', '(MDM Platform)', 'US$ 20.00M', 'US$ 0', 'down2', '100% Off', '(No License Cost)', 'g'),
        ('gear', 'Implementation', '(Design, Build, Integrate, Test)', 'US$ 4.00M', 'US$ 1.00M', 'down2', '75% Lower', '(Simplified &amp; Accelerated Delivery)', 'g'),
        ('cloud', 'Cloud Infrastructure', '(Compute, Storage, Processing)', 'US$ 6.00M', 'US$ 6.00M', 'minus', 'As-Is', '(Based on Workload &amp; Scale)', 'n'),
        ('headset', 'Operations &amp; Support', '(Run, Support, Monitoring)', 'US$ 3.75M', 'US$ 1.875M', 'down2', '50% Lower', '(Through YPT BPO Operations Center in Pakistan)', 'g'),
    ]
    tr = ''.join(f'<div class="dk-tr a" style="--d:{420 + i * 100}"><div class="dk-tc1">{ic(a, 44, "#1f57f0", 1.8)}<div><b>{b}</b><small>{c}</small></div></div><div class="dk-tc2">{d}</div><div class="dk-tc3">{e}</div><div class="dk-tc4"><span class="dk-dot dk-dot-{g}">{ic(f, 26, "#fff", 3)}</span><div><b class="dk-{g}">{h}</b><small>{i_}</small></div></div></div>' for i, (a, b, c, d, e, f, h, i_, g) in enumerate(rows))
    dm = [('IMPLEMENTATION', '4-5 Resources', 0), ('ONGOING OPERATIONS', '4-5 Resources', 0), ('OPERATIONAL TEAM', '5-6 Resources', 0), ('POC', '2-3 Months', 1), ('IMPLEMENTATION', '6 Months', 1)]
    dl = ''.join(f'<div><small>{a}</small><b{" class=o" if o else ""}>{b}</b></div>' for a, b, o in dm)
    return f'''{ghost_plane(False)}{wave(110)}{LOGO}
<div class="dk-pad dk-pad-t">{head('YPT OFFERING', 'The YPT Advantage – Enterprise MDM', None, None, 1600, 54).replace('Enterprise MDM', 'Enterprise MDM <em>at a Much Lower TCO</em>')}
<p class="dk-sub dk-sub-s a" style="--d:160;max-width:1500px">Same enterprise outcomes for 1 Billion+ Customer Transactions &amp; Records Processed.</p></div>
<section class="dk-panel dk-cmp a" style="--d:240;left:110px;top:252px;width:690px;height:612px"><h3>5-Year TCO Comparison</h3>
<div class="dk-cmp-in"><div class="dk-bars"><div class="dk-barcol"><b class="dk-tot">US$ 33.75M</b><div class="dk-stack">{bi}</div><span>Industry MDM<small>(IBM / Informatica / Reltio / Semarchy)</small></span></div>
<div class="dk-barcol dk-barcol-y"><b class="dk-tot o">US$ 8.875M</b><div class="dk-stack dk-stack-y">{by}</div><ul class="dk-yl">{yl}</ul><span>YPT MDM<small>(Our Delivery Model)</small></span></div></div>
<div class="dk-lower"><b>≈74%</b><span>Lower TCO<small>(5 Years)</small></span></div></div></section>
<section class="dk-panel dk-tbl a" style="--d:300;left:830px;top:252px;width:980px"><h3>Cost Breakdown &amp; YPT Offering</h3>
<div class="dk-th"><div></div><div>Cost Component</div><div>Industry (5 Years)<small>(Expected Scenario)</small></div><div>YPT Offering<small>(5 Years)</small></div><div>Change / Value</div></div>
{tr}
<div class="dk-tot-r a" style="--d:850"><b>Total 5-Year TCO</b><span>US$ 33.75M</span><span class="y">US$ 8.875M</span><span class="g">≈74% LOWER TCO</span></div></section>
<section class="dk-dm a" style="--d:900"><div class="dk-dm-h"><b>YPT DELIVERY<br>MODEL</b></div>{dl}</section>'''


def s7():
    pill = [('hands', 'Partner'), ('rocket', 'Build'), ('layers', 'Deliver'), ('up', 'Create Value')]
    pi = ''.join(f'<div class="dk-pil a" style="--d:{420 + i * 100}">{chip(icn, ["#1f57f0", "#ff6a13", "#7a3cf0", "#0fa968"][i], "#fff", 108, 52)}<b>{t}</b></div>' for i, (icn, t) in enumerate(pill))
    ct = [('globe', 'WEBSITE', '<a href="https://www.yourpartnertechnologies.com" target="_blank" rel="noopener">www.yourpartner<wbr>technologies.com</a>'),
          ('at', 'EMAIL', '<a href="mailto:sales@yourpartnertechnologies.com">sales@yourpartner<wbr>technologies.com</a>'),
          ('tel', 'PHONE', '<a href="tel:+601123209594">+60 11 2320 9594</a>'),
          ('pin', 'OFFICE', '15-03A, One Jelatek Condominium, Jalan Jelatek, Kementah, Kuala Lumpur')]
    cs = ''.join(f'<div class="dk-ct">{ic(icn, 62, "#fff", 1.7)}<div><small>{t}</small><b>{v}</b></div></div>' for icn, t, v in ct)
    return f'''{scene()}<div class="dk-fade dk-fade-r"></div>{wave(250)}
<div class="dk-pad">
  <img class="dk-logo dk-logo-cover a" style="--d:0" src="assets/images/ypt-logo-320.png" alt="Your Partner Technologies" width="320" height="320">
  <h1 class="dk-thanks a" style="--d:120">Thank <em>You!</em></h1>
  <svg class="dk-swoosh a" style="--d:300" viewBox="0 0 900 70" aria-hidden="true"><path d="M0 52 C220 18 560 8 840 30" stroke="#0b1f6b" stroke-width="6" fill="none" stroke-linecap="round"/><g transform="translate(850 18) rotate(10)" fill="#0b1f6b"><path d="M0 0 L40 12 L0 24 L8 12Z"/></g></svg>
  <p class="dk-appr a" style="--d:360">We appreciate your time, consideration and the opportunity to present our Customer MDM solution for your airline.</p>
  <div class="dk-pils">{pi}</div>
</div>
<footer class="dk-contact a" style="--d:700">{cs}</footer>'''


def slides():
    return [s1(), s2(), s3(), s4(), s5(), s6(), s7()]
