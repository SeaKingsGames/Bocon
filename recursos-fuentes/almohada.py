"""Almohada (acostada, esponjosa, con rayitas). Uso: python3 almohada.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a2440'
F = 'M70 90 Q40 40 90 50 Q300 20 510 50 Q560 40 530 90 Q560 170 530 250 Q560 300 510 290 Q300 320 90 290 Q40 300 70 250 Q40 170 70 90 Z'
c = f'<clipPath id="f"><path d="{F}"/></clipPath>'
c += f'<path d="{F}" fill="#fbf7ee"/>'
for x in range(90, 540, 62):
    c += f'<path d="M{x} 0 Q{x + (x - 300) * .08:.0f} 170 {x} 340" fill="none" stroke="#8fb8e8" stroke-width="12" clip-path="url(#f)"/>'
c += '<path d="M60 230 Q300 285 540 230 L540 330 L60 330 Z" fill="#6b6fa0" opacity=".16" clip-path="url(#f)"/>'
c += '<path d="M130 85 Q300 62 470 85" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".9"/>'
c += f'<path d="{F}" fill="none" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
c += f'<path d="M92 82 Q112 96 118 122 M508 82 Q488 96 482 122 M92 258 Q112 246 118 222 M508 258 Q488 246 482 222" fill="none" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
b = f'<path d="{F}" fill="#fff" stroke="#fff" stroke-width="36" stroke-linejoin="round"/>'
open(f'{OUT}/almohada.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="340" viewBox="0 0 600 340">{b}{c}</svg>')
