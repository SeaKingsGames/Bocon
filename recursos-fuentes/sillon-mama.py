"""Imagen «Sillón floreado de mamá» (con carpetitas tejidas). Uso: python3 sillon-mama.py <carpeta>"""
import sys, math
OUT = sys.argv[1]
O = '#2a1f24'
TELA, TELA2 = '#b4513f', '#93402f'


def carpetita(cx, cy, r, n=14):
    """Carpetita tejida: medio círculo con orilla de ondas y hoyitos."""
    pts = []
    for i in range(n + 1):
        a = math.pi * i / n
        pts.append((cx - math.cos(a) * r, cy + math.sin(a) * r))
    d = f'M{cx - r - 6:.0f} {cy:.0f} '
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ux, uy = (mx - cx) / r, (my - cy) / r
        d += f'Q{mx + ux * 16:.0f} {my + uy * 16:.0f} {x1:.0f} {y1:.0f} '
    d += f'L{cx + r + 6:.0f} {cy:.0f} Z'
    s = f'<path d="{d}" fill="#fbf6ea" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>'
    for k, rr in ((n, r * .72), (n - 4, r * .42)):
        for i in range(1, k):
            a = math.pi * i / k
            s += f'<circle cx="{cx - math.cos(a) * rr:.0f}" cy="{cy + math.sin(a) * rr:.0f}" r="{r * .05:.1f}" fill="none" stroke="#d9cdb4" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy + r * .12:.0f}" r="{r * .12:.0f}" fill="none" stroke="#d9cdb4" stroke-width="3"/>'
    return s


flor = ('<pattern id="f" width="64" height="64" patternUnits="userSpaceOnUse">'
        f'<rect width="64" height="64" fill="{TELA}"/>'
        '<g transform="translate(18 18)"><ellipse cx="-9" cy="4" rx="7" ry="4" fill="#5f7d43" transform="rotate(-30)"/>'
        + ''.join(f'<circle cx="{math.cos(a) * 6:.1f}" cy="{math.sin(a) * 6:.1f}" r="5" fill="#f4d9a6"/>' for a in [i * 1.2566 for i in range(5)])
        + '<circle r="3.5" fill="#e59b3a"/></g>'
        '<g transform="translate(50 48) scale(.8)"><ellipse cx="9" cy="-5" rx="7" ry="4" fill="#5f7d43" transform="rotate(-20)"/>'
        + ''.join(f'<circle cx="{math.cos(a) * 6:.1f}" cy="{math.sin(a) * 6:.1f}" r="5" fill="#f6b8a8"/>' for a in [i * 1.2566 + .6 for i in range(5)])
        + '<circle r="3.5" fill="#e59b3a"/></g>'
        '<circle cx="46" cy="14" r="2.5" fill="#f4d9a6"/><circle cx="12" cy="48" r="2.5" fill="#f4d9a6"/></pattern>')

c = f'<defs>{flor}</defs>'
# patas de madera
for x in (112, 388):
    c += f'<path d="M{x - 16} 430 L{x + 16} 430 L{x + 10} 482 L{x - 10} 482 Z" fill="#8a5631" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
# respaldo
c += f'<path d="M92 300 L92 120 Q92 34 180 30 L340 30 Q428 34 428 120 L428 300 Z" fill="url(#f)" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<path d="M130 300 L130 140 Q132 84 190 80 L330 80 Q388 84 390 140 L390 300" fill="none" stroke="{TELA2}" stroke-width="6" opacity=".55"/>'
# botones capitonados
for x, y in ((200, 150), (260, 130), (320, 150), (230, 220), (290, 220)):
    c += f'<circle cx="{x}" cy="{y}" r="7" fill="{TELA2}" stroke="{O}" stroke-width="4"/>'
c += carpetita(260, 32, 84)
# cojín del asiento
c += f'<rect x="108" y="290" width="304" height="78" rx="30" fill="url(#f)" stroke="{O}" stroke-width="9"/>'
c += f'<path d="M132 304 Q260 292 388 304" fill="none" stroke="#fff" stroke-width="7" opacity=".35" stroke-linecap="round"/>'
# frente y faldón
c += f'<path d="M96 356 L424 356 L424 420 Q424 436 408 436 L112 436 Q96 436 96 420 Z" fill="url(#f)" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<path d="M100 404 L420 404" stroke="{TELA2}" stroke-width="7"/>'
for i in range(11):
    x = 112 + i * 29.6
    c += f'<path d="M{x:.0f} 406 L{x:.0f} 432" stroke="{TELA2}" stroke-width="4"/>'
# descansabrazos
for lado in (-1, 1):
    cx = 260 + lado * 190
    d = (f'M{cx - 52} 436 L{cx - 52} 230 Q{cx - 52} 178 {cx} 176 Q{cx + 52} 178 {cx + 52} 230 L{cx + 52} 436 '
         f'Q{cx + 52} 448 {cx + 40} 448 L{cx - 40} 448 Q{cx - 52} 448 {cx - 52} 436 Z')
    c += f'<path d="{d}" fill="url(#f)" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
    c += f'<path d="M{cx - 30} 214 Q{cx} 196 {cx + 30} 214" fill="none" stroke="#fff" stroke-width="7" opacity=".35" stroke-linecap="round"/>'
    c += carpetita(cx, 182, 50, 9)

open(f'{OUT}/sillon-de-mama.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="500" viewBox="0 0 520 500">{c}</svg>')
