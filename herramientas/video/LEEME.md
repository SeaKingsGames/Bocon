# Kit de video

Para hacer videos con Bocón sin abrir la app: se maneja desde Python con las mismas funciones del programa. No se publica (Vercel solo sube `dist/`).

## Una vez por máquina

```bash
bash herramientas/video/preparar.sh
```

Instala lo de Python (OpenCV y Pillow para `gameplay.py`), baja Whisper small desde npm (unos 250 MB, porque Hugging Face suele estar bloqueado) y arma las fuentes de la app desde @fontsource. Todo se guarda en `~/.cache/bocon-video`. Si se vuelve a correr, no baja nada de nuevo.

## Video rápido (un comando)

```bash
python3 herramientas/video/video_rapido.py voz.mp3 -o video.mp4 \
  --marioneta ajolote --musica alegre --titulo "Texto de arriba"
```

- `--marioneta`: `ajolote`, `gato`, `robot`, `calavera` o la ruta de un `.marioneta.json`.
- `--musica`: un estilo hecho con código (`alegre`, `chill`, `misterio`, `accion`, `tonta`) o un archivo de audio. Siempre lleva música.
- `--fondo`: clave de un fondo de Bocón o una imagen. `--formato`: `9:16` (default), `16:9` o `1:1`.
- Junto al video deja `video.cuadros.jpg` con 10 cuadros para revisarlo de un vistazo.
- El audio sale en AAC a -14 LUFS (TikTok, Reels, Shorts).

## Videos con más cosas

```python
import sys; sys.path.insert(0, 'herramientas/video')
from bocon import Bocon
from transcribir import transcribir

palabras = transcribir('voz.mp3')            # [{w, a, b}] en segundos
with Bocon() as b:
    b.nuevo('9:16')
    b.fondo('cocina')                         # clave de REC_FONDOS o una imagen
    ch = b.marioneta('mi.marioneta.json')
    v = b.voz(ch, 'voz.mp3')                  # lip-sync automático
    b.subtitulos(ch, palabras, desfase=v['inicio'])
    b.bloques(ch, gestos=[('feliz', 0, 2)], poses=[('saludar', 0, 1.5)])
    b.imagen('manzana.webp', 1, 3, x=.7, y=.35, anim='flotar')
    b.texto('¡Atención!', 0, 2, preset='comic', y=.15)
    b.sonido('pop', 1.0)
    b.musica(estilo='chill')                  # al final: dura lo que dure el video
    b.hoja([0.5, 2, 4], 'revisar.jpg')
    b.exportar('video.mp4')
```

- `b.catalogo()`: las claves de gestos, poses, acciones, estilos de texto, fondos, imágenes y sonidos rápidos.
- `b.js("código", arg)`: para todo lo que no tenga atajo (cámara, movimientos, varias escenas). Ahí están `S`, `cur()`, `newProp`, `fixMove`, etc.
- `b.errores`: errores de la app durante la sesión.
- `b.plantilla('podcast')`: pone una plantilla de video (fondo, muebles, personajes y cámara automática) y regresa `{nombre: id}`. Claves: `noticiero`, `podcast`, `consultorio`, `salon`, `banco`, `carcel`, `tierlist`, `calle`.
- `b.guion(texto, audios=[...])`: del guion al video. Un renglón `NOMBRE: lo que dice` por cada vez que alguien habla (`(gesto)` al principio para pedir uno) y un audio por renglón, en orden. Cada renglón entra con lip-sync en su personaje, uno tras otro (sin silencios al principio ni al final), con subtítulos del color de cada quien y actuación automática. `voces={'GATO': ('esf', 'normal')}`, `quien={'GATO': id}`, `subtitulos='karaoke'` o `None`, `camara='cortes'`, `pausa=.25`. Sin `audios` usa Texto a voz de la app, que baja las voces de Hugging Face (en el sandbox suele estar bloqueado).

```python
with Bocon() as b:
    b.nuevo('9:16')
    b.plantilla('banco')
    b.guion("CLIENTE: Vengo a sacar todo mi dinero.\nCAJERO: (feliz) Claro, ¿cuánto tiene?", audios=['01.mp3', '02.mp3'])
    b.musica(estilo='tonta')
    b.exportar('banco.mp4')
```
- `b.vista(ch, .5)`: hacia dónde mira (0 de frente, ±.5 de 3/4, ±1 de perfil; positivo = a la derecha). Por defecto voltea solo hacia quien mira y al caminar (`giro='caminar'` o `'no'` para cambiarlo). Para voltear un rato: `b.accion(ch, 'reposo', 2, 4, vista=1)`.
- `b.postura(ch, 'sentado')`: postura base (`sentado`, `hincado`, `agacharse` o `None`). Sentado se acomoda solo en el mueble que tenga atrás (sillón, silla, diván, cama); si no hay, en el piso.
- `b.accion(ch, 'abrazar', 1.0, con=otro)`: acciones con otro personaje (`abrazar`, `darMano`, `chocarManos`: se acercan solos y el otro también la hace) o con un objeto (`tomarObjeto`, `obj=id_imagen`: lo agarra a la mitad y se lo queda). También sirve para `patada`, `proponer`, etc.
- `b.dialogo(audio, lineas, colores)`: un audio con varias voces. Cada línea va al personaje que la dice (solo él mueve la boca) y sus subtítulos salen de su color.
- `b.mover(id, t0, t1, x=, y=, s=, o=)`: mueve, escala o desvanece un personaje o una imagen (pasa siempre x, y y s).
- `b.desde_imagen('personaje.png', 'Nombre')`: arma una marioneta con «Marioneta desde una imagen» (PNG transparente o fondo verde).
- `b.texto(..., scale=2.5)`: si no le das `wrap`, lo calcula para que el texto quepa a lo ancho (el ancho crece con la escala).
- `b.guardar_proyecto('video.bocon.json')`: solo si se necesita el proyecto para editarlo en Bocón.
- `b.exportar_sin_fondo('lito.webm')`: el video con fondo transparente. `.webm` (VP9 con transparencia) sirve para OBS, navegadores y `gameplay.py`; `.mov` (ProRes 4444) para Premiere, DaVinci o Final Cut. Sale de los cuadros PNG de la app, así que no se brinca cuadros. `audio=False` para que salga sin sonido.

## Videos de gameplay (estilo Fernanfloo / Rubius)

`gameplay.py` edita la grabación de un juego: partes con velocidad, zooms de golpe, temblores, textos que gritan, memes, efectos de sonido, subtítulos, una marioneta de VTuber con lip-sync y música. Los sonidos salen del repo privado `SeaKingsGames/Marionetas` (carpeta `sonidos/`, clonado en `/home/claude/marionetas`; otra ruta con `BOCON_SONIDOS`).

```python
import sys; sys.path.insert(0, 'herramientas/video')
from gameplay import Edicion, vtuber, catalogo_sonidos

e = Edicion('toma.mp4', formato='9:16')           # OBS o grabar.py; si la forma no cuadra, lo que sobra va borroso
e.tramo(0, 4)                                     # partes del original, en orden
e.tramo(10, 18, vel=2)                            # acelerado (.5 = cámara lenta)
e.tramo(30.5, dur=1.5, vel=0)                     # cuadro congelado
e.voz('01.mp3', .3); e.voz('02.mp3', 3.1)         # un mp3 por línea, en segundos del video final
e.subtitulos()                                    # Whisper; si hay VTuber abajo, se suben para no taparlo
e.zoom(5.2, x=.5, y=.4, escala=1.8)               # de golpe; suave=True para acercarse poco a poco
e.temblor(8.0, 8.6)
e.drama(9, 11)                                    # blanco y negro con viñeta
e.texto('¡¿QUÉ?!', 8.0, 9.2, estilo='grito')      # grito, rojo, meme o normal
e.imagen('meme.png', 12, 13.5, x=.7, y=.3, ancho=.4, anim='pop')
e.sonido('golpe-cabeza', 8.0)                     # nombre solo o 'golpes/golpe-cabeza'; catalogo_sonidos() los lista
e.vtuber(vtuber('/home/claude/marionetas/Lito de frente.marioneta.json', e.pista_voz(),
                gestos=[('feliz', 0, 3)], poses=[('saludar', .2, 1.6)]))
e.musica('kevin-macleod-sneaky-snitch')           # o musica(estilo='tonta') hecha con código
e.hoja([1, 5, 8.2], 'revisar.jpg')                # revisar antes de armar
e.render('video.mp4')                             # imprime el crédito de la música si lo necesita
```

- Los tiempos de voces, zooms, textos y sonidos son del **video final** (después de los tramos). `e.tramo()` regresa dónde empieza cada parte.
- La voz va arriba: el sonido del juego y la música bajan solos cuando hablan. Sale en AAC a -14 LUFS.
- `vtuber()` anima la marioneta con la pista completa de voces (`e.pista_voz()`) y la exporta sin fondo; `e.vtuber(webm, esquina='abajo-izq'|'abajo-der'|'arriba-izq'|'arriba-der', marco=True)` la pone en un recuadro de cámara (o sin recuadro con `marco=False`).
- `sonido(..., memes=True)` deja usar `memes/` (pueden reclamar el video); las groserías nunca.

## Grabar juegos web

`grabar.py` abre la página en Chrome sin ventana y guarda cada cuadro que pinta, así la toma sale fluida aunque la máquina vaya lenta.

```python
from grabar import Grabadora
with Grabadora('/home/claude/arcada', 'ajolote-volador.html', 'toma') as g:   # carpeta, página, salida
    g.pagina.evaluate("start()")      # JS del juego, g.pagina.mouse o g.pagina.keyboard (Playwright)
    g.marca('empieza'); g.esperar(5)  # marcas con su segundo para cuadrar la voz
# toma/toma.mp4 (vertical 1080×1920 a 30 cuadros por segundo) y toma/toma.json con las marcas
```

No graba el sonido del juego: los efectos se ponen en la edición.

## Archivos

- `preparar.sh`: instala y baja lo necesario.
- `fuentes.py`: arma el CSS de fuentes a partir de lo que pide `index.html`.
- `transcribir.py`: Whisper con tiempos por palabra (`python3 transcribir.py voz.mp3`).
- `musica.py`: música de fondo con código, sin derechos de autor (`python3 musica.py --estilo tonta --dur 20`).
- `bocon.py`: abre Bocón sin ventana y trae los atajos.
- `video_rapido.py`: el video de un comando.
- `gameplay.py`: edición de gameplay con efectos, sonidos, subtítulos y VTuber.
- `grabar.py`: graba juegos web cuadro por cuadro.
