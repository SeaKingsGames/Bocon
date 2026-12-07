"""Fondo «Banco (cajas)» vertical/horizontal y la imagen «Mostrador de banco» (va enfrente de los personajes).
Uso: python3 banco.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{c}</svg>'


def R(x, y, w, h, fill, sw=0, rx=0, op=1):
    st = f' stroke="{O}" stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}"{st} opacity="{op}"/>'


def T(x, y, txt, size, col, peso=800, anchor='middle'):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial, Helvetica, sans-serif" font-weight="{peso}" font-size="{size:.0f}" fill="{col}" text-anchor="{anchor}">{txt}</text>'


def fondo(W, H, L):
    u = L['u']
    piso = L['piso']
    c = R(0, 0, W, H, '#d7ebe6')
    # luces del techo
    for x in L['luces']:
        c += R(x - 110 * u, 40 * u, 220 * u, 26 * u, '#fdfbe9', 5 * u, 8)
        c += f'<path d="M{x - 150 * u:.0f} {66 * u:.0f} L{x + 150 * u:.0f} {66 * u:.0f} L{x + 260 * u:.0f} {360 * u:.0f} L{x - 260 * u:.0f} {360 * u:.0f} Z" fill="#fffbe0" opacity=".35"/>'
    c += R(0, L['moldura'], W, 18 * u, '#b9d6cf', 4 * u)
    # lambrín
    c += R(-5, L['lambrin'], W + 10, piso - L['lambrin'], '#9cc4bc', 5 * u)
    for x in range(0, W, int(150 * u)):
        c += R(x + 22 * u, L['lambrin'] + 30 * u, 106 * u, piso - L['lambrin'] - 60 * u, '#8fb8b0', 3 * u, 6)
    # piso de mosaico
    c += R(-5, piso, W + 10, H - piso + 5, '#e9ecef', 5 * u)
    t = 120 * u
    fila = 0
    y = piso
    while y < H:
        x = -(fila % 2) * t / 2
        while x < W:
            if (int((x + t) / t) + fila) % 2:
                c += R(x, y, t, t * .55, '#d3d9e0')
            x += t
        y += t * .55
        fila += 1
    c += f'<path d="M0 {piso} H{W}" stroke="{O}" stroke-width="{5 * u}"/>'
    # reloj
    rx_, ry_, rr = L['reloj']
    c += f'<circle cx="{rx_}" cy="{ry_}" r="{rr}" fill="#fff" stroke="{O}" stroke-width="{6 * u}"/>'
    c += f'<path d="M{rx_} {ry_} L{rx_} {ry_ - rr * .62} M{rx_} {ry_} L{rx_ + rr * .45} {ry_ + rr * .15}" stroke="{O}" stroke-width="{6 * u}" stroke-linecap="round"/>'
    # cartel de créditos
    px, py, pw, ph = L['cartel']
    c += R(px, py, pw, ph, '#fff7d6', 5 * u, 10)
    c += R(px, py, pw, ph * .22, '#e8574a', 5 * u, 10)
    c += T(px + pw / 2, py + ph * .155, '¡CRÉDITOS', pw * .13, '#fff')
    c += T(px + pw / 2, py + ph * .36, 'FÁCILES!*', pw * .16, '#24406b')
    # cochinito
    cx, cy, s = px + pw / 2, py + ph * .62, pw * .0042
    c += f'<ellipse cx="{cx}" cy="{cy}" rx="{70 * s * 100 / 100:.0f}" ry="{50 * s:.0f}" fill="#ff9fb8" stroke="{O}" stroke-width="{4 * u}"/>'
    c += f'<circle cx="{cx + 62 * s:.0f}" cy="{cy - 4 * s:.0f}" r="{18 * s:.0f}" fill="#ff8aa8" stroke="{O}" stroke-width="{3 * u}"/>'
    c += f'<circle cx="{cx + 30 * s:.0f}" cy="{cy - 18 * s:.0f}" r="{5 * s:.0f}" fill="{O}"/>'
    c += R(cx - 20 * s, cy - 52 * s, 34 * s, 8 * s, O, 0, 3)
    for dx in (-40, -10, 25, 50):
        c += R(cx + dx * s - 6 * s, cy + 40 * s, 12 * s, 22 * s, '#ff9fb8', 3 * u, 3)
    c += T(px + pw / 2, py + ph * .93, '*no tan fáciles', pw * .065, '#6b6b6b', 600)
    # planta
    mx, my = L['planta']
    for dx, dy, rot in [(-40, -170, -25), (0, -200, 0), (40, -170, 25), (-55, -110, -45), (55, -110, 45)]:
        c += f'<ellipse cx="{mx + dx * u:.0f}" cy="{my + dy * u:.0f}" rx="{20 * u:.0f}" ry="{60 * u:.0f}" fill="#5aa86a" stroke="{O}" stroke-width="{4 * u}" transform="rotate({rot} {mx + dx * u:.0f} {my + dy * u:.0f})"/>'
    c += f'<path d="M{mx - 55 * u:.0f} {my - 90 * u:.0f} L{mx + 55 * u:.0f} {my - 90 * u:.0f} L{mx + 42 * u:.0f} {my} L{mx - 42 * u:.0f} {my} Z" fill="#e7e2da" stroke="{O}" stroke-width="{5 * u}" stroke-linejoin="round"/>'
    # zona de cajas
    bx = L['caja_x']
    top = L['caja_top']
    c += R(bx, top + 90 * u, W - bx + 10, piso - top - 90 * u, '#a8744c', 5 * u)
    for x in range(int(bx + 40 * u), W, int(70 * u)):
        c += f'<path d="M{x} {top + 100 * u:.0f} V{piso}" stroke="#93633e" stroke-width="{5 * u}"/>'
    c += R(bx - 20 * u, top, W - bx + 40 * u, 100 * u, '#24406b', 5 * u)
    c += T(bx + (W - bx) / 2, top + 72 * u, 'CAJAS', 64 * u, '#fff')
    # turnero
    tx, ty = L['turnero']
    c += R(tx, ty, 170 * u, 90 * u, '#1b1d24', 5 * u, 8)
    c += T(tx + 85 * u, ty + 64 * u, 'A-023', 46 * u, '#ff4d3d', 700)
    # letrero caja 1
    lx, ly = L['letrero']
    c += f'<path d="M{lx + 40 * u:.0f} {top + 100 * u:.0f} V{ly} M{lx + 160 * u:.0f} {top + 100 * u:.0f} V{ly}" stroke="#555" stroke-width="{3 * u}"/>'
    c += R(lx, ly, 200 * u, 70 * u, '#fff', 5 * u, 8)
    c += T(lx + 100 * u, ly + 50 * u, 'CAJA 1', 42 * u, '#24406b')
    # puerta de «solo personal»
    dx, dy, dw = L['puerta']
    c += R(dx - 10 * u, dy - 10 * u, dw + 20 * u, piso - dy + 10 * u, '#5b3c28', 5 * u)
    c += R(dx, dy, dw, piso - dy, '#7a5236', 4 * u)
    c += R(dx + dw * .2, dy + 50 * u, dw * .6, 110 * u, '#cfe6f2', 4 * u, 4)
    c += R(dx + dw * .08, dy + 196 * u, dw * .84, 64 * u, '#fff', 3 * u, 4)
    c += T(dx + dw / 2, dy + 222 * u, 'SOLO', 20 * u, '#c0392b')
    c += T(dx + dw / 2, dy + 248 * u, 'PERSONAL', 20 * u, '#c0392b')
    c += f'<circle cx="{dx + dw * .82:.0f}" cy="{dy + (piso - dy) * .55:.0f}" r="{9 * u:.0f}" fill="#e3c25a" stroke="{O}" stroke-width="{3 * u}"/>'
    # postes de la fila
    for (sx, sy) in L['postes']:
        c += R(sx - 9 * u, sy - 190 * u, 18 * u, 190 * u, '#c9ced6', 4 * u, 6)
        c += f'<ellipse cx="{sx}" cy="{sy}" rx="{40 * u:.0f}" ry="{12 * u:.0f}" fill="#9aa2ad" stroke="{O}" stroke-width="{4 * u}"/>'
        c += f'<circle cx="{sx}" cy="{sy - 196 * u:.0f}" r="{14 * u:.0f}" fill="#d8dde3" stroke="{O}" stroke-width="{4 * u}"/>'
    (a, b) = L['postes'][:2]
    c += f'<path d="M{a[0]} {a[1] - 175 * u:.0f} Q{(a[0] + b[0]) / 2} {a[1] - 120 * u:.0f} {b[0]} {b[1] - 175 * u:.0f}" fill="none" stroke="#c0392b" stroke-width="{12 * u}" stroke-linecap="round"/>'
    return svg(W, H, c)


def mostrador(w, h):
    """Mostrador suelto (imagen con fondo transparente)."""
    c = ''
    c += R(0, 50, w, h - 60, '#8a5a3a', 6, 6)                           # frente
    for i in range(4):
        pw = (w - 100) / 4
        c += R(30 + i * (pw + 13), 120, pw, h - 170, '#7a4e31', 5, 8)
    c += R(0, 82, w, 26, '#24406b', 0)
    c += R(0, h - 26, w, 20, '#5e3c26', 5, 4)
    c += R(-14, 0, w + 28, 58, '#efe9dd', 6, 10)                       # cubierta
    c += f'<path d="M20 20 H{w - 40}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
    # timbre
    c += f'<ellipse cx="{w * .22:.0f}" cy="6" rx="34" ry="10" fill="#6b6f78" stroke="{O}" stroke-width="5"/>'
    c += f'<path d="M{w * .22 - 26:.0f} 4 Q{w * .22:.0f} -40 {w * .22 + 26:.0f} 4 Z" fill="#f1c84b" stroke="{O}" stroke-width="5"/>'
    c += f'<circle cx="{w * .22:.0f}" cy="-38" r="6" fill="#6b6f78" stroke="{O}" stroke-width="4"/>'
    pad = 60
    body = f'<g transform="translate({pad} {pad})">{c}</g>'
    return svg(w + 2 * pad, h + 2 * pad, body)


VERT = dict(u=1.0, piso=1380, moldura=130, lambrin=980, luces=[270, 810], reloj=(210, 330, 70),
            cartel=(70, 520, 300, 400), planta=(150, 1390), caja_x=430, caja_top=470, turnero=(470, 640),
            letrero=(680, 700), puerta=(870, 820, 160), postes=[(110, 1560), (370, 1560)])
HORI = dict(u=.85, piso=820, moldura=70, lambrin=560, luces=[480, 1440], reloj=(420, 190, 58),
            cartel=(80, 250, 250, 330), planta=(650, 830), caja_x=900, caja_top=160, turnero=(960, 310),
            letrero=(1250, 330), puerta=(1680, 370, 150), postes=[(380, 1000), (700, 1000)])
open(f'{OUT}/banco-vertical.svg', 'w').write(fondo(1080, 1920, VERT))
open(f'{OUT}/banco-horizontal.svg', 'w').write(fondo(1920, 1080, HORI))
open(f'{OUT}/mostrador-de-banco.svg', 'w').write(mostrador(700, 280))
