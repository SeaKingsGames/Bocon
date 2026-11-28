"""Marco de escarcha: orillas congeladas + carámbanos arriba + copitos en las esquinas.
Genera una versión vertical (1080x1920) y una horizontal (1920x1080) con fondo transparente."""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
rng = np.random.default_rng(7)


def ruido(w, h, escalas=(8, 16, 32, 64), semilla=0):
    r = np.random.default_rng(semilla)
    tot = np.zeros((h, w))
    amp, suma = 1.0, 0
    for s in escalas:
        g = r.random((h // s + 2, w // s + 2))
        im = Image.fromarray((g * 255).astype(np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        tot += amp * np.array(im)[s:s + h, s:s + w] / 255
        suma += amp
        amp *= .55
    return tot / suma


def copo(d, cx, cy, r, col, ancho):
    for k in range(6):
        a = k * math.pi / 3
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line([(cx, cy), (x1, y1)], fill=col, width=ancho)
        for f in (.45, .7):
            bx, by = cx + r * f * math.cos(a), cy + r * f * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 4
                d.line([(bx, by), (bx + r * .28 * math.cos(b), by + r * .28 * math.sin(b))], fill=col, width=max(2, ancho - 2))


def marco(W, H, semilla):
    yy, xx = np.mgrid[0:H, 0:W]
    m = min(W, H)
    # distancia a la orilla, las esquinas se congelan más
    d = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy]).astype(float)
    dc = np.minimum(np.hypot(xx, yy), np.hypot(W - 1 - xx, yy))
    dc = np.minimum(dc, np.minimum(np.hypot(xx, H - 1 - yy), np.hypot(W - 1 - xx, H - 1 - yy)))
    n = ruido(W, H, semilla=semilla)
    ancho = m * .10 * (.55 + .9 * n)
    esq = np.clip(1 - dc / (m * .55), 0, 1) ** 1.5 * m * .22
    lim = ancho + esq
    a = np.clip(1 - d / lim, 0, 1) ** 1.3
    fino = ruido(W, H, escalas=(2, 4, 8), semilla=semilla + 1)
    a = np.clip(a * (.75 + .5 * fino), 0, 1) * .92
    # color: blanco en la orilla, azul hielo hacia adentro
    t = np.clip(d / (lim + 1e-6), 0, 1)[..., None]
    c0, c1 = np.array([250, 253, 255]), np.array([170, 220, 245])
    rgb = c0 * (1 - t) + c1 * t
    img = Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), 'RGBA')
    # velo azul muy leve en toda la pantalla (se siente frío)
    velo = Image.new('RGBA', (W, H), (150, 205, 240, 34))
    img = Image.alpha_composite(velo, img)

    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(capa)
    # carámbanos colgando de arriba
    x = -10
    r2 = np.random.default_rng(semilla + 2)
    while x < W:
        w = r2.integers(int(m * .025), int(m * .055))
        L = r2.integers(int(m * .06), int(m * .2))
        pts = [(x, -4), (x + w, -4), (x + w * .55, L)]
        d2.polygon(pts, fill=(205, 238, 252, 245), outline=(70, 130, 170, 255), width=max(3, m // 300))
        d2.line([(x + w * .25, 6), (x + w * .45, L * .7)], fill=(255, 255, 255, 230), width=max(3, m // 270))
        x += w + r2.integers(-int(m * .008), int(m * .02))
    # franja de hielo donde nacen
    d2.rectangle([0, 0, W, int(m * .018)], fill=(225, 245, 255, 250))
    d2.line([(0, int(m * .018)), (W, int(m * .018))], fill=(70, 130, 170, 255), width=max(3, m // 300))
    # copitos en las esquinas
    for (cx, cy, r) in [(.08, .06, .07), (.92, .07, .06), (.07, .93, .08), (.93, .94, .065), (.17, .14, .035), (.85, .86, .04)]:
        copo(d2, cx * W, cy * H, r * m, (255, 255, 255, 235), max(4, m // 160))
    capa = capa.filter(ImageFilter.SMOOTH)
    return Image.alpha_composite(img, capa)


v = marco(1080, 1920, 1)
v.save(f'{OUT}/escarcha-vertical.webp', 'WEBP', quality=88, method=6)
h = marco(1920, 1080, 3)
h.save(f'{OUT}/escarcha-horizontal.webp', 'WEBP', quality=88, method=6)
print('ok')
