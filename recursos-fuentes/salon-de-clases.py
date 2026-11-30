"""Fondo «Salón de clases» (vertical y horizontal) y «Cartel de exposición» en SVG."""
import sys, random
OUT = sys.argv[1]
O = '#14182b'

def pizarron(x, y, w, h, rnd):
    s = []
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#a8743f" stroke="{O}" stroke-width="8"/>')
    s.append(f'<rect x="{x+30}" y="{y+30}" width="{w-60}" height="{h-60}" rx="8" fill="#2f5a48" stroke="{O}" stroke-width="6"/>')
    # manchas de gis borrado
    for _ in range(9):
        cx, cy = x + 60 + rnd.random() * (w - 120), y + 60 + rnd.random() * (h - 120)
        s.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{60+rnd.random()*110:.0f}" ry="{20+rnd.random()*40:.0f}" fill="#ffffff" opacity=".05"/>')
    # garabatos de gis (sin letras)
    gx, gy = x + 70, y + 80
    s.append(f'<path d="M{gx} {gy} q20 -24 40 0 t40 0 t40 0" fill="none" stroke="#f4f1e6" stroke-width="6" stroke-linecap="round" opacity=".75"/>')
    s.append(f'<path d="M{gx} {gy+45} h110 M{gx+130} {gy+45} h60" stroke="#f4f1e6" stroke-width="6" stroke-linecap="round" opacity=".6"/>')
    sx, sy = x + w - 150, y + 110
    s.append(f'<circle cx="{sx}" cy="{sy}" r="34" fill="none" stroke="#ffe98a" stroke-width="6" opacity=".8"/>')
    for k in range(8):
        import math
        a = k * math.pi / 4
        s.append(f'<path d="M{sx+46*math.cos(a):.0f} {sy+46*math.sin(a):.0f} L{sx+66*math.cos(a):.0f} {sy+66*math.sin(a):.0f}" stroke="#ffe98a" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
    bx, by = x + 80, y + h - 120
    s.append(f'<path d="M{bx} {by} l60 -50 l60 50 M{bx+20} {by-17} h80" fill="none" stroke="#f4f1e6" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity=".65"/>')
    s.append(f'<path d="M{x+w-230} {y+h-110} c30 -40 70 -40 100 0 s70 40 100 0" fill="none" stroke="#ffb3c7" stroke-width="6" stroke-linecap="round" opacity=".7"/>')
    # repisa con gises
    s.append(f'<rect x="{x+20}" y="{y+h-6}" width="{w-40}" height="26" rx="8" fill="#8a5a2f" stroke="{O}" stroke-width="6"/>')
    s.append(f'<rect x="{x+90}" y="{y+h-20}" width="54" height="16" rx="6" fill="#ffffff" stroke="{O}" stroke-width="4"/>')
    s.append(f'<rect x="{x+170}" y="{y+h-20}" width="40" height="16" rx="6" fill="#ffb3c7" stroke="{O}" stroke-width="4"/>')
    s.append(f'<rect x="{x+w-200}" y="{y+h-26}" width="90" height="22" rx="6" fill="#4a5060" stroke="{O}" stroke-width="4"/>')
    return s

def reloj(cx, cy, r):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{O}" stroke-width="8"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r-14}" fill="none" stroke="#d64545" stroke-width="5"/>',
            f'<path d="M{cx} {cy} V{cy-r*.55} M{cx} {cy} L{cx+r*.42} {cy+r*.12}" stroke="{O}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="{O}"/>']

def banderines(x0, x1, y, rnd):
    cols = ['#ff8fab', '#ffd166', '#6ee7b7', '#7cc4ff', '#c4a7ff']
    s = [f'<path d="M{x0} {y} Q{(x0+x1)/2} {y+40} {x1} {y}" fill="none" stroke="{O}" stroke-width="4"/>']
    n = int((x1 - x0) / 70)
    for i in range(n):
        t = (i + .5) / n
        px = x0 + (x1 - x0) * t
        py = y + 40 * 4 * t * (1 - t) * .5 * 2
        s.append(f'<path d="M{px-24:.0f} {py:.0f} L{px+24:.0f} {py:.0f} L{px:.0f} {py+46:.0f} Z" fill="{cols[i%5]}" stroke="{O}" stroke-width="4" stroke-linejoin="round"/>')
    return s

def salon(W, H, piso_y, zoc_y, pz, rel, ban):
    rnd = random.Random(4)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ead6"/><stop offset="1" stop-color="#e6dbc3"/></linearGradient>'
         '<radialGradient id="luz" cx=".5" cy=".25" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".35"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#pared)"/>']
    s += banderines(*ban, rnd)
    s += pizarron(*pz, rnd)
    s += reloj(*rel)
    # zoclo de madera
    s.append(f'<rect x="0" y="{zoc_y}" width="{W}" height="{piso_y-zoc_y}" fill="#c8a97a"/>')
    s.append(f'<path d="M0 {zoc_y} H{W}" stroke="{O}" stroke-width="6"/>')
    for x in range(0, W, 160):
        s.append(f'<path d="M{x} {zoc_y+10} V{piso_y-8}" stroke="#a88757" stroke-width="4"/>')
    # piso de mosaico
    s.append(f'<rect x="0" y="{piso_y}" width="{W}" height="{H-piso_y}" fill="#ddd3c0"/>')
    t = 120
    for j, y in enumerate(range(piso_y, H, t)):
        for i, x in enumerate(range(0, W, t)):
            if (i + j) % 2:
                s.append(f'<rect x="{x}" y="{y}" width="{t}" height="{t}" fill="#cfc4ae"/>')
    s.append(f'<path d="M0 {piso_y} H{W}" stroke="{O}" stroke-width="6"/>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#luz)"/>')
    s.append('</svg>')
    return '\n'.join(s)

open(f'{OUT}/salon-de-clases-vertical.svg', 'w').write(
    salon(1080, 1920, 1380, 1250, (80, 470, 920, 560), (975, 345, 62), (40, 860, 300)))
open(f'{OUT}/salon-de-clases-horizontal.svg', 'w').write(
    salon(1920, 1080, 820, 720, (330, 150, 1260, 470), (1730, 150, 70), (40, 1620, 42)))

# cartel de la exposición (estampita con borde blanco)
c = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="900" viewBox="0 0 760 900"><g transform="rotate(-2 380 450)" stroke-linejoin="round" stroke-linecap="round">',
     '<rect x="70" y="60" width="620" height="780" rx="10" fill="#fff" stroke="#fff" stroke-width="40"/>',
     f'<rect x="70" y="60" width="620" height="780" rx="10" fill="#fffdf4" stroke="{O}" stroke-width="8"/>']
for (x, y, r) in [(80, 70, -20), (680, 70, 20), (80, 830, 20), (680, 830, -20)]:
    c.append(f'<rect x="{x-50}" y="{y-16}" width="100" height="32" rx="4" fill="#f3e3a0" opacity=".9" transform="rotate({r} {x} {y})"/>')
for k, y in enumerate([170, 230, 290]):
    w = [380, 300, 340][k]
    c.append(f'<path d="M130 {y} q20 -14 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" fill="none" stroke="#5a5f6e" stroke-width="7" transform="scale({w/380} 1) translate({130*(380/w-1)} 0)"/>')
c.append(f'<circle cx="560" cy="210" r="70" fill="#d9f7e2" stroke="{O}" stroke-width="7"/>')
c.append(f'<path d="M525 210 l28 30 l55 -66" fill="none" stroke="#22a95a" stroke-width="16"/>')
for k, y in enumerate([420, 480, 540]):
    c.append(f'<path d="M130 {y} h{[220,170,200][k]}" stroke="#5a5f6e" stroke-width="7"/>')
# monito de palitos y lupa
c.append(f'<circle cx="540" cy="470" r="30" fill="none" stroke="{O}" stroke-width="7"/>')
c.append(f'<path d="M540 500 v90 M500 535 h80 M540 590 l-35 60 M540 590 l35 60" stroke="{O}" stroke-width="7" fill="none"/>')
c.append(f'<circle cx="250" cy="680" r="55" fill="#e7f4ff" stroke="{O}" stroke-width="7"/>')
c.append(f'<path d="M290 720 l60 60" stroke="#a8743f" stroke-width="18"/>')
c.append(f'<path d="M420 700 h170 M420 760 h120" stroke="#5a5f6e" stroke-width="7"/>')
c.append('</g></svg>')
open(f'{OUT}/cartel-de-exposicion.svg', 'w').write('\n'.join(c))
print('ok')
