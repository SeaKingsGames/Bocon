"""Perrito tierno sentado (feliz y fastidiado). Uso: python3 perrito.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#3b2414'
PIEL, OREJA, PANZA = '#eab47a', '#b8733d', '#fff1dc'


def perrito(fastidiado):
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
    if fastidiado:
        p.append(f'<path d="M190 186 L258 198" stroke="{O}" stroke-width="9" stroke-linecap="round"/>')
        p.append(f'<path d="M342 182 Q378 160 414 176" stroke="{O}" stroke-width="9" stroke-linecap="round" fill="none"/>')
    # nariz y boca
    p.append(f'<path d="M272 276 Q300 262 328 276 Q326 300 300 306 Q274 300 272 276 Z" fill="#2b1a10"/>')
    p.append('<ellipse cx="290" cy="276" rx="9" ry="5" fill="#fff" opacity=".7"/>')
    if not fastidiado:
        p.append(f'<path d="M300 306 L300 318 M262 316 Q281 340 300 318 Q319 340 338 316" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>')
        p.append(f'<path d="M286 330 Q300 362 314 330 Z" fill="#ff6f8a" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>')
    else:
        p.append(f'<path d="M300 306 L300 320 M270 330 L330 326" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    c = ''.join(p)
    blanco = c.replace(O, '#fff').replace('stroke-width="9"', 'stroke-width="40"').replace('stroke-width="10"', 'stroke-width="40"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="720" viewBox="0 0 600 720">'
            f'<g>{blanco}</g><g>{c}</g></svg>')


open(f'{OUT}/perrito-tierno.svg', 'w').write(perrito(False))
open(f'{OUT}/perrito-fastidiado.svg', 'w').write(perrito(True))
