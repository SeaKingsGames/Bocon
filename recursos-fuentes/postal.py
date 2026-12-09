"""Fondo «Postal» (rosita, con marco de encaje, timbre y nubes). Uso: python3 postal.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#7a3b52'


def corazon(x, y, s, col, op=1, rot=0):
    return (f'<path transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.2f})" opacity="{op}" fill="{col}" '
            'd="M0 18 C-14 8 -22 0 -22 -9 C-22 -17 -16 -22 -10 -22 C-5 -22 -1 -19 0 -15 C1 -19 5 -22 10 -22 '
            'C16 -22 22 -17 22 -9 C22 0 14 8 0 18 Z"/>')


def postal(W, H):
    r = random.Random(7)
    u = min(W, H) / 1080
    c = ('<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd3e4"/>'
         '<stop offset=".6" stop-color="#ffe3ea"/><stop offset="1" stop-color="#ffeedd"/></linearGradient>'
         '<pattern id="pt" width="56" height="56" patternUnits="userSpaceOnUse">'
         '<circle cx="14" cy="14" r="4" fill="#fff" opacity=".55"/><circle cx="42" cy="42" r="4" fill="#fff" opacity=".55"/></pattern>'
         '<radialGradient id="bk"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
         '</defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#pt)"/>'
    for _ in range(14):
        c += f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, H * .8):.0f}" r="{r.uniform(40, 120) * u:.0f}" fill="url(#bk)"/>'
    for _ in range(26):
        c += corazon(r.uniform(60, W - 60), r.uniform(60, H * .75), r.uniform(.5, 1.3) * u,
                     r.choice(['#ff8fb1', '#ff6f96', '#ffb3c9']), r.uniform(.35, .7), r.uniform(-25, 25))
    # nubes abajo (donde se para la marioneta)
    ny = H * .8
    for i in range(9):
        x = W * (i / 8)
        rr = r.uniform(150, 220) * u
        c += f'<circle cx="{x:.0f}" cy="{ny + r.uniform(-20, 30) * u:.0f}" r="{rr:.0f}" fill="#ffc0d4"/>'
    c += f'<rect x="0" y="{ny:.0f}" width="{W}" height="{H - ny:.0f}" fill="#ffc0d4"/>'
    for i in range(10):
        x = W * (i / 9) + r.uniform(-30, 30)
        rr = r.uniform(120, 180) * u
        c += f'<circle cx="{x:.0f}" cy="{ny + 90 * u + r.uniform(-20, 20) * u:.0f}" r="{rr:.0f}" fill="#fff4f7"/>'
    c += f'<rect x="0" y="{ny + 90 * u:.0f}" width="{W}" height="{H:.0f}" fill="#fff4f7"/>'
    # marco de postal: orilla blanca con encaje
    m = 34 * u
    b = 26 * u
    c += (f'<path fill-rule="evenodd" fill="#fffaf3" d="M0 0 H{W} V{H} H0 Z M{m + b} {m + b} H{W - m - b} V{H - m - b} H{m + b} Z"/>')
    n = int((W - 2 * (m + b)) / (34 * u))
    for side in ('t', 'b'):
        y = m + b if side == 't' else H - m - b
        for i in range(n + 1):
            x = m + b + i * (W - 2 * (m + b)) / n
            c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{14 * u:.0f}" fill="#fffaf3"/>'
    n = int((H - 2 * (m + b)) / (34 * u))
    for side in ('l', 'r'):
        x = m + b if side == 'l' else W - m - b
        for i in range(n + 1):
            y = m + b + i * (H - 2 * (m + b)) / n
            c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{14 * u:.0f}" fill="#fffaf3"/>'
    c += (f'<rect x="{m * .45:.0f}" y="{m * .45:.0f}" width="{W - m * .9:.0f}" height="{H - m * .9:.0f}" rx="{18 * u:.0f}" '
          f'fill="none" stroke="#ff8fb1" stroke-width="{5 * u:.0f}" stroke-dasharray="{18 * u:.0f} {12 * u:.0f}"/>')
    # corazoncitos en las esquinas
    for x, y in ((m + b, m + b), (W - m - b, m + b), (m + b, H - m - b), (W - m - b, H - m - b)):
        c += corazon(x, y, 1.5 * u, '#ff5a86')
    # timbre con matasellos
    tw, th = 150 * u, 180 * u
    tx, ty = W - m - b - tw - 40 * u, m + b + 40 * u
    c += f'<g transform="rotate(6 {tx + tw / 2:.0f} {ty + th / 2:.0f})">'
    c += f'<rect x="{tx:.0f}" y="{ty:.0f}" width="{tw:.0f}" height="{th:.0f}" fill="#fff" stroke="#e9c6d1" stroke-width="{3 * u:.0f}"/>'
    for i in range(9):
        c += f'<circle cx="{tx + i * tw / 8:.0f}" cy="{ty:.0f}" r="{7 * u:.0f}" fill="#ffd3e4"/>'
        c += f'<circle cx="{tx + i * tw / 8:.0f}" cy="{ty + th:.0f}" r="{7 * u:.0f}" fill="#ffd3e4"/>'
    for i in range(11):
        c += f'<circle cx="{tx:.0f}" cy="{ty + i * th / 10:.0f}" r="{7 * u:.0f}" fill="#ffd3e4"/>'
        c += f'<circle cx="{tx + tw:.0f}" cy="{ty + i * th / 10:.0f}" r="{7 * u:.0f}" fill="#ffd3e4"/>'
    c += f'<rect x="{tx + 16 * u:.0f}" y="{ty + 16 * u:.0f}" width="{tw - 32 * u:.0f}" height="{th - 32 * u:.0f}" fill="#ffe1ea"/>'
    c += corazon(tx + tw / 2, ty + th / 2 + 4 * u, 2.4 * u, '#ff5a86')
    c += '</g>'
    px, py = tx - 30 * u, ty + th * .7
    c += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{62 * u:.0f}" fill="none" stroke="{O}" stroke-width="{5 * u:.0f}" opacity=".35"/>'
    for k in range(3):
        yy = py - 24 * u + k * 24 * u
        c += (f'<path d="M{px - 150 * u:.0f} {yy:.0f} q{25 * u:.0f} {-14 * u:.0f} {50 * u:.0f} 0 t{50 * u:.0f} 0 t{50 * u:.0f} 0 t{50 * u:.0f} 0" '
              f'fill="none" stroke="{O}" stroke-width="{5 * u:.0f}" opacity=".35"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


open(f'{OUT}/postal-vertical.svg', 'w').write(postal(1080, 1920))
open(f'{OUT}/postal-horizontal.svg', 'w').write(postal(1920, 1080))
