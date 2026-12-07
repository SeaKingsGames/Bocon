"""Recursos del video «Corte comercial»: fondo «Salón de gala» (vertical/horizontal) e imágenes
«Charola de chocolates dorados», «Exhibidor de cartón», «Costal de café», «Jarrito de barro» y «Palanqueta».
Uso: python3 comerciales.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{c}</svg>'


def R(x, y, w, h, fill, sw=0, rx=0, op=1, st=O):
    s = f' stroke="{st}" stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}"{s} opacity="{op}"/>'


ORO, ORO2, ORO3 = '#f3c64b', '#c9962c', '#fff1b0'
GRAD = ('<radialGradient id="bola" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff3b8"/><stop offset=".45" stop-color="#f0c04a"/>'
        '<stop offset="1" stop-color="#a8761c"/></radialGradient>'
        '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2c4" stop-opacity=".7"/><stop offset="1" stop-color="#fff2c4" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a1424"/><stop offset="1" stop-color="#6e2236"/></linearGradient>'
        '<linearGradient id="cortina" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8e1b2c"/><stop offset=".5" stop-color="#c4283f"/><stop offset="1" stop-color="#8e1b2c"/></linearGradient>')


def bola(cx, cy, r):
    """Chocolate envuelto en papel dorado (con su capacillo café)."""
    c = f'<path d="M{cx - r * .82:.0f} {cy + r * .35:.0f} L{cx + r * .82:.0f} {cy + r * .35:.0f} L{cx + r * .62:.0f} {cy + r * .98:.0f} L{cx - r * .62:.0f} {cy + r * .98:.0f} Z" fill="#7a4a24" stroke="{O}" stroke-width="{r * .1:.1f}" stroke-linejoin="round"/>'
    c += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="url(#bola)" stroke="{O}" stroke-width="{r * .1:.1f}"/>'
    for k in range(3):
        a = -2.4 + k * .9
        c += f'<path d="M{cx:.0f} {cy:.0f} L{cx + r * .9 * math.cos(a):.0f} {cy + r * .9 * math.sin(a):.0f}" stroke="#c9962c" stroke-width="{r * .07:.1f}" opacity=".7"/>'
    c += f'<ellipse cx="{cx - r * .35:.0f}" cy="{cy - r * .38:.0f}" rx="{r * .22:.0f}" ry="{r * .13:.0f}" fill="#fff" opacity=".85"/>'
    return c


# ---------- fondo: salón de gala ----------
def salon(W, H, u, piso, col, araña_y, espejo):
    rnd = random.Random(3)
    c = f'<rect width="{W}" height="{H}" fill="url(#pared)"/>'
    # tapiz damasco
    for y in range(40, piso, int(120 * u)):
        for x in range(0 if (y // int(120 * u)) % 2 else int(60 * u), W, int(120 * u)):
            c += f'<path d="M{x} {y - 26 * u:.0f} L{x + 20 * u:.0f} {y} L{x} {y + 26 * u:.0f} L{x - 20 * u:.0f} {y} Z" fill="{ORO}" opacity=".13"/>'
    # espejo dorado al centro
    ex, ey, ew, eh = espejo
    c += f'<ellipse cx="{ex}" cy="{ey}" rx="{ew / 2 + 26 * u:.0f}" ry="{eh / 2 + 26 * u:.0f}" fill="{ORO2}" stroke="{O}" stroke-width="{6 * u}"/>'
    c += f'<ellipse cx="{ex}" cy="{ey}" rx="{ew / 2 + 12 * u:.0f}" ry="{eh / 2 + 12 * u:.0f}" fill="{ORO}" stroke="{O}" stroke-width="{4 * u}"/>'
    c += f'<ellipse cx="{ex}" cy="{ey}" rx="{ew / 2:.0f}" ry="{eh / 2:.0f}" fill="#a9c6d6" stroke="{O}" stroke-width="{4 * u}"/>'
    c += f'<path d="M{ex - ew * .25:.0f} {ey - eh * .2:.0f} L{ex - ew * .05:.0f} {ey - eh * .38:.0f} M{ex - ew * .28:.0f} {ey - eh * .05:.0f} L{ex + ew * .02:.0f} {ey - eh * .3:.0f}" stroke="#fff" stroke-width="{10 * u}" stroke-linecap="round" opacity=".6"/>'
    # piso de mármol a cuadros
    c += R(-5, piso, W + 10, H - piso + 5, '#efe6d4', 5 * u)
    t = 130 * u
    fila, y = 0, piso
    while y < H:
        x = -(fila % 2) * t
        while x < W:
            c += R(x, y, t, t * .5, '#2b2230')
            x += 2 * t
        y += t * .5
        fila += 1
    c += R(-5, piso - 22 * u, W + 10, 26 * u, ORO2, 5 * u)
    # columnas doradas
    for cx in col:
        c += R(cx - 55 * u, 230 * u, 110 * u, piso - 250 * u, '#f6e7c1', 5 * u)
        for k in range(-2, 3):
            c += f'<path d="M{cx + k * 20 * u:.0f} {260 * u:.0f} V{piso - 40 * u:.0f}" stroke="#d9c08a" stroke-width="{6 * u}"/>'
        c += R(cx - 75 * u, 190 * u, 150 * u, 50 * u, ORO, 5 * u, 8)
        c += R(cx - 75 * u, piso - 60 * u, 150 * u, 45 * u, ORO, 5 * u, 8)
    # cortinas
    for lado in (0, 1):
        x0 = 0 if lado == 0 else W
        s = 1 if lado == 0 else -1
        c += f'<path d="M{x0} 0 L{x0 + s * 330 * u:.0f} 0 Q{x0 + s * 180 * u:.0f} {H * .3:.0f} {x0 + s * 120 * u:.0f} {H * .48:.0f} Q{x0 + s * 90 * u:.0f} {H * .62:.0f} {x0 + s * 130 * u:.0f} {piso:.0f} L{x0} {piso} Z" fill="url(#cortina)" stroke="{O}" stroke-width="{6 * u}" stroke-linejoin="round"/>'
        c += f'<path d="M{x0 + s * 80 * u:.0f} 20 Q{x0 + s * 120 * u:.0f} {H * .25:.0f} {x0 + s * 100 * u:.0f} {H * .46:.0f}" fill="none" stroke="#7a1626" stroke-width="{8 * u}"/>'
        tx, ty = x0 + s * 120 * u, H * .48
        c += f'<path d="M{tx - 50 * u:.0f} {ty} Q{tx:.0f} {ty - 20 * u:.0f} {tx + 50 * u:.0f} {ty}" fill="none" stroke="{ORO}" stroke-width="{16 * u}" stroke-linecap="round"/>'
        c += f'<path d="M{tx:.0f} {ty:.0f} L{tx - 18 * u:.0f} {ty + 70 * u:.0f} L{tx + 18 * u:.0f} {ty + 70 * u:.0f} Z" fill="{ORO}" stroke="{O}" stroke-width="{4 * u}"/>'
    c += f'<path d="M0 0 H{W} V{60 * u:.0f} Q{W * .75:.0f} {130 * u:.0f} {W / 2:.0f} {60 * u:.0f} Q{W * .25:.0f} {130 * u:.0f} 0 {60 * u:.0f} Z" fill="url(#cortina)" stroke="{O}" stroke-width="{6 * u}"/>'
    # candil
    ax, ay = W / 2, araña_y
    c += f'<circle cx="{ax}" cy="{ay + 40 * u:.0f}" r="{300 * u:.0f}" fill="url(#glow)"/>'
    c += f'<path d="M{ax} 60 V{ay - 40 * u:.0f}" stroke="{ORO2}" stroke-width="{8 * u}"/>'
    c += f'<ellipse cx="{ax}" cy="{ay + 30 * u:.0f}" rx="{170 * u:.0f}" ry="{40 * u:.0f}" fill="none" stroke="{ORO}" stroke-width="{14 * u}"/>'
    c += f'<path d="M{ax - 170 * u:.0f} {ay + 30 * u:.0f} Q{ax:.0f} {ay + 130 * u:.0f} {ax + 170 * u:.0f} {ay + 30 * u:.0f}" fill="none" stroke="{ORO2}" stroke-width="{10 * u}"/>'
    c += f'<circle cx="{ax}" cy="{ay - 20 * u:.0f}" r="{36 * u:.0f}" fill="{ORO}" stroke="{O}" stroke-width="{5 * u}"/>'
    for k in range(7):
        x = ax - 150 * u + k * 50 * u
        c += R(x - 9 * u, ay - 40 * u, 18 * u, 50 * u, '#fffaf0', 3 * u, 3)
        c += f'<path d="M{x:.0f} {ay - 42 * u:.0f} q{-9 * u:.0f} {-18 * u:.0f} 0 {-34 * u:.0f} q{9 * u:.0f} {16 * u:.0f} 0 {34 * u:.0f}" fill="#ffcf4a" stroke="{O}" stroke-width="{2.5 * u}"/>'
        c += f'<path d="M{x:.0f} {ay + 60 * u:.0f} l{-10 * u:.0f} {24 * u:.0f} l{10 * u:.0f} {24 * u:.0f} l{10 * u:.0f} {-24 * u:.0f} z" fill="#dff3ff" stroke="{O}" stroke-width="{2.5 * u}"/>'
    # destellos
    for _ in range(14):
        x, y = rnd.uniform(.08, .92) * W, rnd.uniform(.05, .55) * H
        r = rnd.uniform(7, 14) * u
        c += f'<path d="M{x:.0f} {y - r:.0f} Q{x + r * .2:.0f} {y - r * .2:.0f} {x + r:.0f} {y:.0f} Q{x + r * .2:.0f} {y + r * .2:.0f} {x:.0f} {y + r:.0f} Q{x - r * .2:.0f} {y + r * .2:.0f} {x - r:.0f} {y:.0f} Q{x - r * .2:.0f} {y - r * .2:.0f} {x:.0f} {y - r:.0f} Z" fill="{ORO3}" opacity=".75"/>'
    return svg(W, H, c, GRAD)


# ---------- imágenes (estampita con borde blanco) ----------
def estampa(w, h, cuerpo, borde):
    return svg(w, h, f'<g>{borde}</g>{cuerpo}', GRAD)


def charola():
    c = '<ellipse cx="300" cy="300" rx="260" ry="62" fill="#fff" stroke="#fff" stroke-width="40"/>'
    for n, y in [(4, 262), (3, 196), (2, 130), (1, 64)]:
        for k in range(n):
            c += f'<circle cx="{300 - (n - 1) * 46 + k * 92}" cy="{y + 10}" r="68" fill="#fff"/>'
    c += f'<ellipse cx="300" cy="312" rx="258" ry="58" fill="#a9b0bb" stroke="{O}" stroke-width="7"/>'
    c += f'<ellipse cx="300" cy="298" rx="258" ry="58" fill="#dfe4ea" stroke="{O}" stroke-width="7"/>'
    c += '<ellipse cx="300" cy="298" rx="210" ry="40" fill="none" stroke="#fff" stroke-width="8" opacity=".8"/>'
    r = 46
    filas = [(4, 262), (3, 196), (2, 130), (1, 64)]
    for n, y in filas:
        x0 = 300 - (n - 1) * r
        for k in range(n):
            c += bola(x0 + k * 2 * r, y, r)
    return svg(600, 380, c, GRAD)


def exhibidor():
    CAR, CAR2 = '#c99b62', '#a87a45'
    borde = f'<path d="M60 60 L340 60 L340 640 L60 640 Z" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
    c = borde
    c += f'<path d="M80 150 L320 150 L330 640 L70 640 Z" fill="{CAR}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<path d="M60 40 L340 40 L340 160 L60 160 Z" fill="{ORO}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<path d="M80 62 H320" stroke="#fff6c8" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="M95 100 H305 M110 128 H290" stroke="{ORO2}" stroke-width="12" stroke-linecap="round"/>'
    for i, y in enumerate((290, 420, 550)):
        c += f'<path d="M72 {y} L328 {y} L318 {y + 24} L82 {y + 24} Z" fill="{CAR2}" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'
        n = 4 if i < 2 else 3
        for k in range(n):
            c += bola(115 + k * (170 / (n - 1)), y - 40, 30)
    # abolladura y cinta (sacado de la basura)
    c += f'<path d="M80 470 Q110 486 92 520" fill="none" stroke="{CAR2}" stroke-width="7" stroke-linecap="round"/>'
    c += f'<path d="M262 200 l52 26 l-6 14 l-52 -26 z" fill="#e8e0c4" stroke="{O}" stroke-width="4" opacity=".95"/>'
    return svg(400, 700, c, GRAD)


def costal():
    saco = 'M110 120 Q160 92 220 104 Q290 90 330 120 Q370 300 350 470 Q240 500 120 470 Q80 300 110 120 Z'
    c = f'<path d="{saco}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
    c += f'<ellipse cx="220" cy="118" rx="120" ry="40" fill="#fff" stroke="#fff" stroke-width="44"/>'
    c += f'<path d="{saco}" fill="#d9b98a" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    for y in range(160, 470, 26):
        c += f'<path d="M115 {y} Q220 {y + 8} 345 {y}" stroke="#c4a173" stroke-width="3" fill="none"/>'
    c += f'<ellipse cx="220" cy="118" rx="112" ry="34" fill="#6b4024" stroke="{O}" stroke-width="7"/>'
    rnd = random.Random(5)
    for _ in range(26):
        x, y = rnd.uniform(130, 310), rnd.uniform(96, 132)
        a = rnd.uniform(0, 180)
        c += f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="14" ry="10" fill="#5a3218" stroke="{O}" stroke-width="3"/><path d="M{x - 9:.0f} {y:.0f} Q{x:.0f} {y - 4:.0f} {x + 9:.0f} {y:.0f}" stroke="#2b160a" stroke-width="3" fill="none"/></g>'
    c += f'<path d="M150 230 Q220 214 290 230 L284 330 Q220 342 156 330 Z" fill="#f4e6c8" stroke="{O}" stroke-width="5"/>'
    c += (f'<g transform="translate(220 280)"><path d="M-30 0 Q0 -40 30 0 Q0 40 -30 0 Z" fill="#5fa04e" stroke="{O}" stroke-width="4"/>'
          f'<circle cx="-12" cy="22" r="11" fill="#c0392b" stroke="{O}" stroke-width="3"/><circle cx="8" cy="26" r="11" fill="#d94a3a" stroke="{O}" stroke-width="3"/></g>')
    return svg(450, 540, c)


def jarrito():
    cuerpo = 'M90 120 Q80 260 120 330 Q170 380 230 330 Q270 260 260 120 Z'
    c = f'<path d="{cuerpo}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
    c += '<path d="M255 160 Q340 170 320 250 Q300 300 248 280" fill="none" stroke="#fff" stroke-width="64"/>'
    c += f'<path d="M255 160 Q330 170 314 246 Q298 292 250 278" fill="none" stroke="{O}" stroke-width="34"/>'
    c += '<path d="M255 160 Q330 170 314 246 Q298 292 250 278" fill="none" stroke="#b9572c" stroke-width="20"/>'
    c += f'<path d="{cuerpo}" fill="#c4632f" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<ellipse cx="175" cy="120" rx="86" ry="22" fill="#3b1d0e" stroke="{O}" stroke-width="7"/>'
    c += '<ellipse cx="160" cy="116" rx="40" ry="6" fill="#7a4a24" opacity=".7"/>'
    for (x, y) in ((140, 220), (205, 240), (175, 290)):
        for k in range(5):
            a = k * 2 * math.pi / 5
            c += f'<circle cx="{x + 12 * math.cos(a):.0f}" cy="{y + 12 * math.sin(a):.0f}" r="7" fill="#fff4e0"/>'
        c += f'<circle cx="{x}" cy="{y}" r="6" fill="#f2c14e"/>'
    c += '<path d="M118 160 Q112 230 130 280" stroke="#e8935f" stroke-width="10" stroke-linecap="round" fill="none" opacity=".8"/>'
    for x in (140, 180, 220):
        c += f'<path d="M{x} 90 q-18 -24 0 -46 q18 -22 0 -44" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".85"/>'
    return svg(360, 400, c)


def palanqueta():
    c = '<rect x="40" y="60" width="440" height="160" rx="30" fill="#fff" stroke="#fff" stroke-width="40"/>'
    c += f'<rect x="40" y="60" width="440" height="160" rx="30" fill="#e0a33c" stroke="{O}" stroke-width="7"/>'
    c += '<rect x="56" y="74" width="408" height="40" rx="18" fill="#f2c369" opacity=".8"/>'
    rnd = random.Random(9)
    for _ in range(34):
        x, y = rnd.uniform(70, 450), rnd.uniform(90, 200)
        a = rnd.uniform(0, 180)
        c += f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="10" fill="#f6dcae" stroke="#8a5a2b" stroke-width="3"/><path d="M{x:.0f} {y - 9:.0f} V{y + 9:.0f}" stroke="#c99a62" stroke-width="2"/></g>'
    c += '<path d="M70 90 Q160 76 230 86" stroke="#fff6dc" stroke-width="9" stroke-linecap="round" fill="none" opacity=".8"/>'
    return svg(520, 280, c)


open(f'{OUT}/salon-de-gala-vertical.svg', 'w').write(salon(1080, 1920, 1.0, 1400, (120, 960), 300, (540, 820, 420, 600)))
open(f'{OUT}/salon-de-gala-horizontal.svg', 'w').write(salon(1920, 1080, .75, 820, (230, 1690), 170, (960, 470, 420, 420)))
open(f'{OUT}/charola-chocolates-dorados.svg', 'w').write(charola())
open(f'{OUT}/exhibidor-de-carton.svg', 'w').write(exhibidor())
open(f'{OUT}/costal-de-cafe.svg', 'w').write(costal())
open(f'{OUT}/jarrito-de-barro.svg', 'w').write(jarrito())
open(f'{OUT}/palanqueta.svg', 'w').write(palanqueta())
