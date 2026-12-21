"""Abeja tierna (volando) y roncha de piquete. Uso: python3 abeja.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a1d10'


def borde(c, w=36):
    b = c.replace(O, '#fff')
    for k in ('8', '9', '10'):
        b = b.replace(f'stroke-width="{k}"', f'stroke-width="{w}"')
    return b


def abeja():
    p = []
    # alas atrás (transparentes)
    for cx, cy, a in ((250, 120, -25), (340, 110, 20)):
        p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="78" ry="110" transform="rotate({a} {cx} {cy})" fill="#dff4ff" fill-opacity=".85" stroke="{O}" stroke-width="9"/>')
        p.append(f'<ellipse cx="{cx - 10}" cy="{cy - 30}" rx="22" ry="40" transform="rotate({a} {cx} {cy})" fill="#fff" opacity=".9"/>')
    # aguijón
    p.append(f'<path d="M500 300 L575 318 L500 340 Z" fill="#3a2a1a" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    # cuerpo con rayas
    p.append('<clipPath id="cu"><ellipse cx="320" cy="310" rx="200" ry="150"/></clipPath>')
    p.append(f'<ellipse cx="320" cy="310" rx="200" ry="150" fill="#ffcf33"/>')
    for x in (330, 420, 500):
        p.append(f'<path d="M{x - 28} 140 Q{x + 6} 310 {x - 28} 480 L{x + 22} 480 Q{x + 56} 310 {x + 22} 140 Z" fill="#2f2416" clip-path="url(#cu)"/>')
    p.append('<ellipse cx="250" cy="230" rx="90" ry="40" fill="#fff" opacity=".45" clip-path="url(#cu)"/>')
    p.append(f'<ellipse cx="320" cy="310" rx="200" ry="150" fill="none" stroke="{O}" stroke-width="10"/>')
    # antenas
    for x0, x1, y1 in ((190, 140, 70), (240, 230, 50)):
        p.append(f'<path d="M{x0} 190 Q{x0 - 10} 120 {x1} {y1}" fill="none" stroke="{O}" stroke-width="9" stroke-linecap="round"/>')
        p.append(f'<circle cx="{x1}" cy="{y1}" r="16" fill="#2f2416" stroke="{O}" stroke-width="8"/>')
    # carita
    for x in (175, 265):
        p.append(f'<ellipse cx="{x}" cy="300" rx="30" ry="36" fill="#2b1a10"/>')
        p.append(f'<ellipse cx="{x - 9}" cy="288" rx="11" ry="13" fill="#fff"/>')
        p.append(f'<circle cx="{x + 10}" cy="314" r="5" fill="#fff"/>')
    for x in (150, 290):
        p.append(f'<ellipse cx="{x}" cy="352" rx="24" ry="13" fill="#ff8fa6" opacity=".8"/>')
    p.append(f'<path d="M200 356 Q220 376 240 356" fill="none" stroke="{O}" stroke-width="8" stroke-linecap="round"/>')
    # patitas
    for x in (260, 330, 400):
        p.append(f'<path d="M{x} 452 Q{x - 8} 490 {x + 10} 505" fill="none" stroke="{O}" stroke-width="9" stroke-linecap="round"/>')
    c = ''.join(p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="620" height="560" viewBox="0 0 620 560"><g>{borde(c)}</g><g>{c}</g></svg>'


def roncha():
    p = ['<defs><radialGradient id="r" cx=".45" cy=".4" r=".6"><stop offset="0" stop-color="#ff9a8c"/>'
         '<stop offset=".7" stop-color="#f0564a"/><stop offset="1" stop-color="#d93b33"/></radialGradient></defs>']
    p.append(f'<ellipse cx="200" cy="170" rx="150" ry="110" fill="url(#r)" stroke="{O}" stroke-width="10"/>')
    p.append('<ellipse cx="160" cy="125" rx="50" ry="26" fill="#fff" opacity=".55"/>')
    p.append(f'<circle cx="205" cy="172" r="12" fill="#7a1a16"/>')
    # rayitas de dolor
    for x1, y1, x2, y2 in ((40, 40, 70, 75), (200, 18, 200, 50), (360, 40, 330, 75)):
        p.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{O}" stroke-width="10" stroke-linecap="round"/>')
    c = ''.join(p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300"><g>{borde(c)}</g><g>{c}</g></svg>'


open(f'{OUT}/abeja.svg', 'w').write(abeja())
open(f'{OUT}/roncha.svg', 'w').write(roncha())
