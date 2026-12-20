"""Fondo «Pradera soleada»: cielo con rayos de sol, nubes y lomitas de pasto.
Uso: python3 pradera.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]


def pradera(W, H, sol, nubes, lomas):
    r = random.Random(3)
    u = min(W, H) / 1080
    sx, sy = sol
    c = ('<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fbde8"/>'
         '<stop offset="1" stop-color="#c9ecfa"/></linearGradient>'
         '<radialGradient id="brillo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/>'
         '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="pasto1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd14f"/><stop offset="1" stop-color="#5fb236"/></linearGradient>'
         '<linearGradient id="pasto2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6cc03a"/><stop offset="1" stop-color="#3f9a25"/></linearGradient>'
         '</defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    # rayos de sol que salen de arriba
    R = math.hypot(W, H) * 1.2
    n = 22
    for k in range(n):
        a0 = math.pi * k / n
        a1 = a0 + math.pi / n
        if k % 2:
            continue
        c += (f'<path d="M{sx:.0f} {sy:.0f} L{sx + R * math.cos(a0):.0f} {sy + R * math.sin(a0):.0f} '
              f'L{sx + R * math.cos(a1):.0f} {sy + R * math.sin(a1):.0f} Z" fill="#ffffff" opacity=".18"/>')
    c += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{420 * u:.0f}" fill="url(#brillo)"/>'
    # nubes esponjosas
    for nx, ny, ns in nubes:
        s = ns * u
        bolas = ((0, 0, 1), (.85, .1, .8), (-.85, .12, .78), (.4, -.45, .82), (-.4, -.38, .7), (1.5, .25, .55), (-1.5, .28, .5))
        c += ''.join(f'<circle cx="{nx + dx * 90 * s:.0f}" cy="{ny + dy * 90 * s + 8 * u:.0f}" r="{90 * s * rr:.0f}" fill="#b8d9e8"/>' for dx, dy, rr in bolas)
        c += ''.join(f'<circle cx="{nx + dx * 90 * s:.0f}" cy="{ny + dy * 90 * s:.0f}" r="{90 * s * rr:.0f}" fill="#ffffff"/>' for dx, dy, rr in bolas)
    # lomitas de pasto (atrás claritas, adelante más verdes)
    y1, y2 = lomas
    c += f'<path d="M0 {y1:.0f} Q{W * .3:.0f} {y1 - 70 * u:.0f} {W * .6:.0f} {y1 - 10 * u:.0f} T{W} {y1 - 40 * u:.0f} L{W} {H} L0 {H} Z" fill="#a9dd72"/>'
    c += f'<path d="M0 {y2:.0f} Q{W * .45:.0f} {y2 - 90 * u:.0f} {W:.0f} {y2 - 20 * u:.0f} L{W} {H} L0 {H} Z" fill="url(#pasto1)"/>'
    c += f'<path d="M0 {y2 + 30 * u:.0f} Q{W * .45:.0f} {y2 - 60 * u:.0f} {W:.0f} {y2 + 10 * u:.0f}" fill="none" stroke="#c4ef8e" stroke-width="{6 * u:.0f}" opacity=".7"/>'
    y3 = y2 + (H - y2) * .45
    c += f'<path d="M0 {y3 + 40 * u:.0f} Q{W * .6:.0f} {y3 - 50 * u:.0f} {W:.0f} {y3 + 10 * u:.0f} L{W} {H} L0 {H} Z" fill="url(#pasto2)"/>'
    # matitas de pasto y florecitas
    for _ in range(int(60 * W / 1080)):
        x, y = r.uniform(0, W), r.uniform(y2 + 20 * u, H)
        h = r.uniform(14, 26) * u
        col = '#4c9e2c' if y > y3 else '#5fb236'
        c += f'<path d="M{x - 8 * u:.0f} {y:.0f} L{x - 4 * u:.0f} {y - h:.0f} L{x:.0f} {y:.0f} L{x + 4 * u:.0f} {y - h * 1.2:.0f} L{x + 8 * u:.0f} {y:.0f}" fill="none" stroke="{col}" stroke-width="{3.5 * u:.0f}" stroke-linejoin="round"/>'
    for _ in range(int(14 * W / 1080)):
        x, y = r.uniform(0, W), r.uniform(y2 + 40 * u, H - 20 * u)
        col = r.choice(['#ffffff', '#ffe14d', '#ff9ec7'])
        c += ''.join(f'<circle cx="{x + 7 * u * math.cos(a):.0f}" cy="{y + 7 * u * math.sin(a):.0f}" r="{6 * u:.0f}" fill="{col}"/>' for a in (0, 1.26, 2.51, 3.77, 5.03))
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{5 * u:.0f}" fill="#f2a516"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


open(f'{OUT}/pradera-vertical.svg', 'w').write(pradera(1080, 1920, (540, -80), [(260, 170, 1.0), (850, 120, .85), (620, 360, .7)], (1180, 1320)))
open(f'{OUT}/pradera-horizontal.svg', 'w').write(pradera(1920, 1080, (960, -120), [(300, 120, .9), (1000, 90, .8), (1650, 170, .9)], (640, 760)))
