"""Imagen «Bote de palomitas». Uso: python3 palomitas.py <carpeta>"""
import sys, random
OUT = sys.argv[1]
O = '#14182b'
rnd = random.Random(2)
bote = 'M80 170 L320 170 L290 470 L110 470 Z'
c = f'<path d="{bote}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
pops = [(rnd.uniform(90, 310), rnd.uniform(70, 175), rnd.uniform(30, 44)) for _ in range(16)]
for x, y, r in pops:
    c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r + 20:.0f}" fill="#fff"/>'
for x, y, r in sorted(pops, key=lambda p: p[1]):
    c += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#fff6d6" stroke="{O}" stroke-width="6"/>'
    c += f'<circle cx="{x - r * .3:.0f}" cy="{y + r * .2:.0f}" r="{r * .45:.0f}" fill="#ffe08a" opacity=".8"/>'
c += f'<path d="{bote}" fill="#ffffff" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
for k in range(5):
    x0, x1 = 80 + k * 48, 80 + k * 48 + 24
    c += f'<path d="M{x0 + 4} 172 L{x1 + 4} 172 L{110 + (x1 - 80) * .75:.0f} 468 L{110 + (x0 - 80) * .75:.0f} 468 Z" fill="#e63946"/>'
c += f'<path d="{bote}" fill="none" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += f'<rect x="70" y="160" width="260" height="34" rx="10" fill="#ffd23f" stroke="{O}" stroke-width="8"/>'
open(f'{OUT}/bote-de-palomitas.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="520" viewBox="0 0 400 520">{c}</svg>')
