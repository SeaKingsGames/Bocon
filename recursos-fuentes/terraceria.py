"""Fondos «Camino de terracería» (árboles, cerco y camino de tierra) y «Rayos retro (para títulos)».
Uso: python3 terraceria.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#2b2b3a'


def terraceria(W, H, hz, cam):
    """hz = línea donde empieza el pasto; cam = donde empieza el camino de tierra."""
    r = random.Random(11)
    u = min(W, H) / 1080
    c = ('<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc6f2"/><stop offset="1" stop-color="#e3f3fb"/></linearGradient>'
         '<linearGradient id="tierra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b483"/><stop offset="1" stop-color="#b98d5c"/></linearGradient></defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    for nx, ny in ((.2, .1), (.72, .06), (.95, .2)):
        for dx, dy, rr in ((0, 0, 1), (.9, .15, .8), (-.9, .2, .75), (.4, -.4, .85)):
            c += f'<circle cx="{(W * nx + dx * 70 * u):.0f}" cy="{(hz * ny * 1.6 + 60 * u + dy * 70 * u):.0f}" r="{70 * u * rr:.0f}" fill="#fff" opacity=".95"/>'
    # cerros
    c += f'<path d="M0 {hz - 170 * u:.0f} Q{W * .2:.0f} {hz - 380 * u:.0f} {W * .45:.0f} {hz - 210 * u:.0f} T{W} {hz - 260 * u:.0f} L{W} {hz} L0 {hz} Z" fill="#9cc7b2"/>'
    c += f'<path d="M0 {hz - 90 * u:.0f} Q{W * .35:.0f} {hz - 230 * u:.0f} {W * .7:.0f} {hz - 110 * u:.0f} T{W} {hz - 150 * u:.0f} L{W} {hz} L0 {hz} Z" fill="#7fb58c"/>'
    # árboles
    n = max(4, round(W / (250 * u)))
    for k in range(n):
        x = W * (k + .5) / n + r.uniform(-40, 40) * u
        e = r.uniform(.85, 1.25) * u
        y = hz + 14 * u
        c += f'<path d="M{x - 18 * e:.0f} {y:.0f} L{x - 11 * e:.0f} {y - 220 * e:.0f} L{x + 11 * e:.0f} {y - 220 * e:.0f} L{x + 18 * e:.0f} {y:.0f} Z" fill="#7a5233" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
        bolas = ((0, -400, 105), (-95, -320, 88), (95, -320, 88), (0, -270, 100))
        v = r.choice(['#4f9f4b', '#5fae5a', '#44913f'])
        c += ''.join(f'<circle cx="{x + dx * e:.0f}" cy="{y + dy * e:.0f}" r="{rr * e + 5 * u:.0f}" fill="{O}"/>' for dx, dy, rr in bolas)
        c += ''.join(f'<circle cx="{x + dx * e:.0f}" cy="{y + dy * e:.0f}" r="{rr * e:.0f}" fill="{v}"/>' for dx, dy, rr in bolas)
        c += f'<circle cx="{x - 30 * e:.0f}" cy="{y - 430 * e:.0f}" r="{38 * e:.0f}" fill="#fff" opacity=".16"/>'
    # pasto y cerco de alambre
    c += f'<rect x="-20" y="{hz:.0f}" width="{W + 40}" height="{cam - hz + 20 * u:.0f}" fill="#7cc255" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    py = hz + (cam - hz) * .55
    for k in range(int(W / (210 * u)) + 2):
        x = k * 210 * u + 30 * u
        c += f'<rect x="{x - 9 * u:.0f}" y="{py - 130 * u:.0f}" width="{18 * u:.0f}" height="{140 * u:.0f}" rx="{5 * u:.0f}" fill="#a9794a" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    for dy in (-105, -62):
        c += f'<path d="M0 {py + dy * u:.0f} L{W} {py + dy * u:.0f}" stroke="#5a5a68" stroke-width="{4 * u:.0f}"/>'
    # camino
    c += f'<path d="M-20 {cam:.0f} Q{W * .25:.0f} {cam - 22 * u:.0f} {W * .5:.0f} {cam:.0f} T{W + 20} {cam - 6 * u:.0f} L{W + 20} {H + 20} L-20 {H + 20} Z" fill="url(#tierra)" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    for f in (.42, .74):
        y = cam + (H - cam) * f
        c += f'<path d="M0 {y:.0f} Q{W * .5:.0f} {y - 26 * u:.0f} {W} {y + 8 * u:.0f}" fill="none" stroke="#a67c4e" stroke-width="{26 * u:.0f}" opacity=".45"/>'
    for _ in range(int(26 * W / 1080)):
        x, y, e = r.uniform(0, W), r.uniform(cam + 30 * u, H), r.uniform(7, 17) * u
        c += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{e * 1.5:.0f}" ry="{e:.0f}" fill="#c9bfae" stroke="{O}" stroke-width="{3 * u:.0f}"/>'
    for _ in range(int(34 * W / 1080)):
        x, y, h = r.uniform(0, W), r.choice([r.uniform(hz + 20 * u, cam), cam + 4 * u]), r.uniform(18, 34) * u
        c += f'<path d="M{x - 10 * u:.0f} {y:.0f} L{x - 5 * u:.0f} {y - h:.0f} L{x:.0f} {y:.0f} L{x + 5 * u:.0f} {y - h * 1.2:.0f} L{x + 10 * u:.0f} {y:.0f}" fill="none" stroke="#4c9e2c" stroke-width="{4 * u:.0f}" stroke-linejoin="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


def rayos(W, H):
    """Rayos de dos colores que salen del centro, con papel picado arriba y abajo: para poner encima un título."""
    u = min(W, H) / 1080
    R = math.hypot(W, H)
    c = ('<defs><radialGradient id="v" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#3a0d3f" stop-opacity="0"/><stop offset="1" stop-color="#3a0d3f" stop-opacity=".6"/></radialGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="#ff8a3d"/>')
    n = 32
    for k in range(0, n, 2):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        c += (f'<path d="M{W / 2} {H / 2} L{W / 2 + R * math.cos(a0):.0f} {H / 2 + R * math.sin(a0):.0f} '
              f'L{W / 2 + R * math.cos(a1):.0f} {H / 2 + R * math.sin(a1):.0f} Z" fill="#ffb52e"/>')
    c += f'<rect width="{W}" height="{H}" fill="url(#v)"/>'
    cols = ['#e83e8c', '#2fb8ac', '#7a4fd0', '#f2f2f2', '#3f8fe0', '#7ac142']
    pw, ph = 216 * u, 230 * u

    def picado(y, volteado):
        s = ''
        m = int(W / pw) + 1
        for k in range(m):
            x = k * pw + (W - m * pw) / 2
            col = cols[k % len(cols)]
            d = f'M0 0 L{pw:.0f} 0 L{pw:.0f} {ph * .8:.0f}'
            for j in range(4):
                x1 = pw - pw * (j + 1) / 4
                d += f' Q{x1 + pw / 8:.0f} {ph * 1.08:.0f} {x1:.0f} {ph * .8:.0f}'
            d += ' Z'
            hoyos = ''
            fx, fy = pw / 2, ph * .44
            for a in range(6):
                hoyos += f'<ellipse cx="{fx + 38 * u * math.cos(a * math.pi / 3):.0f}" cy="{fy + 38 * u * math.sin(a * math.pi / 3):.0f}" rx="{15 * u:.0f}" ry="{15 * u:.0f}"/>'
            hoyos += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{13 * u:.0f}"/>'
            for hx in (.14, .86):
                for hy in (.2, .44, .68):
                    hoyos += f'<path d="M{pw * hx:.0f} {ph * hy - 15 * u:.0f} l{12 * u:.0f} {15 * u:.0f} l{-12 * u:.0f} {15 * u:.0f} l{-12 * u:.0f} {-15 * u:.0f} Z"/>'
            t = f'translate({x:.0f} {y:.0f})' + (' scale(1 -1)' if volteado else '')
            s += f'<g transform="{t}"><path d="{d}" fill="{col}" stroke="{O}" stroke-width="{5 * u:.0f}"/><g fill="#7a2a1c" opacity=".55">{hoyos}</g></g>'
        yy = y
        s += f'<path d="M0 {yy:.0f} L{W} {yy:.0f}" stroke="{O}" stroke-width="{10 * u:.0f}"/>'
        return s
    c += picado(70 * u, False) + picado(H - 70 * u, True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


open(f'{OUT}/terraceria-vertical.svg', 'w').write(terraceria(1080, 1920, 1060, 1320))
open(f'{OUT}/terraceria-horizontal.svg', 'w').write(terraceria(1920, 1080, 560, 730))
open(f'{OUT}/rayos-retro-vertical.svg', 'w').write(rayos(1080, 1920))
open(f'{OUT}/rayos-retro-horizontal.svg', 'w').write(rayos(1920, 1080))
