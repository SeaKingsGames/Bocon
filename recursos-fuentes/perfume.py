"""Frasco de perfume con atomizador. Uso: python3 perfume.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#2a1f33'
c = ''
c += f'<path d="M150 90 L150 60 Q150 46 164 46 L196 46 Q210 46 210 60 L210 90 Z" fill="#d4a93c" stroke="{O}" stroke-width="8"/>'
c += f'<path d="M210 66 Q260 60 280 92 Q300 130 270 150" fill="none" stroke="{O}" stroke-width="8" stroke-linecap="round"/>'
c += f'<ellipse cx="270" cy="168" rx="30" ry="34" fill="#ff7aa8" stroke="{O}" stroke-width="8"/>'
c += f'<path d="M80 150 Q80 96 140 92 L220 92 Q280 96 280 150 L280 320 Q280 360 240 360 L120 360 Q80 360 80 320 Z" fill="#c9a3ff" fill-opacity=".9" stroke="{O}" stroke-width="9" stroke-linejoin="round"/>'
c += '<path d="M100 300 L100 160 Q100 120 140 116" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".6"/>'
c += f'<rect x="120" y="200" width="120" height="90" rx="14" fill="#fff6e0" stroke="{O}" stroke-width="6"/>'
c += f'<path d="M180 222 C168 210 150 220 164 236 L180 252 L196 236 C210 220 192 210 180 222 Z" fill="#ff5a86"/>'
c += '<path d="M134 274 L226 274" stroke="#d6c7a8" stroke-width="5" stroke-linecap="round"/>'
blanco = c.replace(O, '#fff').replace('stroke-width="8"', 'stroke-width="34"').replace('stroke-width="9"', 'stroke-width="34"')
open(f'{OUT}/perfume.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="340" height="400" viewBox="0 0 340 400"><g>{blanco}</g><g>{c}</g></svg>')
