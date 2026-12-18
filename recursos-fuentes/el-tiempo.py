"""«El Tiempo» como entidad: cuerpo con reloj, boca abierta, manecillas (para girarlas) y su mano.
Uso: python3 el-tiempo.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#0d0a18'
F = 'font-family="DejaVu Sans" font-weight="bold"'


def svg(nombre, w, h, c, defs=''):
    open(f'{OUT}/{nombre}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{c}</svg>')


CUERPO = ('M120 900 C90 700 96 520 140 380 C160 300 170 250 200 200 L180 70 L290 160 C330 150 370 150 410 160 '
          'L520 70 L500 200 C530 250 540 300 560 380 C604 520 610 700 580 900 '
          'C540 940 520 880 480 930 C440 980 420 900 380 950 C340 990 320 905 280 950 C240 990 220 900 180 940 C150 960 140 920 120 900 Z')
defs = ('<radialGradient id="g" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#3a2d66"/>'
        '<stop offset="1" stop-color="#16112a"/></radialGradient>'
        f'<clipPath id="cl"><path d="{CUERPO}"/></clipPath>'
        '<radialGradient id="ojo"><stop offset="0" stop-color="#fff7c8"/><stop offset="1" stop-color="#ffd23f"/></radialGradient>')
r = random.Random(11)
c = f'<path d="{CUERPO}" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
c += f'<path d="{CUERPO}" fill="url(#g)" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
c += '<g clip-path="url(#cl)">' + ''.join(
    f'<circle cx="{r.uniform(110, 600):.0f}" cy="{r.uniform(150, 940):.0f}" r="{r.uniform(1.5, 4.5):.1f}" fill="#fff" opacity="{r.uniform(.35, .9):.2f}"/>'
    for _ in range(70)) + '</g>'
c += '<path d="M220 230 Q350 170 480 230" fill="none" stroke="#5a4a96" stroke-width="10" stroke-linecap="round" opacity=".6"/>'
# brazos
for s in (-1, 1):
    x0 = 350 + s * 205
    c += (f'<path d="M{x0} 430 C{x0 + s * 40} 520 {x0 + s * 40} 640 {x0 + s * 10} 740 C{x0 - s * 20} 790 {x0 - s * 70} 770 {x0 - s * 60} 720 '
          f'C{x0 - s * 40} 640 {x0 - s * 30} 540 {x0 - s * 40} 460 Z" fill="#241c44" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>')
# ojos amarillos medio cerrados (cara de «no»)
for x in (275, 425):
    c += f'<ellipse cx="{x}" cy="300" rx="50" ry="38" fill="url(#ojo)" stroke="{O}" stroke-width="7"/>'
    c += f'<ellipse cx="{x}" cy="306" rx="9" ry="26" fill="{O}"/>'
    c += f'<path d="M{x - 56} 296 Q{x} 270 {x + 56} 296 L{x + 56} 250 L{x - 56} 250 Z" fill="#2a2050" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
c += '<path d="M330 372 Q350 382 370 372" fill="none" stroke="#9d8ad6" stroke-width="7" stroke-linecap="round"/>'
# reloj en la panza (sin manecillas: van aparte para que giren)
cx, cy, R = 350, 610, 170
c += f'<circle cx="{cx}" cy="{cy}" r="{R + 10}" fill="#c9a24a" stroke="{O}" stroke-width="10"/>'
c += f'<circle cx="{cx}" cy="{cy}" r="{R - 8}" fill="#f7f2e4" stroke="{O}" stroke-width="6"/>'
for i in range(60):
    a = i * math.pi / 30
    l = 22 if i % 5 == 0 else 10
    c += (f'<path d="M{cx + math.cos(a) * (R - 18):.1f} {cy + math.sin(a) * (R - 18):.1f} L{cx + math.cos(a) * (R - 18 - l):.1f} '
          f'{cy + math.sin(a) * (R - 18 - l):.1f}" stroke="{O}" stroke-width="{5 if i % 5 == 0 else 3}" stroke-linecap="round"/>')
for n, a in ((12, -90), (3, 0), (6, 90), (9, 180)):
    x, y = cx + math.cos(math.radians(a)) * (R - 64), cy + math.sin(math.radians(a)) * (R - 64) + 16
    c += f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" {F} font-size="44" fill="{O}">{n}</text>'
c += f'<text x="{cx}" y="{cy + 66}" text-anchor="middle" {F} font-size="30" fill="#6b4f9c" letter-spacing="3">TIEMPO</text>'
svg('el-tiempo', 700, 1000, c, defs)

# boca abierta (va encima de la boca cerrada)
c = (f'<ellipse cx="60" cy="50" rx="44" ry="34" fill="#fff" stroke="#fff" stroke-width="20"/>'
     f'<ellipse cx="60" cy="50" rx="44" ry="34" fill="#1a0d22" stroke="{O}" stroke-width="7"/>'
     '<ellipse cx="60" cy="68" rx="24" ry="12" fill="#e2577a"/>')
svg('el-tiempo-boca', 120, 100, c)

# manecillas centradas (para girarlas desde el centro)
c = (f'<path d="M150 150 L150 30" stroke="{O}" stroke-width="12" stroke-linecap="round"/>'
     f'<path d="M150 150 L232 196" stroke="{O}" stroke-width="16" stroke-linecap="round"/>'
     f'<path d="M150 170 L150 52" stroke="#d6453b" stroke-width="5" stroke-linecap="round"/>'
     f'<circle cx="150" cy="150" r="16" fill="#c9a24a" stroke="{O}" stroke-width="6"/>')
svg('el-tiempo-manecillas', 300, 300, c)

# la mano que toca el hombro (sale desde la izquierda)
mano = ('M0 80 C160 60 340 70 470 92 C520 70 570 64 600 84 C640 76 668 96 652 116 C680 124 676 152 648 154 '
        'C660 176 630 190 604 178 C560 196 510 182 470 160 C330 176 160 186 0 176 Z')
c = f'<path d="{mano}" fill="#fff" stroke="#fff" stroke-width="30" stroke-linejoin="round"/>'
c += f'<path d="{mano}" fill="#241c44" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff" opacity=".7"/>' for x, y in ((90, 120), (210, 110), (330, 140), (420, 118), (160, 150)))
c += '<path d="M610 104 L640 104 M612 132 L650 136 M600 160 L628 166" stroke="#0d0a18" stroke-width="5" stroke-linecap="round"/>'
svg('el-tiempo-mano', 690, 210, c)
