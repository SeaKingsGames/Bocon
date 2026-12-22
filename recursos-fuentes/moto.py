"""Moto de lado (viendo a la derecha) y flamazo de escape. Uso: python3 moto.py <carpeta>"""
import sys, math
OUT = sys.argv[1]
O = '#1f1d2b'


def linea(d, col, w):
    """Tubo con contorno: primero el trazo oscuro ancho y encima el de color."""
    return (f'<path d="{d}" fill="none" stroke="{O}" stroke-width="{w + 14}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def rueda(cx, cy, r):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#33323f" stroke="{O}" stroke-width="8"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r - 26}" fill="#e9eef5" stroke="{O}" stroke-width="7"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r - 40}" fill="#8b93a6"/>'
    for k in range(8):
        a = math.pi * k / 8
        dx, dy = (r - 38) * math.cos(a), (r - 38) * math.sin(a)
        s += f'<path d="M{cx - dx:.0f} {cy - dy:.0f} L{cx + dx:.0f} {cy + dy:.0f}" stroke="#eef2f8" stroke-width="7"/>'
    s += f'<path d="M{cx - r * .72:.0f} {cy - r * .5:.0f} A{r - 13} {r - 13} 0 0 1 {cx - r * .1:.0f} {cy - r * .87:.0f}" fill="none" stroke="#6b6a7c" stroke-width="8" stroke-linecap="round"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="22" fill="#c9cfdb" stroke="{O}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="7" fill="{O}"/>'
    return s


def moto():
    rojo, rojo2, cromo = '#e23a3a', '#b3242c', '#cfd6e2'
    p = []
    p.append(rueda(180, 430, 125))
    p.append(rueda(760, 430, 125))
    # brazo trasero, amortiguador y horquilla
    p.append(linea('M180 430 L400 420', cromo, 16))
    p.append(linea('M205 420 L270 265', '#f2c230', 14))
    p.append(linea('M760 430 L655 160', cromo, 20))
    # salpicaderas
    p.append(f'<path d="M50 372 Q100 262 220 272 Q290 280 318 340 L292 352 Q262 310 210 306 Q130 304 86 384 Z" fill="{rojo}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append(f'<path d="M652 352 Q700 272 790 288 Q862 304 890 372 L862 380 Q832 326 776 320 Q716 316 680 366 Z" fill="{rojo}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    # chasis
    p.append(linea('M300 270 L400 440 L590 440 L650 220', '#3a3947', 18))
    # motor con aletas
    p.append(f'<rect x="395" y="345" width="190" height="112" rx="34" fill="#8d95a8" stroke="{O}" stroke-width="8"/>')
    p.append(f'<circle cx="455" cy="405" r="36" fill="{cromo}" stroke="{O}" stroke-width="7"/><circle cx="455" cy="405" r="14" fill="#8d95a8" stroke="{O}" stroke-width="5"/>')
    p.append(f'<path d="M492 262 L590 262 L574 356 L482 356 Z" fill="#aab2c4" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    for k in range(4):
        y = 280 + k * 19
        p.append(f'<path d="M{484 - k * 2} {y} L{594 - k * 4} {y}" stroke="{O}" stroke-width="6" stroke-linecap="round"/>')
    # escape
    p.append(linea('M575 330 Q640 400 560 470 L330 478', cromo, 18))
    p.append(f'<path d="M95 452 L335 456 Q352 478 335 500 L95 512 Q80 482 95 452 Z" fill="{cromo}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append(f'<path d="M115 468 L320 470" stroke="#fff" stroke-width="9" stroke-linecap="round"/><ellipse cx="96" cy="482" rx="10" ry="24" fill="#33323f"/>')
    # asiento y tanque
    p.append(f'<path d="M160 236 Q170 196 230 206 Q300 222 370 214 Q440 206 448 246 Q440 282 370 278 L230 272 Q168 270 160 236 Z" fill="#33323f" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append('<path d="M190 226 Q220 214 262 224" fill="none" stroke="#6b6a7c" stroke-width="8" stroke-linecap="round"/>')
    p.append(f'<path d="M425 262 Q430 170 530 160 Q640 156 660 216 Q640 276 560 278 Q470 284 425 262 Z" fill="{rojo}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append(f'<path d="M437 256 Q540 250 648 234 Q624 274 560 276 Q470 282 437 256 Z" fill="{rojo2}"/>')
    p.append('<path d="M468 208 Q490 178 545 176" fill="none" stroke="#ff9a94" stroke-width="13" stroke-linecap="round"/>')
    p.append(f'<path d="M520 232 l34 -34 l-6 22 l30 -4 l-38 38 l8 -24 z" fill="#ffd84a" stroke="{O}" stroke-width="4" stroke-linejoin="round"/>')
    # faro, manubrio y espejo
    p.append(f'<path d="M668 150 Q730 128 752 168 Q756 212 706 218 Q668 214 668 150 Z" fill="{cromo}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="742" cy="172" rx="16" ry="34" transform="rotate(-10 742 172)" fill="#fff3b0" stroke="{O}" stroke-width="6"/>')
    p.append(linea('M656 170 L640 92 L596 78', cromo, 12))
    p.append(linea('M604 80 L556 72', '#33323f', 20))
    p.append(linea('M640 96 L662 40', cromo, 7))
    p.append(f'<ellipse cx="668" cy="30" rx="30" ry="20" fill="#bfe4f7" stroke="{O}" stroke-width="7"/>')
    # calavera (luz trasera)
    p.append(f'<path d="M160 226 L118 222 Q104 240 118 258 L162 254 Z" fill="#ff5a4d" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="920" height="580" viewBox="0 0 920 580">{"".join(p)}</svg>')


def flamazo():
    def fl(k, col, extra=''):
        pts = [(1, .5), (.78, .2), (.55, .3), (.42, .05), (.3, .32), (0, .22), (.16, .48), (.02, .7), (.3, .66), (.44, .95), (.56, .7), (.8, .8)]
        cx, cy = .62, .5
        d = ' L'.join(f'{(cx + (x - cx) * k) * 380 + 30:.0f} {(cy + (y - cy) * k) * 240 + 30:.0f}' for x, y in pts)
        return f'<path d="M{d} Z" fill="{col}" stroke-linejoin="round" {extra}/>'
    c = fl(1, '#fff', 'stroke="#fff" stroke-width="34"')
    c += fl(1, '#ff7a1f', f'stroke="{O}" stroke-width="9"') + fl(.68, '#ffc532') + fl(.36, '#fff6cf')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="440" height="300" viewBox="0 0 440 300">{c}</svg>'


open(f'{OUT}/moto.svg', 'w').write(moto())
open(f'{OUT}/flamazo-escape.svg', 'w').write(flamazo())
