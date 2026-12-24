"""Rejas de celda (van enfrente) y banca de parque. Uso: python3 rejas-banca.py <carpeta>"""
import sys
OUT = sys.argv[1]
O = '#1b1d2e'


def rejas():
    c = ('<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b6076"/><stop offset=".35" stop-color="#aab1c6"/><stop offset=".6" stop-color="#767c93"/><stop offset="1" stop-color="#474b5f"/></linearGradient>'
         '<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b6076"/><stop offset=".35" stop-color="#aab1c6"/><stop offset=".6" stop-color="#767c93"/><stop offset="1" stop-color="#474b5f"/></linearGradient></defs>')
    for k in range(4):
        x = 135 + 270 * k
        c += f'<rect x="{x - 19}" y="-20" width="38" height="1960" fill="url(#b)" stroke="{O}" stroke-width="8"/>'
    for y in (330, 1250, 1700):
        c += f'<rect x="-20" y="{y}" width="1120" height="42" fill="url(#h)" stroke="{O}" stroke-width="8"/>'
        for k in range(4):
            c += f'<circle cx="{135 + 270 * k}" cy="{y + 21}" r="10" fill="#c9cfdf" stroke="{O}" stroke-width="5"/>'
    c += f'<rect x="850" y="1130" width="190" height="280" rx="18" fill="#6d738a" stroke="{O}" stroke-width="10"/><rect x="872" y="1152" width="146" height="236" rx="10" fill="none" stroke="#9aa1b8" stroke-width="6"/>'
    c += f'<circle cx="945" cy="1240" r="24" fill="{O}"/><path d="M936 1250 L954 1250 L962 1320 L928 1320 Z" fill="{O}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{c}</svg>'


def banca():
    st = f'stroke="{O}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    c = ''
    for x in (120, 780):
        c += f'<path d="M{x - 26} 60 L{x + 6} 60 L{x + 20} 300 L{x + 44} 470 L{x + 8} 470 L{x - 6} 330 Z" fill="#3b4056" {st}/><path d="M{x - 40} 470 L{x - 24} 320 L{x + 8} 320 L{x - 2} 470 Z" fill="#2e3245" {st}/>'
    for y, h in ((70, 46), (130, 46), (190, 46)):
        c += f'<rect x="40" y="{y}" width="820" height="{h}" rx="14" fill="#c98a4b" {st}/><path d="M70 {y + 14} L300 {y + 14} M340 {y + 28} L620 {y + 28}" stroke="#e6b27a" stroke-width="6" stroke-linecap="round"/>'
    c += f'<path d="M50 282 L850 282 L880 336 L20 336 Z" fill="#dba061" {st}/><path d="M36 310 L864 310" stroke="{O}" stroke-width="6"/><rect x="18" y="336" width="864" height="30" rx="10" fill="#a86d36" {st}/>'
    for x in (62, 838):
        c += f'<path d="M{x} 232 Q{x + (-34 if x < 400 else 34)} 236 {x + (-36 if x < 400 else 36)} 300" fill="none" stroke="{O}" stroke-width="30" stroke-linecap="round"/><path d="M{x} 232 Q{x + (-34 if x < 400 else 34)} 236 {x + (-36 if x < 400 else 36)} 300" fill="none" stroke="#3b4056" stroke-width="14" stroke-linecap="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="490" viewBox="0 0 900 490">{c}</svg>'


open(f'{OUT}/rejas-celda.svg', 'w').write(rejas())
open(f'{OUT}/banca.svg', 'w').write(banca())
