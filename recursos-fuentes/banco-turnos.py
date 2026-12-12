"""Pantalla de turnos, ticket de turno y silla de espera (para escenas de banco, hospital, oficina de gobierno…).
Uso: python3 banco-turnos.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#1b2236'
F = "font-family=\"DejaVu Sans\" font-weight=\"bold\""


def svg(nombre, w, h, c):
    open(f'{OUT}/{nombre}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>')


# pantalla colgada del techo, con «TURNO» arriba y el resto en blanco para poner el número
c = ''
for x in (250, 650):
    c += f'<rect x="{x - 9}" y="0" width="18" height="110" fill="#8d97a8" stroke="{O}" stroke-width="6"/>'
c += f'<rect x="40" y="100" width="820" height="500" rx="34" fill="#25345a" stroke="{O}" stroke-width="12"/>'
c += '<rect x="58" y="118" width="784" height="18" rx="9" fill="#3d5288"/>'
c += f'<rect x="86" y="146" width="728" height="408" rx="14" fill="#fbfcff" stroke="{O}" stroke-width="8"/>'
c += '<rect x="96" y="156" width="708" height="60" rx="8" fill="#e9eef8"/>'
c += f'<text x="450" y="202" text-anchor="middle" {F} font-size="44" fill="{O}" letter-spacing="4">TURNO</text>'
c += '<path d="M110 540 L790 540" stroke="#e9eef8" stroke-width="10" stroke-linecap="round"/>'
c += '<circle cx="800" cy="578" r="7" fill="#7cf07c" stroke="#123" stroke-width="3"/>'
svg('pantalla-turnos', 900, 620, c)

# ticket de papel con orillas de zigzag
zz = lambda y0, d: ' '.join(f'L{40 + i * 40 + 20} {y0 + d} L{40 + (i + 1) * 40} {y0}' for i in range(18))
borde = f'M40 70 {zz(70, -26)} L760 500 {zz(500, 26).replace("L", "§")} Z'
pts = [f'{40 + (18 - i) * 40 - 20} {526}' if j == 0 else f'{40 + (18 - i - 1) * 40} {500}'
       for i in range(18) for j in (0, 1)]
borde = f'M40 70 {zz(70, -26)} L760 500 ' + ' '.join('L' + p for p in pts) + ' Z'
c = f'<path d="{borde}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
c += f'<path d="{borde}" fill="#f8f2de" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<text x="400" y="168" text-anchor="middle" {F} font-size="76" fill="{O}" letter-spacing="3">BANCO</text>'
c += '<path d="M120 200 L680 200" stroke="#c9bd98" stroke-width="6" stroke-dasharray="16 12"/>'
c += f'<text x="400" y="262" text-anchor="middle" {F} font-size="50" fill="#5a5f73" letter-spacing="6">TURNO</text>'
c += '<path d="M120 452 L680 452" stroke="#c9bd98" stroke-width="6" stroke-dasharray="16 12"/>'
svg('ticket-turno', 800, 580, c)

# silla de espera de plástico negro con patas de metal
c = ''
for x in (150, 350):
    c += f'<path d="M{x} 400 L{x - 30 if x < 250 else x + 30} 600" stroke="{O}" stroke-width="26" stroke-linecap="round"/>'
    c += f'<path d="M{x} 400 L{x - 30 if x < 250 else x + 30} 600" stroke="#c3cad6" stroke-width="12" stroke-linecap="round"/>'
c += f'<path d="M110 40 Q250 0 390 40 Q410 46 406 70 L388 330 Q384 356 358 356 L142 356 Q116 356 112 330 L94 70 Q90 46 110 40 Z" fill="#2c2f38" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
c += '<path d="M128 70 Q250 40 372 70" fill="none" stroke="#5b6070" stroke-width="12" stroke-linecap="round"/>'
c += f'<path d="M60 360 Q250 320 440 360 Q462 366 456 392 Q450 420 420 424 L80 424 Q50 420 44 392 Q38 366 60 360 Z" fill="#3a3e4a" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
c += '<path d="M80 372 Q250 342 420 372" fill="none" stroke="#666c7e" stroke-width="10" stroke-linecap="round"/>'
svg('silla-de-espera', 500, 620, c)
