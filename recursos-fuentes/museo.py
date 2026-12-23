"""Fondo «Museo con columnas» y la estatua del ajolote ilustre (normal y harta). Uso: python3 museo.py <carpeta>"""
import sys, random, math
OUT = sys.argv[1]
O = '#2f2c3a'


def estatua(harta=False):
    P, P2, P3, L = '#c9ccd3', '#a7abb6', '#868b99', '#e9ebef'
    c = ''
    st = f'stroke="{O}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    # pedestal
    c += f'<path d="M70 1120 L70 1060 L530 1060 L530 1120 Z M100 1060 L112 860 L488 860 L500 1060 Z M80 860 L80 810 L520 810 L520 860 Z" fill="{P2}" {st}/>'
    c += f'<path d="M126 1050 L136 872 L190 872 L186 1050 Z" fill="{L}" opacity=".45"/>'
    c += f'<rect x="170" y="912" width="260" height="104" rx="10" fill="#d8b04a" {st}/>'
    c += f'<text x="300" y="955" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="33" fill="{O}">AJOLOTE</text><text x="300" y="996" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="33" fill="{O}">ILUSTRE</text>'
    # cola y capa
    c += f'<path d="M190 730 Q70 760 52 690 Q110 690 150 650 Q180 620 210 640 Z" fill="{P2}" {st}/>'
    c += f'<path d="M205 520 Q120 640 140 800 Q230 770 300 800 Q400 770 470 805 Q480 640 395 520 Z" fill="{P3}" {st}/>'
    c += f'<path d="M180 640 Q170 720 176 780 M430 640 Q440 720 434 784" fill="none" stroke="{O}" stroke-width="6" opacity=".6"/>'
    # piernas y cuerpo
    for x in (238, 362):
        c += f'<path d="M{x - 40} 700 L{x - 36} 800 Q{x} 822 {x + 42} 800 L{x + 40} 700 Z" fill="{P}" {st}/>'
    c += f'<path d="M212 540 Q196 720 240 750 Q300 772 360 750 Q404 720 388 540 Z" fill="{P}" {st}/>'
    c += f'<path d="M250 600 Q242 700 268 730 Q300 742 332 730 Q358 700 350 600 Q300 570 250 600 Z" fill="{L}"/>'
    # brazo en la cintura y brazo levantado con antorcha
    c += f'<path d="M222 556 Q140 590 150 650 Q164 676 226 664" fill="none" stroke="{O}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/><path d="M222 556 Q140 590 150 650 Q164 676 226 664" fill="none" stroke="{P}" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>'
    c += '<g transform="translate(70 -96)">'
    c += f'<path d="M492 330 L518 330 L510 420 L498 420 Z" fill="{P2}" {st}/><path d="M476 300 L534 300 L522 338 L488 338 Z" fill="{P}" {st}/>'
    c += f'<path d="M505 178 Q560 236 532 298 L478 298 Q448 240 505 178 Z" fill="{L}" {st}/><path d="M505 232 Q526 262 516 292 L494 292 Q482 262 505 232 Z" fill="{P2}"/>'
    c += '</g>'
    c += f'<path d="M380 560 Q500 540 570 326" fill="none" stroke="{O}" stroke-width="58" stroke-linecap="round"/><path d="M380 560 Q500 540 570 326" fill="none" stroke="{P}" stroke-width="38" stroke-linecap="round"/>'
    # branquias
    for lado in (-1, 1):
        for a, l in ((-52, 150), (-16, 165), (18, 140)):
            g = math.radians(a)
            x0, y0 = 300 + lado * 130, 395 + 60 * math.sin(g)
            c += f'<g transform="translate({x0:.0f} {y0:.0f}) rotate({(a if lado > 0 else 180 - a)})"><path d="M0 -24 Q{l * .5:.0f} -48 {l} -8 Q{l * .92:.0f} 6 {l * .8:.0f} 6 Q{l * .74:.0f} 22 {l * .6:.0f} 14 Q{l * .5:.0f} 32 {l * .36:.0f} 20 Q{l * .2:.0f} 34 0 24 Z" fill="{P2}" {st}/></g>'
    # cabeza
    c += f'<path d="M300 268 Q470 268 478 404 Q478 530 300 532 Q122 530 122 404 Q130 268 300 268 Z" fill="{P}" {st}/>'
    c += f'<path d="M170 350 Q200 300 270 290" fill="none" stroke="{L}" stroke-width="20" stroke-linecap="round"/>'
    # corona de laurel
    for k in range(-5, 6):
        x = 300 + k * 28
        y = 282 + (k * k) * 1.7
        c += f'<ellipse cx="{x}" cy="{y:.0f}" rx="20" ry="10" transform="rotate({k * 9 - (28 if k < 0 else -28)} {x} {y:.0f})" fill="{P3}" stroke="{O}" stroke-width="6"/>'
    if harta:
        for x in (222, 378):
            c += f'<ellipse cx="{x}" cy="405" rx="37" ry="38" fill="{L}" {st}/><path d="M{x - 42} 404 Q{x} 356 {x + 42} 404 Z" fill="{P2}" {st}/><circle cx="{x + 12}" cy="418" r="13" fill="{O}"/>'
        c += f'<path d="M178 352 L262 364 M422 352 L338 364" fill="none" stroke="{O}" stroke-width="12" stroke-linecap="round"/>'
        c += f'<path d="M262 484 Q300 466 338 484" fill="none" stroke="{O}" stroke-width="11" stroke-linecap="round"/>'
        c += f'<path d="M448 300 Q480 344 456 366 Q428 372 424 344 Q428 322 448 300 Z" fill="#8fd3f5" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    else:
        for x in (222, 378):
            c += f'<ellipse cx="{x}" cy="405" rx="33" ry="38" fill="{L}" {st}/>'
        c += f'<path d="M180 350 Q216 330 256 350 M420 350 Q384 330 344 350" fill="none" stroke="{O}" stroke-width="9" stroke-linecap="round"/>'
        c += f'<path d="M258 474 Q280 494 300 474 Q320 494 342 474" fill="none" stroke="{O}" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="M150 470 l22 14 l-8 18 l20 16 M330 690 l-16 22 l14 20" fill="none" stroke="{O}" stroke-width="5" opacity=".6"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="650" height="1060" viewBox="0 70 650 1060">{c}</svg>'


def museo(W, H, piso, cols, arcos, fuente, plantas, macetas):
    u = min(W, H) / 1080
    r = random.Random(8)
    c = ('<defs><linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe3cc"/><stop offset="1" stop-color="#dcc8a6"/></linearGradient>'
         '<linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fa39b"/><stop offset="1" stop-color="#2f7d78"/></linearGradient>'
         '<linearGradient id="k" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fffaf0"/><stop offset=".6" stop-color="#efe6d6"/><stop offset="1" stop-color="#cdbfa6"/></linearGradient></defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#m)"/>'
    # tragaluz
    th = 150 * u
    c += f'<rect x="-10" y="-10" width="{W + 20}" height="{th:.0f}" fill="#9ad9f3" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    for k in range(int(W / (150 * u)) + 2):
        c += f'<path d="M{k * 150 * u:.0f} 0 L{k * 150 * u - 30 * u:.0f} {th:.0f}" stroke="#fff" stroke-width="{9 * u:.0f}"/>'
    c += f'<rect x="-10" y="{th - 14 * u:.0f}" width="{W + 20}" height="{44 * u:.0f}" fill="#c96f4a" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    # arcos con cuadros
    for ax, aw, col in arcos:
        y0, y1 = piso - 640 * u, piso - 60 * u
        c += f'<path d="M{ax - aw / 2:.0f} {y1:.0f} L{ax - aw / 2:.0f} {y0 + aw / 2:.0f} A{aw / 2:.0f} {aw / 2:.0f} 0 0 1 {ax + aw / 2:.0f} {y0 + aw / 2:.0f} L{ax + aw / 2:.0f} {y1:.0f} Z" fill="{col}" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
        fw, fh = aw * .62, 230 * u
        fy = y0 + aw * .42
        c += f'<rect x="{ax - fw / 2:.0f}" y="{fy:.0f}" width="{fw:.0f}" height="{fh:.0f}" fill="#d8b04a" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
        m = 18 * u
        c += f'<rect x="{ax - fw / 2 + m:.0f}" y="{fy + m:.0f}" width="{fw - 2 * m:.0f}" height="{fh - 2 * m:.0f}" fill="#8ecbe8" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
        c += f'<path d="M{ax - fw / 2 + m:.0f} {fy + fh - m:.0f} L{ax - fw * .12:.0f} {fy + fh * .45:.0f} L{ax + fw * .08:.0f} {fy + fh * .7:.0f} L{ax + fw * .22:.0f} {fy + fh * .52:.0f} L{ax + fw / 2 - m:.0f} {fy + fh - m:.0f} Z" fill="#6fae6a" stroke="{O}" stroke-width="{4 * u:.0f}"/><circle cx="{ax + fw * .24:.0f}" cy="{fy + fh * .28:.0f}" r="{16 * u:.0f}" fill="#ffe27a"/>'
    # zoclo y piso
    c += f'<rect x="-10" y="{piso - 60 * u:.0f}" width="{W + 20}" height="{62 * u:.0f}" fill="#b98a63" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    c += f'<rect x="-10" y="{piso:.0f}" width="{W + 20}" height="{H - piso + 20:.0f}" fill="url(#p)" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    vx, vy = W / 2, piso - 520 * u
    n = int(W / (170 * u)) * 3
    for k in range(-n, n + 1):
        x1 = vx + k * 240 * u
        t = (piso - vy) / (H - vy)
        c += f'<path d="M{vx + (x1 - vx) * t:.0f} {piso:.0f} L{x1:.0f} {H}" stroke="#7cc4bb" stroke-width="{3 * u:.0f}" opacity=".55"/>'
    y, d = piso, 34 * u
    while y < H:
        c += f'<path d="M0 {y:.0f} L{W} {y:.0f}" stroke="#7cc4bb" stroke-width="{3 * u:.0f}" opacity=".55"/>'
        y += d
        d *= 1.4
    # fuente de piedra
    fx, fy, fe = fuente
    e = fe * u
    c += f'<g transform="translate({fx:.0f} {fy:.0f}) scale({e:.3f})">'
    c += f'<path d="M-24 -70 L-14 -210 L14 -210 L24 -70 Z" fill="#c4b7a3" stroke="{O}" stroke-width="7"/><path d="M-90 -230 Q0 -160 90 -230 Z" fill="#d8ccb8" stroke="{O}" stroke-width="7"/><ellipse cx="0" cy="-230" rx="90" ry="16" fill="#8fd6ee" stroke="{O}" stroke-width="7"/>'
    c += '<path d="M0 -238 Q-6 -300 -44 -286 M0 -238 Q6 -300 44 -286 M-84 -226 Q-120 -180 -112 -96 M84 -226 Q120 -180 112 -96" fill="none" stroke="#c9f0fb" stroke-width="13" stroke-linecap="round"/>'
    c += f'<path d="M-230 -84 L-214 0 L214 0 L230 -84 Z" fill="#c9a98a" stroke="{O}" stroke-width="8"/><ellipse cx="0" cy="-84" rx="230" ry="34" fill="#6ec3e0" stroke="{O}" stroke-width="8"/>'
    for sx, sy in ((-150, -34), (-60, -22), (40, -34), (130, -24)):
        c += f'<rect x="{sx - 34}" y="{sy - 14}" width="68" height="26" rx="9" fill="#dcc4a6" stroke="{O}" stroke-width="5"/>'
    c += '</g>'
    # columnas
    for x in cols:
        cw = 78 * u
        c += f'<rect x="{x - cw / 2:.0f}" y="{th + 60 * u:.0f}" width="{cw:.0f}" height="{piso - th - 90 * u:.0f}" fill="url(#k)" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
        for k in (-.22, 0, .22):
            c += f'<path d="M{x + cw * k:.0f} {th + 100 * u:.0f} L{x + cw * k:.0f} {piso - 60 * u:.0f}" stroke="#cdbfa6" stroke-width="{5 * u:.0f}"/>'
        c += f'<rect x="{x - cw * .75:.0f}" y="{th + 30 * u:.0f}" width="{cw * 1.5:.0f}" height="{48 * u:.0f}" rx="{8 * u:.0f}" fill="#fffaf0" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
        c += f'<rect x="{x - cw * .75:.0f}" y="{piso - 34 * u:.0f}" width="{cw * 1.5:.0f}" height="{56 * u:.0f}" rx="{8 * u:.0f}" fill="#fffaf0" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    # enredaderas colgando
    for x, w, l in plantas:
        for k in range(7):
            xx = x + (k - 3) * w / 7
            ll = l * (1 - abs(k - 3) * .16) * r.uniform(.85, 1.1)
            c += f'<path d="M{xx:.0f} {th + 20 * u:.0f} q{r.uniform(-14, 14) * u:.0f} {ll / 2:.0f} 0 {ll:.0f}" fill="none" stroke="#3f8a43" stroke-width="{9 * u:.0f}" stroke-linecap="round"/>'
            for q in range(int(ll / (34 * u))):
                yy = th + 30 * u + q * 34 * u
                c += f'<ellipse cx="{xx + (13 if q % 2 else -13) * u:.0f}" cy="{yy:.0f}" rx="{15 * u:.0f}" ry="{9 * u:.0f}" fill="{"#6cc24a" if q % 2 else "#55ad45"}" stroke="{O}" stroke-width="{2.5 * u:.0f}" transform="rotate({28 if q % 2 else -28} {xx:.0f} {yy:.0f})"/>'
    for x, y, e in macetas:
        c += f'<g transform="translate({x:.0f} {y:.0f}) scale({e * u:.3f})">'
        for a in (-60, -35, -12, 12, 35, 60):
            c += f'<path d="M0 -90 Q-22 -190 0 -260 Q22 -190 0 -90 Z" transform="rotate({a} 0 -90)" fill="#4fa04a" stroke="{O}" stroke-width="6"/>'
        c += f'<path d="M-62 -100 L62 -100 L46 0 L-46 0 Z" fill="#c8693f" stroke="{O}" stroke-width="7" stroke-linejoin="round"/><rect x="-70" y="-116" width="140" height="28" rx="7" fill="#dd7d50" stroke="{O}" stroke-width="7"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


open(f'{OUT}/estatua.svg', 'w').write(estatua())
open(f'{OUT}/estatua-harta.svg', 'w').write(estatua(True))
open(f'{OUT}/museo-vertical.svg', 'w').write(museo(1080, 1920, 1240, (60, 1020), ((300, 330, '#c9b28c'), (780, 330, '#c9b28c')), (540, 1330, 1.05), ((540, 190, 330), (190, 130, 210), (900, 130, 240)), ((150, 1330, .95), (945, 1330, .95))))
open(f'{OUT}/museo-horizontal.svg', 'w').write(museo(1920, 1080, 760, (90, 700, 1220, 1830), ((395, 330, '#c9b28c'), (960, 330, '#c9b28c'), (1525, 330, '#c9b28c')), (960, 830, .95), ((960, 190, 170), (250, 130, 150), (1660, 130, 150)), ((590, 830, .8), (1330, 830, .8))))
