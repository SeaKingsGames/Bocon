"""Diván de psicólogo y sillón de cuero (consultorio). Uso: python3 consultorio.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2b1a14'
C1, C2, C3 = '#9a4f33', '#7d3d27', '#b8694a'      # cuero: base, sombra, brillo
MAD = '#5a3424'


def svg(nombre, w, h, c):
    open(f'{OUT}/{nombre}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>')


def boton(x, y):
    return f'<circle cx="{x}" cy="{y}" r="7" fill="{C2}" stroke="{O}" stroke-width="4"/>'


# diván: respaldo alto a la izquierda que baja hacia la derecha
c = ''
for x in (110, 300, 560, 740):
    c += f'<path d="M{x - 14} 400 L{x + 14} 400 L{x + 8} 470 L{x - 8} 470 Z" fill="{MAD}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
c += (f'<path d="M60 330 L60 150 Q60 60 150 56 Q220 54 250 120 Q300 220 420 262 L780 270 Q820 272 820 310 L820 330 Z" '
      f'fill="{C1}" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
c += f'<path d="M92 150 Q96 92 150 88 Q200 88 224 136" fill="none" stroke="{C3}" stroke-width="12" stroke-linecap="round"/>'
for x, y in ((130, 160), (170, 210), (120, 250), (200, 270), (260, 250), (320, 290), (400, 300)):
    c += boton(x, y)
c += f'<rect x="40" y="310" width="800" height="96" rx="40" fill="{C1}" stroke="{O}" stroke-width="10"/>'
c += f'<path d="M80 330 Q440 312 800 330" fill="none" stroke="{C3}" stroke-width="10" stroke-linecap="round"/>'
c += f'<path d="M60 388 Q440 404 820 388" fill="none" stroke="{C2}" stroke-width="9" stroke-linecap="round"/>'
c += f'<path d="M28 300 Q28 250 74 250 L96 250 L96 410 L60 410 Q28 410 28 376 Z" fill="{C2}" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
svg('divan-de-psicologo', 870, 480, c)

# sillón de cuero de frente
c = ''
for x in (120, 380):
    c += f'<path d="M{x - 16} 440 L{x + 16} 440 L{x + 10} 492 L{x - 10} 492 Z" fill="{MAD}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
c += f'<path d="M92 300 L92 110 Q92 30 180 28 L320 28 Q408 30 408 110 L408 300 Z" fill="{C1}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<path d="M128 116 Q132 66 186 64" fill="none" stroke="{C3}" stroke-width="12" stroke-linecap="round"/>'
for x, y in ((180, 120), (250, 100), (320, 120), (210, 190), (290, 190)):
    c += boton(x, y)
c += f'<rect x="100" y="286" width="300" height="80" rx="30" fill="{C1}" stroke="{O}" stroke-width="9"/>'
c += f'<path d="M126 300 Q250 288 374 300" fill="none" stroke="{C3}" stroke-width="8" stroke-linecap="round"/>'
c += f'<path d="M96 356 L404 356 L404 428 Q404 446 386 446 L114 446 Q96 446 96 428 Z" fill="{C2}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
for lado in (-1, 1):
    cx = 250 + lado * 180
    c += (f'<path d="M{cx - 50} 446 L{cx - 50} 226 Q{cx - 50} 176 {cx} 174 Q{cx + 50} 176 {cx + 50} 226 L{cx + 50} 446 '
          f'Q{cx + 50} 458 {cx + 38} 458 L{cx - 38} 458 Q{cx - 50} 458 {cx - 50} 446 Z" fill="{C1}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>')
    c += f'<path d="M{cx - 30} 208 Q{cx} 192 {cx + 30} 208" fill="none" stroke="{C3}" stroke-width="8" stroke-linecap="round"/>'
svg('sillon-de-cuero', 500, 500, c)
