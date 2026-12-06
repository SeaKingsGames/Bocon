"""Imágenes «Piñata de estrella» y «Silla de madera». Uso: python3 pinata-silla.py <carpeta>"""
import sys, math
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def pinata():
    cx, cy, R = 330, 330, 120
    cols = ['#ffd23f', '#3fc1f0', '#ff7a45', '#5fd068', '#b46cf0', '#ff5c8a', '#ffd23f']
    picos = []
    for k in range(7):
        a = -math.pi / 2 + math.pi / 7 + k * 2 * math.pi / 7
        w = .4
        p1 = (cx + R * .92 * math.cos(a - w), cy + R * .92 * math.sin(a - w))
        p2 = (cx + R * .92 * math.cos(a + w), cy + R * .92 * math.sin(a + w))
        tip = (cx + 265 * math.cos(a), cy + 265 * math.sin(a))
        picos.append((a, p1, p2, tip, cols[k]))
    c = ''
    # borde blanco de estampita
    for a, p1, p2, tip, col in picos:
        c += f'<path d="M{p1[0]:.0f} {p1[1]:.0f} L{tip[0]:.0f} {tip[1]:.0f} L{p2[0]:.0f} {p2[1]:.0f} Z" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
        c += f'<circle cx="{tip[0]:.0f}" cy="{tip[1]:.0f}" r="44" fill="#fff"/>'
    c += f'<circle cx="{cx}" cy="{cy}" r="{R + 20}" fill="#fff"/>'
    for a, p1, p2, tip, col in picos:
        # flecos en la punta
        for j in range(-2, 3):
            b = a + j * .32
            c += f'<path d="M{tip[0]:.0f} {tip[1]:.0f} q{18 * math.cos(b + .5):.0f} {18 * math.sin(b + .5):.0f} {34 * math.cos(b):.0f} {34 * math.sin(b):.0f}" fill="none" stroke="{["#ff5c8a", "#3fc1f0", "#ffd23f", "#5fd068", "#b46cf0"][j + 2]}" stroke-width="8" stroke-linecap="round"/>'
        c += f'<path d="M{p1[0]:.0f} {p1[1]:.0f} L{tip[0]:.0f} {tip[1]:.0f} L{p2[0]:.0f} {p2[1]:.0f} Z" fill="{col}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
        # rayitas de papel china
        for t in (.35, .6):
            m1 = (p1[0] + (tip[0] - p1[0]) * t, p1[1] + (tip[1] - p1[1]) * t)
            m2 = (p2[0] + (tip[0] - p2[0]) * t, p2[1] + (tip[1] - p2[1]) * t)
            c += f'<path d="M{m1[0]:.0f} {m1[1]:.0f} L{m2[0]:.0f} {m2[1]:.0f}" stroke="#fff" stroke-width="6" opacity=".55"/>'
    # la olla del centro
    c += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#ff5c8a" stroke="{O}" stroke-width="7"/>'
    for r, col in [(R * .78, '#ffd23f'), (R * .56, '#3fc1f0'), (R * .34, '#fff3f6')]:
        c += f'<circle cx="{cx}" cy="{cy}" r="{r:.0f}" fill="none" stroke="{col}" stroke-width="14" stroke-dasharray="18 12"/>'
    c += f'<path d="M{cx - 70} {cy - 70} q30 -26 70 -30" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    # mecate de arriba
    c += f'<path d="M{cx} {cy - R} C{cx + 10} {cy - R - 40} {cx - 10} {cy - R - 70} {cx} {cy - R - 100}" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'
    c += f'<path d="M{cx} {cy - R} C{cx + 10} {cy - R - 40} {cx - 10} {cy - R - 70} {cx} {cy - R - 100}" fill="none" stroke="#c99a5b" stroke-width="8" stroke-linecap="round"/>'
    return svg(660, 680, f'<g transform="translate(0 20)">{c}</g>')


def silla():
    MAD, MAD2, MAD3 = '#c7834a', '#a86a36', '#e3a467'
    c = ''
    partes = [
        ('rect', 70, 20, 34, 330), ('rect', 256, 20, 34, 330),          # postes del respaldo
        ('rect', 96, 50, 164, 34), ('rect', 96, 120, 164, 30),           # travesaños
        ('rect', 96, 180, 164, 30),
        ('rect', 74, 330, 34, 220), ('rect', 252, 330, 34, 220),         # patas de atrás
    ]
    for t, x, y, w, h in partes:
        c += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
    c += '<path d="M40 330 L320 330 L340 382 L20 382 Z" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
    c += '<rect x="30" y="370" width="40" height="220" rx="10" fill="#fff" stroke="#fff" stroke-width="40"/><rect x="290" y="370" width="40" height="220" rx="10" fill="#fff" stroke="#fff" stroke-width="40"/>'
    for t, x, y, w, h in partes:
        c += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{MAD2 if h > 200 and y > 300 else MAD}" stroke="{O}" stroke-width="7"/>'
    c += f'<path d="M40 330 L320 330 L340 382 L20 382 Z" fill="{MAD3}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<path d="M60 345 L300 345" stroke="#f3c48f" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
    c += f'<rect x="18" y="380" width="324" height="22" rx="8" fill="{MAD2}" stroke="{O}" stroke-width="7"/>'
    c += f'<rect x="30" y="398" width="40" height="192" rx="10" fill="{MAD}" stroke="{O}" stroke-width="7"/>'
    c += f'<rect x="290" y="398" width="40" height="192" rx="10" fill="{MAD}" stroke="{O}" stroke-width="7"/>'
    c += f'<rect x="70" y="490" width="220" height="20" rx="8" fill="{MAD2}" stroke="{O}" stroke-width="6"/>'
    return svg(360, 630, f'<g transform="translate(0 10)">{c}</g>')


open(f'{OUT}/pinata-de-estrella.svg', 'w').write(pinata())
open(f'{OUT}/silla-de-madera.svg', 'w').write(silla())
