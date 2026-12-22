"""Cartera vacía (con polilla) y montón de recibos por pagar. Uso: python3 sin-dinero.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a2030'


def svg(w, h, sil, c):
    b = f'<g fill="#fff" stroke="#fff" stroke-width="34" stroke-linejoin="round" stroke-linecap="round">{sil}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{c}</svg>'


def cartera():
    at = 'M70 250 L470 250 L440 310 L100 310 Z'
    fr = 'M50 262 Q270 330 490 262 L478 455 Q470 480 440 482 L100 482 Q70 480 62 455 Z'
    ta = 'M58 262 Q90 188 130 190 L410 190 Q450 188 482 262 Q270 222 58 262 Z'
    c = f'<path d="{ta}" fill="#8a5631" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
    c += f'<path d="M66 262 Q270 215 474 262 Q270 336 66 262 Z" fill="#3a2418" stroke="{O}" stroke-width="7"/>'
    c += f'<path d="{fr}" fill="#a86a3d" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
    c += '<path d="M76 300 Q270 362 464 300 M84 452 L456 452" fill="none" stroke="#e0ab78" stroke-width="6" stroke-dasharray="18 12" stroke-linecap="round"/>'
    c += f'<rect x="222" y="352" width="96" height="70" rx="14" fill="#8a5631" stroke="{O}" stroke-width="7"/><circle cx="270" cy="387" r="13" fill="#f2c94c" stroke="{O}" stroke-width="6"/>'
    # telaraña en la esquina
    c += '<path d="M66 270 L150 372 M66 270 L190 312 M66 270 L84 392 M78 330 Q108 340 118 326 Q136 320 128 300 M80 366 Q126 372 142 350 Q168 340 162 306" fill="none" stroke="#fff" stroke-width="4" opacity=".85"/>'
    # polilla y su caminito
    pol = '<ellipse cx="300" cy="82" rx="46" ry="34" transform="rotate(-28 300 82)"/><ellipse cx="384" cy="82" rx="46" ry="34" transform="rotate(28 384 82)"/><ellipse cx="342" cy="96" rx="14" ry="34"/>'
    c += '<path d="M262 214 Q216 176 262 150 Q306 130 326 146" fill="none" stroke="#6b6474" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for x, a in ((300, -28), (384, 28)):
        c += f'<ellipse cx="{x}" cy="82" rx="46" ry="34" transform="rotate({a} {x} 82)" fill="#cfc3b0" stroke="{O}" stroke-width="7"/><circle cx="{x}" cy="80" r="11" fill="#8d7f6b"/>'
    c += f'<ellipse cx="342" cy="96" rx="14" ry="34" fill="#8d7f6b" stroke="{O}" stroke-width="7"/><path d="M336 62 Q326 40 314 38 M348 62 Q358 40 370 38" fill="none" stroke="{O}" stroke-width="6" stroke-linecap="round"/>'
    return svg(540, 520, f'<path d="{fr}"/><path d="{ta}"/>{pol}', c)


def recibos():
    hojas = [(120, 60, 230, 300, -13, '#fdf3c8', 'AGUA', '#3f8fe0'), (290, 40, 230, 300, 11, '#fbfbf7', 'LUZ', '#e0a82e'), (205, 70, 240, 310, -2, '#ffffff', 'RENTA', '#d9453d')]
    sil = c = ''
    for x, y, w, h, a, col, t, tc in hojas:
        g = f'transform="rotate({a} {x + w / 2} {y + h / 2})"'
        sil += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" {g}/>'
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{O}" stroke-width="8"/>'
        s += f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="56" rx="6" fill="{tc}"/>'
        s += f'<text x="{x + w / 2}" y="{y + 58}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="40" fill="#fff">{t}</text>'
        for k in range(4):
            s += f'<path d="M{x + 24} {y + 104 + k * 28} L{x + w - (24 if k % 2 else 70)} {y + 104 + k * 28}" stroke="#a9a6b0" stroke-width="8" stroke-linecap="round"/>'
        s += f'<text x="{x + w - 26}" y="{y + h - 34}" text-anchor="end" font-family="DejaVu Sans" font-weight="bold" font-size="44" fill="{O}">$$$</text>'
        c += f'<g {g}>{s}</g>'
    c += '<g transform="rotate(-16 330 300)"><rect x="205" y="262" width="250" height="70" rx="10" fill="none" stroke="#d3262b" stroke-width="10"/><text x="330" y="314" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="46" fill="#d3262b">VENCIDO</text></g>'
    return svg(640, 430, sil, c)


open(f'{OUT}/cartera-vacia.svg', 'w').write(cartera())
open(f'{OUT}/recibos.svg', 'w').write(recibos())
