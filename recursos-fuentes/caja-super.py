"""Caja del súper (va enfrente): banda, caja registradora, numerito de la caja y alcancía de donativos.
Uso: python3 caja-super.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#1f2430'
F = 'font-family="DejaVu Sans" font-weight="bold"'

c = ''
# poste con el número de la caja
c += f'<rect x="60" y="40" width="22" height="300" fill="#9aa3b2" stroke="{O}" stroke-width="7"/>'
c += f'<rect x="20" y="10" width="102" height="86" rx="16" fill="#ffcc33" stroke="{O}" stroke-width="8"/>'
c += f'<text x="71" y="78" text-anchor="middle" {F} font-size="62" fill="{O}">3</text>'
# mueble
c += f'<rect x="20" y="300" width="960" height="210" rx="18" fill="#e3e8ef" stroke="{O}" stroke-width="10"/>'
c += f'<rect x="20" y="440" width="960" height="70" rx="14" fill="#c4ccd8" stroke="{O}" stroke-width="10"/>'
c += '<path d="M60 330 L940 330" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
for x in (260, 520, 780):
    c += f'<path d="M{x} 310 L{x} 440" stroke="#c4ccd8" stroke-width="6"/>'
# banda negra encima
c += f'<rect x="30" y="262" width="640" height="52" rx="22" fill="#2b2f3a" stroke="{O}" stroke-width="8"/>'
for x in range(60, 660, 40):
    c += f'<path d="M{x} 274 L{x + 14} 302" stroke="#454b59" stroke-width="5" stroke-linecap="round"/>'
# productos sobre la banda
c += f'<rect x="120" y="160" width="86" height="110" rx="8" fill="#ff8a3d" stroke="{O}" stroke-width="7"/>'
c += '<rect x="134" y="186" width="58" height="40" rx="6" fill="#fff3c4"/>'
c += f'<path d="M290 270 L290 170 Q290 150 306 146 L306 120 L330 120 L330 146 Q346 150 346 170 L346 270 Z" fill="#7cc8ff" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
c += '<rect x="294" y="196" width="48" height="34" fill="#fff"/>'
c += f'<ellipse cx="460" cy="250" rx="70" ry="22" fill="#ffd84d" stroke="{O}" stroke-width="7"/>'
c += f'<path d="M400 248 Q460 170 520 248" fill="#ffe680" stroke="{O}" stroke-width="7"/>'
# caja registradora
c += f'<path d="M700 300 L700 190 Q700 176 714 176 L930 176 Q944 176 944 190 L944 300 Z" fill="#59647a" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<rect x="724" y="196" width="196" height="40" rx="8" fill="#9fe6b8" stroke="{O}" stroke-width="6"/>'
c += f'<text x="822" y="227" text-anchor="middle" {F} font-size="30" fill="#1d5a36">$ 0.00</text>'
for i in range(3):
    for j in range(5):
        c += f'<rect x="{730 + j * 38}" y="{248 + i * 16}" width="28" height="11" rx="3" fill="#dfe4ea"/>'
c += f'<path d="M760 176 L760 120 L884 120 L884 176" fill="#fdfdfd" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
c += f'<path d="M776 132 L868 132 M776 146 L850 146 M776 160 L860 160" stroke="#bcc3cf" stroke-width="5"/>'
# alcancía de donativos
c += f'<rect x="600" y="200" width="84" height="66" rx="10" fill="#dff3ff" fill-opacity=".85" stroke="{O}" stroke-width="7"/>'
c += '<path d="M624 204 L660 204" stroke="#1f2430" stroke-width="7" stroke-linecap="round"/>'
for x, y in ((622, 252), (642, 246), (664, 254), (652, 238)):
    c += f'<circle cx="{x}" cy="{y}" r="9" fill="#ffc83d" stroke="#b8860b" stroke-width="3"/>'
c += f'<path d="M642 228 C630 216 616 226 630 238 L642 248 L654 238 C668 226 654 216 642 228 Z" fill="#ff5a7a"/>'

open(f'{OUT}/caja-del-super.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="520" viewBox="0 0 1000 520">'
    f'<g stroke-linejoin="round">{c}</g></svg>')
