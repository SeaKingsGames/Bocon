"""Imágenes «Plato vacío» (con migajas y tenedor) y «Vaso de agua». Uso: python3 plato-vacio.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#14182b'


def svg(w, h, c):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def plato():
    c = ''
    # borde blanco de estampita
    c += '<ellipse cx="300" cy="140" rx="262" ry="98" fill="#fff" stroke="#fff" stroke-width="40"/>'
    c += f'<ellipse cx="300" cy="150" rx="262" ry="98" fill="#d9dde3" stroke="{O}" stroke-width="7"/>'      # canto
    c += f'<ellipse cx="300" cy="138" rx="262" ry="96" fill="#fbfbf7" stroke="{O}" stroke-width="7"/>'
    c += '<ellipse cx="300" cy="140" rx="178" ry="60" fill="#eef0ee" stroke="#c9cdd2" stroke-width="5"/>'
    c += '<path d="M150 112 Q300 70 450 112" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".9"/>'
    # embarrado de salsa y migajas
    c += '<path d="M205 150 Q240 128 290 140 Q330 150 360 136" fill="none" stroke="#d9573f" stroke-width="12" stroke-linecap="round" opacity=".55"/>'
    for (x, y, r, col) in [(240, 120, 6, '#d9a45b'), (262, 165, 5, '#c98a3f'), (330, 118, 4, '#d9a45b'), (372, 160, 6, '#e0b36e'),
                           (300, 172, 4, '#c98a3f'), (214, 140, 4, '#e0b36e'), (395, 132, 5, '#d9a45b'), (285, 112, 3, '#c98a3f')]:
        c += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{O}" stroke-width="2"/>'
    c += '<path d="M318 168 l14 -6 l4 10 z" fill="#7cb342" stroke="{O}" stroke-width="2"/>'.replace('{O}', O)
    # tenedor
    c += (f'<g transform="rotate(-14 420 150)"><rect x="330" y="146" width="150" height="14" rx="7" fill="#b8bec8" stroke="{O}" stroke-width="5"/>'
          f'<path d="M478 140 h40 M478 148 h44 M478 156 h44 M478 164 h40" stroke="{O}" stroke-width="5" stroke-linecap="round"/>'
          f'<rect x="470" y="138" width="16" height="30" rx="6" fill="#b8bec8" stroke="{O}" stroke-width="5"/></g>')
    return svg(600, 270, c)


def vaso():
    cuerpo = 'M30 40 L190 40 L172 300 Q170 318 150 318 L70 318 Q50 318 48 300 Z'
    agua = 'M42 150 L178 150 L172 300 Q170 312 150 312 L70 312 Q50 312 48 300 Z'
    c = f'<path d="{cuerpo}" fill="#fff" stroke="#fff" stroke-width="40" stroke-linejoin="round"/>'
    c += f'<path d="{cuerpo}" fill="#eaf6fb" stroke="none"/>'
    c += f'<path d="{agua}" fill="#8fd0f0"/>'
    c += '<ellipse cx="110" cy="150" rx="68" ry="12" fill="#b9e4f7" stroke="#5fb3dc" stroke-width="4"/>'
    c += '<path d="M62 70 L74 290" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/>'
    c += f'<path d="{cuerpo}" fill="none" stroke="{O}" stroke-width="7" stroke-linejoin="round"/>'
    c += f'<ellipse cx="110" cy="40" rx="80" ry="14" fill="#f5fbfd" stroke="{O}" stroke-width="7"/>'
    return svg(220, 360, c)


open(f'{OUT}/plato-vacio.svg', 'w').write(plato())
open(f'{OUT}/vaso-de-agua.svg', 'w').write(vaso())
