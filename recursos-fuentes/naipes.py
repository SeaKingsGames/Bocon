"""Castillo de naipes y naipes sueltos. Uso: python3 naipes.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a2440'
R = '#e0354a'


def corazon(cx, cy, s, col=R):
    return f'<path d="M{cx} {cy + s * .9:.1f} C{cx - s * 1.5:.1f} {cy - s * .1:.1f} {cx - s * .8:.1f} {cy - s * 1.1:.1f} {cx} {cy - s * .3:.1f} C{cx + s * .8:.1f} {cy - s * 1.1:.1f} {cx + s * 1.5:.1f} {cy - s * .1:.1f} {cx} {cy + s * .9:.1f} Z" fill="{col}"/>'


def pica(cx, cy, s):
    return (f'<path d="M{cx} {cy - s:.1f} C{cx + s * 1.5:.1f} {cy + s * .1:.1f} {cx + s * .8:.1f} {cy + s:.1f} {cx} {cy + s * .3:.1f} C{cx - s * .8:.1f} {cy + s:.1f} {cx - s * 1.5:.1f} {cy + s * .1:.1f} {cx} {cy - s:.1f} Z" fill="{O}"/>'
            f'<path d="M{cx} {cy + s * .2:.1f} L{cx + s * .4:.1f} {cy + s * 1.05:.1f} L{cx - s * .4:.1f} {cy + s * 1.05:.1f} Z" fill="{O}"/>')


def naipe(t):
    b = '<rect x="22" y="22" width="256" height="376" rx="30" fill="#fff" stroke="#fff" stroke-width="34"/>'
    c = f'<rect x="22" y="22" width="256" height="376" rx="30" fill="#fffdf6" stroke="{O}" stroke-width="10"/>'
    if t == 'reverso':
        c += f'<rect x="46" y="46" width="208" height="328" rx="16" fill="#3f6fd1" stroke="{O}" stroke-width="6"/>'
        for i in range(4):
            for j in range(6):
                c += f'<path d="M{72 + i * 52} {62 + j * 54} l18 22 l-18 22 l-18 -22 Z" fill="#a9c6ff"/>'
    else:
        f, col = (corazon, R) if t == 'corazones' else (pica, O)
        letra = 'A' if t == 'corazones' else 'K'
        g = f'<text x="66" y="92" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="58" fill="{col}">{letra}</text>' + f(66, 124, 18)
        c += g + f'<g transform="rotate(180 150 210)">{g}</g>' + f(150, 208, 66)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="420" viewBox="0 0 300 420">{b}{c}</svg>'


def castillo(niveles=4):
    """Cada carta es un paralelogramo: orilla de abajo a arriba y un poco de fondo."""
    A, H, dx, dy = 128, 150, 34, -18
    W, HH = A * niveles + 120, H * niveles + 14 * niveles + 90
    sil = c = ''

    def carta(p, q, col, marca):
        nonlocal sil, c
        d = f'M{p[0]:.0f} {p[1]:.0f} L{q[0]:.0f} {q[1]:.0f} L{q[0] + dx:.0f} {q[1] + dy:.0f} L{p[0] + dx:.0f} {p[1] + dy:.0f} Z'
        sil += f'<path d="{d}"/>'
        c += f'<path d="{d}" fill="{col}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
        mx, my = (p[0] + q[0] + dx) / 2, (p[1] + q[1] + dy) / 2
        if marca == 'r':
            for k in (.25, .5, .75):
                x, y = p[0] + (q[0] - p[0]) * k + dx / 2, p[1] + (q[1] - p[1]) * k + dy / 2
                c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#dbe7ff"/>'
        elif marca == 'c':
            c += corazon(mx, my, 11)
        elif marca == 'p':
            c += pica(mx, my, 11)
    y = HH - 34
    for n in range(niveles, 0, -1):
        x0 = (W - A * n - dx) / 2
        for k in range(n):
            a = x0 + k * A
            carta((a + 6, y), (a + A / 2 - 3, y - H), '#6f97e8' if (k + n) % 2 else '#ef7f8d', 'r')
            carta((a + A - 6, y), (a + A / 2 + 3, y - H), '#fffdf6', 'c' if (k + n) % 2 else 'p')
        y -= H
        if n > 1:
            for k in range(n - 1):
                a = x0 + A / 2 + k * A - 14
                carta((a, y - 3), (a + A + 28, y - 3), '#fffdf6', '')
            y -= 12
    b = f'<g fill="#fff" stroke="#fff" stroke-width="26" stroke-linejoin="round">{sil}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HH}" viewBox="0 0 {W} {HH}">{b}{c}</svg>'


for t in ('corazones', 'picas', 'reverso'):
    open(f'{OUT}/naipe-{t}.svg', 'w').write(naipe(t))
open(f'{OUT}/castillo-naipes.svg', 'w').write(castillo())
