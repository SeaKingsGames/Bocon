"""Fondo «Oficina» (vertical/horizontal) e imagen «Escritorio de oficina (va enfrente)».
Uso: python3 oficina.py <carpeta>"""
import sys, random
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def R(x, y, w, h, fill, sw=0, rx=0, op=1):
    s = f' stroke="{O}" stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}"{s} opacity="{op}"/>'


def T(x, y, txt, size, col, peso=800):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial, Helvetica, sans-serif" font-weight="{peso}" font-size="{size:.0f}" fill="{col}" text-anchor="middle">{txt}</text>'


def oficina(W, H, L):
    u, piso = L['u'], L['piso']
    rnd = random.Random(4)
    c = R(0, 0, W, H, '#dfe7ee')
    for x in L['luces']:
        c += R(x - 120 * u, 30 * u, 240 * u, 30 * u, '#fbfdff', 5 * u, 6)
    # ventanal con la ciudad
    vx, vy, vw, vh = L['ventana']
    c += R(vx - 14 * u, vy - 14 * u, vw + 28 * u, vh + 28 * u, '#5d6b7a', 6 * u, 6)
    c += f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="#9fd0f0"/>'
    c += f'<rect x="{vx}" y="{vy + vh * .55:.0f}" width="{vw}" height="{vh * .45:.0f}" fill="#c4e4f6"/>'
    x = vx
    while x < vx + vw:
        bw = rnd.uniform(60, 130) * u
        bh = rnd.uniform(.25, .75) * vh
        col = rnd.choice(['#6f8fb0', '#7fa0bf', '#5f7fa0', '#8aa9c6'])
        c += R(x, vy + vh - bh, min(bw, vx + vw - x), bh, col, 0)
        for yy in range(int(vy + vh - bh + 18 * u), int(vy + vh - 10 * u), int(32 * u)):
            for xx in range(int(x + 12 * u), int(min(x + bw, vx + vw) - 14 * u), int(26 * u)):
                c += R(xx, yy, 12 * u, 16 * u, '#e9f5fd', 0, 2, .75)
        x += bw + rnd.uniform(4, 16) * u
    for k in range(1, 3):
        xx = vx + vw * k / 3
        c += f'<path d="M{xx:.0f} {vy} V{vy + vh}" stroke="#5d6b7a" stroke-width="{12 * u}"/>'
    c += f'<path d="M{vx} {vy + vh * .5:.0f} H{vx + vw}" stroke="#5d6b7a" stroke-width="{10 * u}"/>'
    c += R(vx - 30 * u, vy + vh + 8 * u, vw + 60 * u, 22 * u, '#c9d2dc', 5 * u, 4)
    # cuadro de «empleado del mes»
    fx, fy = L['cuadro']
    c += R(fx, fy, 230 * u, 170 * u, '#c9962c', 6 * u, 6)
    c += R(fx + 16 * u, fy + 16 * u, 198 * u, 138 * u, '#fffaf0', 4 * u, 4)
    c += T(fx + 115 * u, fy + 52 * u, 'EMPLEADO', 30 * u, '#24406b')
    c += T(fx + 115 * u, fy + 86 * u, 'DEL MES', 30 * u, '#24406b')
    c += f'<path d="M{fx + 115 * u:.0f} {fy + 100 * u:.0f} l10 22 24 3 -18 16 5 24 -21 -12 -21 12 5 -24 -18 -16 24 -3 z" fill="#f3c64b" stroke="{O}" stroke-width="{3 * u}" transform="scale(1)"/>'
    # piso alfombrado
    c += R(-5, piso, W + 10, H - piso + 5, '#8d96a3', 5 * u)
    for k in range(0, W, int(40 * u)):
        c += f'<path d="M{k} {piso + 6 * u:.0f} V{H}" stroke="#848d9a" stroke-width="{3 * u}"/>'
    c += R(-5, piso - 16 * u, W + 10, 20 * u, '#b9c3ce', 4 * u)
    # archivero
    ax, aw = L['archivero']
    ah = 420 * u
    c += R(ax, piso - ah, aw, ah, '#a7b0bb', 6 * u, 6)
    for k in range(3):
        y = piso - ah + 20 * u + k * 130 * u
        c += R(ax + 16 * u, y, aw - 32 * u, 112 * u, '#b8c0ca', 4 * u, 4)
        c += R(ax + aw / 2 - 30 * u, y + 40 * u, 60 * u, 16 * u, '#6b7480', 3 * u, 6)
    c += R(ax + 20 * u, piso - ah - 60 * u, 120 * u, 60 * u, '#f2e6c4', 4 * u, 3)
    c += R(ax + 30 * u, piso - ah - 80 * u, 110 * u, 24 * u, '#e8d8a8', 4 * u, 3)
    # planta
    px = L['planta']
    for dx, dy, rot in [(-50, -230, -25), (0, -270, 0), (50, -230, 25), (-70, -160, -50), (70, -160, 50), (0, -190, 8)]:
        c += f'<ellipse cx="{px + dx * u:.0f}" cy="{piso + dy * u:.0f}" rx="{26 * u:.0f}" ry="{80 * u:.0f}" fill="#4f9a5e" stroke="{O}" stroke-width="{4 * u}" transform="rotate({rot} {px + dx * u:.0f} {piso + dy * u:.0f})"/>'
    c += f'<path d="M{px - 70 * u:.0f} {piso - 120 * u:.0f} L{px + 70 * u:.0f} {piso - 120 * u:.0f} L{px + 55 * u:.0f} {piso} L{px - 55 * u:.0f} {piso} Z" fill="#e9ecef" stroke="{O}" stroke-width="{5 * u}" stroke-linejoin="round"/>'
    return svg(W, H, c)


def escritorio():
    w, h = 900, 300
    c = ''
    # monitor visto por detrás (a un lado) y papeles
    c += R(600, -150, 250, 170, '#2f343d', 6, 12)
    c += R(700, 20, 50, 40, '#3b414b', 5)
    c += R(660, 52, 130, 16, '#3b414b', 5, 6)
    for k in range(4):
        c += R(70 + k * 3, 30 - k * 9, 190, 30, '#fbfbf7', 4, 2)
    # taza «#1 PAPÁ»
    c += R(330, -40, 90, 100, '#ffffff', 6, 12)
    c += f'<path d="M420 -20 Q470 -10 462 20 Q456 44 420 40" fill="none" stroke="{O}" stroke-width="16"/>'
    c += f'<path d="M420 -20 Q470 -10 462 20 Q456 44 420 40" fill="none" stroke="#ffffff" stroke-width="7"/>'
    c += T(375, 6, '#1', 30, '#d62828', 900)
    c += T(375, 40, 'PAPÁ', 24, '#d62828', 900)
    # escritorio
    c += R(-10, 50, w + 20, 46, '#c79a6b', 6, 8)
    c += R(10, 90, w - 20, h - 90, '#a8794e', 6, 6)
    c += R(40, 120, 260, h - 150, '#b98a5c', 5, 6)
    c += R(150, 150, 60, 14, '#6b4a2e', 3, 6)
    c += R(600, 120, 260, h - 150, '#b98a5c', 5, 6)
    c += R(690, 150, 60, 14, '#6b4a2e', 3, 6)
    c += f'<path d="M20 70 H{w - 30}" stroke="#e0bb8f" stroke-width="8" stroke-linecap="round"/>'
    pad = 50
    borde = f'<g transform="translate({pad} {150 + pad})">{c}</g>'
    return svg(w + 2 * pad, h + 150 + 2 * pad, borde)


V = dict(u=1.0, piso=1420, luces=[270, 810], ventana=(110, 250, 860, 760), cuadro=(80, 1060),
         archivero=(840, 200), planta=(470, None))
V['planta'] = 470
Hh = dict(u=.75, piso=860, luces=[480, 1440], ventana=(420, 120, 1080, 520), cuadro=(110, 260),
          archivero=(1640, 220), planta=(1540, None))
Hh['planta'] = 1520
open(f'{OUT}/oficina-vertical.svg', 'w').write(oficina(1080, 1920, V))
open(f'{OUT}/oficina-horizontal.svg', 'w').write(oficina(1920, 1080, Hh))
open(f'{OUT}/escritorio-de-oficina.svg', 'w').write(escritorio())
