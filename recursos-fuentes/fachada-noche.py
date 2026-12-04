"""Fondos «Fachada de noche» (puerta abierta con luz / puerta cerrada y luces apagadas) y la imagen «Casita de perro».
Uso: python3 fachada-noche.py <carpeta>  → escribe los SVG."""
import sys, math, random
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, cuerpo, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{cuerpo}</svg>'


def estrellita(cx, cy, r, col='#fff6c8', op=1):
    k = r * .28
    return (f'<path d="M{cx} {cy-r} Q{cx+k} {cy-k} {cx+r} {cy} Q{cx+k} {cy+k} {cx} {cy+r} Q{cx-k} {cy+k} {cx-r} {cy} Q{cx-k} {cy-k} {cx} {cy-r} Z" '
            f'fill="{col}" opacity="{op}"/>')


def rect(x, y, w, h, fill, sw=0, rx=0, op=1, extra=''):
    st = f' stroke="{O}" stroke-width="{sw}"' if sw else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st} opacity="{op}" {extra}/>'


def fachada(W, H, L, abierta):
    """L: medidas de la composición (vertical u horizontal)."""
    u = L['u']                      # grosor base de línea
    rnd = random.Random(7)
    defs = (
        '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1433"/><stop offset="1" stop-color="#2d3a78"/></linearGradient>'
        '<linearGradient id="adentro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe7ad"/><stop offset="1" stop-color="#e9a95e"/></linearGradient>'
        '<linearGradient id="vidrioOn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#f3b866"/></linearGradient>'
        '<linearGradient id="calle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f52"/><stop offset="1" stop-color="#262a39"/></linearGradient>'
        '<radialGradient id="foco" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe6a0" stop-opacity=".75"/><stop offset=".45" stop-color="#ffcf73" stop-opacity=".28"/><stop offset="1" stop-color="#ffcf73" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="luna" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6cf" stop-opacity=".55"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></radialGradient>'
    )
    c = f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    # estrellas
    for _ in range(L['estrellas']):
        x, y = rnd.uniform(0, W), rnd.uniform(0, L['techo'] - 40)
        c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.5, 3.6) * u / 6:.1f}" fill="#fff" opacity="{rnd.uniform(.35, .9):.2f}"/>'
    for (x, y, r) in L['brillos']:
        c += estrellita(x, y, r, op=.9)
    mx, my, mr = L['luna']
    c += f'<circle cx="{mx}" cy="{my}" r="{mr * 2.6}" fill="url(#luna)"/>'
    c += f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="#fff3c4" stroke="{O}" stroke-width="{u}"/>'
    c += f'<circle cx="{mx - mr * .3}" cy="{my - mr * .2}" r="{mr * .18}" fill="#ecdca2"/><circle cx="{mx + mr * .32}" cy="{my + mr * .28}" r="{mr * .13}" fill="#ecdca2"/><circle cx="{mx + mr * .1}" cy="{my - mr * .45}" r="{mr * .08}" fill="#ecdca2"/>'
    # casas del fondo (siluetas con tinacos)
    T = L['techo']
    sil = L['silueta']
    pts = ' '.join(f'{x},{y}' for x, y in sil)
    c += f'<polygon points="0,{T} {pts} {W},{T}" fill="#1b2150"/>'
    for (x, y, w) in L['tinacosFondo']:
        c += f'<rect x="{x}" y="{y}" width="{w}" height="{w * 1.05:.0f}" rx="{w * .12:.0f}" fill="#151a40"/>'
    # poste y cables
    px, pw = L['poste']
    c += f'<path d="M{px + pw / 2} {L["posteTop"] + 30} C{W * .45} {L["posteTop"] + 160} {W * .75} {L["posteTop"] + 120} {W + 20} {L["posteTop"] + 60}" fill="none" stroke="#0b0e24" stroke-width="{u * .7}"/>'
    c += f'<path d="M{px + pw / 2} {L["posteTop"] + 70} C{W * .4} {L["posteTop"] + 230} {W * .8} {L["posteTop"] + 190} {W + 20} {L["posteTop"] + 140}" fill="none" stroke="#0b0e24" stroke-width="{u * .6}"/>'
    # fachada
    F0, F1 = T, L['banqueta']
    c += rect(-10, F0, W + 20, F1 - F0, '#c06f45', u)
    # repellado: manchitas
    for _ in range(L['manchas']):
        x, y = rnd.uniform(0, W), rnd.uniform(F0 + 80, F1 - 120)
        c += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(14, 40) * u / 6:.0f}" ry="{rnd.uniform(6, 14) * u / 6:.0f}" fill="#a95f3b" opacity=".45"/>'
    # ladrillos que se asoman
    for (bx, by, cols, rows) in L['ladrillos']:
        bw, bh = 46 * u / 6, 22 * u / 6
        g = ''
        for r in range(rows):
            off = (bw / 2) if r % 2 else 0
            for k in range(cols):
                g += rect(bx + k * bw + off, by + r * bh, bw - 4 * u / 6, bh - 4 * u / 6, '#8f4a2c', 0, 3)
        c += f'<g opacity=".8">{g}</g>'
    # pretil
    c += rect(-10, F0 - L['pretil'], W + 20, L['pretil'], '#9a5434', u)
    # tinaco y varillas
    tx, ty, tw = L['tinaco']
    c += f'<rect x="{tx}" y="{ty}" width="{tw}" height="{F0 - L["pretil"] - ty}" rx="{tw * .14:.0f}" fill="#22242c" stroke="{O}" stroke-width="{u}"/>'
    c += f'<rect x="{tx + tw * .2:.0f}" y="{ty - tw * .12:.0f}" width="{tw * .6:.0f}" height="{tw * .16:.0f}" rx="{tw * .05:.0f}" fill="#2e3039" stroke="{O}" stroke-width="{u * .8}"/>'
    for k in range(3):
        c += f'<path d="M{tx + tw * .18:.0f} {ty + tw * (.35 + k * .28):.0f} H{tx + tw * .82:.0f}" stroke="#3a3d48" stroke-width="{u * .7}"/>'
    vx = L['varillas']
    for k in range(4):
        x = vx + k * 22 * u / 6
        c += f'<path d="M{x:.0f} {F0 - L["pretil"]} L{x + (k - 1.5) * 6:.0f} {F0 - L["pretil"] - 70 * u / 6:.0f}" stroke="#4a4f5d" stroke-width="{u * .8}" stroke-linecap="round"/>'
    # poste (enfrente de la fachada)
    c += rect(px, L['posteTop'], pw, L['guarnicion'] - L['posteTop'], '#7c7f8a', u)
    c += rect(px - pw * .9, L['posteTop'] + 20, pw * 2.8, pw * .55, '#5f626c', u * .8)
    # ventana
    wx, wy, ww, wh = L['ventana']
    c += rect(wx - u * 3, wy - u * 3, ww + u * 6, wh + u * 6, '#e9d7b8', u)
    c += rect(wx, wy, ww, wh, 'url(#vidrioOn)' if abierta else '#1d2551', u * .8)
    if abierta:
        c += f'<path d="M{wx} {wy} Q{wx + ww * .18} {wy + wh * .5} {wx + ww * .08} {wy + wh} L{wx} {wy + wh} Z" fill="#d9675b" stroke="{O}" stroke-width="{u * .6}"/>'
        c += f'<path d="M{wx + ww} {wy} Q{wx + ww * .82} {wy + wh * .5} {wx + ww * .92} {wy + wh} L{wx + ww} {wy + wh} Z" fill="#d9675b" stroke="{O}" stroke-width="{u * .6}"/>'
    else:
        c += f'<path d="M{wx + ww * .12} {wy + wh * .12} L{wx + ww * .32} {wy + wh * .12} L{wx + ww * .12} {wy + wh * .4} Z" fill="#fff" opacity=".12"/>'
    for k in range(1, 5):
        x = wx + ww * k / 5
        c += f'<path d="M{x:.0f} {wy} V{wy + wh}" stroke="#1d1f27" stroke-width="{u * .9}"/>'
    c += f'<path d="M{wx} {wy + wh * .5:.0f} H{wx + ww}" stroke="#1d1f27" stroke-width="{u * .9}"/>'
    for k in range(5):
        cx = wx + ww * (k + .5) / 5
        c += f'<path d="M{cx - ww * .06:.0f} {wy + wh * .5:.0f} q{ww * .06:.0f} {-wh * .1:.0f} {ww * .12:.0f} 0" fill="none" stroke="#1d1f27" stroke-width="{u * .6}"/>'
    c += rect(wx - u * 6, wy + wh + u * 3, ww + u * 12, u * 3.4, '#d8c4a2', u * .8)
    # puerta
    dx, dy, dw, dh = L['puerta']
    c += rect(dx - u * 4, dy - u * 4, dw + u * 8, dh + u * 4, '#6b6e78', u)       # marco
    VERDE, VERDE2 = '#2f6a58', '#245246'
    if abierta:
        c += rect(dx, dy, dw, dh, 'url(#adentro)', u * .8)
        c += rect(dx, dy + dh * .82, dw, dh * .18, '#c98a55', 0)                     # piso de adentro
        c += f'<path d="M{dx} {dy + dh * .82:.0f} H{dx + dw}" stroke="#a96d3d" stroke-width="{u * .8}"/>'
        c += rect(dx + dw * .18, dy + dh * .2, dw * .34, dh * .2, '#f6e6c4', u * .6)  # cuadrito en la pared
        c += f'<path d="M{dx + dw * .22:.0f} {dy + dh * .37:.0f} l{dw * .1:.0f} {-dh * .09:.0f} l{dw * .08:.0f} {dh * .05:.0f} l{dw * .08:.0f} {dh * .04:.0f}" fill="none" stroke="#6aa67a" stroke-width="{u * .7}"/>'
        # hoja de la puerta abierta hacia adentro
        lw = dw * .2
        c += f'<path d="M{dx + dw} {dy} L{dx + dw - lw} {dy + dh * .05:.0f} L{dx + dw - lw} {dy + dh * .97:.0f} L{dx + dw} {dy + dh} Z" fill="{VERDE}" stroke="{O}" stroke-width="{u * .8}" stroke-linejoin="round"/>'
        c += f'<path d="M{dx + dw - lw * .55:.0f} {dy + dh * .1:.0f} V{dy + dh * .9:.0f}" stroke="{VERDE2}" stroke-width="{u * .8}"/>'
        # luz que sale a la banqueta
        bq = L['banqueta']
        c += f'<polygon points="{dx},{bq} {dx + dw},{bq} {dx + dw * 1.35:.0f},{L["guarnicion"]} {dx - dw * .35:.0f},{L["guarnicion"]}" fill="#ffd98a" opacity=".0"/>'
    else:
        c += rect(dx, dy, dw, dh, VERDE, u * .8)
        m = dw * .1
        for (py, ph) in [(dy + m, dh * .36), (dy + m + dh * .36 + m * .8, dh * .44)]:
            c += rect(dx + m, py, dw - 2 * m, ph, VERDE2, u * .6)
            n = 6
            for k in range(1, n):
                x = dx + m + (dw - 2 * m) * k / n
                c += f'<path d="M{x:.0f} {py:.0f} V{py + ph:.0f}" stroke="#1a3d34" stroke-width="{u * .7}"/>'
            c += f'<path d="M{dx + m:.0f} {py + ph / 2:.0f} H{dx + dw - m:.0f}" stroke="#1a3d34" stroke-width="{u * .7}"/>'
        c += f'<circle cx="{dx + dw * .82:.0f}" cy="{dy + dh * .52:.0f}" r="{u * 2.2}" fill="#d9b44a" stroke="{O}" stroke-width="{u * .6}"/>'
        c += rect(dx + dw * .79, dy + dh * .56, u * 1.4, u * 3, '#14182b', 0, 2)
    # lámpara
    lx, ly = L['lampara']
    if abierta:
        c += f'<circle cx="{lx}" cy="{ly}" r="{L["glow"]}" fill="url(#foco)"/>'
    c += f'<path d="M{lx} {ly - u * 9} V{ly - u * 4}" stroke="{O}" stroke-width="{u * .9}"/>'
    c += rect(lx - u * 5, ly - u * 12, u * 10, u * 3.5, '#2a2c35', u * .6, 3)
    c += f'<path d="M{lx - u * 4} {ly - u * 4} L{lx + u * 4} {ly - u * 4} L{lx + u * 3} {ly + u * 4} L{lx - u * 3} {ly + u * 4} Z" fill="{"#fff1b8" if abierta else "#8a8f9c"}" stroke="{O}" stroke-width="{u * .7}" stroke-linejoin="round"/>'
    c += rect(lx - u * 4, ly + u * 4, u * 8, u * 1.6, '#2a2c35', u * .6, 2)
    # número de la casa
    nx, ny = L['numero']
    c += rect(nx, ny, u * 13, u * 8, '#2f6fa8', u * .6, 4)
    c += rect(nx + u * 1.5, ny + u * 1.5, u * 10, u * 5, '#ffffff', 0, 3)
    c += f'<text x="{nx + u * 6.5}" y="{ny + u * 5.7}" font-family="Arial, sans-serif" font-weight="700" font-size="{u * 4.6}" fill="#2f6fa8" text-anchor="middle">15</text>'
    # rodapié
    bq = L['banqueta']
    c += rect(-10, bq - u * 8, W + 20, u * 8, '#8e4b2e', u * .8)
    # maceta con nopal
    mx_, my_ = L['maceta']
    s = u / 6
    c += f'<ellipse cx="{mx_}" cy="{my_ - 150 * s:.0f}" rx="{30 * s:.0f}" ry="{46 * s:.0f}" fill="#4d9a55" stroke="{O}" stroke-width="{u * .8}"/>'
    c += f'<ellipse cx="{mx_ - 34 * s:.0f}" cy="{my_ - 196 * s:.0f}" rx="{20 * s:.0f}" ry="{30 * s:.0f}" fill="#58a860" stroke="{O}" stroke-width="{u * .8}" transform="rotate(-25 {mx_ - 34 * s:.0f} {my_ - 196 * s:.0f})"/>'
    c += f'<ellipse cx="{mx_ + 30 * s:.0f}" cy="{my_ - 204 * s:.0f}" rx="{18 * s:.0f}" ry="{28 * s:.0f}" fill="#58a860" stroke="{O}" stroke-width="{u * .8}" transform="rotate(22 {mx_ + 30 * s:.0f} {my_ - 204 * s:.0f})"/>'
    c += f'<path d="M{mx_ - 52 * s:.0f} {my_ - 110 * s:.0f} L{mx_ + 52 * s:.0f} {my_ - 110 * s:.0f} L{mx_ + 40 * s:.0f} {my_} L{mx_ - 40 * s:.0f} {my_} Z" fill="#c8643d" stroke="{O}" stroke-width="{u * .8}" stroke-linejoin="round"/>'
    c += rect(mx_ - 58 * s, my_ - 122 * s, 116 * s, 20 * s, '#d9774e', u * .8, 4)
    # escalón y tapete
    c += rect(dx - u * 6, bq - u * 2, dw + u * 12, u * 5, '#9fa1aa', u * .8, 3)
    # banqueta, guarnición y calle
    G = L['guarnicion']
    c += rect(-10, bq + u * 3, W + 20, G - bq - u * 3, '#7d808c', u * .8)
    for k in range(0, int(W / L['junta']) + 2):
        x = k * L['junta'] + L['junta'] * .4
        c += f'<path d="M{x:.0f} {bq + u * 3} L{x - 30 * s:.0f} {G}" stroke="#6a6d78" stroke-width="{u * .6}"/>'
    if abierta:
        c += f'<polygon points="{dx},{bq + u * 3} {dx + dw},{bq + u * 3} {dx + dw * 1.3:.0f},{G} {dx - dw * .3:.0f},{G}" fill="#ffd98a" opacity=".32"/>'
    c += rect(dx + dw * .14, bq + u * 3.2, dw * .72, u * 6, '#7a4a2c', u * .6, 4)           # tapete
    c += rect(-10, G, W + 20, u * 4.5, '#5f626d', u * .8)
    c += f'<rect x="-10" y="{G + u * 4.5}" width="{W + 20}" height="{H - G}" fill="url(#calle)"/>'
    c += f'<ellipse cx="{L["charco"][0]}" cy="{L["charco"][1]}" rx="{L["charco"][2]}" ry="{L["charco"][2] * .22:.0f}" fill="#4e5a86" opacity=".7"/>'
    c += f'<ellipse cx="{L["charco"][0] + L["charco"][2] * .2:.0f}" cy="{L["charco"][1]}" rx="{L["charco"][2] * .18:.0f}" ry="{L["charco"][2] * .05:.0f}" fill="#fff3c4" opacity=".6"/>'
    return svg(W, H, c, defs)


V = dict(u=6, techo=600, pretil=40, banqueta=1500, guarnicion=1660, estrellas=70,
         brillos=[(150, 160, 16), (520, 110, 12), (980, 470, 10), (360, 330, 9)], luna=(860, 250, 74),
         silueta=[(0, 520), (140, 520), (140, 470), (330, 470), (330, 540), (520, 540), (520, 495), (760, 495), (760, 530), (1080, 530)],
         tinacosFondo=[(190, 410, 64), (600, 440, 58), (900, 470, 56)],
         poste=(36, 44), posteTop=230, manchas=26, ladrillos=[(90, 1240, 4, 4), (850, 700, 3, 3), (330, 660, 3, 2)],
         tinaco=(150, 440, 150), varillas=880, ventana=(110, 840, 300, 330), puerta=(560, 880, 330, 620),
         lampara=(725, 830), glow=330, numero=(940, 1000), maceta=(470, 1492), junta=180, charco=(300, 1800, 170))
Hz = dict(u=5, techo=250, pretil=34, banqueta=880, guarnicion=980, estrellas=90,
          brillos=[(300, 70, 13), (900, 50, 10), (1500, 190, 9), (1240, 90, 11)], luna=(1690, 120, 56),
          silueta=[(0, 190), (260, 190), (260, 150), (620, 150), (620, 205), (1000, 205), (1000, 165), (1400, 165), (1400, 200), (1920, 200)],
          tinacosFondo=[(420, 100, 50), (1150, 120, 46), (1600, 150, 44)],
          poste=(70, 40), posteTop=40, manchas=34, ladrillos=[(240, 640, 4, 4), (1600, 380, 4, 3), (900, 330, 3, 2)],
          tinaco=(300, 110, 120), varillas=1700, ventana=(560, 400, 300, 270), puerta=(1100, 390, 280, 490),
          lampara=(1240, 345), glow=280, numero=(1480, 470), maceta=(1040, 874), junta=220, charco=(560, 1040, 150))

for nombre, W_, H_, L in [('vertical', 1080, 1920, V), ('horizontal', 1920, 1080, Hz)]:
    open(f'{OUT}/fachada-noche-{nombre}.svg', 'w').write(fachada(W_, H_, L, True))
    open(f'{OUT}/fachada-noche-cerrada-{nombre}.svg', 'w').write(fachada(W_, H_, L, False))


# ---------- casita de perro (estampita) ----------
def casita(hueco_libre=False):
    techo = 'M30 262 L300 52 L570 262 L530 292 L300 114 L70 292 Z'
    cuerpo = 'M92 250 L300 96 L508 250 L508 540 L92 540 Z'
    hueco = 'M210 540 L210 400 C210 330 390 330 390 400 L390 540 Z'
    plato = 'M520 500 L640 500 L626 548 L534 548 Z'
    c = ''
    for d in (techo, cuerpo, plato):
        c += f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
    c += f'<path d="{cuerpo}" fill="#c98b4f" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    defs = ''
    if hueco_libre:   # versión «frente»: el hueco queda transparente para meter a alguien detrás
        defs = f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="680" height="600"><rect width="680" height="600" fill="#fff"/><path d="{hueco}" fill="#000"/></mask>'
    for x in range(140, 500, 52):
        c += f'<path d="M{x} {250 - (min(x, 600 - x) - 92) * .74 + 6:.0f} V540" stroke="#a46d39" stroke-width="5"/>'
    if not hueco_libre:
        c += f'<path d="{hueco}" fill="#2a1d17" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
        c += '<path d="M232 540 L232 410 C232 360 300 350 330 360" fill="none" stroke="#3d2b22" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="{techo}" fill="#d64545" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    c += '<path d="M120 236 L300 98 L480 236" fill="none" stroke="#f07a6a" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
    # letrerito con hueso
    c += f'<rect x="240" y="232" width="120" height="58" rx="10" fill="#f3dfb6" stroke="{O}" stroke-width="7"/>'
    c += (f'<g transform="translate(300 261)"><rect x="-30" y="-7" width="60" height="14" rx="6" fill="#fff" stroke="{O}" stroke-width="4"/>'
          f'<circle cx="-32" cy="-8" r="9" fill="#fff" stroke="{O}" stroke-width="4"/><circle cx="-32" cy="8" r="9" fill="#fff" stroke="{O}" stroke-width="4"/>'
          f'<circle cx="32" cy="-8" r="9" fill="#fff" stroke="{O}" stroke-width="4"/><circle cx="32" cy="8" r="9" fill="#fff" stroke="{O}" stroke-width="4"/>'
          '<rect x="-28" y="-5" width="56" height="10" fill="#fff"/></g>')
    # platito
    c += f'<ellipse cx="580" cy="500" rx="58" ry="14" fill="#8b5a3c" stroke="{O}" stroke-width="6"/>'
    c += f'<path d="{plato}" fill="#3f86d6" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += '<path d="M546 516 H614" stroke="#8fc0f0" stroke-width="7" stroke-linecap="round"/>'
    if hueco_libre:
        c = f'<g mask="url(#m)">{c}</g><path d="{hueco}" fill="none" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    return svg(680, 600, c, defs)


open(f'{OUT}/casita-de-perro.svg', 'w').write(casita())
open(f'{OUT}/casita-de-perro-frente.svg', 'w').write(casita(True))
