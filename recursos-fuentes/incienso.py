"""Imagen «Incienso con humito» (varita en su platito de barro). Uso: python3 incienso.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#3a2418'

# varita y platito (dos veces: primero en blanco grueso para el borde de estampita)
varita = 'M150 548 L232 300'
plato = 'M64 540 Q64 512 180 512 Q296 512 296 540 Q296 586 180 590 Q64 586 64 540 Z'
base = 'M130 520 Q150 478 180 478 Q210 478 230 520 Z'


def piezas(borde):
    if borde:
        w = 'fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round" stroke-linecap="round"'
        return (f'<path d="{varita}" {w}/><path d="{plato}" {w}/><path d="{base}" {w}/>'
                '<circle cx="232" cy="300" r="14" fill="#fff"/>')
    c = f'<path d="{varita}" stroke="{O}" stroke-width="15" stroke-linecap="round"/>'
    c += f'<path d="{varita}" stroke="#a5653a" stroke-width="7" stroke-linecap="round"/>'
    c += f'<path d="{plato}" fill="#d77b4a" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    c += '<path d="M84 532 Q180 552 276 532" fill="none" stroke="#f4a678" stroke-width="7" stroke-linecap="round"/>'
    c += f'<path d="{base}" fill="#b85f35" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    for x in (150, 180, 210):
        c += f'<circle cx="{x}" cy="566" r="6" fill="#f1c27a"/>'
    c += '<circle cx="232" cy="300" r="22" fill="#ffb347" opacity=".35"/>'
    c += f'<circle cx="232" cy="300" r="9" fill="#ff7a2f" stroke="{O}" stroke-width="4"/>'
    c += '<circle cx="230" cy="297" r="3" fill="#fff3b0"/>'
    return c


humo = ''
for w, op, d in ((30, .28, 'M232 290 C200 240 270 210 236 160 C206 116 266 84 232 30'),
                 (18, .45, 'M232 290 C200 240 270 210 236 160 C206 116 266 84 232 30'),
                 (16, .3, 'M234 250 C276 220 286 176 258 140 C240 116 260 96 286 80'),
                 (12, .5, 'M234 250 C276 220 286 176 258 140 C240 116 260 96 286 80'),
                 (14, .3, 'M230 220 C190 196 176 160 200 126 C214 108 196 86 176 70')):
    humo += f'<path d="{d}" fill="none" stroke="#d9d0ee" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'
humo += '<path d="M232 290 C200 240 270 210 236 160" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".55"/>'

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="620" viewBox="0 0 360 620">'
       f'{humo}{piezas(True)}{piezas(False)}</svg>')
open(f'{OUT}/incienso.svg', 'w').write(svg)
