"""Íconos de redes estilo estampita (seguir, campanita, comentar, galería, like) y la chancla.
Uso: python3 redes.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#14182b'


def svg(c, w=400, h=400):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def insignia(k, col, col2, glifo):
    """Cuadrito redondeado de color con el dibujo en blanco, borde blanco grueso y brillo."""
    c = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/>'
         f'<stop offset="1" stop-color="{col2}"/></linearGradient></defs>')
    c += '<rect x="50" y="50" width="300" height="300" rx="84" fill="#fff" stroke="#fff" stroke-width="44"/>'
    c += f'<rect x="50" y="50" width="300" height="300" rx="84" fill="url(#g)" stroke="{O}" stroke-width="10"/>'
    c += '<path d="M92 120 Q96 82 136 78 L230 78" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".45"/>'
    c += glifo
    open(f'{OUT}/{k}.svg', 'w').write(svg(c))


B = f'fill="#fff" stroke="{O}" stroke-width="9" stroke-linejoin="round"'

insignia('seguir', '#ff4f86', '#e0245e',
         f'<circle cx="178" cy="158" r="44" {B}/>'
         f'<path d="M96 292 Q96 222 178 222 Q260 222 260 292 Z" {B}/>'
         f'<path d="M268 168 L268 248 M228 208 L308 208" stroke="{O}" stroke-width="40" stroke-linecap="round"/>'
         f'<path d="M268 168 L268 248 M228 208 L308 208" stroke="#fff" stroke-width="22" stroke-linecap="round"/>')
insignia('campanita', '#ffc23a', '#f08a00',
         f'<circle cx="200" cy="296" r="24" {B}/>'
         f'<path d="M200 96 Q262 98 270 176 L276 236 Q280 262 304 278 L96 278 Q120 262 124 236 L130 176 Q138 98 200 96 Z" {B}/>'
         f'<circle cx="200" cy="92" r="14" {B}/>'
         '<path d="M300 112 Q324 140 322 178 M100 112 Q76 140 78 178" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
insignia('comentar', '#4fb0ff', '#1f7fe0',
         f'<path d="M110 120 Q110 96 136 96 L264 96 Q290 96 290 120 L290 236 Q290 260 264 260 L178 260 L128 306 L134 260 Q110 260 110 236 Z" {B}/>'
         + ''.join(f'<circle cx="{x}" cy="178" r="15" fill="{O}"/>' for x in (154, 200, 246)))
insignia('galeria', '#a07cff', '#6d3fe0',
         f'<rect x="96" y="112" width="208" height="176" rx="22" {B}/>'
         '<path d="M112 272 L170 196 L210 244 L238 214 L288 272 Z" fill="#7a5ad6"/>'
         '<circle cx="250" cy="156" r="20" fill="#ffc23a"/>'
         f'<rect x="96" y="112" width="208" height="176" rx="22" fill="none" stroke="{O}" stroke-width="9"/>')
insignia('like', '#ff5a6a', '#e0213a',
         f'<path d="M200 300 C120 248 92 210 92 168 C92 128 122 104 154 104 C178 104 192 118 200 134 '
         f'C208 118 222 104 246 104 C278 104 308 128 308 168 C308 210 280 248 200 300 Z" {B}/>'
         '<ellipse cx="146" cy="150" rx="18" ry="11" fill="#ffd0d6" transform="rotate(-35 146 150)"/>')

# chancla vista desde arriba, un poquito ladeada
sole = ('M150 40 C215 40 248 92 246 160 C244 220 222 262 220 310 C218 360 246 410 240 452 '
        'C234 494 196 512 160 512 C120 512 88 494 84 452 C80 404 108 360 104 310 C100 252 66 214 66 154 C66 88 96 40 150 40 Z')
c = f'<g transform="rotate(-12 160 280)">'
c += f'<path d="{sole}" fill="#fff" stroke="#fff" stroke-width="44" stroke-linejoin="round"/>'
c += f'<path d="{sole}" fill="#1f6fb8" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
c += f'<path d="{sole}" fill="#58b4f0" transform="translate(160 280) scale(.86) translate(-160 -286)"/>'
c += '<path d="M120 76 Q150 64 180 76" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
for y in (380, 410, 440, 470):
    c += f'<path d="M124 {y} L196 {y}" stroke="#3d93d4" stroke-width="7" stroke-linecap="round"/>'
c += f'<path d="M158 128 Q96 170 84 250 M158 128 Q224 170 236 250" fill="none" stroke="{O}" stroke-width="38" stroke-linecap="round"/>'
c += '<path d="M158 128 Q96 170 84 250 M158 128 Q224 170 236 250" fill="none" stroke="#ff5a4f" stroke-width="22" stroke-linecap="round"/>'
c += '<path d="M150 140 Q112 172 102 220" fill="none" stroke="#ffb3a8" stroke-width="6" stroke-linecap="round"/>'
c += f'<circle cx="158" cy="126" r="17" fill="#ff5a4f" stroke="{O}" stroke-width="8"/>'
c += '</g>'
open(f'{OUT}/chancla.svg', 'w').write(svg(c, 320, 560))
