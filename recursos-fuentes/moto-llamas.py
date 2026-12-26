"""Moto deportiva roja con llamas, de lado (viendo a la derecha). Punta del escape en (138, 368) de 960x580.
Uso: python3 moto-llamas.py <carpeta>"""
import sys, math
OUT = sys.argv[1]
O = '#1f1d2b'
ST = f'stroke="{O}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'


def tubo(d, col, w):
    return (f'<path d="{d}" fill="none" stroke="{O}" stroke-width="{w + 14}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def rueda(cx, cy, r, aro):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#33323f" {ST}/><circle cx="{cx}" cy="{cy}" r="{r - 27}" fill="#1b1a26" stroke="{O}" stroke-width="6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r - 32}" fill="none" stroke="{aro}" stroke-width="9"/>'
    for k in range(5):
        a = math.pi * 2 * k / 5 - math.pi / 2
        for d in (-.17, .17):
            x, y = cx + (r - 35) * math.cos(a + d), cy + (r - 35) * math.sin(a + d)
            s += f'<path d="M{cx} {cy} L{x:.0f} {y:.0f}" stroke="{aro}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#c9cfdb" stroke-width="11"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{O}" stroke-width="11" stroke-dasharray="4 19"/>'
    s += f'<path d="M{cx - r * .74:.0f} {cy - r * .48:.0f} A{r - 13} {r - 13} 0 0 1 {cx - r * .12:.0f} {cy - r * .87:.0f}" fill="none" stroke="#6b6a7c" stroke-width="8" stroke-linecap="round"/>'
    return s + f'<circle cx="{cx}" cy="{cy}" r="20" fill="#c9cfdb" stroke="{O}" stroke-width="7"/>'


def moto(col, osc, luz, llamas):
    p = [rueda(170, 430, 120, luz), rueda(780, 430, 120, luz)]
    p.append(tubo('M170 430 L410 402', '#aab2c4', 22))
    p.append(f'<path d="M66 352 Q112 288 196 292 Q262 296 300 356 L272 366 Q236 326 184 324 Q124 322 92 364 Z" fill="#33323f" {ST}/>')
    p.append(tubo('M780 430 L700 190', '#f2b830', 20))
    p.append(f'<path d="M684 330 Q726 276 800 286 Q872 298 904 362 L878 372 Q838 322 786 318 Q738 316 706 350 Z" fill="{col}" {ST}/>')
    # motor
    p.append(f'<path d="M352 262 L620 262 L640 452 L392 452 Z" fill="#4a4a5c" {ST}/>')
    for k in range(4):
        p.append(f'<path d="M392 {312 + k * 26} L520 {312 + k * 26}" stroke="#8d95a8" stroke-width="9" stroke-linecap="round"/>')
    p.append(f'<circle cx="438" cy="404" r="36" fill="#c9cfdb" {ST}/><circle cx="438" cy="404" r="13" fill="#7d8598" stroke="{O}" stroke-width="5"/>')
    # colita, asiento y calavera
    p.append(f'<path d="M404 256 L300 270 L128 190 Q92 168 120 150 L236 152 Q300 160 322 212 L404 226 Z" fill="{col}" {ST}/>')
    p.append(f'<path d="M150 186 L300 256 L396 244" fill="none" stroke="{osc}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<path d="M166 150 Q240 122 296 164 L308 190 Q246 164 172 166 Z" fill="#33323f" {ST}/>')
    p.append(f'<path d="M300 206 Q350 230 414 214 L410 246 Q340 254 292 236 Z" fill="#33323f" {ST}/>')
    p.append(f'<path d="M124 148 L96 144 Q82 164 106 178 L132 180 Z" fill="#ff5a4d" {ST}/>')
    # carenado con ventila
    cuerpo = 'M612 176 Q700 150 772 196 Q826 226 830 254 Q800 282 748 292 L714 344 Q716 420 676 470 Q664 484 640 484 L408 490 Q380 488 376 462 L450 446 Q506 430 520 380 L540 300 L566 246 Z'
    p.append(f'<path d="{cuerpo}" fill="{col}" {ST}/>')
    p.append(f'<path d="M398 474 L634 470 Q656 468 666 450 Q700 402 698 344 L640 428 Q620 450 590 452 L384 462 Z" fill="{osc}"/>')
    p.append(f'<path d="M590 316 L668 304 L650 336 L582 346 Z M576 366 L644 356 L622 388 L566 394 Z" fill="#1b1a26" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>')
    # tanque
    p.append(f'<path d="M402 236 Q404 138 512 126 Q604 122 634 176 L584 248 Q486 276 402 236 Z" fill="{col}" {ST}/>')
    p.append(f'<path d="M414 234 Q500 250 600 220 L580 242 Q486 266 414 234 Z" fill="{osc}"/><path d="M446 178 Q470 146 528 142" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".65"/>')
    if llamas:
        p.append(f'<path d="M812 246 L706 214 L742 246 L640 226 L690 266 L586 272 L672 296 L748 282 Q786 274 812 246 Z" fill="#ffc532" stroke="{O}" stroke-width="5" stroke-linejoin="round"/><path d="M790 250 L728 236 L748 258 L690 252 L716 272 L752 272 Q776 264 790 250 Z" fill="#ff7a1f"/>')
        p.append(f'<path d="M606 192 L540 166 L560 188 L494 176 L528 204 L470 206 L530 226 L586 216 Z" fill="#ffc532" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>')
    else:
        p.append(f'<path d="M640 206 L742 262 L690 270 L720 300 L612 240 L664 236 Z" fill="#fff" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>')
        p.append(f'<path d="M462 214 L530 172 L520 198 L570 190 L500 230 L510 206 Z" fill="#fff" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>')
    # parabrisas, faro, manubrio y espejo
    p.append(f'<path d="M634 170 L612 84 Q700 80 768 194 Q700 156 634 170 Z" fill="#bfe4f7" fill-opacity=".9" {ST}/><path d="M640 104 Q684 112 716 150" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')
    p.append(f'<path d="M770 206 Q818 226 824 250 Q796 258 766 244 Z" fill="#fff3b0" {ST}/>')
    p.append(tubo('M616 168 L566 142', '#33323f', 20))
    p.append(tubo('M668 126 L664 72', '#33323f', 7) + f'<ellipse cx="660" cy="56" rx="32" ry="18" fill="#bfe4f7" stroke="{O}" stroke-width="7"/>')
    # escape
    p.append(tubo('M470 456 Q420 470 350 424', '#c9cfdb', 18))
    p.append(f'<g transform="translate(285 405) rotate(14)"><path d="M-148 -28 L70 -30 Q88 0 70 30 L-148 32 Q-160 2 -148 -28 Z" fill="#c9cfdb" {ST}/><path d="M-120 -12 L58 -14" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M-96 -28 L-96 30 M44 -30 L44 30" stroke="{O}" stroke-width="7"/><ellipse cx="-148" cy="2" rx="11" ry="26" fill="#1b1a26" stroke="{O}" stroke-width="6"/></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="580" viewBox="0 0 960 580">{"".join(p)}</svg>'


open(f'{OUT}/moto-llamas.svg', 'w').write(moto('#e2303a', '#a81c2a', '#ffb03a', True))
