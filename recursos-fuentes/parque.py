"""Fondo «Parque con juegos»: kiosko, resbaladilla, columpios, árboles y un camino que se va al fondo.
Uso: python3 parque.py <carpeta>"""
import sys, random
OUT = sys.argv[1]
O = '#2b2b3a'


def tubo(d, col, w):
    return (f'<path d="{d}" fill="none" stroke="{O}" stroke-width="{w + 9:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.0f}" stroke-linecap="round" stroke-linejoin="round"/>')


def arbol(x, y, e, v):
    c = f'<path d="M{-20} 0 L-12 -230 L12 -230 L20 0 Z" fill="#7a5233" stroke="{O}" stroke-width="6"/>'
    bolas = ((0, -420, 110), (-100, -335, 92), (100, -335, 92), (0, -285, 105))
    c += ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r + 6}" fill="{O}"/>' for dx, dy, r in bolas)
    c += ''.join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{v}"/>' for dx, dy, r in bolas)
    c += '<circle cx="-34" cy="-452" r="40" fill="#fff" opacity=".17"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({e:.3f})">{c}</g>'


def kiosko(x, y, e):
    c = f'<path d="M-190 0 L-190 -46 L190 -46 L190 0 Z" fill="#e8dcc6" stroke="{O}" stroke-width="6"/>'
    c += f'<path d="M-60 0 L-60 -15 L60 -15 L60 0 M-48 -15 L-48 -30 L48 -30 L48 -15 M-38 -30 L-38 -46 L38 -46 L38 -30" fill="#cdbfa5" stroke="{O}" stroke-width="5"/>'
    for px in (-172, -92, 92, 172):
        c += f'<rect x="{px - 8}" y="-225" width="16" height="180" fill="#f7f3ea" stroke="{O}" stroke-width="5"/>'
    for a, b in ((-172, -92), (92, 172)):
        c += f'<path d="M{a} -100 L{b} -100 M{a} -52 L{b} -52" stroke="{O}" stroke-width="6"/>'
        for k in range(1, 6):
            xx = a + (b - a) * k / 6
            c += f'<path d="M{xx:.0f} -100 L{xx:.0f} -50" stroke="{O}" stroke-width="4"/>'
    c += f'<path d="M-215 -222 Q-120 -290 -52 -352 L52 -352 Q120 -290 215 -222 Z" fill="#d9534a" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<path d="M-72 -222 Q-46 -300 -22 -352 M72 -222 Q46 -300 22 -352" fill="none" stroke="#a83a35" stroke-width="7"/>'
    c += f'<rect x="-218" y="-232" width="436" height="20" rx="8" fill="#f2c14e" stroke="{O}" stroke-width="6"/>'
    c += f'<path d="M-46 -352 Q-40 -396 0 -410 Q40 -396 46 -352 Z" fill="#f2c14e" stroke="{O}" stroke-width="6"/><circle cx="0" cy="-420" r="11" fill="#d9534a" stroke="{O}" stroke-width="5"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({e:.3f})">{c}</g>'


def resbaladilla(x, y, e):
    c = ''
    for px in (-150, -40):
        c += f'<rect x="{px - 9}" y="-330" width="18" height="330" fill="#3fa7d6" stroke="{O}" stroke-width="6"/>'
    for k in range(5):
        c += f'<path d="M-146 {-40 - k * 40} L-44 {-40 - k * 40}" stroke="{O}" stroke-width="17"/><path d="M-144 {-40 - k * 40} L-46 {-40 - k * 40}" stroke="#ffd166" stroke-width="8"/>'
    c += f'<rect x="-170" y="-232" width="150" height="20" rx="6" fill="#f08a4b" stroke="{O}" stroke-width="6"/>'
    c += f'<path d="M-185 -325 L-95 -405 L-5 -325 Z" fill="#ef6461" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<path d="M-30 -240 Q60 -210 105 -110 Q135 -36 215 -34 L215 -8 Q110 -4 76 -92 Q36 -186 -30 -206 Z" fill="#ffd166" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += '<path d="M-22 -226 Q64 -196 98 -108 Q126 -34 205 -28" fill="none" stroke="#fff" stroke-width="8" opacity=".55"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({e:.3f})">{c}</g>'


def columpios(x, y, e):
    c = tubo('M-150 0 L-115 -300 L-80 0', '#ef6461', 14) + tubo('M150 0 L115 -300 L80 0', '#ef6461', 14) + tubo('M-125 -300 L125 -300', '#ef6461', 16)
    for px, inc in ((-42, 0), (42, 0)):
        c += f'<path d="M{px - 24} -295 L{px - 24} -92 M{px + 24} -295 L{px + 24} -92" stroke="{O}" stroke-width="6"/>'
        c += f'<rect x="{px - 34}" y="-98" width="68" height="17" rx="6" fill="#3fa7d6" stroke="{O}" stroke-width="6"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({e:.3f})">{c}</g>'


def parque(W, H, hz, L):
    r = random.Random(4)
    u = min(W, H) / 1080
    c = ('<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6cc3f0"/><stop offset="1" stop-color="#dff3fc"/></linearGradient>'
         '<linearGradient id="pasto" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93d65c"/><stop offset="1" stop-color="#62b53c"/></linearGradient>'
         '<linearGradient id="camino" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6dfa8"/><stop offset="1" stop-color="#e9c77c"/></linearGradient></defs>')
    c += f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>'
    for nx, ny in L['nubes']:
        for dx, dy, rr in ((0, 0, 1), (.9, .15, .8), (-.9, .2, .75), (.4, -.4, .85)):
            c += f'<circle cx="{nx + dx * 72 * u:.0f}" cy="{ny + dy * 72 * u:.0f}" r="{72 * u * rr:.0f}" fill="#fff" opacity=".95"/>'
    n = round(W / (215 * u)) + 1
    for k in range(n):
        c += arbol(W * (k + .5) / n + r.uniform(-30, 30) * u, hz + 6 * u, r.uniform(.8, 1.1) * u, r.choice(['#4f9f4b', '#5fae5a', '#44913f']))
    # seto
    d = f'M-20 {hz + 30 * u:.0f} L-20 {hz - 50 * u:.0f}'
    x = -20
    while x < W + 20:
        d += f' q{45 * u:.0f} {-44 * u:.0f} {90 * u:.0f} 0'
        x += 90 * u
    c += f'<path d="{d} L{x:.0f} {hz + 30 * u:.0f} Z" fill="#3f8a43" stroke="{O}" stroke-width="{5 * u:.0f}"/>'
    c += f'<rect x="-20" y="{hz:.0f}" width="{W + 40}" height="{H - hz + 20:.0f}" fill="url(#pasto)" stroke="{O}" stroke-width="{4 * u:.0f}"/>'
    c += f'<path d="{L["camino"]}" fill="url(#camino)" stroke="{O}" stroke-width="{5 * u:.0f}" stroke-linejoin="round"/>'
    for (kx, ky, ke), f in ((L['kiosko'], kiosko), (L['resb'], resbaladilla), (L['colu'], columpios)):
        c += f'<ellipse cx="{kx:.0f}" cy="{ky:.0f}" rx="{215 * ke:.0f}" ry="{22 * ke:.0f}" fill="#3c7a2a" opacity=".35"/>' + f(kx, ky, ke)
    for _ in range(int(46 * W / 1080)):
        x, y, h = r.uniform(0, W), r.uniform(hz + 60 * u, H), r.uniform(16, 30) * u
        if L['libre'](x, y):
            c += f'<path d="M{x - 9 * u:.0f} {y:.0f} L{x - 4 * u:.0f} {y - h:.0f} L{x:.0f} {y:.0f} L{x + 4 * u:.0f} {y - h * 1.2:.0f} L{x + 9 * u:.0f} {y:.0f}" fill="none" stroke="#4c9e2c" stroke-width="{4 * u:.0f}" stroke-linejoin="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{c}</svg>'


V = dict(nubes=[(190, 210), (800, 130), (560, 400)], kiosko=(560, 1075, .72), resb=(165, 1185, .95), colu=(930, 1150, .82),
         camino='M-20 1500 Q420 1440 660 1330 Q800 1260 690 1180 Q600 1120 520 1085 L600 1085 Q720 1120 860 1190 Q1010 1270 1100 1400 L1100 1800 Q560 1700 -20 1820 Z',
         libre=lambda x, y: y > 1840 or 1230 < y < 1400 and x < 420)
Hz = dict(nubes=[(320, 120), (1050, 80), (1640, 190)], kiosko=(1010, 590, .62), resb=(330, 690, .85), colu=(1600, 660, .78),
          camino='M-20 830 Q700 800 1080 740 Q1260 700 1140 650 Q1050 620 980 598 L1050 598 Q1180 620 1320 660 Q1560 740 1940 800 L1940 1000 Q900 930 -20 1010 Z',
          libre=lambda x, y: y > 1020 or 700 < y < 780 and x < 800)
open(f'{OUT}/parque-vertical.svg', 'w').write(parque(1080, 1920, 1040, V))
open(f'{OUT}/parque-horizontal.svg', 'w').write(parque(1920, 1080, 560, Hz))
