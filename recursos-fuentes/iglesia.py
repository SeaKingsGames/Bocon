"""Fondo «Iglesia» (vertical y horizontal) y las estampitas «Biblia» y «Fajo de billetes», en SVG."""
import sys, math, random
OUT = sys.argv[1]
O = '#14182b'
VIDRIOS = ['#5aa9ff', '#ff6b6b', '#ffd166', '#6ee7b7', '#c4a7ff', '#ff9ecd']


def vitral(x, y, w, h, rnd):
    """Ventana de arco con vidrios de colores, marco de piedra y cruz."""
    r = w / 2
    arco = f'M{x} {y+h} V{y+r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h} Z'
    s = [f'<path d="{arco}" fill="#b9a98c" stroke="{O}" stroke-width="8" transform="translate(0 0)"/>']
    m = 22
    xi, yi, wi, hi, ri = x + m, y + m, w - 2 * m, h - 2 * m, r - m
    s.append(f'<clipPath id="v{x}"><path d="M{xi} {yi+hi} V{yi+ri} A{ri} {ri} 0 0 1 {xi+wi} {yi+ri} V{yi+hi} Z"/></clipPath>')
    s.append(f'<g clip-path="url(#v{x})">')
    cols, filas = 4, max(4, int(hi / (wi / 4)))
    cw, ch = wi / cols, hi / filas
    for j in range(filas):
        for i in range(cols):
            c = VIDRIOS[(i * 2 + j * 3 + rnd.randint(0, 5)) % len(VIDRIOS)]
            s.append(f'<rect x="{xi+i*cw:.1f}" y="{yi+j*ch:.1f}" width="{cw+1:.1f}" height="{ch+1:.1f}" fill="{c}"/>')
            s.append(f'<path d="M{xi+i*cw:.1f} {yi+j*ch:.1f} l{cw:.1f} {ch:.1f}" stroke="#2a2440" stroke-width="5" opacity=".55"/>')
    for i in range(1, cols):
        s.append(f'<path d="M{xi+i*cw:.1f} {yi} V{yi+hi}" stroke="#2a2440" stroke-width="7"/>')
    for j in range(1, filas):
        s.append(f'<path d="M{xi} {yi+j*ch:.1f} H{xi+wi}" stroke="#2a2440" stroke-width="7"/>')
    cx, cy = xi + wi / 2, yi + ri * .9
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{ri*.55:.0f}" fill="#fff3b0" stroke="#2a2440" stroke-width="7"/>')
    k = ri * .32
    s.append(f'<path d="M{cx} {cy-k*1.2} V{cy+k*1.2} M{cx-k*.8} {cy-k*.35} H{cx+k*.8}" stroke="#c98a1b" stroke-width="{max(10,k*.32):.0f}" stroke-linecap="round"/>')
    s.append('<rect x="0" y="0" width="4000" height="4000" fill="#ffffff" opacity=".12"/></g>')
    s.append(f'<path d="M{xi} {yi+hi} V{yi+ri} A{ri} {ri} 0 0 1 {xi+wi} {yi+ri} V{yi+hi} Z" fill="none" stroke="{O}" stroke-width="6"/>')
    return s


def vela(x, y, h):
    return [f'<rect x="{x-34}" y="{y+h}" width="68" height="18" rx="6" fill="#d9a531" stroke="{O}" stroke-width="6"/>',
            f'<rect x="{x-10}" y="{y+h-60}" width="20" height="64" fill="#d9a531" stroke="{O}" stroke-width="6"/>',
            f'<rect x="{x-24}" y="{y}" width="48" height="{h-56}" rx="6" fill="#fffaf0" stroke="{O}" stroke-width="6"/>',
            f'<path d="M{x} {y-50} C{x+18} {y-28} {x+14} {y-6} {x} {y-4} C{x-14} {y-6} {x-18} {y-28} {x} {y-50} Z" fill="#ffb43b" stroke="{O}" stroke-width="5"/>',
            f'<ellipse cx="{x}" cy="{y-16}" rx="6" ry="10" fill="#fff2a8"/>',
            f'<circle cx="{x}" cy="{y-24}" r="60" fill="#ffd166" opacity=".18"/>']


def banca(x, y, w, h):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h*.42:.0f}" rx="10" fill="#9a6034" stroke="{O}" stroke-width="7"/>',
            f'<rect x="{x}" y="{y+h*.42:.0f}" width="{w}" height="{h*.2:.0f}" rx="8" fill="#b87645" stroke="{O}" stroke-width="7"/>',
            f'<rect x="{x+18}" y="{y+h*.62:.0f}" width="26" height="{h*.38:.0f}" fill="#7a4626" stroke="{O}" stroke-width="6"/>',
            f'<rect x="{x+w-44}" y="{y+h*.62:.0f}" width="26" height="{h*.38:.0f}" fill="#7a4626" stroke="{O}" stroke-width="6"/>',
            f'<path d="M{x+16} {y+h*.14:.0f} H{x+w-16}" stroke="#7a4626" stroke-width="5"/>']


def iglesia(W, H, piso, ventanas, altar, velas, bancas):
    rnd = random.Random(11)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="muro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe3cb"/><stop offset="1" stop-color="#e2d2b3"/></linearGradient>'
         '<linearGradient id="rayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8" stop-opacity=".5"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#muro)"/>']
    # bloques de piedra
    for j, y in enumerate(range(0, piso, 90)):
        off = 0 if j % 2 else 90
        s.append(f'<path d="M0 {y} H{W}" stroke="#d6c5a4" stroke-width="4"/>')
        for x in range(-off, W, 180):
            s.append(f'<path d="M{x} {y} V{y+90}" stroke="#d6c5a4" stroke-width="4"/>')
    for v in ventanas:
        s += vitral(*v, rnd)
    # rayos de luz desde la ventana grande
    vx, vy, vw, vh = ventanas[0]
    s.append(f'<path d="M{vx+30} {vy+vh*.4} L{vx+vw-30} {vy+vh*.4} L{vx+vw+vw*.5} {piso+200} L{vx-vw*.5} {piso+200} Z" fill="url(#rayo)"/>')
    # piso de piedra con alfombra roja al centro
    s.append(f'<rect x="0" y="{piso}" width="{W}" height="{H-piso}" fill="#cbbd9f"/>')
    for y in range(piso + 70, H, 110):
        s.append(f'<path d="M0 {y} H{W}" stroke="#b9aa89" stroke-width="4"/>')
    s.append(f'<path d="M0 {piso} H{W}" stroke="{O}" stroke-width="6"/>')
    cx = W / 2
    s.append(f'<path d="M{cx-W*.1} {piso} L{cx+W*.1} {piso} L{cx+W*.22} {H} L{cx-W*.22} {H} Z" fill="#b8323a" stroke="{O}" stroke-width="6"/>')
    s.append(f'<path d="M{cx-W*.085} {piso} L{cx-W*.19} {H} M{cx+W*.085} {piso} L{cx+W*.19} {H}" stroke="#e0b33c" stroke-width="7"/>')
    # altar
    ax, ay, aw, ah = altar
    s.append(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="8" fill="#f8f4ea" stroke="{O}" stroke-width="7"/>')
    s.append(f'<rect x="{ax+aw*.36}" y="{ay}" width="{aw*.28}" height="{ah}" fill="#d9a531" stroke="{O}" stroke-width="6"/>')
    s.append(f'<path d="M{ax+aw*.5} {ay+ah*.22} V{ay+ah*.78} M{ax+aw*.43} {ay+ah*.4} H{ax+aw*.57}" stroke="#fff6d6" stroke-width="10" stroke-linecap="round"/>')
    s.append(f'<rect x="{ax-14}" y="{ay-16}" width="{aw+28}" height="22" rx="8" fill="#9a6034" stroke="{O}" stroke-width="6"/>')
    for (x, y, h) in velas:
        s += vela(x, y, h)
    for b in bancas:
        s += banca(*b)
    s.append('</svg>')
    return '\n'.join(s)


open(f'{OUT}/iglesia-vertical.svg', 'w').write(iglesia(
    1080, 1920, 1180, [(330, 170, 420, 700), (60, 330, 170, 380), (850, 330, 170, 380)],
    (300, 1000, 480, 180), [(225, 880, 230), (855, 880, 230)],
    [(-40, 1330, 300, 230), (820, 1330, 300, 230), (-60, 1620, 330, 260), (810, 1620, 330, 260)]))
open(f'{OUT}/iglesia-horizontal.svg', 'w').write(iglesia(
    1920, 1080, 700, [(760, 40, 400, 560), (330, 140, 190, 380), (1400, 140, 190, 380)],
    (720, 560, 480, 150), [(640, 470, 200), (1280, 470, 200)],
    [(-30, 760, 420, 200), (1530, 760, 420, 200), (-60, 900, 470, 220), (1510, 900, 470, 220)]))

# Biblia (estampita con borde blanco)
b = ['<svg xmlns="http://www.w3.org/2000/svg" width="560" height="660" viewBox="0 0 560 660"><g stroke-linejoin="round" stroke-linecap="round" transform="rotate(-6 280 330)">',
     '<g fill="#fff" stroke="#fff" stroke-width="40"><rect x="110" y="90" width="340" height="470" rx="26"/></g>',
     f'<rect x="130" y="110" width="330" height="450" rx="18" fill="#f6efd9" stroke="{O}" stroke-width="8"/>',
     '<path d="M150 125 V545 M165 125 V545 M180 125 V545" stroke="#d8cdb0" stroke-width="4"/>',
     f'<rect x="110" y="90" width="320" height="450" rx="22" fill="#2b2733" stroke="{O}" stroke-width="8"/>',
     '<rect x="128" y="108" width="284" height="414" rx="14" fill="none" stroke="#d9a531" stroke-width="6"/>',
     '<path d="M270 190 V430 M205 270 H335" stroke="#e7b43a" stroke-width="30"/>',
     f'<path d="M270 190 V430 M205 270 H335" stroke="{O}" stroke-width="30" stroke-opacity="0"/>',
     '<path d="M150 108 Q170 92 190 108" fill="none" stroke="#fff" stroke-width="6" opacity=".35"/>',
     f'<path d="M360 540 L360 610 L380 592 L400 610 L400 540" fill="#d64545" stroke="{O}" stroke-width="6"/>',
     '</g></svg>']
open(f'{OUT}/biblia.svg', 'w').write('\n'.join(b))

# Fajo de billetes (estampita con borde blanco)
f = ['<svg xmlns="http://www.w3.org/2000/svg" width="700" height="520" viewBox="0 0 700 520"><g stroke-linejoin="round" stroke-linecap="round">']
billetes = [(-14, 90, 150), (-4, 110, 135), (6, 130, 120)]
f.append('<g fill="#fff" stroke="#fff" stroke-width="44">' + ''.join(
    f'<rect x="{x}" y="{y}" width="440" height="220" rx="18" transform="rotate({r} 350 260)"/>' for r, x, y in billetes) + '</g>')
for r, x, y in billetes:
    f.append(f'<g transform="rotate({r} 350 260)"><rect x="{x}" y="{y}" width="440" height="220" rx="18" fill="#8fd17a" stroke="{O}" stroke-width="8"/>'
             f'<rect x="{x+22}" y="{y+22}" width="396" height="176" rx="12" fill="none" stroke="#3f8f3a" stroke-width="6"/>'
             f'<ellipse cx="{x+220}" cy="{y+110}" rx="62" ry="70" fill="#c8ecb9" stroke="#3f8f3a" stroke-width="6"/>'
             f'<path d="M{x+238} {y+72} C{x+200} {y+60} {x+188} {y+104} {x+220} {y+110} C{x+254} {y+116} {x+244} {y+162} {x+200} {y+150} M{x+220} {y+52} V{y+168}" fill="none" stroke="#2f6e2b" stroke-width="12"/>'
             f'<circle cx="{x+70}" cy="{y+60}" r="20" fill="#c8ecb9" stroke="#3f8f3a" stroke-width="5"/><circle cx="{x+370}" cy="{y+160}" r="20" fill="#c8ecb9" stroke="#3f8f3a" stroke-width="5"/></g>')
f.append(f'<rect x="128" y="108" width="74" height="250" rx="10" fill="#f2d16b" stroke="{O}" stroke-width="7" transform="rotate(6 350 260)"/>')
f.append('</g></svg>')
open(f'{OUT}/fajo-de-billetes.svg', 'w').write('\n'.join(f))
print('ok')
