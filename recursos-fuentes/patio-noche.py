"""Fondo «Patio de noche»: pared de la casa con ventana iluminada, barda de block al fondo, luna y piso de cemento.
Uso: python3 patio-noche.py <carpeta>  → patio-noche-{vertical,horizontal}.svg y patio-noche-barda-vertical.svg
(la barda sola, del tamaño del fondo, para tapar a un personaje que se asoma por detrás)."""
import sys, random
OUT = sys.argv[1]
O = '#1d2140'


def lerp(a, b, t):
    return a + (b - a) * t


def patio(W, H, L, solo_barda=False):
    r = random.Random(7)
    u = min(W, H) / 1080
    cx = L['esquina']                      # x de la esquina donde la pared de la casa toca la barda
    tl, tr, bl, br = L['techo0'], L['techo1'], L['piso0'], L['piso1']   # y de la pared: arriba/abajo, izq/esquina
    bt, bb = L['barda'], L['suelo']        # barda: arriba y abajo
    top = lambda x: lerp(tl, tr, x / cx)
    bot = lambda x: lerp(bl, br, x / cx)
    c = ('<defs>'
         '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1440"/><stop offset="1" stop-color="#2c3f86"/></linearGradient>'
         '<radialGradient id="halo"><stop offset="0" stop-color="#fff7d6" stop-opacity=".55"/><stop offset="1" stop-color="#fff7d6" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="piso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6281"/><stop offset="1" stop-color="#7c84a3"/></linearGradient>'
         '<radialGradient id="luzpiso" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".75"/><stop offset="1" stop-color="#ffcf6b" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="vidrio" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a3"/><stop offset="1" stop-color="#ffb84a"/></linearGradient>'
         '<linearGradient id="pared" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9c7b0"/><stop offset="1" stop-color="#b9a993"/></linearGradient>'
         '</defs>')
    barda = ''
    # barda de block: tapa arriba y blocks
    bh = bb - bt
    barda += f'<rect x="{cx - 4 * u:.0f}" y="{bt:.0f}" width="{W - cx + 8 * u:.0f}" height="{bh:.0f}" fill="#a9a6b4" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    filas = 5
    for f in range(filas):
        y0 = bt + bh * .14 + (bh * .86) * f / filas
        barda += f'<path d="M{cx:.0f} {y0:.0f} L{W} {y0:.0f}" stroke="#87849a" stroke-width="{3 * u:.0f}"/>'
        bw = 92 * u
        off = (bw / 2) * (f % 2)
        x = cx + off
        while x < W:
            barda += f'<path d="M{x:.0f} {y0:.0f} L{x:.0f} {y0 + (bh * .86) / filas:.0f}" stroke="#87849a" stroke-width="{3 * u:.0f}"/>'
            x += bw
    barda += f'<rect x="{cx - 4 * u:.0f}" y="{bt - 6 * u:.0f}" width="{W - cx + 8 * u:.0f}" height="{bh * .14 + 6 * u:.0f}" fill="#c4c1cd" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    barda += f'<rect x="{cx - 4 * u:.0f}" y="{bb - 8 * u:.0f}" width="{W - cx + 8 * u:.0f}" height="{8 * u:.0f}" fill="#000" opacity=".18"/>'
    if solo_barda:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{barda}</svg>'

    c += f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    for _ in range(int(90 * W * H / (1080 * 1920))):
        x, y = r.uniform(0, W), r.uniform(0, bt * .9)
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.2, 3.2) * u:.1f}" fill="#ffffff" opacity="{r.uniform(.4, .95):.2f}"/>'
    mx, my, mr = L['luna']
    c += f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="{mr * 3:.0f}" fill="url(#halo)"/>'
    c += f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="{mr:.0f}" fill="#fdf6dc" stroke="#e8dcae" stroke-width="{4 * u:.0f}"/>'
    for dx, dy, rr in ((-.3, -.2, .18), (.25, .1, .22), (-.05, .35, .14), (.35, -.35, .1)):
        c += f'<circle cx="{mx + dx * mr:.0f}" cy="{my + dy * mr:.0f}" r="{rr * mr:.0f}" fill="#e9dfb8"/>'
    # nubes oscuras
    for nx, ny in L['nubes']:
        c += ''.join(f'<ellipse cx="{nx + dx * u:.0f}" cy="{ny + dy * u:.0f}" rx="{rx * u:.0f}" ry="{ry * u:.0f}" fill="#24357a"/>'
                     for dx, dy, rx, ry in ((0, 0, 130, 34), (70, -22, 80, 34), (-60, -14, 70, 28)))
    # casas del fondo con ventanitas prendidas, árboles y cables
    x = cx - 60 * u
    while x < W:
        w = r.uniform(170, 260) * u
        h = r.uniform(.6, 1.2) * (bt - L['horizonte'])
        y0 = bt - h - 30 * u
        col = r.choice(['#2e3866', '#36406f', '#3b3a6b', '#5a3446'])
        c += f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{bt - y0 + 10:.0f}" fill="{col}" stroke="#151935" stroke-width="{3 * u:.0f}"/>'
        c += f'<rect x="{x - 6 * u:.0f}" y="{y0 - 10 * u:.0f}" width="{w + 12 * u:.0f}" height="{12 * u:.0f}" fill="#23294f"/>'
        for k in range(r.randint(1, 3)):
            wx = x + w * r.uniform(.12, .7)
            on = r.random() < .65
            c += f'<rect x="{wx:.0f}" y="{y0 + h * .3:.0f}" width="{28 * u:.0f}" height="{30 * u:.0f}" fill="{"#ffd36b" if on else "#1b2147"}" opacity="{.95 if on else 1}"/>'
        x += w + r.uniform(0, 40) * u
    for tx in L['arboles']:
        for dx, dy, rr in ((0, 0, 70), (-55, 30, 55), (55, 30, 55), (0, 50, 60)):
            c += f'<circle cx="{tx + dx * u:.0f}" cy="{bt - 90 * u + dy * u:.0f}" r="{rr * u:.0f}" fill="#1f4a3c"/>'
    px = L['poste']
    c += f'<rect x="{px - 7 * u:.0f}" y="{L["horizonte"] - 60 * u:.0f}" width="{14 * u:.0f}" height="{bt - L["horizonte"] + 60 * u:.0f}" fill="#3a3f5c"/>'
    for k in range(3):
        y0 = L['horizonte'] - 50 * u + k * 14 * u
        c += f'<path d="M{cx:.0f} {y0 + 70 * u:.0f} Q{(cx + px) / 2:.0f} {y0 + 110 * u:.0f} {px:.0f} {y0:.0f} Q{(px + W) / 2:.0f} {y0 + 60 * u:.0f} {W + 10} {y0 + 20 * u:.0f}" fill="none" stroke="#151935" stroke-width="{2.5 * u:.0f}"/>'
    c += barda
    # piso de cemento con grietas y la luz de la ventana
    c += f'<path d="M0 {bl:.0f} L{cx:.0f} {br:.0f} L{cx:.0f} {bb:.0f} L{W} {bb:.0f} L{W} {H} L0 {H} Z" fill="url(#piso)"/>'
    for _ in range(9):
        x0, y0 = r.uniform(0, W), r.uniform(bb + 40 * u, H)
        d = f'M{x0:.0f} {y0:.0f}'
        for k in range(4):
            x0 += r.uniform(-90, 90) * u
            y0 += r.uniform(-30, 30) * u
            d += f' L{x0:.0f} {y0:.0f}'
        c += f'<path d="{d}" fill="none" stroke="#4b526f" stroke-width="{2.5 * u:.0f}" opacity=".7"/>'
    # pared de la casa (en perspectiva) con alero de madera y tejas
    c += f'<path d="M0 {tl:.0f} L{cx:.0f} {tr:.0f} L{cx:.0f} {br:.0f} L0 {bl:.0f} Z" fill="url(#pared)" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    c += f'<path d="M0 {bl - 30 * u:.0f} L{cx:.0f} {br - 22 * u:.0f} L{cx:.0f} {br:.0f} L0 {bl:.0f} Z" fill="#9c8d7a" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    ae = 46 * u
    c += f'<path d="M0 {tl - ae:.0f} L{cx + 30 * u:.0f} {tr - ae * .6:.0f} L{cx + 30 * u:.0f} {tr + 6 * u:.0f} L0 {tl + 10 * u:.0f} Z" fill="#7a4a2c" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    for k in range(9):
        t = k / 8
        x = t * (cx + 30 * u)
        c += f'<path d="M{x:.0f} {lerp(tl - ae, tr - ae * .6, t):.0f} L{x:.0f} {lerp(tl + 10 * u, tr + 6 * u, t):.0f}" stroke="#5c3520" stroke-width="{4 * u:.0f}"/>'
    te = 70 * u
    c += f'<path d="M0 {tl - ae - te:.0f} L{cx + 40 * u:.0f} {tr - ae * .6 - te * .55:.0f} L{cx + 30 * u:.0f} {tr - ae * .6:.0f} L0 {tl - ae:.0f} Z" fill="#8f4d3a" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    for k in range(1, 4):
        t = k / 4
        c += f'<path d="M0 {tl - ae - te * t:.0f} L{cx + 30 * u + 10 * u * t:.0f} {tr - ae * .6 - te * .55 * t:.0f}" stroke="#6e3828" stroke-width="{3 * u:.0f}"/>'
    # ventana iluminada con cortinas azules
    x0, x1 = L['ventana']
    q = lambda x, f: lerp(top(x), bot(x), f)
    f0, f1 = .2, .62
    marco = f'M{x0:.0f} {q(x0, f0):.0f} L{x1:.0f} {q(x1, f0):.0f} L{x1:.0f} {q(x1, f1):.0f} L{x0:.0f} {q(x0, f1):.0f} Z'
    c += f'<path d="{marco}" fill="#f4efe6" stroke="{O}" stroke-width="{6 * u:.0f}"/>'
    m = 16 * u
    ix0, ix1 = x0 + m, x1 - m
    vid = f'M{ix0:.0f} {q(ix0, f0) + m:.0f} L{ix1:.0f} {q(ix1, f0) + m:.0f} L{ix1:.0f} {q(ix1, f1) - m:.0f} L{ix0:.0f} {q(ix0, f1) - m:.0f} Z'
    c += f'<path d="{vid}" fill="url(#vidrio)" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    mid = (ix0 + ix1) / 2
    c += f'<path d="M{mid:.0f} {q(mid, f0) + m:.0f} L{mid:.0f} {q(mid, f1) - m:.0f}" stroke="#f4efe6" stroke-width="{10 * u:.0f}"/>'
    for a, b in ((ix0, lerp(ix0, mid, .45)), (ix1, lerp(ix1, mid, .45))):
        ya0, yb0 = q(a, f0) + m, q(b, f0) + m
        ya1, yb1 = q(a, f1) - m, q(b, f1) - m
        c += (f'<path d="M{a:.0f} {ya0:.0f} L{b:.0f} {yb0:.0f} Q{lerp(a, b, .3):.0f} {(yb0 + yb1) / 2:.0f} {lerp(a, b, .55):.0f} {yb1:.0f} '
              f'L{a:.0f} {ya1:.0f} Z" fill="#3f6fd1" stroke="{O}" stroke-width="{4 * u:.0f}"/>')
        for k in (.3, .6):
            c += f'<path d="M{lerp(a, b, k):.0f} {lerp(ya0, yb0, k):.0f} L{lerp(a, b, k * .7):.0f} {lerp(ya1, yb1, k * .7):.0f}" stroke="#2c52a8" stroke-width="{3 * u:.0f}"/>'
    c += f'<path d="M{x0 - 8 * u:.0f} {q(x0, f1) + 4 * u:.0f} L{x1 + 8 * u:.0f} {q(x1, f1) + 4 * u:.0f} L{x1 + 8 * u:.0f} {q(x1, f1) + 18 * u:.0f} L{x0 - 8 * u:.0f} {q(x0, f1) + 20 * u:.0f} Z" fill="#e8e2d6" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    # luz de la ventana sobre la pared y el piso
    c += f'<ellipse cx="{(x0 + x1) / 2:.0f}" cy="{q((x0 + x1) / 2, .42):.0f}" rx="{(x1 - x0) * .9:.0f}" ry="{(x1 - x0) * .7:.0f}" fill="url(#halo)" opacity=".5"/>'
    lx = (x0 + x1) / 2 + 60 * u
    c += f'<ellipse cx="{lx:.0f}" cy="{bl + 60 * u:.0f}" rx="{(x1 - x0) * 1.25:.0f}" ry="{(x1 - x0) * .42:.0f}" fill="url(#luzpiso)"/>'
    # lamparita en la pared
    lpx = cx * .86
    lpy = q(lpx, .14)
    c += f'<circle cx="{lpx:.0f}" cy="{lpy + 14 * u:.0f}" r="{60 * u:.0f}" fill="url(#halo)"/>'
    c += f'<rect x="{lpx - 12 * u:.0f}" y="{lpy:.0f}" width="{24 * u:.0f}" height="{30 * u:.0f}" rx="{5 * u:.0f}" fill="#ffe9a3" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    # macetita junto a la esquina
    mx2, my2 = cx - 70 * u, br - 8 * u
    c += f'<path d="M{mx2 - 34 * u:.0f} {my2 - 60 * u:.0f} L{mx2 + 34 * u:.0f} {my2 - 60 * u:.0f} L{mx2 + 24 * u:.0f} {my2:.0f} L{mx2 - 24 * u:.0f} {my2:.0f} Z" fill="#c8693f" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    for dx, a in ((-18, -20), (0, 0), (18, 20)):
        c += f'<ellipse cx="{mx2 + dx * u:.0f}" cy="{my2 - 96 * u:.0f}" rx="{16 * u:.0f}" ry="{40 * u:.0f}" transform="rotate({a} {mx2 + dx * u:.0f} {my2 - 60 * u:.0f})" fill="#3f8a4f" stroke="{O}" stroke-width="{3.5 * u:.0f}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


V = dict(esquina=440, techo0=330, techo1=600, piso0=1250, piso1=1080, barda=880, suelo=1080, horizonte=720,
         luna=(840, 210, 62), nubes=[(180, 130), (760, 360), (420, 520)], arboles=[560, 1010], poste=900, ventana=(40, 360))
Hz = dict(esquina=720, techo0=110, techo1=330, piso0=1040, piso1=760, barda=560, suelo=760, horizonte=360,
          luna=(1620, 140, 58), nubes=[(300, 70), (1200, 160), (1780, 300)], arboles=[900, 1500], poste=1350, ventana=(80, 580))
open(f'{OUT}/patio-noche-vertical.svg', 'w').write(patio(1080, 1920, V))
open(f'{OUT}/patio-noche-horizontal.svg', 'w').write(patio(1920, 1080, Hz))
open(f'{OUT}/patio-noche-barda-vertical.svg', 'w').write(patio(1080, 1920, V, solo_barda=True))
