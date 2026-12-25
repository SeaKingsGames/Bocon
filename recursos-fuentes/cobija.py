"""Durmiendo bien tapado y con la cobija corta (los pies de fuera). Uso: python3 cobija.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a2240'
ST = f'stroke="{O}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'


def pie(x, y, a, frio):
    p = '#b9d3ee' if frio else '#f6c9a4'
    c = f'<g transform="translate({x} {y}) rotate({a})"><path d="M-34 60 Q-46 0 -36 -46 Q-26 -84 4 -84 Q38 -82 38 -40 Q38 6 30 60 Z" fill="{p}" {ST}/>'
    for dx, dy, r in ((-24, -88, 12), (-4, -98, 12), (16, -96, 12), (36, -80, 17)):
        c += f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{p}" stroke="{O}" stroke-width="7"/>'
    c += f'<ellipse cx="2" cy="-46" rx="22" ry="17" fill="{"#8fb2dd" if frio else "#efad83"}" opacity=".75"/><ellipse cx="-4" cy="26" rx="17" ry="20" fill="{"#8fb2dd" if frio else "#efad83"}" opacity=".6"/></g>'
    return c


def copo(x, y, s):
    c = ''
    for a in (0, 60, 120):
        c += f'<path d="M{x - s} {y} L{x + s} {y} M{x - s * .6:.0f} {y - s * .28:.0f} L{x - s * .78:.0f} {y} L{x - s * .6:.0f} {y + s * .28:.0f} M{x + s * .6:.0f} {y - s * .28:.0f} L{x + s * .78:.0f} {y} L{x + s * .6:.0f} {y + s * .28:.0f}" transform="rotate({a} {x} {y})" fill="none" stroke="#4aa3e0" stroke-width="7" stroke-linecap="round"/>'
    return c


def cama(corta):
    sil = '<path d="M40 110 L100 110 L100 300 L760 300 L760 420 L40 420 Z"/>'
    c = f'<path d="M44 128 Q44 100 72 100 Q100 100 100 128 L100 430 L44 430 Z" fill="#a9683a" {ST}/><path d="M700 380 L744 380 L744 430 L700 430 Z" fill="#a9683a" {ST}/>'
    c += f'<path d="M92 320 L750 320 L750 392 L92 392 Z" fill="#a9683a" {ST}/><rect x="96" y="262" width="650" height="74" rx="24" fill="#f7f1e3" {ST}/>'
    c += f'<path d="M108 262 Q92 196 150 190 Q230 176 262 204 Q286 246 258 266 Q180 282 108 262 Z" fill="#fff" {ST}/>'
    # pies (parados, porque está acostado boca arriba)
    pies = pie(622, 204, -7, corta) + pie(686, 208, 8, corta)
    sil += '<ellipse cx="655" cy="180" rx="90" ry="110"/>'
    # cobija con rombos y flecos
    fin = 520 if corta else 752
    if corta:
        cuerpo = 'M226 268 Q232 176 312 170 Q420 150 512 186 L526 300 Q372 318 226 300 Z'
        c += f'<path d="M500 214 Q560 208 640 232 L640 268 L500 268 Z" fill="#7aa7e0" {ST}/><path d="M524 238 L640 250" stroke="{O}" stroke-width="6" opacity=".5"/>' + pies
    else:
        cuerpo = 'M226 268 Q232 176 312 170 Q440 152 540 186 Q572 190 584 130 Q606 78 660 78 Q730 82 744 150 L758 300 Q480 324 226 300 Z'
    c += f'<clipPath id="k"><path d="{cuerpo}"/></clipPath><path d="{cuerpo}" fill="#b32a55" {ST}/><g clip-path="url(#k)">'
    for i in range(9):
        for j in range(5):
            x, y = 250 + i * 66 + (33 if j % 2 else 0), 96 + j * 48
            c += f'<path d="M{x} {y - 19} L{x + 21} {y} L{x} {y + 19} L{x - 21} {y} Z" fill="{"#ffd05a" if (i + j) % 2 else "#ff8fae"}"/>'
    c += f'<path d="M226 300 Q232 200 262 168 L300 168 Q268 220 266 304 Z" fill="#fff4e0" stroke="{O}" stroke-width="7"/></g><path d="{cuerpo}" fill="none" {ST}/>'
    x = 246
    while x < fin:
        c += f'<path d="M{x} {303 + (4 if 330 < x < 520 else 0)} l-3 24" stroke="#ffd05a" stroke-width="8" stroke-linecap="round"/>'
        x += 19
    # cabeza con gorro de dormir
    c += f'<ellipse cx="196" cy="196" rx="66" ry="60" fill="#f6c9a4" {ST}/>'
    c += f'<path d="M134 178 Q150 116 206 124 Q250 130 258 172 Q196 150 134 178 Z" fill="#4c7fd6" {ST}/><path d="M156 134 Q110 96 66 132 Q80 150 134 178" fill="#4c7fd6" {ST}/><circle cx="62" cy="142" r="19" fill="#fff" {ST}/>'
    c += f'<path d="M130 184 Q196 152 262 178" fill="none" stroke="{O}" stroke-width="28" stroke-linecap="round"/><path d="M130 184 Q196 152 262 178" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/>'
    if corta:
        for x in (176, 222):
            c += f'<circle cx="{x}" cy="204" r="14" fill="#fff" stroke="{O}" stroke-width="6"/><circle cx="{x + 3}" cy="205" r="5" fill="{O}"/>'
        c += f'<rect x="180" y="226" width="42" height="17" rx="6" fill="#fff" stroke="{O}" stroke-width="6"/><path d="M194 226 L194 243 M208 226 L208 243" stroke="{O}" stroke-width="4"/>'
        c += copo(560, 74, 30) + copo(782, 96, 26) + copo(746, 34, 20)
        for d in ('M548 140 q-14 14 0 28 q14 14 0 28', 'M768 146 q14 14 0 28 q-14 14 0 28'):
            c += f'<path d="{d}" fill="none" stroke="#4aa3e0" stroke-width="9" stroke-linecap="round"/>'
        sil += '<circle cx="560" cy="74" r="34"/><circle cx="782" cy="96" r="30"/><circle cx="746" cy="34" r="24"/>'
    else:
        c += f'<path d="M164 206 q12 12 24 0 M208 206 q12 12 24 0 M188 228 q10 9 20 0" fill="none" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
        for x, y, s in ((288, 118, 34), (322, 76, 44), (366, 28, 56)):
            c += f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="bold" font-size="{s}" fill="#4c7fd6" stroke="#fff" stroke-width="12" paint-order="stroke">Z</text>'
    b = f'<g fill="#fff" stroke="#fff" stroke-width="32" stroke-linejoin="round"><path d="{cuerpo}"/>{sil}<circle cx="170" cy="176" r="86"/><circle cx="66" cy="140" r="24"/><path d="M50 420 L744 420"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="470" viewBox="0 -16 840 470">{b}{c}</svg>'


open(f'{OUT}/cobija-bien-tapado.svg', 'w').write(cama(False))
open(f'{OUT}/cobija-corta.svg', 'w').write(cama(True))
