"""Audífonos inalámbricos (par) y audífonos inalámbricos enredados. Uso: python3 audifonos.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#2a2f3d'


def bud(x, y, rot, flip=1):
    """Un audífono genérico: cabeza redonda con tallo."""
    s = f'<g transform="translate({x} {y}) rotate({rot}) scale({flip} 1)">'
    s += f'<rect x="-17" y="10" width="34" height="120" rx="17" fill="#fdfdff" stroke="{O}" stroke-width="8"/>'
    s += f'<ellipse cx="0" cy="0" rx="46" ry="40" fill="#fdfdff" stroke="{O}" stroke-width="8"/>'
    s += '<ellipse cx="-14" cy="-4" rx="16" ry="13" fill="#3d4352"/>'
    s += '<ellipse cx="18" cy="-18" rx="12" ry="6" fill="#fff" opacity=".9"/>'
    s += '<path d="M8 30 L8 118" stroke="#d6dae4" stroke-width="7" stroke-linecap="round"/>'
    s += f'<rect x="-11" y="116" width="22" height="10" rx="4" fill="#c9ced9"/>'
    return s + '</g>'


def borde(contenido):
    """Borde blanco de estampita alrededor de todo."""
    blanco = contenido.replace(O, '#fff').replace('stroke-width="8"', 'stroke-width="36"')
    blanco = blanco.replace('stroke-width="14"', 'stroke-width="36"')
    return f'<g>{blanco}</g><g>{contenido}</g>'


def svg(nombre, c, w=520, h=440):
    open(f'{OUT}/{nombre}.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>')


# el par, separados
par = bud(170, 150, -12) + bud(350, 150, 12, -1)
svg('audifonos-inalambricos', borde(par))

# enredados: los dos tallos cruzados y un nudo de hilo mágico
r = random.Random(4)
nudo = ''
pts = []
for i in range(26):
    a = r.uniform(0, 2 * math.pi)
    rr = r.uniform(30, 95)
    pts.append((260 + math.cos(a) * rr * 1.25, 250 + math.sin(a) * rr * .8))
d = f'M{pts[0][0]:.0f} {pts[0][1]:.0f} ' + ' '.join(
    f'Q{(pts[i][0] + pts[i + 1][0]) / 2 + r.uniform(-60, 60):.0f} {(pts[i][1] + pts[i + 1][1]) / 2 + r.uniform(-50, 50):.0f} '
    f'{pts[i + 1][0]:.0f} {pts[i + 1][1]:.0f}' for i in range(len(pts) - 1))
nudo += f'<path d="{d}" fill="none" stroke="{O}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
nudo += f'<path d="{d}" fill="none" stroke="#e9ecf3" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
enr = bud(200, 120, 28) + bud(320, 120, -28, -1) + nudo
enr += ''.join(f'<path d="M{x} {y} l{dx} {dy}" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
               for x, y, dx, dy in ((80, 120, -30, -14), (78, 170, -34, 4), (440, 120, 30, -14), (442, 170, 34, 4)))
svg('audifonos-enredados', borde(enr), 520, 400)
