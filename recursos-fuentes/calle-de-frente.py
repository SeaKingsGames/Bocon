"""Fondo «Calle de la colonia (de frente)»: casas en fila, banqueta y calle de lado a lado.
Para poner personajes parados lado a lado sobre la banqueta. Uso: python3 calle-de-frente.py <carpeta>"""
import sys, random
OUT = sys.argv[1]
O = '#2b2b3a'
COLORES = ['#f4a7b9', '#f7d36b', '#9fd0f0', '#f5b27a', '#a8dba0', '#c9a9e8', '#f28f8f', '#ffe4a8']


def casa(x, w, top, base, col, r, u):
    """Una fachada: pared, barda del techo, tinaco, ventana con protección y puerta (o cortina de garage)."""
    s = f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{base - top:.0f}" fill="{col}" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    s += f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{22 * u:.0f}" fill="#ffffff" opacity=".35"/>'
    s += f'<path d="M{x:.0f} {top + 22 * u:.0f} L{x + w:.0f} {top + 22 * u:.0f}" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    # tinaco y varillas
    if r.random() < .75:
        tx = x + w * r.uniform(.2, .7)
        tw, th = 70 * u, 64 * u
        s += f'<rect x="{tx - tw / 2:.0f}" y="{top - th:.0f}" width="{tw:.0f}" height="{th:.0f}" rx="{14 * u:.0f}" fill="#2f3038" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
        s += f'<rect x="{tx - tw / 2 + 8 * u:.0f}" y="{top - th + 10 * u:.0f}" width="{tw - 16 * u:.0f}" height="{8 * u:.0f}" rx="4" fill="#4a4c57"/>'
    if r.random() < .5:
        for k in range(3):
            vx = x + w * (.82 if k else .8) + k * 12 * u
            s += f'<path d="M{vx:.0f} {top:.0f} L{vx + 4 * u:.0f} {top - 46 * u:.0f}" stroke="#6b5a4a" stroke-width="{4 * u:.0f}"/>'
    alto = base - top
    # ventana con protección
    vw, vh = w * .36, alto * .3
    vx, vy = x + w * .1, top + alto * .2
    s += f'<rect x="{vx:.0f}" y="{vy:.0f}" width="{vw:.0f}" height="{vh:.0f}" fill="#cfe9f7" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    s += f'<path d="M{vx + vw * .12:.0f} {vy + vh * .8:.0f} L{vx + vw * .45:.0f} {vy + vh * .2:.0f}" stroke="#ffffff" stroke-width="{8 * u:.0f}" opacity=".7"/>'
    for k in range(1, 6):
        px = vx + vw * k / 6
        s += f'<path d="M{px:.0f} {vy:.0f} L{px:.0f} {vy + vh:.0f}" stroke="{O}" stroke-width="{3.5 * u:.0f}"/>'
    s += f'<path d="M{vx:.0f} {vy + vh / 2:.0f} L{vx + vw:.0f} {vy + vh / 2:.0f}" stroke="{O}" stroke-width="{3.5 * u:.0f}"/>'
    s += f'<rect x="{vx - 6 * u:.0f}" y="{vy + vh:.0f}" width="{vw + 12 * u:.0f}" height="{10 * u:.0f}" fill="#e8e2d6" stroke="{O}" stroke-width="{3 * u:.0f}"/>'
    # puerta de metal o cortina de garage
    if r.random() < .3:
        gw, gh = w * .42, alto * .5
        gx = x + w * .52
        s += f'<rect x="{gx:.0f}" y="{base - gh:.0f}" width="{gw:.0f}" height="{gh:.0f}" fill="#9aa0aa" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
        for k in range(1, 9):
            s += f'<path d="M{gx:.0f} {base - gh + gh * k / 9:.0f} L{gx + gw:.0f} {base - gh + gh * k / 9:.0f}" stroke="#7d838e" stroke-width="{3 * u:.0f}"/>'
    else:
        dw, dh = w * .28, alto * .5
        dx = x + w * .58
        dc = r.choice(['#5b6b8a', '#8a5a3c', '#3f7a5c', '#7a4a6a'])
        s += f'<rect x="{dx:.0f}" y="{base - dh:.0f}" width="{dw:.0f}" height="{dh:.0f}" fill="{dc}" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
        s += f'<rect x="{dx + dw * .15:.0f}" y="{base - dh + dh * .1:.0f}" width="{dw * .7:.0f}" height="{dh * .3:.0f}" fill="none" stroke="{O}" stroke-width="{3 * u:.0f}" opacity=".6"/>'
        s += f'<circle cx="{dx + dw * .82:.0f}" cy="{base - dh * .45:.0f}" r="{6 * u:.0f}" fill="#f2c94c" stroke="{O}" stroke-width="{2.5 * u:.0f}"/>'
        s += f'<rect x="{dx - 10 * u:.0f}" y="{base - 8 * u:.0f}" width="{dw + 20 * u:.0f}" height="{8 * u:.0f}" fill="#c7c2b8"/>'
    # numerito de la casa
    s += (f'<rect x="{x + w * .14:.0f}" y="{base - alto * .2:.0f}" width="{40 * u:.0f}" height="{28 * u:.0f}" rx="{4 * u:.0f}" fill="#ffffff" stroke="{O}" stroke-width="{3 * u:.0f}"/>'
          f'<text x="{x + w * .14 + 20 * u:.0f}" y="{base - alto * .2 + 21 * u:.0f}" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="{18 * u:.0f}" fill="{O}">{r.randint(1, 99)}</text>')
    return s


def calle(W, H, sky, top, banqueta, guarnicion):
    r = random.Random(21)
    u = min(W, H) / 1080
    c = (f'<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc6f2"/>'
         f'<stop offset="1" stop-color="#d8f0fb"/></linearGradient></defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    for _ in range(int(W / 420) + 2):
        cx, cy, rr = r.uniform(0, W), r.uniform(H * .04, sky * .7), r.uniform(50, 80) * u
        c += ''.join(f'<circle cx="{cx + dx * rr:.0f}" cy="{cy + dy * rr:.0f}" r="{rr * s:.0f}" fill="#ffffff" opacity=".95"/>'
                     for dx, dy, s in ((0, 0, 1), (.9, .15, .8), (-.9, .2, .75), (.4, -.4, .85)))
    # cerros lejanos
    c += f'<path d="M0 {top - 60 * u:.0f} Q{W * .25:.0f} {top - 170 * u:.0f} {W * .5:.0f} {top - 80 * u:.0f} T{W:.0f} {top - 110 * u:.0f} L{W} {top} L0 {top} Z" fill="#b9d8c4"/>'
    # casas
    x = -40 * u
    i = r.randint(0, 7)
    while x < W:
        w = r.uniform(300, 390) * u
        alto_casa = r.uniform(.0, .08) * (banqueta - top)
        c += casa(x, w, top + alto_casa, banqueta, COLORES[i % len(COLORES)], r, u)
        x += w
        i += 1
    # árbol en su jardinera y poste con cables
    tx = W * .12
    c += f'<rect x="{tx - 14 * u:.0f}" y="{banqueta - 260 * u:.0f}" width="{28 * u:.0f}" height="{260 * u:.0f}" fill="#7a5233" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    for dx, dy, rr in ((0, -330, 120), (-90, -270, 95), (90, -270, 95), (0, -220, 100)):
        c += f'<circle cx="{tx + dx * u:.0f}" cy="{banqueta + dy * u:.0f}" r="{rr * u:.0f}" fill="#5fae5a" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    c += f'<circle cx="{tx - 30 * u:.0f}" cy="{banqueta - 370 * u:.0f}" r="{40 * u:.0f}" fill="#7cc874"/>'
    px = W * .78
    c += f'<rect x="{px - 12 * u:.0f}" y="{top - 260 * u:.0f}" width="{24 * u:.0f}" height="{banqueta - top + 260 * u:.0f}" fill="#a3a6ad" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    c += f'<rect x="{px - 70 * u:.0f}" y="{top - 240 * u:.0f}" width="{140 * u:.0f}" height="{14 * u:.0f}" fill="#a3a6ad" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    for k, dy in enumerate((0, 22, 44)):
        y0 = top - 236 * u + dy * u
        c += f'<path d="M-20 {y0 + 40 * u:.0f} Q{px / 2:.0f} {y0 + 110 * u:.0f} {px:.0f} {y0:.0f} Q{(px + W) / 2:.0f} {y0 + 90 * u:.0f} {W + 20} {y0 + 30 * u:.0f}" fill="none" stroke="{O}" stroke-width="{3 * u:.0f}"/>'
    # banqueta, guarnición y calle
    c += f'<rect x="0" y="{banqueta:.0f}" width="{W}" height="{guarnicion - banqueta:.0f}" fill="#d9d4ca" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    for k in range(int(W / (180 * u)) + 1):
        bx = k * 180 * u + 40 * u
        c += f'<path d="M{bx:.0f} {banqueta:.0f} L{bx - 30 * u:.0f} {guarnicion:.0f}" stroke="#b9b3a8" stroke-width="{4 * u:.0f}"/>'
    gh = 26 * u
    c += f'<rect x="0" y="{guarnicion:.0f}" width="{W}" height="{gh:.0f}" fill="#f2efe8" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    for k in range(int(W / (120 * u)) + 1):
        c += f'<rect x="{k * 120 * u:.0f}" y="{guarnicion:.0f}" width="{60 * u:.0f}" height="{gh:.0f}" fill="#f2c94c"/>'
    c += f'<path d="M0 {guarnicion + gh:.0f} L{W} {guarnicion + gh:.0f}" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    c += f'<rect x="0" y="{guarnicion + gh:.0f}" width="{W}" height="{H - guarnicion - gh:.0f}" fill="#7d7f86"/>'
    sy = guarnicion + gh + (H - guarnicion - gh) * .55
    for k in range(int(W / (260 * u)) + 1):
        c += f'<rect x="{k * 260 * u + 30 * u:.0f}" y="{sy:.0f}" width="{140 * u:.0f}" height="{14 * u:.0f}" fill="#f4f1e8" opacity=".85"/>'
    c += f'<ellipse cx="{W * .62:.0f}" cy="{guarnicion + gh + (H - guarnicion - gh) * .3:.0f}" rx="{70 * u:.0f}" ry="{14 * u:.0f}" fill="#55575e" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


open(f'{OUT}/calle-de-frente-vertical.svg', 'w').write(calle(1080, 1920, 760, 860, 1500, 1640))
open(f'{OUT}/calle-de-frente-horizontal.svg', 'w').write(calle(1920, 1080, 330, 380, 830, 930))
