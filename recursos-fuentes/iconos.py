"""Íconos estilo estampita: cerebro, bandera tricolor, muela, urna, matraz, cristal y átomo.
Uso: python3 iconos.py <carpeta>"""
import sys, math
OUT = sys.argv[1]
O = '#14182b'


def svg(c, w=400, h=400):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def borde(d):
    return f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'


def cerebro():
    d = 'M200 70 C260 50 320 80 330 130 C370 140 380 200 350 230 C365 280 320 320 270 310 C250 340 200 340 180 320 C130 340 80 310 85 265 C45 240 45 180 80 160 C70 110 130 60 200 70 Z'
    c = borde(d) + f'<path d="{d}" fill="#f7a8c0" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += f'<path d="M205 75 C190 120 220 160 200 200 C185 240 215 280 200 320" fill="none" stroke="{O}" stroke-width="8" stroke-linecap="round"/>'
    for p in ('M120 140 q30 -20 50 10', 'M100 210 q40 -10 60 20', 'M130 280 q20 -30 50 -10', 'M250 120 q30 0 40 30',
              'M240 200 q40 -20 70 10', 'M250 270 q30 -20 50 0'):
        c += f'<path d="{p}" fill="none" stroke="#c76a8b" stroke-width="8" stroke-linecap="round"/>'
    c += '<ellipse cx="150" cy="105" rx="30" ry="14" fill="#fff" opacity=".6" transform="rotate(-20 150 105)"/>'
    return svg(c)


def bandera():
    c = f'<path d="M70 60 L70 360" stroke="#fff" stroke-width="64" stroke-linecap="round"/>'
    c += borde('M80 70 Q200 40 340 80 L340 260 Q200 230 80 260 Z')
    c += f'<path d="M70 60 L70 360" stroke="{O}" stroke-width="30" stroke-linecap="round"/><path d="M70 60 L70 360" stroke="#b08a5a" stroke-width="14" stroke-linecap="round"/>'
    cols = ['#2e8b57', '#ffffff', '#d62828']
    for i, col in enumerate(cols):
        x0, x1 = 80 + i * 87, 80 + (i + 1) * 87
        c += (f'<path d="M{x0} {70 - i * 4} Q{(x0 + x1) / 2} {60 - i * 2} {x1} {66 - i * 2} L{x1} {250 - i * 2} Q{(x0 + x1) / 2} {244 - i * 2} {x0} {256 - i * 4} Z" '
              f'fill="{col}"/>')
    c += f'<path d="M80 70 Q200 40 340 80 L340 260 Q200 230 80 260 Z" fill="none" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += f'<circle cx="210" cy="160" r="26" fill="#c9962c" stroke="{O}" stroke-width="5"/><circle cx="210" cy="160" r="12" fill="#5fa04e"/>'
    return svg(c)


def muela():
    d = 'M110 90 C150 60 180 90 200 90 C220 90 250 60 290 90 C330 120 320 190 300 230 C285 260 290 330 260 340 C230 350 225 280 200 280 C175 280 170 350 140 340 C110 330 115 260 100 230 C80 190 70 120 110 90 Z'
    c = borde(d) + f'<path d="{d}" fill="#fffdf6" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += '<path d="M130 110 C150 100 165 120 160 150" fill="none" stroke="#dfe6ee" stroke-width="12" stroke-linecap="round"/>'
    c += f'<circle cx="165" cy="190" r="9" fill="{O}"/><circle cx="235" cy="190" r="9" fill="{O}"/>'
    c += f'<path d="M180 220 q20 16 40 0" fill="none" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
    c += '<ellipse cx="140" cy="215" rx="16" ry="9" fill="#ff9fb8" opacity=".7"/><ellipse cx="260" cy="215" rx="16" ry="9" fill="#ff9fb8" opacity=".7"/>'
    return svg(c)


def urna():
    c = borde('M70 150 L330 150 L330 350 L70 350 Z') + borde('M140 60 L260 60 L265 150 L135 150 Z')
    c += f'<path d="M150 70 L250 64 L262 150 L138 150 Z" fill="#fffdf6" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    c += f'<path d="M170 92 L196 120 L238 84" fill="none" stroke="#2e8b57" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    c += f'<path d="M70 150 L330 150 L330 350 L70 350 Z" fill="#cfe3f5" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += f'<rect x="70" y="150" width="260" height="40" fill="#9fc3e6" stroke="{O}" stroke-width="10"/>'
    c += f'<rect x="140" y="162" width="120" height="14" rx="6" fill="{O}"/>'
    c += f'<rect x="120" y="230" width="160" height="70" rx="10" fill="#fff" stroke="{O}" stroke-width="6"/>'
    c += f'<text x="200" y="278" font-family="Arial, sans-serif" font-weight="900" font-size="40" fill="{O}" text-anchor="middle">VOTO</text>'
    return svg(c)


def matraz():
    d = 'M165 60 L235 60 L235 150 L320 320 Q330 350 300 350 L100 350 Q70 350 80 320 L165 150 Z'
    c = borde(d) + f'<path d="{d}" fill="#eaf6fb" stroke="none"/>'
    c += '<path d="M128 240 L272 240 L318 330 Q322 344 300 344 L100 344 Q78 344 82 330 Z" fill="#7ee08a"/>'
    for (x, y, r) in ((160, 290, 14), (220, 270, 10), (250, 310, 16), (190, 210, 9), (215, 175, 7)):
        c += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9f7cf" stroke="#3fa34d" stroke-width="3"/>'
    c += f'<path d="{d}" fill="none" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += f'<rect x="150" y="44" width="100" height="26" rx="8" fill="#b08a5a" stroke="{O}" stroke-width="8"/>'
    c += '<path d="M150 170 L105 300" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/>'
    return svg(c)


def cristal():
    pts = [(200, 50), (300, 140), (260, 350), (140, 350), (100, 140)]
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts) + ' Z'
    c = borde(d) + f'<path d="{d}" fill="#a98cf2" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += f'<path d="M200 50 L170 140 L200 350 L230 140 Z" fill="#c7b3ff" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'
    c += f'<path d="M100 140 L300 140" stroke="{O}" stroke-width="6"/>'
    c += '<path d="M135 150 L150 300" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    for (x, y) in ((320, 80), (80, 300)):
        c += f'<path d="M{x} {y - 22} L{x + 6} {y - 6} L{x + 22} {y} L{x + 6} {y + 6} L{x} {y + 22} L{x - 6} {y + 6} L{x - 22} {y} L{x - 6} {y - 6} Z" fill="#ffe14d" stroke="{O}" stroke-width="3"/>'
    return svg(c)


def atomo():
    c = '<circle cx="200" cy="200" r="170" fill="#fff"/>'
    for a in (0, 60, 120):
        c += f'<ellipse cx="200" cy="200" rx="160" ry="56" fill="none" stroke="{O}" stroke-width="20" transform="rotate({a} 200 200)"/>'
        c += f'<ellipse cx="200" cy="200" rx="160" ry="56" fill="none" stroke="#4fc3f7" stroke-width="9" transform="rotate({a} 200 200)"/>'
    c += f'<circle cx="200" cy="200" r="34" fill="#ff6b6b" stroke="{O}" stroke-width="8"/><circle cx="190" cy="190" r="10" fill="#fff" opacity=".7"/>'
    for a in (20, 140, 260):
        r = math.radians(a)
        x, y = 200 + 160 * math.cos(r), 200 + 56 * math.sin(r)
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="#ffe14d" stroke="{O}" stroke-width="5" transform="rotate({a // 2} 200 200)"/>'
    return svg(c)


for n, f in [('cerebro', cerebro), ('bandera-tricolor', bandera), ('muela', muela), ('urna', urna),
             ('matraz', matraz), ('cristal', cristal), ('atomo', atomo)]:
    open(f'{OUT}/{n}.svg', 'w').write(f())
