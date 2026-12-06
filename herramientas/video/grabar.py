"""Graba un juego web con Chrome sin ventana, cuadro por cuadro, para editarlo con gameplay.py.

    from grabar import Grabadora
    with Grabadora('/home/claude/arcada', 'ajolote-volador.html', 'toma') as g:   # carpeta, página, salida
        g.pagina.evaluate("start()")       # g.pagina es la página de Playwright: JS del juego, mouse o teclado
        g.marca('empieza')                 # eventos con su segundo en la toma, para cuadrar la voz después
        g.esperar(5)
    # deja toma/toma.mp4 (30 cuadros por segundo) y toma/toma.json ({eventos, dur})

tam = tamaño de la ventana en px CSS (vertical por defecto) y escala = densidad: la toma sale de tam × escala.
No graba el audio del juego: los sonidos se ponen en la edición."""
import functools, http.server, json, os, shutil, subprocess, threading, time
from playwright.sync_api import sync_playwright


class Grabadora:
    def __init__(self, carpeta, pagina, salida='toma', tam=(540, 960), escala=2, puerto=8790, chrome='/usr/bin/google-chrome', calidad=88):
        self.carpeta, self.ruta, self.salida = carpeta, pagina, salida
        self.tam, self.escala, self.puerto, self.chrome, self.calidad = tam, escala, puerto, chrome, calidad
        self.eventos, self.cuadros = [], []

    def __enter__(self):
        os.makedirs(os.path.join(self.salida, 'f'), exist_ok=True)
        class Callado(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        h = functools.partial(Callado, directory=self.carpeta)
        self.srv = http.server.ThreadingHTTPServer(('127.0.0.1', self.puerto), h)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        self.nav = self.pw.chromium.launch(executable_path=self.chrome, args=['--autoplay-policy=no-user-gesture-required', f'--force-device-scale-factor={self.escala}'])
        self.ctx = self.nav.new_context(viewport={'width': self.tam[0], 'height': self.tam[1]}, device_scale_factor=self.escala)
        self.pagina = self.ctx.new_page()
        self.pagina.goto(f'http://127.0.0.1:{self.puerto}/{self.ruta}', wait_until='networkidle')
        self.cdp = self.ctx.new_cdp_session(self.pagina)
        self.cdp.on('Page.screencastFrame', self._cuadro)
        self.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': self.calidad, 'everyNthFrame': 1,
                                               'maxWidth': self.tam[0] * self.escala, 'maxHeight': self.tam[1] * self.escala})
        self.t0 = time.time()
        return self

    def _cuadro(self, ev):
        n = len(self.cuadros)
        with open(os.path.join(self.salida, 'f', f'{n:05d}.jpg'), 'wb') as f:
            import base64; f.write(base64.b64decode(ev['data']))
        self.cuadros.append(ev['metadata'].get('timestamp') or time.time())
        try: self.cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
        except Exception: pass

    def marca(self, que, **datos):
        self.eventos.append(dict(t=round(time.time() - self.t0, 3), que=que, **datos))

    def esperar(self, seg):
        self.pagina.wait_for_timeout(int(seg * 1000))

    def __exit__(self, *a):
        self.esperar(.3)
        try: self.cdp.send('Page.stopScreencast')
        except Exception: pass
        fin = time.time()
        self.nav.close(); self.pw.stop(); self.srv.shutdown()
        if not self.cuadros: raise RuntimeError('No llegó ningún cuadro de la página')
        # la pantalla solo manda cuadro cuando cambia: cada uno dura hasta que llega el siguiente
        t0 = self.t0; ts = [max(0.0, c - t0) for c in self.cuadros] + [fin - t0]
        lista = os.path.join(self.salida, 'cuadros.txt')
        with open(lista, 'w') as f:
            f.write(f"file 'f/{0:05d}.jpg'\nduration {max(ts[0], 1 / 30):.4f}\n")  # lo de antes del primer cuadro
            for i in range(len(self.cuadros)):
                f.write(f"file 'f/{i:05d}.jpg'\nduration {max(ts[i + 1] - ts[i], .001):.4f}\n")
            f.write(f"file 'f/{len(self.cuadros) - 1:05d}.jpg'\n")
        mp4 = os.path.join(self.salida, os.path.basename(os.path.normpath(self.salida)) + '.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-vf', 'fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', mp4], check=True)
        json.dump({'eventos': self.eventos, 'dur': round(fin - t0, 3), 'cuadros': len(self.cuadros)},
                  open(os.path.join(self.salida, os.path.basename(os.path.normpath(self.salida)) + '.json'), 'w'), ensure_ascii=False, indent=1)
        shutil.rmtree(os.path.join(self.salida, 'f'), ignore_errors=True); os.remove(lista)
        self.video = mp4
