"""Carro tuneado con bocinas (vidrios transparentes: mete a alguien atrás), cono de bocina, cuarto con ventana
(el hueco deja ver lo que haya atrás) y la calle de frente al atardecer. Uso: python3 carro-bocinas.py <carpeta>"""
import sys, math, re, os
OUT = sys.argv[1]
O = '#1f1a2b'


def bocina(cx, cy, r, aro='#c9cfdb'):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{aro}" stroke="{O}" stroke-width="8"/>'
    for k in range(8):
        a = math.pi * 2 * k / 8 + .4
        s += f'<circle cx="{cx + (r - 8) * math.cos(a):.0f}" cy="{cy + (r - 8) * math.sin(a):.0f}" r="{max(3, r * .05):.0f}" fill="{O}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r * .82:.0f}" fill="#2c2838" stroke="{O}" stroke-width="6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r * .64:.0f}" fill="none" stroke="#ff4fd8" stroke-width="{r * .07:.0f}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r * .52:.0f}" fill="#4a4560"/><circle cx="{cx}" cy="{cy}" r="{r * .26:.0f}" fill="#1c1826" stroke="{O}" stroke-width="5"/>'
    s += f'<path d="M{cx - r * .44:.0f} {cy - r * .1:.0f} A{r * .45:.0f} {r * .45:.0f} 0 0 1 {cx:.0f} {cy - r * .44:.0f}" fill="none" stroke="#8d86ad" stroke-width="{r * .08:.0f}" stroke-linecap="round"/>'
    return s


def rueda(cx, cy, r):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2c2a36" stroke="{O}" stroke-width="8"/><circle cx="{cx}" cy="{cy}" r="{r * .7:.0f}" fill="#e6ebf3" stroke="{O}" stroke-width="7"/>'
    for k in range(5):
        a = math.pi * 2 * k / 5 - math.pi / 2
        a1, a2 = a - .34, a + .34
        s += f'<path d="M{cx} {cy} L{cx + r * .6 * math.cos(a1):.0f} {cy + r * .6 * math.sin(a1):.0f} A{r * .6:.0f} {r * .6:.0f} 0 0 1 {cx + r * .6 * math.cos(a2):.0f} {cy + r * .6 * math.sin(a2):.0f} Z" fill="#7d8598" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>'
    return s + f'<circle cx="{cx}" cy="{cy}" r="{r * .16:.0f}" fill="#ffd84a" stroke="{O}" stroke-width="5"/>'


def carro():
    st = f'stroke="{O}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    v1 = 'M560 158 L742 158 L872 330 L560 330 Z'
    v2 = 'M318 158 L522 158 L522 330 L232 330 Z'
    cuerpo = 'M100 350 Q100 322 150 316 L270 134 Q286 112 316 112 L748 112 Q776 112 794 134 L926 318 L1120 344 Q1172 356 1176 410 L1180 520 Q1180 548 1150 548 L110 548 Q84 548 84 520 Z'
    c = '<defs><radialGradient id="neon" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3fe0" stop-opacity=".95"/><stop offset=".6" stop-color="#b23bff" stop-opacity=".55"/><stop offset="1" stop-color="#6a3bff" stop-opacity="0"/></radialGradient></defs>'
    c += '<ellipse cx="640" cy="640" rx="630" ry="66" fill="url(#neon)"/>'
    # alerón
    c += f'<path d="M150 316 L128 238 M232 200 L206 226" {st}/><path d="M36 214 L250 214 L262 244 L40 244 Z" fill="#c22436" {st}/>'
    # cajón de bocinas en el techo
    c += f'<rect x="330" y="14" width="400" height="100" rx="14" fill="#3a3450" {st}/>'
    for x in (392, 480, 580, 668):
        c += bocina(x, 64, 40)
    # vidrios (transparentes) y cuerpo con huecos
    c += f'<path d="{v1} {v2}" fill="#4a2f86" fill-opacity=".32"/><path d="M590 180 L650 180 L600 310 L590 310 Z M350 180 L400 180 L320 310 L280 310 Z" fill="#fff" opacity=".28"/>'
    c += f'<path d="{cuerpo} {v1} {v2}" fill="#e8283c" fill-rule="evenodd" {st}/>'
    c += '<path d="M112 470 L1172 470 L1174 520 Q1174 540 1150 540 L112 540 Q92 540 92 520 Z" fill="#a8182c"/>'
    c += '<path d="M300 126 L752 126 M170 334 L262 334 M940 334 L1110 356" fill="none" stroke="#ff8f98" stroke-width="10" stroke-linecap="round"/>'
    # rayo decorativo
    c += f'<path d="M842 372 L1090 392 L1010 412 L1120 440 L900 426 L968 408 Z" fill="#fff" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'
    # puerta y bocinas grandes
    c += f'<path d="M540 112 L540 540" {st}/><path d="M835 345 L835 470" stroke="{O}" stroke-width="7"/>'
    c += bocina(452, 432, 92) + bocina(660, 432, 92)
    c += f'<rect x="770" y="372" width="48" height="16" rx="8" fill="#e6ebf3" stroke="{O}" stroke-width="6"/>'
    # faros, placa y defensa
    c += f'<path d="M1118 384 L1172 392 L1176 440 L1130 434 Z" fill="#fff3b0" {st}/><path d="M86 380 L126 380 L126 440 L84 440 Z" fill="#ff7a5c" {st}/>'
    c += f'<path d="M1100 520 L1200 520 L1200 556 L1080 556 Z" fill="#c9cfdb" {st}/><path d="M60 520 L160 520 L160 556 L60 556 Z" fill="#c9cfdb" {st}/>'
    c += f'<path d="M20 566 L90 566 L90 588 L20 588 Z" fill="#8d95a8" stroke="{O}" stroke-width="7"/>'
    # ruedas
    for x in (258, 968):
        c += f'<path d="M{x - 112} 556 A112 112 0 0 1 {x + 112} 556 Z" fill="#241f30" {st}/>' + rueda(x, 562, 88)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">{c}</svg>'


def ventana():
    """Pared con ventana: el hueco es transparente. 1080x1920."""
    x0, y0, y1 = 330, 300, 1230
    hueco = f'M{x0} {y0} L1100 {y0} L1100 {y1} L{x0} {y1} Z'
    st = f'stroke="{O}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
    c = ('<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b5524d"/><stop offset="1" stop-color="#d9775c"/></linearGradient>'
         '<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c4f38"/><stop offset="1" stop-color="#7a3829"/></linearGradient>'
         '<linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d1f4e"/><stop offset=".5" stop-color="#b02f63"/><stop offset="1" stop-color="#8f2556"/></linearGradient></defs>')
    c += f'<path d="M-10 -10 L1090 -10 L1090 1930 L-10 1930 Z {hueco}" fill="url(#w)" fill-rule="evenodd"/>'
    for k in range(0, 1080, 90):
        c += f'<path d="M{k} 0 L{k} {290 if k > 300 else 1540}" stroke="#fff" stroke-width="22" opacity=".05"/>'
        if k > 300: c += f'<path d="M{k} 1330 L{k} 1540" stroke="#fff" stroke-width="22" opacity=".05"/>'
    # marco
    m = 34
    c += f'<path d="M{x0 - m} {y0 - m} L1100 {y0 - m} L1100 {y0} L{x0} {y0} L{x0} {y1} L{x0 - m} {y1} Z" fill="#f6e3bd" {st}/>'
    c += f'<rect x="{x0}" y="560" width="780" height="30" fill="#f6e3bd" {st}/><rect x="{x0 - 60}" y="{y1}" width="860" height="66" fill="#f6e3bd" {st}/><rect x="{x0 - 34}" y="{y1 + 66}" width="820" height="30" fill="#dcbf8d" {st}/>'
    c += f'<path d="M{x0 + 60} 330 L{x0 + 190} 330 L{x0 + 60} 520 Z M{x0 + 300} 330 L{x0 + 350} 330 L{x0 + 210} 540 L{x0 + 160} 540 Z" fill="#fff" opacity=".16"/>'
    # cortina con amarre
    c += f'<rect x="-10" y="150" width="1100" height="24" rx="12" fill="#d8b04a" {st}/>'
    c += f'<path d="M40 162 L330 162 Q340 520 200 820 Q190 850 214 900 Q262 1100 250 1400 L20 1400 Q40 800 40 162 Z" fill="url(#t)" {st}/>'
    for a, b, d in ((110, 120, 90), (185, 150, 140), (260, 180, 195)):
        c += f'<path d="M{a} 172 Q{a + 6} 520 {b} 836 Q{b + 4} 1100 {d} 1390" fill="none" stroke="#5f1540" stroke-width="7" opacity=".7"/>'
    c += f'<path d="M46 812 Q130 880 214 822 L220 862 Q130 924 44 856 Z" fill="#f2c94c" {st}/>'
    # macetita en la repisa
    for a in (-55, -28, 0, 28, 55):
        c += f'<path d="M960 1130 Q930 1040 960 970 Q990 1040 960 1130 Z" transform="rotate({a} 960 1130)" fill="#4fa04a" stroke="{O}" stroke-width="7"/>'
    c += f'<path d="M898 1126 L1022 1126 L1004 1232 L916 1232 Z" fill="#d9774a" {st}/><rect x="888" y="1108" width="144" height="30" rx="8" fill="#e98f5e" {st}/>'
    # zoclo y piso de madera
    c += f'<rect x="-10" y="1540" width="1100" height="46" fill="#5a2734" {st}/><rect x="-10" y="1586" width="1100" height="350" fill="url(#f)" {st}/>'
    y = 1586
    for f, h in enumerate((56, 72, 94, 130)):
        c += f'<path d="M0 {y + h} L1080 {y + h}" stroke="{O}" stroke-width="6" opacity=".7"/>'
        for k in range(4):
            xx = 120 + k * 300 + (150 if f % 2 else 0)
            c += f'<path d="M{xx} {y} L{xx - 14} {y + h}" stroke="{O}" stroke-width="6" opacity=".7"/>'
        y += h
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{c}</svg>'


def atardecer(svg):
    """La calle de frente con cielo de atardecer, ventanas prendidas y todo en sombra morada."""
    svg = svg.replace('#7cc6f2', '#6a45b0').replace('#d8f0fb', '#ffb27a').replace('fill="#b9d8c4"', 'fill="#8a5a97"').replace('#cfe9f7', '#ffe08a')
    w, h = re.search(r'width="(\d+)" height="(\d+)"', svg).groups()
    capa = f'<rect width="{w}" height="{h}" fill="#c3a4e2" style="mix-blend-mode:multiply"/>'
    return svg.replace('fill="#ffffff" opacity=".95"', 'fill="#ff9fb0" opacity=".9"').replace('</svg>', capa + '</svg>')


open(f'{OUT}/carro-bocinas.svg', 'w').write(carro())
open(f'{OUT}/cono-bocina.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="220" height="220" viewBox="0 0 220 220">{bocina(110, 110, 100)}</svg>')
open(f'{OUT}/cuarto-ventana.svg', 'w').write(ventana())
aqui = os.path.dirname(os.path.abspath(__file__))
for o in ('vertical', 'horizontal'):
    open(f'{OUT}/calle-de-frente-tarde-{o}.svg', 'w').write(atardecer(open(f'{aqui}/calle-de-frente-{o}.svg').read()))
