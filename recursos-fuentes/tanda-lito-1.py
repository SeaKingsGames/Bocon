"""Recursos de la tanda 1 de Lito: lámpara mágica, humo mágico azul y los fondos Templo y Puertas del cielo.
Uso: python3 tanda-lito-1.py <carpeta>  → escribe los SVG."""
import sys, math, random
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, cuerpo, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{cuerpo}</svg>'


def estrellita(cx, cy, r, col='#fff6c8', op=1):
    k = r * .28
    return (f'<path d="M{cx} {cy-r} Q{cx+k} {cy-k} {cx+r} {cy} Q{cx+k} {cy+k} {cx} {cy+r} Q{cx-k} {cy+k} {cx-r} {cy} Q{cx-k} {cy-k} {cx} {cy-r} Z" '
            f'fill="{col}" opacity="{op}"/>')


# ---------- lámpara mágica (estampita) ----------
def lampara():
    piezas = [
        ('path', 'M222 288 C150 292 112 250 62 204 C52 196 40 206 48 216 C92 282 150 326 232 320 Z'),       # pico
        ('ellipse', 'cx="352" cy="300" rx="152" ry="58"'),                                                   # cuerpo
        ('path', 'M240 282 C250 220 454 220 464 282 Z'),                                                     # domo
        ('ellipse', 'cx="352" cy="236" rx="62" ry="16"'),                                                    # tapa
        ('circle', 'cx="352" cy="208" r="17"'),                                                              # perilla
        ('path', 'M322 352 L382 352 L392 386 L312 386 Z'),                                                   # cuello
        ('ellipse', 'cx="352" cy="392" rx="96" ry="22"'),                                                    # base
    ]
    def capa(fill, stroke, sw):
        s = ''
        for tag, a in piezas:
            if tag == 'path':
                s += f'<path d="{a}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            else:
                s += f'<{tag} {a} fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        return s
    asa = 'M492 272 C590 236 610 344 500 334'
    c = ''
    c += f'<path d="{asa}" fill="none" stroke="#fff" stroke-width="70" stroke-linecap="round"/>' + capa('#fff', '#fff', 44)
    c += f'<path d="{asa}" fill="none" stroke="{O}" stroke-width="34" stroke-linecap="round"/>'
    c += f'<path d="{asa}" fill="none" stroke="#e9b23a" stroke-width="20" stroke-linecap="round"/>'
    c += capa('#f2c14e', O, 8)
    c += '<path d="M206 312 C260 350 444 350 498 312 C470 352 236 352 206 312 Z" fill="#c98a1b" opacity=".55"/>'
    c += f'<path d="M212 296 C280 316 424 316 492 296" fill="none" stroke="#b97a14" stroke-width="7"/>'
    c += f'<circle cx="352" cy="300" r="20" fill="#e2463f" stroke="{O}" stroke-width="6"/><circle cx="346" cy="294" r="6" fill="#fff" opacity=".8"/>'
    c += '<path d="M262 262 C290 240 330 236 352 236" fill="none" stroke="#fff6d6" stroke-width="9" stroke-linecap="round" opacity=".85"/>'
    c += '<path d="M96 226 C120 252 150 270 190 280" fill="none" stroke="#fff6d6" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
    c += '<ellipse cx="320" cy="388" rx="36" ry="6" fill="#fff6d6" opacity=".6"/>'
    c += estrellita(560, 170, 34) + estrellita(608, 230, 18) + estrellita(120, 130, 22)
    return svg(680, 460, c)


# ---------- humo mágico azul (estampita) ----------
def humo():
    bolas = [(300, 210, 120), (190, 260, 95), (410, 260, 100), (250, 140, 85), (360, 130, 90), (300, 320, 95),
             (160, 340, 60), (440, 345, 62)]
    cola = 'M262 380 C230 470 330 500 300 560 C280 610 330 640 316 690 L296 690 C300 650 250 610 268 560 C290 500 200 470 238 380 Z'
    c = ''
    c += f'<path d="{cola}" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
    c += ''.join(f'<circle cx="{x}" cy="{y}" r="{r+20}" fill="#fff"/>' for x, y, r in bolas)
    c += f'<path d="{cola}" fill="#5bb8f5" stroke="#2c6fb0" stroke-width="7" stroke-linejoin="round"/>'
    c += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7fd0ff" stroke="#2c6fb0" stroke-width="7"/>' for x, y, r in bolas)
    c += ''.join(f'<circle cx="{x}" cy="{y}" r="{r-7}" fill="#7fd0ff"/>' for x, y, r in bolas)
    c += ''.join(f'<circle cx="{x-r*.25:.0f}" cy="{y-r*.3:.0f}" r="{r*.45:.0f}" fill="#c9f0ff" opacity=".75"/>' for x, y, r in bolas)
    c += '<path d="M200 250 C230 220 270 230 290 255 M330 200 C350 175 390 180 400 205" fill="none" stroke="#3f8fd6" stroke-width="8" stroke-linecap="round" opacity=".6"/>'
    c += estrellita(140, 120, 30) + estrellita(470, 150, 24) + estrellita(480, 420, 20, '#ffe98a') + estrellita(110, 430, 18, '#ffe98a') + estrellita(300, 60, 22)
    return svg(600, 720, c)


# ---------- fondo: templo místico ----------
def templo(W, H, win, altar_y, pasos, piso, cols, faroles, velas):
    rnd = random.Random(5)
    d = ('<linearGradient id="muro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b2f2a"/><stop offset=".55" stop-color="#a8513a"/><stop offset="1" stop-color="#c9774a"/></linearGradient>'
         '<radialGradient id="sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d0"/><stop offset=".55" stop-color="#ffd27a"/><stop offset="1" stop-color="#f08a3c"/></radialGradient>'
         '<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe3a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe3a0" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="rayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".45"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></linearGradient>')
    s = f'<rect width="{W}" height="{H}" fill="url(#muro)"/>'
    cx, cy, r = win
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*1.9:.0f}" fill="url(#halo)"/>'
    s += f'<path d="M{cx-r*.7:.0f} {cy} L{cx+r*.7:.0f} {cy} L{cx+r*1.6:.0f} {piso} L{cx-r*1.6:.0f} {piso} Z" fill="url(#rayo)"/>'
    # ventana redonda con mandala
    s += f'<circle cx="{cx}" cy="{cy}" r="{r+34}" fill="#d9a531" stroke="{O}" stroke-width="9"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sol)" stroke="{O}" stroke-width="7"/>'
    for k in range(12):
        a = k * math.pi / 6
        px, py = cx + r * .62 * math.cos(a), cy + r * .62 * math.sin(a)
        s += f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r*.3:.0f}" ry="{r*.13:.0f}" transform="rotate({k*30} {px:.0f} {py:.0f})" fill="#ffb347" stroke="#c4602a" stroke-width="5" opacity=".85"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*.3:.0f}" fill="#fff2c2" stroke="#c4602a" stroke-width="6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*.14:.0f}" fill="#ffd27a"/>'
    # columnas rojas con capitel dorado
    for x in cols:
        s += f'<rect x="{x-46}" y="0" width="92" height="{piso}" fill="#b8402f" stroke="{O}" stroke-width="8"/>'
        s += f'<rect x="{x-46}" y="0" width="26" height="{piso}" fill="#8f2e22" opacity=".6"/>'
        s += f'<rect x="{x-62}" y="{piso-40}" width="124" height="44" rx="6" fill="#d9a531" stroke="{O}" stroke-width="7"/>'
        for yy in (int(H * .18), int(H * .2)):
            s += f'<rect x="{x-56}" y="{yy}" width="112" height="16" rx="4" fill="#d9a531" stroke="{O}" stroke-width="6"/>'
    # faroles colgando
    for (fx, fy) in faroles:
        s += f'<path d="M{fx} 0 V{fy-50}" stroke="{O}" stroke-width="5"/>'
        s += f'<circle cx="{fx}" cy="{fy}" r="90" fill="url(#halo)"/>'
        s += f'<rect x="{fx-36}" y="{fy-50}" width="72" height="100" rx="30" fill="#e2463f" stroke="{O}" stroke-width="7"/>'
        s += f'<path d="M{fx-36} {fy} H{fx+36} M{fx} {fy-50} V{fy+50}" stroke="#ffd27a" stroke-width="5" opacity=".8"/>'
        s += f'<rect x="{fx-22}" y="{fy-62}" width="44" height="14" rx="4" fill="#d9a531" stroke="{O}" stroke-width="5"/>'
        s += f'<rect x="{fx-22}" y="{fy+48}" width="44" height="14" rx="4" fill="#d9a531" stroke="{O}" stroke-width="5"/>'
    # piso de madera
    s += f'<rect x="0" y="{piso}" width="{W}" height="{H-piso}" fill="#7a4a30"/>'
    for y in range(piso + 60, H, 90):
        s += f'<path d="M0 {y} H{W}" stroke="#5f3823" stroke-width="5"/>'
    s += f'<path d="M0 {piso} H{W}" stroke="{O}" stroke-width="7"/>'
    s += f'<ellipse cx="{W/2}" cy="{piso+(H-piso)*.55:.0f}" rx="{W*.42:.0f}" ry="{(H-piso)*.28:.0f}" fill="#a3322b" stroke="{O}" stroke-width="7"/>'
    s += f'<ellipse cx="{W/2}" cy="{piso+(H-piso)*.55:.0f}" rx="{W*.34:.0f}" ry="{(H-piso)*.2:.0f}" fill="none" stroke="#e0b33c" stroke-width="6"/>'
    # altar de escalones (el de arriba es donde va la tortuga)
    aw0, paso_h = W * .3, (piso - altar_y) / pasos
    for i in range(pasos):
        y = altar_y + i * paso_h
        w = aw0 + i * W * .08
        s += f'<rect x="{W/2-w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{paso_h+2:.0f}" fill="{["#e7d3ad","#d9c19a","#ccb088"][i%3]}" stroke="{O}" stroke-width="7"/>'
    s += f'<rect x="{W/2-aw0*.42:.0f}" y="{altar_y-22}" width="{aw0*.84:.0f}" height="26" rx="10" fill="#d9a531" stroke="{O}" stroke-width="7"/>'
    s += f'<ellipse cx="{W/2}" cy="{altar_y-24}" rx="{aw0*.32:.0f}" ry="20" fill="#7b4fb5" stroke="{O}" stroke-width="6"/>'
    # velas en los escalones
    for (vx, vy, vh) in velas:
        s += f'<circle cx="{vx}" cy="{vy-vh-14}" r="46" fill="url(#halo)"/>'
        s += f'<rect x="{vx-14}" y="{vy-vh}" width="28" height="{vh}" rx="5" fill="#fff6e0" stroke="{O}" stroke-width="5"/>'
        s += f'<path d="M{vx} {vy-vh-34} C{vx+11} {vy-vh-18} {vx+8} {vy-vh-4} {vx} {vy-vh-3} C{vx-8} {vy-vh-4} {vx-11} {vy-vh-18} {vx} {vy-vh-34} Z" fill="#ffb43b" stroke="{O}" stroke-width="4"/>'
    # polvo de luz
    for _ in range(26):
        x, y = rnd.random() * W, rnd.random() * piso
        s += estrellita(round(x), round(y), round(5 + rnd.random() * 10), '#fff2c2', round(.35 + rnd.random() * .5, 2))
    return svg(W, H, s, d)


# ---------- fondo: puertas del cielo ----------
def nube(cx, cy, w, col='#ffffff', sombra='#d7e6f7'):
    h = w * .32
    bolas = [(-.32, .1, .26), (-.12, -.12, .32), (.14, -.08, .3), (.34, .1, .24), (0, .14, .3)]
    s = ''.join(f'<circle cx="{cx+dx*w:.0f}" cy="{cy+dy*w:.0f}" r="{r*w:.0f}" fill="{sombra}"/>' for dx, dy, r in bolas)
    s += ''.join(f'<circle cx="{cx+dx*w:.0f}" cy="{cy+dy*w-w*.04:.0f}" r="{r*w*.92:.0f}" fill="{col}"/>' for dx, dy, r in bolas)
    return s


def cielo(W, H, rej, suelo):
    rnd = random.Random(9)
    d = ('<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d8ff"/><stop offset=".55" stop-color="#ffe6f2"/><stop offset="1" stop-color="#fff4d8"/></linearGradient>'
         '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7cf" stop-opacity=".95"/><stop offset=".6" stop-color="#ffe59a" stop-opacity=".45"/><stop offset="1" stop-color="#ffe59a" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="oro" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e3a92f"/><stop offset=".5" stop-color="#ffd66b"/><stop offset="1" stop-color="#e3a92f"/></linearGradient>')
    s = f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    x0, y0, x1, y1 = rej
    gw = x1 - x0
    s += f'<ellipse cx="{(x0+x1)/2}" cy="{(y0+y1)/2}" rx="{gw*.95:.0f}" ry="{(y1-y0)*.8:.0f}" fill="url(#glow)"/>'
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * .22
        s += f'<path d="M{(x0+x1)/2} {y0+40} L{(x0+x1)/2+math.cos(a-.05)*W*1.2:.0f} {y0+40+math.sin(a-.05)*W*1.2:.0f} L{(x0+x1)/2+math.cos(a+.05)*W*1.2:.0f} {y0+40+math.sin(a+.05)*W*1.2:.0f} Z" fill="#fff6c8" opacity=".25"/>'
    m = min(W, H)
    for (nx, ny, nw) in [(.12, .12, .2), (.85, .18, .24), (.3, .3, .16), (.75, .34, .14)]:
        s += nube(nx * W, ny * H, nw * m)
    # columnas y arco dorado
    cw = gw * .11
    for x in (x0 - cw, x1):
        s += f'<rect x="{x:.0f}" y="{y0+gw*.18:.0f}" width="{cw:.0f}" height="{y1-y0-gw*.18:.0f}" fill="url(#oro)" stroke="{O}" stroke-width="8"/>'
        s += f'<rect x="{x-cw*.2:.0f}" y="{y0+gw*.14:.0f}" width="{cw*1.4:.0f}" height="{cw*.5:.0f}" rx="8" fill="#ffd66b" stroke="{O}" stroke-width="7"/>'
        s += f'<circle cx="{x+cw/2:.0f}" cy="{y0+gw*.06:.0f}" r="{cw*.42:.0f}" fill="#ffe9a8" stroke="{O}" stroke-width="7"/>'
    s += f'<path d="M{x0-cw:.0f} {y0+gw*.2:.0f} Q{(x0+x1)/2} {y0-gw*.42:.0f} {x1+cw:.0f} {y0+gw*.2:.0f}" fill="none" stroke="{O}" stroke-width="{cw*.55+8:.0f}"/>'
    s += f'<path d="M{x0-cw:.0f} {y0+gw*.2:.0f} Q{(x0+x1)/2} {y0-gw*.42:.0f} {x1+cw:.0f} {y0+gw*.2:.0f}" fill="none" stroke="#ffd66b" stroke-width="{cw*.55:.0f}"/>'
    # rejas (dos hojas) con remates de espiral
    mid = (x0 + x1) / 2
    for (a, b) in ((x0, mid), (mid, x1)):
        n = 6
        for i in range(n + 1):
            x = a + (b - a) * i / n
            top = y0 + gw * .16 - (math.sin(math.pi * (x - x0) / gw) * gw * .14)
            s += f'<path d="M{x:.0f} {y1} V{top:.0f}" stroke="{O}" stroke-width="16" stroke-linecap="round"/>'
            s += f'<path d="M{x:.0f} {y1} V{top:.0f}" stroke="#ffd66b" stroke-width="8" stroke-linecap="round"/>'
            s += f'<circle cx="{x:.0f}" cy="{top-12:.0f}" r="11" fill="#ffd66b" stroke="{O}" stroke-width="5"/>'
        for yy in (y0 + gw * .3, (y0 + y1) / 2 + gw * .08, y1 - gw * .12):
            s += f'<path d="M{a:.0f} {yy:.0f} H{b:.0f}" stroke="{O}" stroke-width="18"/><path d="M{a:.0f} {yy:.0f} H{b:.0f}" stroke="#ffd66b" stroke-width="9"/>'
        cxx = (a + b) / 2
        s += f'<path d="M{cxx-gw*.12:.0f} {(y0+y1)/2-gw*.02:.0f} c0 -{gw*.1:.0f} {gw*.12:.0f} -{gw*.1:.0f} {gw*.12:.0f} 0 c0 -{gw*.1:.0f} {gw*.12:.0f} -{gw*.1:.0f} {gw*.12:.0f} 0" fill="none" stroke="{O}" stroke-width="14"/>'
        s += f'<path d="M{cxx-gw*.12:.0f} {(y0+y1)/2-gw*.02:.0f} c0 -{gw*.1:.0f} {gw*.12:.0f} -{gw*.1:.0f} {gw*.12:.0f} 0 c0 -{gw*.1:.0f} {gw*.12:.0f} -{gw*.1:.0f} {gw*.12:.0f} 0" fill="none" stroke="#ffd66b" stroke-width="7"/>'
    # piso de nubes
    s += f'<rect x="0" y="{suelo+60}" width="{W}" height="{H-suelo}" fill="#f4f8ff"/>'
    for i in range(-1, int(W / (m / 6)) + 2):
        s += nube(i * m / 6 + rnd.random() * 40, suelo + 20 + rnd.random() * 30, m * .32)
    for i in range(-1, int(W / (m / 4.5)) + 2):
        s += nube(i * m / 4.5 + 60, suelo + (H - suelo) * .45 + rnd.random() * 30, min(m * .38, (H - suelo) * 1.1))
    for i in range(-1, int(W / (m / 3.5)) + 2):
        s += nube(i * m / 3.5 + 20, H - (H - suelo) * .12, min(m * .45, (H - suelo) * 1.2))
    for _ in range(18):
        s += estrellita(round(rnd.random() * W), round(rnd.random() * suelo * .9), round(6 + rnd.random() * 10), '#fffbe6', .8)
    return svg(W, H, s, d)


open(f'{OUT}/lampara-magica.svg', 'w').write(lampara())
open(f'{OUT}/humo-magico-azul.svg', 'w').write(humo())
open(f'{OUT}/templo-vertical.svg', 'w').write(templo(
    1080, 1920, (540, 560, 290), 1120, 3, 1460, (90, 990), [(250, 330), (830, 330)],
    [(330, 1235, 70), (750, 1235, 70), (270, 1350, 90), (810, 1350, 90), (220, 1455, 110), (860, 1455, 110)]))
open(f'{OUT}/templo-horizontal.svg', 'w').write(templo(
    1920, 1080, (960, 330, 230), 600, 3, 860, (260, 1660), [(520, 200), (1400, 200)],
    [(700, 673, 60), (1220, 673, 60), (620, 766, 70), (1300, 766, 70), (540, 860, 80), (1380, 860, 80)]))
open(f'{OUT}/puertas-del-cielo-vertical.svg', 'w').write(cielo(1080, 1920, (300, 560, 780, 1330), 1260))
open(f'{OUT}/puertas-del-cielo-horizontal.svg', 'w').write(cielo(1920, 1080, (760, 190, 1160, 800), 800))
print('ok')
