"""Perrito tierno sentado (feliz, fastidiado y triste) y perrhijo en carriola (contento y llorando).
Uso: python3 perrito.py <carpeta>"""
import sys, re
OUT = sys.argv[1]
O = '#3b2414'
PIEL, OREJA, PANZA = '#eab47a', '#b8733d', '#fff1dc'


def lagrimas():
    s = ''
    for x, k in ((196, -1), (404, 1)):
        s += f'<path d="M{x - 14} 262 C{x - 20 + k * 8} 300 {x - 22 + k * 14} 340 {x - 14 + k * 16} 372 Q{x + k * 18} 388 {x + 14 + k * 16} 372 C{x + 22 + k * 10} 340 {x + 18 + k * 6} 300 {x + 14} 262 Z" fill="#7fd0ff" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'
        s += f'<path d="M{x - 2 + k * 3} 282 Q{x - 4 + k * 10} 320 {x + k * 14} 352" stroke="#e6f7ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return s


def perrito(estado, partes=False):
    fastidiado, triste = estado == 'fastidiado', estado == 'triste'
    p = []
    # cola, cuerpo, patas
    p.append(f'<path d="M420 560 C500 540 520 470 490 440 C470 470 450 500 410 515 Z" fill="{PIEL}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>')
    p.append(f'<path d="M180 640 C150 520 190 420 300 410 C410 420 450 520 420 640 C380 670 220 670 180 640 Z" fill="{PIEL}" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
    p.append(f'<path d="M240 630 C230 560 250 490 300 480 C350 490 370 560 360 630 Z" fill="{PANZA}"/>')
    for x in (150, 450):
        p.append(f'<ellipse cx="{x}" cy="625" rx="58" ry="42" fill="{PIEL}" stroke="{O}" stroke-width="9"/>')
    for x in (250, 350):
        p.append(f'<ellipse cx="{x}" cy="648" rx="40" ry="30" fill="{PANZA}" stroke="{O}" stroke-width="9"/>')
        p.append(f'<path d="M{x - 12} 640 L{x - 12} 656 M{x + 12} 640 L{x + 12} 656" stroke="{O}" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<path d="M215 350 L385 350 L395 440 L205 440 Z" fill="{PIEL}"/>')
    # collar con placa
    p.append(f'<path d="M205 418 Q300 460 395 418 L398 448 Q300 492 202 448 Z" fill="#4aa3ff" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    p.append(f'<path d="M300 470 C286 456 266 468 282 484 L300 500 L318 484 C334 468 314 456 300 470 Z" fill="#ffcc33" stroke="{O}" stroke-width="6"/>')
    cuerpo, p = p, []
    # cabeza y orejas
    for s in (-1, 1):
        x = 300 + s * 150
        p.append(f'<path d="M{300 + s * 105} 120 C{x + s * 70} 110 {x + s * 80} 260 {x + s * 30} 330 C{x} 360 {x - s * 40} 330 {x - s * 35} 290 '
                 f'C{x - s * 40} 220 {x - s * 50} 150 {300 + s * 105} 120 Z" fill="{OREJA}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="300" cy="235" rx="168" ry="150" fill="{PIEL}" stroke="{O}" stroke-width="10"/>')
    p.append(f'<path d="M190 150 Q300 70 410 150" fill="none" stroke="#f6cf9e" stroke-width="16" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="300" cy="300" rx="92" ry="64" fill="{PANZA}"/>')
    # cachetes
    op = '.35' if fastidiado else '.75'
    for x in (180, 420):
        p.append(f'<ellipse cx="{x}" cy="290" rx="30" ry="18" fill="#ff8fa6" opacity="{op}"/>')
    # ojos
    for x in (225, 375):
        if not fastidiado:
            p.append(f'<ellipse cx="{x}" cy="230" rx="40" ry="46" fill="#2b1a10"/>')
            p.append(f'<ellipse cx="{x - 12}" cy="214" rx="15" ry="17" fill="#fff"/>')
            p.append(f'<circle cx="{x + 14}" cy="250" r="7" fill="#fff"/>')
            p.append(f'<path d="M{x - 6} 266 Q{x} 272 {x + 6} 266" stroke="#7a4a2a" stroke-width="3" fill="none"/>')
        else:
            p.append(f'<ellipse cx="{x}" cy="238" rx="40" ry="34" fill="#fff" stroke="{O}" stroke-width="6"/>')
            p.append(f'<circle cx="{x - 20}" cy="246" r="17" fill="#2b1a10"/>')
            p.append(f'<path d="M{x - 46} 232 L{x + 46} 232 L{x + 46} 196 L{x - 46} 196 Z" fill="{PIEL}"/>')
            p.append(f'<path d="M{x - 44} 232 L{x + 44} 232" stroke="{O}" stroke-width="7" stroke-linecap="round"/>')
    if triste:
        p.append(f'<path d="M184 182 Q210 156 252 152 M416 182 Q390 156 348 152" stroke="{O}" stroke-width="9" stroke-linecap="round" fill="none"/>')
        p.append(lagrimas())
    if fastidiado:
        p.append(f'<path d="M190 186 L258 198" stroke="{O}" stroke-width="9" stroke-linecap="round"/>')
        p.append(f'<path d="M342 182 Q378 160 414 176" stroke="{O}" stroke-width="9" stroke-linecap="round" fill="none"/>')
    # nariz y boca
    p.append(f'<path d="M272 276 Q300 262 328 276 Q326 300 300 306 Q274 300 272 276 Z" fill="#2b1a10"/>')
    p.append('<ellipse cx="290" cy="276" rx="9" ry="5" fill="#fff" opacity=".7"/>')
    if triste:
        p.append(f'<path d="M300 306 L300 316 M262 344 Q270 322 284 330 Q300 316 316 330 Q330 322 338 344" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    elif not fastidiado:
        p.append(f'<path d="M300 306 L300 318 M262 316 Q281 340 300 318 Q319 340 338 316" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>')
        p.append(f'<path d="M286 330 Q300 362 314 330 Z" fill="#ff6f8a" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>')
    else:
        p.append(f'<path d="M300 306 L300 320 M270 330 L330 326" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if partes:
        return ''.join(p)
    return calcomania(''.join(cuerpo + p), 600, 720)


def calcomania(c, w, h):
    """Orilla blanca de estampita: el mismo dibujo en blanco y con línea gruesa, abajo."""
    blanco = re.sub(r'stroke-width="(8|9|10|11)"', 'stroke-width="40"', c.replace(O, '#fff'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g>{blanco}</g><g>{c}</g></svg>'


def perrhijo(estado):
    """Perrito con gorrito de bebé en su carriola; contento trae chupón."""
    A, B, C = '#7cc6f5', '#4a9fe0', '#fff'
    ST = f'stroke="{O}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    c = f'<path d="M640 560 Q730 540 748 430" fill="none" stroke="{O}" stroke-width="30" stroke-linecap="round"/><path d="M640 560 Q730 540 748 430" fill="none" stroke="#c9cfdb" stroke-width="13" stroke-linecap="round"/>'
    c += f'<path d="M94 560 C70 180 220 60 390 60 C560 60 716 180 690 560 Z" fill="{B}" {ST}/>'
    c += f'<path d="M150 560 C130 260 250 130 390 130 C530 130 654 260 634 560 Z" fill="#2f6fae"/>'
    c += f'<path d="M390 62 L390 128 M228 116 L268 172 M552 116 L512 172 M124 262 L172 282 M660 262 L610 282" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
    cab = perrito('triste' if estado == 'triste' else 'tierno', True)
    # gorrito con holanes
    cab += f'<path d="M136 214 C104 34 496 34 464 214 Q300 100 136 214 Z" fill="{C}" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
    for k in range(9):
        t = k / 8; x = (1 - t) ** 2 * 136 + 2 * t * (1 - t) * 300 + t * t * 464; y = (1 - t) ** 2 * 214 + 2 * t * (1 - t) * 100 + t * t * 214
        cab += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="23" fill="{A}" stroke="{O}" stroke-width="6"/>'
    cab += f'<path d="M300 58 L262 34 Q250 62 262 88 Z M300 58 L338 34 Q350 62 338 88 Z" fill="#ff8fb0" stroke="{O}" stroke-width="7" stroke-linejoin="round"/><circle cx="300" cy="60" r="13" fill="#ff6f98" stroke="{O}" stroke-width="6"/>'
    if estado != 'triste':
        cab += f'<ellipse cx="300" cy="334" rx="46" ry="27" fill="#ff8fb0" stroke="{O}" stroke-width="7"/><circle cx="300" cy="352" r="21" fill="none" stroke="{O}" stroke-width="18"/><circle cx="300" cy="352" r="21" fill="none" stroke="#ffd84a" stroke-width="8"/><circle cx="300" cy="332" r="11" fill="#ffd84a" stroke="{O}" stroke-width="5"/>'
    c += f'<g transform="translate(96 142)">{cab}</g>'
    # canasta, patitas y llantas
    c += f'<path d="M250 740 L210 830 M534 740 L574 830" stroke="{O}" stroke-width="26" stroke-linecap="round"/><path d="M250 740 L210 830 M534 740 L574 830" stroke="#c9cfdb" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="M86 548 L698 548 Q704 760 520 768 L264 768 Q80 760 86 548 Z" fill="{A}" {ST}/><path d="M112 640 Q140 744 264 750 L520 750 Q644 744 672 640 Q600 716 392 716 Q184 716 112 640 Z" fill="{B}"/>'
    c += f'<rect x="70" y="524" width="644" height="52" rx="26" fill="{C}" {ST}/>'
    for x in (300, 484):
        c += f'<ellipse cx="{x}" cy="540" rx="46" ry="34" fill="{PANZA}" stroke="{O}" stroke-width="9"/><path d="M{x - 13} 540 L{x - 13} 560 M{x + 13} 540 L{x + 13} 560" stroke="{O}" stroke-width="6" stroke-linecap="round"/>'
    c += f'<path d="M392 700 C330 654 338 612 366 612 Q384 612 392 630 Q400 612 418 612 C446 612 454 654 392 700 Z" fill="#ff8fb0" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    for x in (204, 580):
        c += f'<circle cx="{x}" cy="846" r="62" fill="#4a4858" {ST}/><circle cx="{x}" cy="846" r="30" fill="#e6ebf3" stroke="{O}" stroke-width="7"/><circle cx="{x}" cy="846" r="9" fill="{O}"/>'
    return calcomania(f'<g transform="translate(24 -10)">{c}</g>', 820, 940)


for n in ('tierno', 'fastidiado', 'triste'):
    open(f'{OUT}/perrito-{n}.svg', 'w').write(perrito(n))
open(f'{OUT}/perrhijo.svg', 'w').write(perrhijo('contento'))
open(f'{OUT}/perrhijo-llorando.svg', 'w').write(perrhijo('triste'))
