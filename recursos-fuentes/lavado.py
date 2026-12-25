"""Lavar la camioneta: camioneta de lado, montón de espuma, cubeta con jabón, portarretratos vacío y celular con
llamada entrante (el círculo es un hueco: pon a alguien atrás). Uso: python3 lavado.py <carpeta>"""
import sys, math, random
OUT = sys.argv[1]
O = '#1f1a2b'
ST = f'stroke="{O}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'


def svg(w, h, c): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def espumar(bolas, borde=10, sem=3):
    """Une círculos en un solo montón: contorno abajo, relleno encima, sombras y burbujitas."""
    random.seed(sem)
    s = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}" stroke="{O}" stroke-width="{borde * 2}"/>' for x, y, r in bolas)
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d3e9fb"/>' for x, y, r in bolas)
    s += ''.join(f'<circle cx="{x - r * .07:.0f}" cy="{y - r * .12:.0f}" r="{r * .9:.0f}" fill="#fff"/>' for x, y, r in bolas)
    for x, y, r in bolas:
        s += f'<path d="M{x + r * .28:.0f} {y + r * .5:.0f} A{r * .58:.0f} {r * .58:.0f} 0 0 0 {x + r * .56:.0f} {y + r * .06:.0f}" fill="none" stroke="#a9cdec" stroke-width="{max(4, r * .1):.0f}" stroke-linecap="round"/>'
        if r > 34:
            a, d, q = random.random() * 6.28, r * .4, r * .15
            s += f'<circle cx="{x + d * math.cos(a):.0f}" cy="{y + d * math.sin(a):.0f}" r="{q:.0f}" fill="#eaf6ff" stroke="#8fbfe6" stroke-width="4"/>'
    return s


def burbuja(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff3ff" fill-opacity=".75" stroke="{O}" stroke-width="6"/><path d="M{x - r * .5:.0f} {y - r * .05:.0f} A{r * .5:.0f} {r * .5:.0f} 0 0 1 {x - r * .05:.0f} {y - r * .5:.0f}" fill="none" stroke="#fff" stroke-width="{max(4, r * .2):.0f}" stroke-linecap="round"/>'


def rueda(x, y, r):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2c2a36" {ST}/><circle cx="{x}" cy="{y}" r="{r * .62:.0f}" fill="#dfe5ee" stroke="{O}" stroke-width="8"/>'
    for k in range(6):
        a = math.pi * k / 3
        s += f'<circle cx="{x + r * .4 * math.cos(a):.0f}" cy="{y + r * .4 * math.sin(a):.0f}" r="{r * .1:.0f}" fill="#7d8598" stroke="{O}" stroke-width="4"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="{r * .2:.0f}" fill="#aab2c2" stroke="{O}" stroke-width="6"/>'


def camioneta():
    cuerpo = 'M64 300 L556 300 L600 100 Q608 66 646 66 L826 66 Q858 66 874 94 L976 278 L1160 304 Q1216 314 1222 372 L1228 506 Q1228 540 1194 540 L90 540 Q60 540 60 508 Z'
    c = f'<ellipse cx="640" cy="640" rx="610" ry="34" fill="{O}" opacity=".22"/>'
    c += f'<path d="{cuerpo}" fill="#3f8ae6" {ST}/>'
    c += '<path d="M66 446 L1224 446 L1226 506 Q1226 534 1194 534 L92 534 Q66 534 66 506 Z" fill="#2a64b5"/>'
    c += '<path d="M640 84 L826 84 M84 320 L540 320 M985 296 L1150 320" fill="none" stroke="#9cc8ff" stroke-width="12" stroke-linecap="round"/>'
    # vidrios
    c += f'<path d="M640 118 L728 118 L728 282 L604 282 Z M752 118 L826 118 Q838 118 846 132 L926 282 L752 282 Z" fill="#cdeafc" {ST}/>'
    c += '<path d="M672 134 L708 134 L660 266 L632 266 Z M780 134 L812 134 L790 266 L766 266 Z" fill="#fff" opacity=".7"/>'
    # caja, puertas y manijas
    c += f'<path d="M48 282 L566 282 L566 316 L48 316 Z" fill="#2a64b5" {ST}/>'
    c += f'<path d="M576 316 L576 540 M740 300 L740 540 M946 300 L934 452" fill="none" stroke="{O}" stroke-width="8" stroke-linecap="round"/>'
    c += f'<rect x="668" y="344" width="50" height="18" rx="9" fill="#e6ebf3" stroke="{O}" stroke-width="6"/><rect x="766" y="344" width="50" height="18" rx="9" fill="#e6ebf3" stroke="{O}" stroke-width="6"/>'
    c += f'<path d="M922 238 L968 226 Q986 224 986 244 L986 274 L934 280 Z" fill="#2a64b5" {ST}/>'
    # faros y defensas
    c += f'<path d="M1158 344 L1216 354 L1222 416 L1172 408 Z" fill="#fff3b0" {ST}/><path d="M62 342 L104 342 L104 422 L62 422 Z" fill="#ff6a55" {ST}/>'
    c += f'<rect x="1116" y="498" width="136" height="48" rx="16" fill="#c9cfdb" {ST}/><rect x="34" y="498" width="124" height="48" rx="16" fill="#c9cfdb" {ST}/>'
    for x in (286, 1000):
        c += f'<path d="M{x - 122} 540 A122 122 0 0 1 {x + 122} 540 Z" fill="#241f30" {ST}/>' + rueda(x, 548, 96)
    return svg(1290, 690, c)


def espuma():
    b = [(70, 212, 50), (140, 166, 62), (228, 128, 76), (330, 112, 84), (430, 134, 74), (516, 176, 60), (580, 220, 46), (240, 196, 60), (340, 190, 60), (440, 200, 60), (180, 230, 56), (290, 222, 70), (400, 226, 66), (490, 240, 48)]
    return svg(660, 340, espumar(b) + burbuja(58, 82, 24) + burbuja(592, 96, 30) + burbuja(494, 36, 18))


def espuma_chorreada():
    b = [(80, 92, 56), (170, 74, 62), (270, 86, 66), (372, 72, 60), (462, 94, 54), (92, 168, 40), (100, 226, 30), (262, 172, 48), (262, 246, 36), (262, 300, 24), (394, 156, 40), (400, 206, 26)]
    return svg(550, 350, espumar(b, sem=8))


def cubeta():
    c = f'<path d="M62 170 Q220 -40 378 170" fill="none" stroke="{O}" stroke-width="26" stroke-linecap="round"/><path d="M62 170 Q220 -40 378 170" fill="none" stroke="#c9cfdb" stroke-width="10" stroke-linecap="round"/>'
    c += f'<path d="M50 176 L390 176 L346 452 Q342 474 318 474 L122 474 Q98 474 94 452 Z" fill="#ffcf3f" {ST}/>'
    c += '<path d="M300 190 L376 190 L336 446 Q334 460 318 460 L262 460 Z" fill="#e3a51f"/><path d="M92 214 L124 420" stroke="#fff2b8" stroke-width="16" stroke-linecap="round"/>'
    c += f'<path d="M62 250 L378 250" stroke="{O}" stroke-width="7" opacity=".5"/>'
    c += espumar([(80, 172, 40), (146, 148, 48), (222, 134, 54), (298, 148, 48), (362, 172, 40), (190, 184, 38), (260, 186, 40), (112, 212, 24), (330, 214, 26)], sem=5)
    return svg(440, 490, c + burbuja(404, 92, 22) + burbuja(44, 104, 16))


def marco():
    """Hueco transparente de 300x360 en (70,70)."""
    c = f'<path d="M20 20 L420 20 L420 480 L20 480 Z M70 70 L70 430 L370 430 L370 70 Z" fill="#c98a3c" fill-rule="evenodd" {ST}/>'
    c += f'<path d="M20 20 L70 70 M420 20 L370 70 M20 480 L70 430 M420 480 L370 430" stroke="{O}" stroke-width="7"/>'
    c += '<path d="M44 40 L396 40 M40 60 L40 440" stroke="#f0c67e" stroke-width="10" stroke-linecap="round" fill="none"/>'
    c += '<path d="M110 84 L170 84 L92 230 L84 230 L84 130 Z M210 84 L236 84 L100 330 L86 330 Z" fill="#fff" opacity=".2"/>'
    return svg(440, 500, c)


def llamada():
    """Círculo transparente de radio 150 en (270,330)."""
    r = 150
    hueco = f'M{270 - r} 330 A{r} {r} 0 1 0 {270 + r} 330 A{r} {r} 0 1 0 {270 - r} 330 Z'
    c = '<defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b46c9"/><stop offset="1" stop-color="#241b5e"/></linearGradient></defs>'
    c += f'<path d="M80 14 L460 14 Q520 14 520 74 L520 946 Q520 1006 460 1006 L80 1006 Q20 1006 20 946 L20 74 Q20 14 80 14 Z {hueco}" fill="#17141f" fill-rule="evenodd" {ST}/>'
    c += f'<path d="M86 44 L454 44 Q490 44 490 80 L490 940 Q490 976 454 976 L86 976 Q50 976 50 940 L50 80 Q50 44 86 44 Z {hueco}" fill="url(#p)" fill-rule="evenodd"/>'
    c += f'<rect x="200" y="62" width="140" height="28" rx="14" fill="#17141f"/>'
    for k, op in ((26, .55), (52, .28)):
        c += f'<circle cx="270" cy="330" r="{r + k}" fill="none" stroke="#fff" stroke-width="10" opacity="{op}"/>'
    c += f'<circle cx="270" cy="330" r="{r}" fill="none" stroke="#fff" stroke-width="12"/>'
    tel = 'M-34 -14 Q-34 -34 -14 -32 L-8 -14 L-18 -6 Q-10 12 6 18 L14 8 L32 14 Q34 34 14 34 Q-32 30 -34 -14 Z'
    for x, col, rot in ((156, '#ef3f4d', 135), (384, '#2fc35f', 0)):
        c += f'<circle cx="{x}" cy="836" r="66" fill="{col}" stroke="{O}" stroke-width="8"/><g transform="translate({x} {836 - (6 if rot else 0)}) rotate({rot}) scale(1.1)"><path d="{tel}" fill="#fff"/></g>'
    c += '<path d="M190 940 L350 940" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    return svg(540, 1020, c)


for n, f in (('camioneta', camioneta), ('espuma', espuma), ('espuma-chorreada', espuma_chorreada), ('cubeta', cubeta), ('portarretratos', marco), ('llamada-entrante', llamada)):
    open(f'{OUT}/{n}.svg', 'w').write(f())
