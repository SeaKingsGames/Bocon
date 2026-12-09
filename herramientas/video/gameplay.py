"""Edición de gameplay estilo Fernanfloo / Rubius: partes del juego con velocidad, zooms de golpe, temblores,
textos que gritan, memes, efectos de sonido, subtítulos, una marioneta de VTuber y música. Python + ffmpeg.

    import sys; sys.path.insert(0, 'herramientas/video')
    from gameplay import Edicion, vtuber
    e = Edicion('toma.mp4', formato='9:16')          # grabación del juego (OBS o grabar.py)
    e.tramo(0, 4)                                    # partes del original, en orden (desde, hasta)
    e.tramo(10, 18, vel=2)                           # acelerado (0.5 = cámara lenta)
    e.tramo(30.5, dur=1.5, vel=0)                    # cuadro congelado
    e.voz('01.mp3', .3); e.voz('02.mp3', 3.1)        # un mp3 por línea, en segundos del video final
    e.subtitulos()                                   # transcribe las voces con Whisper
    e.zoom(5.2, x=.5, y=.4, escala=1.8)
    e.temblor(8.0, 8.6)
    e.texto('¡¿QUÉ?!', 8.0, 9.2, estilo='grito')
    e.sonido('golpes/golpe', 8.0)                    # de sonidos/efectos/ del repo Marionetas
    e.vtuber(vtuber('Lito de frente.marioneta.json', e.pista_voz(), gestos=[('feliz', 0, 3)]))
    e.musica('kevin-macleod-...')                    # siempre lleva música
    e.hoja([1, 5, 8.2], 'revisar.jpg')
    e.render('video.mp4')

Los tiempos de zoom, textos, sonidos y voces son del video final (después de los tramos)."""
import bisect, difflib, glob, json, math, os, re, subprocess, sys, tempfile
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
CACHE = os.environ.get('BOCON_CACHE', os.path.expanduser('~/.cache/bocon-video'))
SONIDOS = os.environ.get('BOCON_SONIDOS', '/home/claude/marionetas/sonidos')
FUENTES = os.path.join(CACHE, 'fuentes')
TAM = {'9:16': (1080, 1920), '16:9': (1920, 1080), '1:1': (1080, 1080)}
EXT = ('.mp3', '.wav', '.ogg', '.m4a', '.flac')


def _ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, args)], check=True)


def _dur(ruta):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ruta],
                                capture_output=True, text=True, check=True).stdout.strip())


def _tiene_audio(ruta):
    return bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index',
                                '-of', 'csv=p=0', ruta], capture_output=True, text=True).stdout.strip())


def _ease(k):  # sale rápido y frena
    k = min(1, max(0, k)); return 1 - (1 - k) ** 3


def _back(k):  # pop con rebote
    k = min(1, max(0, k)); c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2


def fuente(nombre='luckiest-guy', peso=400, tam=80):
    from PIL import ImageFont
    f = os.path.join(FUENTES, f'{nombre}-latin-{peso}-normal.woff')
    if not os.path.exists(f):
        raise FileNotFoundError(f'No está la fuente {f}: corre preparar.sh')
    return ImageFont.truetype(f, tam)


# estilos de texto: fuente, peso, color, contorno, grosor (fracción del tamaño), tamaño (fracción del ancho)
ESTILOS = {
    'grito': ('luckiest-guy', 400, '#ffd23f', '#000000', .12, .15),
    'meme': ('anton', 400, '#ffffff', '#000000', .1, .12),
    'normal': ('onest', 800, '#ffffff', '#000000', .1, .065),
    'rojo': ('luckiest-guy', 400, '#ff4040', '#ffffff', .12, .12),
}


def sprite_texto(texto, estilo='grito', ancho_max=900, tam=None, color=None, contorno=None, W=1080):
    """Texto con contorno grueso como imagen RGBA (numpy)."""
    from PIL import Image, ImageDraw
    fn, peso, col, borde, gr, tm = ESTILOS.get(estilo, ESTILOS['grito'])
    px = int(tam or tm * W); f = fuente(fn, peso, px); sw = max(2, int(px * gr))
    d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    lineas, ln = [], ''
    for w in texto.split():  # renglones que quepan a lo ancho
        p = (ln + ' ' + w).strip()
        if ln and d0.textlength(p, font=f) > ancho_max: lineas.append(ln); ln = w
        else: ln = p
    lineas.append(ln)
    t = '\n'.join(lineas)
    x0, y0, x1, y1 = d0.multiline_textbbox((0, 0), t, font=f, stroke_width=sw, align='center', spacing=px * .08)
    x0, y0, x1, y1 = math.floor(x0), math.floor(y0), math.ceil(x1), math.ceil(y1)  # con varios renglones salen decimales
    im = Image.new('RGBA', (x1 - x0 + 8, y1 - y0 + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).multiline_text((4 - x0, 4 - y0), t, font=f, fill=color or col, stroke_width=sw,
                                      stroke_fill=contorno or borde, align='center', spacing=px * .08)
    return np.array(im)


def blit(dst, spr, cx, cy, op=1.0):
    """Pega un RGBA (numpy) centrado en cx, cy sobre un RGB (numpy)."""
    h, w = spr.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    H, W = dst.shape[:2]; a0, b0 = max(0, x0), max(0, y0); a1, b1 = min(W, x0 + w), min(H, y0 + h)
    if a1 <= a0 or b1 <= b0: return
    s = spr[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
    al = s[..., 3:4].astype(np.float32) * (op / 255.0)
    reg = dst[b0:b1, a0:a1].astype(np.float32)
    dst[b0:b1, a0:a1] = (reg * (1 - al) + s[..., :3].astype(np.float32) * al).astype(np.uint8)


def transformar(spr, esc=1.0, rot=0.0):
    import cv2
    if abs(esc - 1) < 1e-3 and abs(rot) < 1e-3: return spr
    h, w = spr.shape[:2]; d = int(math.hypot(w, h) * max(esc, .05)) + 4
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(rot), esc)
    M[0, 2] += d / 2 - w / 2; M[1, 2] += d / 2 - h / 2
    return cv2.warpAffine(spr, M, (d, d), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def leer_imagen(ruta):
    from PIL import Image
    return np.array(Image.open(ruta).convert('RGBA'))


def buscar_sonido(nombre, raiz=SONIDOS, memes=False):
    """'golpes/golpe' o solo 'golpe' → sonidos/efectos/golpes/golpe.mp3. Con memes=True también busca en memes/ (pueden reclamar el video).
    Las groserías nunca."""
    if os.path.exists(nombre): return nombre
    bases = ['efectos', ''] + (['memes'] if memes else [])
    for b in bases:
        for e in ('',) + EXT:
            r = os.path.join(raiz, b, nombre + e)
            if os.path.isfile(r): return r
    todos = [os.path.relpath(f, raiz) for f in glob.glob(os.path.join(raiz, '**', '*'), recursive=True) if f.endswith(EXT)]
    todos = [t for t in todos if 'groserias' not in t and (memes or not t.startswith('memes'))]
    igual = sorted((t for t in todos if os.path.splitext(os.path.basename(t))[0] == os.path.basename(nombre)), key=lambda t: not t.startswith('efectos'))
    if igual: return os.path.join(raiz, igual[0])  # solo el nombre: 'cuak' → efectos/fails/cuak.mp3
    cerca = difflib.get_close_matches(os.path.basename(nombre), [os.path.splitext(os.path.basename(t))[0] for t in todos], 5, .5)
    raise FileNotFoundError(f'No encontré el sonido «{nombre}». Parecidos: {", ".join(cerca) or "ninguno"} (ver catalogo_sonidos())')


_INICIOS = {}
def _inicio_sonido(ruta, umbral=-40):
    """Segundos de silencio al principio de un archivo (para que el efecto suene justo cuando se pide)."""
    if ruta not in _INICIOS:
        err = subprocess.run(['ffmpeg', '-hide_banner', '-i', ruta, '-af', f'silencedetect=n={umbral}dB:d=0.05', '-f', 'null', '-'],
                             capture_output=True, text=True).stderr
        m = re.search(r'silence_start: (-?[0-9.]+)\s.*?silence_end: ([0-9.]+)', err, re.S)
        _INICIOS[ruta] = float(m.group(2)) if m and float(m.group(1)) <= 0.01 else 0.0
    return _INICIOS[ruta]


def catalogo_sonidos(raiz=SONIDOS, memes=False):
    """{categoría: [nombres]} de efectos/ (y memes/ si se pide; nunca groserías)."""
    out = {}
    for f in sorted(glob.glob(os.path.join(raiz, '**', '*'), recursive=True)):
        if not f.endswith(EXT): continue
        r = os.path.relpath(f, raiz).split(os.sep)
        if r[0] == 'memes' and (not memes or 'groserias' in r): continue
        out.setdefault('/'.join(r[:-1]), []).append(os.path.splitext(r[-1])[0])
    return out


def vtuber(marioneta, voz, salida=None, gestos=(), poses=(), formato='1:1', x=.5, y=.56, escala=2.1, res='720'):
    """Anima una marioneta con lip-sync de la voz (la pista completa, empezando en 0) y la exporta sin fondo (.webm).
    gestos/poses: [(clave, t0, t1)] de Bocón (ver Bocon.catalogo()). y y escala acomodan el encuadre (de la cintura para arriba)."""
    from bocon import Bocon
    salida = salida or os.path.join(tempfile.mkdtemp(), 'vtuber.webm')
    with Bocon() as b:
        b.nuevo(formato)
        ch = b.marioneta(marioneta, x=x, y=y, escala=escala)
        b.voz(ch, voz, t=0)
        if gestos or poses: b.bloques(ch, gestos=list(gestos), poses=list(poses))
        b.js("cur().extra=0;")
        b.exportar_sin_fondo(salida, res=res, fps=30, audio=False)
    return salida


class _Lector:
    """Lee cuadros en orden de un video (rgb24 o rgba) con ffmpeg."""
    def __init__(self, ruta, W, H, rgba=False, alfa_vp9=False):
        self.W, self.H, self.c = W, H, 4 if rgba else 3
        args = ['ffmpeg', '-v', 'error'] + (['-c:v', 'libvpx-vp9'] if alfa_vp9 else []) + ['-i', ruta,
                '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgba' if rgba else 'rgb24', '-']
        self.p = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.ult, self.fin = None, False

    def sig(self):
        if not self.fin:
            b = self.p.stdout.read(self.W * self.H * self.c)
            if len(b) == self.W * self.H * self.c: self.ult = np.frombuffer(b, np.uint8).reshape(self.H, self.W, self.c).copy()
            else: self.fin = True
        return self.ult

    def cerrar(self):  # puede sobrar algún cuadro: se corta sin esperar a que lo mande
        self.p.kill(); self.p.stdout.close(); self.p.wait()


class Edicion:
    def __init__(self, fuente, formato='9:16', fps=30, sonidos=SONIDOS, vol_juego=.45, region=None, relleno=None):
        """region = (x, y, ancho, alto) en fracciones para recortar el área del juego en la grabación.
        relleno: 'desenfoque' (lo que sobra se llena con el mismo video borroso) o 'recorte' (llena la pantalla y corta).
        Por defecto: recorte si la forma es parecida, desenfoque si no."""
        self.fuente, self.formato, self.fps, self.sonidos = fuente, formato, fps, sonidos
        self.W, self.H = TAM[formato]
        self.vol_juego, self.region, self.relleno = vol_juego, region, relleno
        self.tramos, self.voces, self.sfx, self.zooms, self.temblores = [], [], [], [], []
        self.textos, self.imagenes, self.subs, self.dramas = [], [], [], []
        self.vt, self.mus, self.creditos = None, None, []
        self.tmp = tempfile.mkdtemp(prefix='gameplay-')
        self._base = None

    # ---------- línea de tiempo ----------
    def tramo(self, desde, hasta=None, vel=1.0, dur=None):
        """Parte del juego. vel=2 acelerado, .5 cámara lenta, 0 congelado (con dur). Regresa dónde empieza en el video final."""
        largo = self._largo = getattr(self, '_largo', None) or _dur(self.fuente)
        if desde >= largo: raise ValueError(f'La grabación dura {largo:.2f} s: no hay nada en el segundo {desde}')
        if vel == 0:
            if not dur: raise ValueError('Un cuadro congelado necesita dur')
            d = dur
        else:
            if hasta is None: raise ValueError('Falta hasta')
            if hasta > largo: print(f'Aviso: la grabación dura {largo:.2f} s; el tramo {desde}–{hasta} se corta ahí'); hasta = largo
            d = (hasta - desde) / vel
        t = self.dur_tramos()
        self.tramos.append({'s0': desde, 's1': hasta, 'vel': vel, 'dur': d})
        return t

    def dur_tramos(self):
        return sum(t['dur'] for t in self.tramos)

    def dur(self):
        """Lo que dura el video: los tramos, o más si la voz o los sonidos siguen."""
        if not self.tramos: self.tramos.append({'s0': 0, 's1': _dur(self.fuente), 'vel': 1, 'dur': _dur(self.fuente)})
        fin = self.dur_tramos()
        for t, r, _ in self.voces: fin = max(fin, t + _dur(r) + .4)
        return fin

    def voz(self, ruta, t, vol=1.0):
        self.voces.append((t, ruta, vol)); return t + _dur(ruta)

    def pista_voz(self, salida=None):
        """Todas las voces en un solo audio desde el segundo 0 (para el lip-sync del VTuber)."""
        salida = salida or os.path.join(self.tmp, 'voz.wav')
        if not self.voces: raise ValueError('Primero agrega las voces con voz()')
        ins, fl = [], []
        for i, (t, r, v) in enumerate(self.voces):
            ins += ['-i', r]; ms = int(t * 1000)
            fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,volume={v},adelay={ms}[v{i}]')
        n = len(self.voces)
        fl.append(''.join(f'[v{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0:dropout_transition=0,apad=whole_dur={self.dur():.3f}[o]')
        _ff(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', salida)
        return salida

    # ---------- efectos ----------
    def zoom(self, t, dur=.8, x=.5, y=.5, escala=1.6, entrada=.07, salida=.12, suave=False):
        """Zoom de golpe al punto (x, y) del cuadro. suave=True: se acerca poco a poco durante dur."""
        self.zooms.append(dict(t0=t, t1=t + dur, x=x, y=y, z=escala, ent=dur if suave else entrada, sal=0 if suave else salida))

    def temblor(self, t0, t1, fuerza=16):
        self.temblores.append((t0, t1, fuerza))

    def drama(self, t0, t1):
        """Blanco y negro con viñeta (momento dramático)."""
        self.dramas.append((t0, t1))

    def texto(self, texto, t0, t1, estilo='grito', x=.5, y=.28, tam=None, color=None, contorno=None, rot=None):
        """estilo: 'grito' (amarillo, tiembla), 'rojo', 'meme' (blanco tipo Impact) o 'normal'. tam en px."""
        spr = sprite_texto(texto, estilo, int(self.W * .86), tam, color, contorno, min(self.W, self.H))  # tamaño según el lado corto
        self.textos.append(dict(s=spr, t0=t0, t1=t1, x=x, y=y, est=estilo, rot=(-.06 if estilo == 'grito' else 0) if rot is None else rot))

    def imagen(self, ruta, t0, t1, x=.5, y=.4, ancho=.5, anim='pop', rot=0):
        """Imagen o meme (PNG/WebP con transparencia). anim: 'pop', 'caer', 'girar' o ''."""
        import cv2
        im = leer_imagen(ruta); w = int(self.W * ancho); h = int(im.shape[0] * w / im.shape[1])
        self.imagenes.append(dict(s=cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA), t0=t0, t1=t1, x=x, y=y, anim=anim, rot=rot))

    def sonido(self, nombre, t, vol=1.0, memes=False, dur=None, desde=None):
        """Efecto de sonido del repo Marionetas ('golpes/golpe', 'fails/cuak'…) o un archivo.
        Se salta el silencio del principio (suena justo en t); dur lo corta con desvanecido; desde fija dónde empieza el archivo."""
        r = buscar_sonido(nombre, self.sonidos, memes)
        self.sfx.append((t, r, vol, _inicio_sonido(r) if desde is None else desde, dur))

    def musica(self, nombre=None, estilo='tonta', vol=.16):
        """Música de fondo para todo el video (baja sola cuando hablan): un archivo de sonidos/musica/ o hecha con código."""
        if nombre:
            r = nombre if os.path.exists(nombre) else next((f for f in glob.glob(os.path.join(self.sonidos, 'musica', nombre + '*')) if f.endswith(EXT)), None)
            if not r: raise FileNotFoundError(f'No está la música {nombre} en {self.sonidos}/musica')
            if 'kevin-macleod' in os.path.basename(r):
                self.creditos.append('Música: Kevin MacLeod (incompetech.com), licencia CC BY 4.0')
        else:
            from scipy.io import wavfile
            import musica as gen
            r = os.path.join(self.tmp, f'musica-{estilo}.wav')
            wavfile.write(r, gen.SR, (gen.hacer(estilo, self.dur() + 1, None, 1) * 32767).astype(np.int16))
        self.mus = (r, vol)

    def vtuber(self, webm, esquina='abajo-izq', ancho=.42, marco=True, borde='#ffffff', fondo='#16202b'):
        """Encima la marioneta (el .webm sin fondo de vtuber()) en una esquina, con o sin recuadro de cámara."""
        self.vt = dict(r=webm, esq=esquina, ancho=ancho, marco=marco, borde=borde, fondo=fondo)

    def subtitulos(self, palabras=None, y=None, max_palabras=3, color='#ffffff', resalte='#ffe14d', tam=None):
        """Subtítulos palabra por palabra. Sin palabras, transcribe cada voz con Whisper (tiempos del video final)."""
        if palabras is None:
            from transcribir import transcribir
            palabras = []
            for t, r, _ in sorted(self.voces):
                palabras += [dict(w=p['w'], a=p['a'] + t, b=p['b'] + t) for p in transcribir(r, mostrar=False)]
        if isinstance(palabras, str): palabras = json.load(open(palabras, encoding='utf-8'))
        grupos, g = [], []
        for i, p in enumerate(palabras):
            g.append(p); nx = palabras[i + 1] if i + 1 < len(palabras) else None
            if not nx or len(g) >= max_palabras or p['w'][-1] in '.,!?…;:' or nx['a'] - p['b'] > .35:
                grupos.append(g); g = []
        for k, g in enumerate(grupos):
            nx = grupos[k + 1][0]['a'] if k + 1 < len(grupos) else 1e9
            self.subs.append(dict(ws=g, t0=g[0]['a'], t1=min(g[-1]['b'] + .5, nx), cache={}))
        self.sub_est = dict(y=y, color=color, resalte=resalte,  # y=None: abajo, o arriba del VTuber si está abajo
                            tam=tam or int(self.W * (.075 if self.formato == '9:16' else .045)))
        return palabras

    # ---------- armar ----------
    def _base_video(self):
        """Los tramos ya con velocidad y acomodados al formato (sin efectos), y el audio del juego."""
        if self._base: return self._base
        total = self.dur(); W, H, F = self.W, self.H, self.fps
        sw, sh = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                          '-of', 'csv=p=0:s=x', self.fuente], capture_output=True, text=True).stdout.strip().split('x'))
        crop = ''
        if self.region:
            x, y, w, h = self.region; crop = f'crop={int(w * sw)}:{int(h * sh)}:{int(x * sw)}:{int(y * sh)},'; sw, sh = int(w * sw), int(h * sh)
        relleno = self.relleno or ('recorte' if abs(math.log((sw / sh) / (W / H))) < .2 else 'desenfoque')
        fl, ent = [], []
        # cada parte se lee como entrada aparte (-ss/-t): con muchas partes de un mismo video, ffmpeg ya no junta cuadros en memoria
        for i, t in enumerate(self.tramos):
            if t['vel'] == 0:
                ent += ['-ss', f"{t['s0']:.3f}", '-t', '0.3', '-i', self.fuente]
                fl.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={F},trim=end_frame=1,"
                          f"tpad=stop_mode=clone:stop_duration={max(0, t['dur'] - 1 / F):.3f}[c{i}]")
            else:
                ent += ['-ss', f"{t['s0']:.3f}", '-t', f"{t['s1'] - t['s0']:.3f}", '-i', self.fuente]
                fl.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{t['vel']},fps={F}[c{i}]")
        n = len(self.tramos)
        fl.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0,{crop}setsar=1[cat]')
        extra = max(0, total - self.dur_tramos()) + .2
        if relleno == 'recorte':
            fl.append(f'[cat]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}[fit]')
        else:
            fl.append(f'[cat]split[a][b];[a]scale={W // 8}:{H // 8}:force_original_aspect_ratio=increase,crop={W // 8}:{H // 8},'
                      f'boxblur=6:2,eq=brightness=-0.12:saturation=1.2,scale={W}:{H}[bg];[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];'
                      f'[bg][fg]overlay=(W-w)/2:(H-h)/2[fit]')
        fl.append(f'[fit]fps={F},tpad=stop_mode=clone:stop_duration={extra:.3f},trim=duration={total:.3f},format=yuv420p[out]')
        base = os.path.join(self.tmp, 'base.mp4')
        _ff(*ent, '-filter_complex', ';'.join(fl), '-map', '[out]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', base)
        juego = None
        if _tiene_audio(self.fuente) and self.vol_juego > 0:
            fa = []
            for i, t in enumerate(self.tramos):
                if t['vel'] == 0:
                    fa.append(f"aevalsrc=0|0:s=48000:d={t['dur']:.3f}[a{i}]")
                else:
                    v, tempo = t['vel'], []
                    while v > 2: tempo.append('atempo=2'); v /= 2
                    while v < .5: tempo.append('atempo=.5'); v /= .5
                    tempo.append(f'atempo={v:.4f}')
                    fa.append(f"[0:a]atrim=start={t['s0']}:end={t['s1']},asetpts=PTS-STARTPTS,aresample=48000,"
                              f"aformat=channel_layouts=stereo,{','.join(tempo)}[a{i}]")
            fa.append(''.join(f'[a{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1,apad=whole_dur={total:.3f}[o]')
            juego = os.path.join(self.tmp, 'juego.wav')
            _ff('-i', self.fuente, '-filter_complex', ';'.join(fa), '-map', '[o]', '-t', f'{total:.3f}', juego)
        self._base = (base, juego, total)
        return self._base

    def _camara(self, t):
        """(zoom, centro x, centro y, dx, dy) del juego en el tiempo t."""
        z, cx, cy = 1.0, .5, .5
        for Z in self.zooms:
            if Z['t0'] <= t < Z['t1'] + Z['sal']:
                k = _ease((t - Z['t0']) / max(Z['ent'], 1e-3))
                if Z['sal'] and t > Z['t1']: k *= 1 - _ease((t - Z['t1']) / Z['sal'])
                z, cx, cy = 1 + (Z['z'] - 1) * k, .5 + (Z['x'] - .5) * k, .5 + (Z['y'] - .5) * k
        dx = dy = 0.0
        for t0, t1, f in self.temblores:
            if t0 <= t < t1:
                a = f * (1 - .6 * (t - t0) / max(t1 - t0, 1e-3)); n = int(t * 60)
                dx += a * math.sin(n * 12.9898) * math.cos(n * 4.1); dy += a * math.cos(n * 78.233) * math.sin(n * 2.3)
        return z, cx, cy, dx, dy

    def _componer(self, fr, t, vt):
        import cv2
        W, H = self.W, self.H
        z, cx, cy, dx, dy = self._camara(t)
        if z > 1.001 or dx or dy:
            ox = min(max(cx * W - W / z / 2, 0), W - W / z); oy = min(max(cy * H - H / z / 2, 0), H - H / z)
            M = np.float32([[z, 0, -ox * z + dx], [0, z, -oy * z + dy]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if any(a <= t < b for a, b in self.dramas):
            g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY).astype(np.float32)
            yy, xx = np.ogrid[:H, :W]; v = 1 - .55 * (((xx - W / 2) / (W * .7)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2)
            g = np.clip((g - 128) * 1.25 + 118, 0, 255) * np.clip(v, .25, 1)
            fr = np.repeat(g[..., None], 3, 2).astype(np.uint8)
        fr = np.ascontiguousarray(fr)
        if vt is not None: self._poner_vt(fr, vt)
        for I in self.imagenes:
            if not I['t0'] <= t < I['t1']: continue
            lt, esc, rot, yy = t - I['t0'], 1.0, I['rot'], I['y'] * H
            if I['anim'] == 'pop': esc = _back(lt / .22)
            elif I['anim'] == 'caer': yy -= (1 - _ease(lt / .3)) * H * .6
            elif I['anim'] == 'girar': rot += lt * 6
            op = min(1, (I['t1'] - t) / .12)
            blit(fr, transformar(I['s'], max(esc, .05), rot), I['x'] * W, yy, op)
        for T in self.textos:
            if not T['t0'] <= t < T['t1']: continue
            lt = t - T['t0']; esc = _back(lt / .18); jx = jy = 0
            if T['est'] in ('grito', 'rojo'):
                n = int(t * 30); jx, jy = 6 * math.sin(n * 7.1), 6 * math.cos(n * 5.3)
            op = min(1, (T['t1'] - t) / .1)
            blit(fr, transformar(T['s'], max(esc, .05), T['rot'] + (.03 * math.sin(lt * 20) if T['est'] == 'grito' else 0)),
                 T['x'] * W + jx, T['y'] * H + jy, op)
        for S in self.subs:
            if S['t0'] <= t < S['t1']:
                k = max([i for i, w in enumerate(S['ws']) if w['a'] <= t] or [0])
                if k not in S['cache']: S['cache'][k] = self._sprite_sub(S['ws'], k)
                spr = S['cache'][k]; y = self.sub_est['y']
                if y is None:
                    y = (.7 if self.formato == '9:16' else .84) * H
                    if vt is not None and 'arriba' not in self.vt['esq']:  # si choca con el VTuber, va arriba de él
                        x0, y0, w, h = self._vt_geo(vt.shape[1], vt.shape[0])
                        if W / 2 - spr.shape[1] / 2 < x0 + w and W / 2 + spr.shape[1] / 2 > x0 and y + spr.shape[0] / 2 > y0:
                            y = y0 - spr.shape[0] / 2 - H * .015
                else: y *= H
                blit(fr, spr, W / 2, y)
        return fr

    def _sprite_sub(self, ws, k):
        from PIL import Image, ImageDraw
        e = self.sub_est; f = fuente('onest', 800, e['tam']); sw = max(3, int(e['tam'] * .14))
        d0 = ImageDraw.Draw(Image.new('L', (1, 1))); sp = d0.textlength(' ', font=f) + e['tam'] * .05
        pal = [w['w'].upper() for w in ws]; anchos = [d0.textlength(p, font=f) for p in pal]
        renglones, cur, lw = [], [], 0  # renglones que quepan
        for i, a in enumerate(anchos):
            if cur and lw + sp + a > self.W * .86: renglones.append(cur); cur, lw = [], 0
            lw += (sp if cur else 0) + a; cur.append(i)
        renglones.append(cur)
        lh = int(e['tam'] * 1.2); Wd = int(max(sum(anchos[i] for i in r) + sp * (len(r) - 1) for r in renglones)) + sw * 2 + 8
        im = Image.new('RGBA', (Wd, lh * len(renglones) + sw * 2 + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for j, r in enumerate(renglones):
            x = (Wd - (sum(anchos[i] for i in r) + sp * (len(r) - 1))) / 2
            for i in r:
                d.text((x, sw + 4 + j * lh), pal[i], font=f, fill=e['resalte'] if i == k else e['color'], stroke_width=sw, stroke_fill='#000000')
                x += anchos[i] + sp
        return np.array(im)

    def _vt_geo(self, vw, vh):
        """Dónde va el VTuber: (x0, y0, ancho, alto) en px. En vertical deja libre lo que tapa TikTok abajo."""
        V = self.vt; W, H = self.W, self.H; w = int(W * V['ancho'] * (.56 if self.formato == '16:9' else 1))
        h = int(vh * w / vw); m = int(W * .03)
        x0 = m if 'izq' in V['esq'] else W - w - m
        y0 = (m + int(H * (.06 if self.formato == '9:16' else 0))) if 'arriba' in V['esq'] else H - h - m - int(H * (.14 if self.formato == '9:16' else 0))
        return x0, y0, w, h

    def _poner_vt(self, fr, vt):
        import cv2
        V = self.vt; x0, y0, w, h = self._vt_geo(vt.shape[1], vt.shape[0])
        spr = cv2.resize(vt, (w, h), interpolation=cv2.INTER_AREA)
        if V['marco']:
            if 'panel' not in V:  # recuadro de cámara: fondo y borde redondeados (se hace una sola vez)
                from PIL import Image, ImageDraw
                r = int(w * .08); bw = max(4, int(w * .018))
                fondo = Image.new('RGBA', (w, h), (0, 0, 0, 0))
                ImageDraw.Draw(fondo).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=V['fondo'] + 'dd')
                borde = Image.new('RGBA', (w, h), (0, 0, 0, 0))
                ImageDraw.Draw(borde).rounded_rectangle((0, 0, w - 1, h - 1), r, outline=V['borde'], width=bw)
                masc = Image.new('L', (w, h), 0); ImageDraw.Draw(masc).rounded_rectangle((bw, bw, w - 1 - bw, h - 1 - bw), max(1, r - bw), fill=255)
                V['panel'] = (np.array(fondo), np.array(borde), np.array(masc)[..., None].astype(np.float32) / 255)
            fondo, borde, masc = V['panel']
            blit(fr, fondo, x0 + w / 2, y0 + h / 2)
            spr = spr.copy(); spr[..., 3:4] = (spr[..., 3:4] * masc).astype(np.uint8)
            blit(fr, spr, x0 + w / 2, y0 + h / 2); blit(fr, borde, x0 + w / 2, y0 + h / 2)
        else:
            blit(fr, spr, x0 + w / 2, y0 + h / 2)

    def _vt_tam(self):
        if not self.vt: return None
        wh = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0:s=x',
                             self.vt['r']], capture_output=True, text=True).stdout.strip().split('x')
        return int(wh[0]), int(wh[1])

    def hoja(self, tiempos, salida, ancho=270):
        """Cuadros sueltos del video final en una sola imagen, para revisar antes de render()."""
        from PIL import Image
        base, _, _ = self._base_video(); vtt = self._vt_tam(); ims = []
        for t in tiempos:
            t = min(t, self._base[2] - 1.5 / self.fps)
            fr = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', base, '-frames:v', '1', '-f', 'rawvideo',
                                               '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(self.H, self.W, 3).copy()
            vt = None
            if vtt:
                tv = min(t, self.vt.setdefault('dur', _dur(self.vt['r'])) - .05)  # al terminar se queda en su último cuadro
                b = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-ss', f'{tv:.3f}', '-i', self.vt['r'], '-frames:v', '1',
                                    '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
                if len(b) == vtt[0] * vtt[1] * 4: vt = np.frombuffer(b, np.uint8).reshape(vtt[1], vtt[0], 4)
            im = Image.fromarray(self._componer(fr, t, vt)); ims.append(im.resize((ancho, int(ancho * self.H / self.W))))
        cols = min(5, len(ims)); filas = math.ceil(len(ims) / cols)
        hoja = Image.new('RGB', (cols * ims[0].width, filas * ims[0].height))
        for i, im in enumerate(ims): hoja.paste(im, ((i % cols) * im.width, (i // cols) * im.height))
        hoja.save(salida, quality=82); return salida

    def _mezcla(self, juego, total):
        ins, fl, mix = [], [], []
        def entrada(r):
            ins.extend(['-i', r]); return len(ins) // 2 - 1
        nv = len(self.voces)
        for i, (t, r, v) in enumerate(self.voces):
            k = entrada(r)
            fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={int(t * 1000)}:all=1[v{i}]')
        if nv:
            fl.append(''.join(f'[v{i}]' for i in range(nv)) + f'amix=inputs={nv}:normalize=0:dropout_transition=0,apad=whole_dur={total:.3f},asplit=3[voz][sc1][sc2]')
            mix.append('[voz]')
        duck = lambda src, sc, o: fl.append(f'{src}{sc}sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[{o}]')
        if juego:
            k = entrada(juego); fl.append(f'[{k}:a]volume={self.vol_juego}[j0]')
            if nv: duck('[j0]', '[sc1]', 'j1'); mix.append('[j1]')
            else: mix.append('[j0]')
        elif nv: fl.append('[sc1]anullsink')
        if self.mus:
            r, v = self.mus; k = entrada(r)
            fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=-1:size=2147483647,atrim=duration={total:.3f},'
                      f'afade=t=out:st={max(0, total - 1.5):.3f}:d=1.5,volume={v}[m0]')
            if nv: duck('[m0]', '[sc2]', 'm1'); mix.append('[m1]')
            else: mix.append('[m0]')
        elif nv: fl.append('[sc2]anullsink')
        for i, (t, r, v, s0, d) in enumerate(self.sfx):
            k = entrada(r)
            corte = f'atrim=start={s0:.3f}' + (f':duration={d:.3f}' if d else '') + ',asetpts=PTS-STARTPTS,'
            fade = f'afade=t=out:st={max(0, d - .25):.3f}:d=0.25,' if d else ''
            fl.append(f'[{k}:a]{corte}aresample=48000,aformat=channel_layouts=stereo,{fade}volume={v},adelay={int(t * 1000)}:all=1[s{i}]'); mix.append(f'[s{i}]')
        if not mix: return None
        fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:dropout_transition=0,atrim=duration={total:.3f},alimiter=limit=0.95[o]')
        salida = os.path.join(self.tmp, 'mezcla.wav')
        _ff(*ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', salida)
        return salida

    def render(self, salida, lufs=-14, tp=-1.5):
        """Arma el video: efectos cuadro por cuadro, mezcla (voz arriba, juego y música bajan cuando hablan) y volumen de TikTok."""
        from bocon import terminar_audio
        if not self.mus: raise ValueError('Falta la música: los videos siempre llevan (musica()).')
        base, juego, total = self._base_video(); W, H = self.W, self.H
        lec = _Lector(base, W, H); vtt = self._vt_tam()
        lvt = _Lector(self.vt['r'], vtt[0], vtt[1], rgba=True, alfa_vp9=True) if vtt else None
        vid = os.path.join(self.tmp, 'video.mp4')
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(self.fps), '-i', '-',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
        N = int(round(total * self.fps))
        for i in range(N):
            fr = lec.sig()
            if fr is None: break
            vt = lvt.sig() if lvt else None
            enc.stdin.write(self._componer(fr, i / self.fps, vt).tobytes())
        enc.stdin.close(); enc.wait(); lec.cerrar()
        if lvt: lvt.cerrar()
        mez = self._mezcla(juego, total)
        crudo = os.path.join(self.tmp, 'crudo.mkv')
        _ff('-i', vid, '-i', mez, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', crudo)
        terminar_audio(crudo, salida, lufs, tp)
        for c in self.creditos: print('Para la descripción:', c)
        return salida
