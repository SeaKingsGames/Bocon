"""Fondo «Panteón» (vertical/horizontal) e imagen «Lápida». Uso: python3 panteon.py <carpeta>"""
import sys, random
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{c}</svg>'


DEFS = ('<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd3f2"/><stop offset="1" stop-color="#dff1fb"/></linearGradient>'
        '<linearGradient id="pasto" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ccf6a"/><stop offset="1" stop-color="#6fae4a"/></linearGradient>')


def lapida_svg(cx, by, w, h, u, cruz=False, flores=True):
    """Lápida gris (o cruz) con su base; by = y de la base."""
    c = ''
    if cruz:
        c += f'<rect x="{cx - w * .12:.0f}" y="{by - h:.0f}" width="{w * .24:.0f}" height="{h:.0f}" rx="{4 * u:.0f}" fill="#b9bec7" stroke="{O}" stroke-width="{4 * u:.1f}"/>'
        c += f'<rect x="{cx - w * .42:.0f}" y="{by - h * .78:.0f}" width="{w * .84:.0f}" height="{w * .22:.0f}" rx="{4 * u:.0f}" fill="#b9bec7" stroke="{O}" stroke-width="{4 * u:.1f}"/>'
    else:
        c += (f'<path d="M{cx - w / 2:.0f} {by:.0f} V{by - h + w / 2:.0f} A{w / 2:.0f} {w / 2:.0f} 0 0 1 {cx + w / 2:.0f} {by - h + w / 2:.0f} V{by:.0f} Z" '
              f'fill="#a9afb9" stroke="{O}" stroke-width="{4 * u:.1f}"/>')
        c += f'<path d="M{cx - w * .25:.0f} {by - h * .55:.0f} H{cx + w * .25:.0f} M{cx - w * .2:.0f} {by - h * .4:.0f} H{cx + w * .2:.0f}" stroke="#7f8692" stroke-width="{3 * u:.1f}" stroke-linecap="round"/>'
    c += f'<rect x="{cx - w * .62:.0f}" y="{by - 6 * u:.0f}" width="{w * 1.24:.0f}" height="{14 * u:.0f}" rx="{4 * u:.0f}" fill="#8d939e" stroke="{O}" stroke-width="{3.5 * u:.1f}"/>'
    if flores:
        for k in (-1, 1):
            fx = cx + k * w * .42
            c += f'<path d="M{fx:.0f} {by - 6 * u:.0f} v{-18 * u:.0f}" stroke="#3f7a3a" stroke-width="{3 * u:.1f}"/>'
            c += f'<circle cx="{fx:.0f}" cy="{by - 26 * u:.0f}" r="{8 * u:.0f}" fill="#ff9a1f" stroke="{O}" stroke-width="{2.5 * u:.1f}"/>'
    return c


def panteon(W, H, L):
    u = L['u']
    rnd = random.Random(11)
    c = f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    for (x, y, s) in L['nubes']:
        c += f'<g opacity=".95"><ellipse cx="{x}" cy="{y}" rx="{90 * s:.0f}" ry="{34 * s:.0f}" fill="#fff"/><ellipse cx="{x - 50 * s:.0f}" cy="{y + 8 * s:.0f}" rx="{55 * s:.0f}" ry="{26 * s:.0f}" fill="#fff"/><ellipse cx="{x + 55 * s:.0f}" cy="{y + 6 * s:.0f}" rx="{60 * s:.0f}" ry="{28 * s:.0f}" fill="#fff"/></g>'
    hz = L['horizonte']
    # loma lejana y barda
    c += f'<path d="M0 {hz + 20 * u:.0f} Q{W * .3:.0f} {hz - 40 * u:.0f} {W * .6:.0f} {hz:.0f} T{W} {hz - 10 * u:.0f} V{H} H0 Z" fill="#b7dc8c"/>'
    by = hz + 12 * u
    c += f'<rect x="0" y="{by - 46 * u:.0f}" width="{W}" height="{10 * u:.0f}" fill="#d8c8b2" stroke="{O}" stroke-width="{3 * u:.1f}"/>'
    for x in range(0, W + 1, int(60 * u)):
        c += f'<rect x="{x - 5 * u:.0f}" y="{by - 70 * u:.0f}" width="{10 * u:.0f}" height="{70 * u:.0f}" fill="#d8c8b2" stroke="{O}" stroke-width="{3 * u:.1f}"/>'
    c += f'<path d="M0 {by:.0f} Q{W * .35:.0f} {by - 24 * u:.0f} {W * .7:.0f} {by - 4 * u:.0f} T{W} {by - 12 * u:.0f} V{H} H0 Z" fill="url(#pasto)" stroke="{O}" stroke-width="{4 * u:.1f}"/>'
    # árbol grande
    tx, ty = L['arbol']
    c += f'<path d="M{tx - 22 * u:.0f} {ty:.0f} Q{tx - 10 * u:.0f} {ty - 200 * u:.0f} {tx - 30 * u:.0f} {ty - 330 * u:.0f} L{tx + 30 * u:.0f} {ty - 330 * u:.0f} Q{tx + 14 * u:.0f} {ty - 200 * u:.0f} {tx + 26 * u:.0f} {ty:.0f} Z" fill="#8a5a3a" stroke="{O}" stroke-width="{4 * u:.1f}"/>'
    for dx, dy, r in [(0, -420, 130), (-110, -360, 95), (110, -360, 100), (-60, -480, 90), (70, -480, 95)]:
        c += f'<circle cx="{tx + dx * u:.0f}" cy="{ty + dy * u:.0f}" r="{r * u:.0f}" fill="#5f9e4a" stroke="{O}" stroke-width="{4 * u:.1f}"/>'
    for dx, dy, r in [(-30, -450, 60), (60, -400, 50)]:
        c += f'<circle cx="{tx + dx * u:.0f}" cy="{ty + dy * u:.0f}" r="{r * u:.0f}" fill="#77b45c" opacity=".8"/>'
    # filas de tumbas (de atrás para adelante)
    for fila, (y, esc, n) in enumerate(L['filas']):
        xs = [W * (k + .5 + rnd.uniform(-.15, .15)) / n for k in range(n)]
        for x in xs:
            if abs(x - tx) < 90 * u and fila == 0:
                continue
            cr = rnd.random() < .3
            c += lapida_svg(x, y, 70 * esc * u, 110 * esc * u, esc * u, cruz=cr, flores=rnd.random() < .6)
    # pasto suelto
    for _ in range(L['matas']):
        x, y = rnd.uniform(0, W), rnd.uniform(by + 30 * u, H)
        c += f'<path d="M{x:.0f} {y:.0f} l{-6 * u:.0f} {-16 * u:.0f} M{x:.0f} {y:.0f} l0 {-20 * u:.0f} M{x:.0f} {y:.0f} l{6 * u:.0f} {-16 * u:.0f}" stroke="#4f8f3a" stroke-width="{3 * u:.1f}" stroke-linecap="round"/>'
    return svg(W, H, c, DEFS)


def lapida():
    w, h = 300, 420
    c = (f'<path d="M30 440 V180 A150 150 0 0 1 330 180 V440 Z" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
         f'<rect x="0" y="420" width="360" height="60" rx="14" fill="#fff" stroke="#fff" stroke-width="40"/>')
    c += f'<path d="M30 440 V180 A150 150 0 0 1 330 180 V440 Z" fill="#a9afb9" stroke="{O}" stroke-width="9"/>'
    c += f'<path d="M60 430 V190 A120 120 0 0 1 120 85" fill="none" stroke="#c6cbd3" stroke-width="12" stroke-linecap="round"/>'
    c += f'<text x="180" y="205" font-family="Georgia, serif" font-weight="700" font-size="54" fill="#5d6470" text-anchor="middle">Q.E.P.D.</text>'
    c += f'<path d="M95 250 H265 M110 290 H250 M125 330 H235" stroke="#7f8692" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="M250 120 l20 30 l-14 24" fill="none" stroke="#7f8692" stroke-width="5" stroke-linecap="round"/>'
    c += f'<rect x="0" y="420" width="360" height="60" rx="14" fill="#8d939e" stroke="{O}" stroke-width="9"/>'
    for fx in (40, 320):
        c += f'<path d="M{fx} 420 v-40" stroke="#3f7a3a" stroke-width="7"/>'
        for dx, dy in ((-14, -48), (12, -54), (0, -66)):
            c += f'<circle cx="{fx + dx}" cy="{420 + dy}" r="16" fill="#ff9a1f" stroke="{O}" stroke-width="5"/>'
    return svg(400, 530, f'<g transform="translate(20 25)">{c}</g>')


V = dict(u=1.0, horizonte=900, nubes=[(220, 200, 1.2), (780, 330, 1.0)], arbol=(150, 1080),
         filas=[(1000, .9, 6), (1120, 1.1, 5), (1270, 1.35, 4)], matas=60)
Hh = dict(u=.8, horizonte=430, nubes=[(400, 120, 1.0), (1400, 90, 1.2)], arbol=(220, 620),
          filas=[(530, .9, 10), (640, 1.1, 8), (780, 1.35, 6)], matas=80)
open(f'{OUT}/panteon-vertical.svg', 'w').write(panteon(1080, 1920, V))
open(f'{OUT}/panteon-horizontal.svg', 'w').write(panteon(1920, 1080, Hh))
open(f'{OUT}/lapida.svg', 'w').write(lapida())
