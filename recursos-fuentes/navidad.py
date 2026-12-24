"""Árbol de Navidad y regalos (estampitas con borde blanco). Uso: python3 navidad.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a1d10'


def borde(c, w=34):
    b = c.replace(O, '#fff')
    for k in ('7', '8', '9', '10'):
        b = b.replace(f'stroke-width="{k}"', f'stroke-width="{w}"')
    return b


def svg(w, h, c):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g>{borde(c)}</g><g>{c}</g></svg>'


def arbol():
    p = []
    # tronco y maceta
    p.append(f'<rect x="232" y="548" width="56" height="50" rx="8" fill="#8a5a33" stroke="{O}" stroke-width="9"/>')
    p.append(f'<path d="M180 586 H340 L326 650 H194 Z" fill="#d6453d" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>')
    p.append('<path d="M196 604 H324" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".55"/>')
    # tres pisos de follaje (de abajo hacia arriba)
    pisos = ((430, 560, 230), (300, 445, 190), (175, 320, 140))
    for top, base, ancho in pisos:
        d = (f'M260 {top} C{260 + ancho * .35} {top + 70} {260 + ancho * .8} {base - 60} {260 + ancho} {base - 14} '
             f'Q{260 + ancho * .5} {base + 22} 260 {base} Q{260 - ancho * .5} {base + 22} {260 - ancho} {base - 14} '
             f'C{260 - ancho * .8} {base - 60} {260 - ancho * .35} {top + 70} 260 {top} Z')
        p.append(f'<path d="{d}" fill="#2fa35a" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
        p.append(f'<path d="M260 {top + 30} C{260 + ancho * .3} {top + 90} {260 + ancho * .6} {base - 70} {260 + ancho * .78} {base - 22} '
                 f'Q{260 + ancho * .4} {base + 4} 262 {base - 6} Z" fill="#1f7f45" opacity=".55"/>')
        p.append(f'<path d="M{260 - ancho * .55} {base - 34} Q260 {base + 6} {260 + ancho * .55} {base - 34}" fill="none" '
                 f'stroke="#ffd447" stroke-width="9" stroke-linecap="round"/>')
    # esferas
    esferas = ((190, 520, '#e63946'), (330, 528, '#3a86ff'), (262, 470, '#ffd447'), (120, 540, '#ffd447'), (402, 536, '#e63946'),
               (205, 402, '#3a86ff'), (318, 410, '#e63946'), (262, 352, '#ff8fd0'), (225, 280, '#ffd447'), (296, 288, '#3a86ff'))
    for x, y, col in esferas:
        p.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{col}" stroke="{O}" stroke-width="7"/>')
        p.append(f'<circle cx="{x - 6}" cy="{y - 6}" r="5" fill="#fff" opacity=".8"/>')
    # estrella
    import math
    pts = []
    for i in range(10):
        r = 62 if i % 2 == 0 else 27
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f'{260 + r * math.cos(a):.1f},{150 + r * math.sin(a):.1f}')
    p.append(f'<polygon points="{" ".join(pts)}" fill="#ffd447" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
    p.append('<path d="M244 128 L252 116" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".85"/>')
    return svg(520, 680, ''.join(p))


def caja(x, y, w, h, col, sombra, liston, moño=True):
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col}" stroke="{O}" stroke-width="9"/>',
         f'<rect x="{x + w * .62}" y="{y}" width="{w * .38}" height="{h}" rx="10" fill="{sombra}" opacity=".45"/>',
         f'<rect x="{x - 10}" y="{y - 4}" width="{w + 20}" height="{h * .26}" rx="10" fill="{col}" stroke="{O}" stroke-width="9"/>',
         f'<rect x="{x + w / 2 - 15}" y="{y - 4}" width="30" height="{h + 4}" fill="{liston}" stroke="{O}" stroke-width="7"/>']
    if moño:
        cx, cy = x + w / 2, y - 6
        p.append(f'<path d="M{cx} {cy} C{cx - 60} {cy - 70} {cx - 92} {cy - 6} {cx} {cy} Z" fill="{liston}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
        p.append(f'<path d="M{cx} {cy} C{cx + 60} {cy - 70} {cx + 92} {cy - 6} {cx} {cy} Z" fill="{liston}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
        p.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{liston}" stroke="{O}" stroke-width="7"/>')
    return ''.join(p)


def regalos():
    p = [caja(40, 210, 230, 190, '#e63946', '#9e1f2a', '#ffd447'),
         caja(300, 250, 200, 150, '#2fa35a', '#1f6f3d', '#ff5d73'),
         caja(150, 92, 150, 118, '#3a86ff', '#1d4fb0', '#ffffff')]
    return svg(560, 430, ''.join(p))


open(f'{OUT}/arbol-navidad.svg', 'w').write(arbol())
open(f'{OUT}/regalos-navidad.svg', 'w').write(regalos())
