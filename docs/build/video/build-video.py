#!/usr/bin/env python3
"""Genera el video demo de la app (grabación real con Chrome + voz sintética).

Uso:  python build-video.py SALIDA/ --voz modelo.onnx
      python build-video.py SALIDA/ --sin-voz        (solo video con subtítulos)

Requisitos (en un entorno virtual, fuera del repo):  pip install playwright piper-tts
Necesita Google Chrome, ffmpeg y un modelo de voz de Piper en español
(por ejemplo es_MX-claude-high.onnx de https://huggingface.co/rhasspy/piper-voices).
La narración está en NARRACION.md; los subtítulos de pantalla salen de ESCENAS.
"""
import argparse, pathlib, subprocess, sys, time, wave, http.server, threading, functools
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[3]
PUERTO = 8765
B = f"http://localhost:{PUERTO}/"

CAP = """(t)=>{let d=document.getElementById('__cap');if(!d){d=document.createElement('div');d.id='__cap';
d.style.cssText='position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:99999;background:rgba(15,12,35,.88);color:#fff;font:600 22px system-ui;padding:10px 22px;border-radius:10px;max-width:80vw;text-align:center;pointer-events:none';document.body.appendChild(d)}d.textContent=t}"""

def setv(p, i, v):
    p.evaluate("([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}", [i, v])
def click(p, i): p.click("#" + i, timeout=2000)
def sel(p, i, v): p.select_option("#" + i, value=v)
def abrir(ruta):
    return lambda p: (p.goto(B + ruta), p.wait_for_timeout(1200))
def zoom(p):
    p.mouse.move(585, 335)
    for _ in range(16): p.mouse.wheel(0, -300); p.wait_for_timeout(300)
def julia(p):
    click(p, "reset"); click(p, "bSplit")
    for x in (600, 680, 760, 640): p.mouse.move(x, 330); p.wait_for_timeout(1000)

# (subtítulo, narración, ruta, [(fracción del tiempo, acción), ...])
ESCENAS = [
 ("Geometría fractal: cinco algoritmos en tiempo real, en el navegador",
  "Esta es nuestra aplicación de geometría fractal: cinco algoritmos que se ejecutan en tiempo real, directamente en el navegador, sin instalar nada.",
  "", []),
 ("Módulo 1 · Se repite z² + c y se pinta según si el punto escapa (GPU)",
  "En el primer módulo se repite una fórmula sencilla, z al cuadrado más c, y cada píxel se pinta según si el punto escapa o no. La tarjeta gráfica calcula todos los píxeles a la vez. Al acercarnos al borde aparece estructura nueva en cada escala.",
  "modulos/01-conjuntos-escape/index.html", [(0.35, zoom)]),
 ("Vista dividida: cada punto c de Mandelbrot define un conjunto de Julia",
  "Con la vista dividida, cada punto del conjunto de Mandelbrot define un conjunto de Julia distinto.",
  None, [(0.0, julia)]),
 ("Módulo 2 · Un punto que salta al azar dibuja una figura exacta",
  "En el segundo módulo, un punto que salta al azar hacia los vértices de un triángulo acaba dibujando el triángulo de Sierpinski. Con otras reglas, el mismo método dibuja el helecho de Barnsley.",
  "modulos/02-ifs-chaos-game/index.html", [(0.55, lambda p: sel(p, "fig", "helecho"))]),
 ("Módulo 3 · Se reescribe un texto y la tortuga lo dibuja (Koch: ×4 por generación)",
  "En el tercer módulo, un sistema de Lindenmayer reescribe un texto y una tortuga gráfica lo dibuja. Cada generación multiplica los segmentos; en la curva de Koch, por cuatro. Aquí vemos crecer un árbol.",
  "modulos/03-l-systems/index.html",
  [(0.15, lambda p: setv(p, "gen", 2)), (0.3, lambda p: setv(p, "gen", 3)), (0.45, lambda p: setv(p, "gen", 4)), (0.6, lambda p: click(p, "grow"))]),
 ("Módulo 4 · La rugosidad decide qué tan áspero es el terreno",
  "En el cuarto módulo, un solo parámetro, la rugosidad, decide qué tan áspero es el terreno. Con otra semilla obtenemos otro paisaje.",
  "modulos/04-terreno-fractal/index.html",
  [(0.15, lambda p: setv(p, "rough", 0.4)), (0.4, lambda p: setv(p, "rough", 0.59)), (0.6, lambda p: setv(p, "rough", 0.8)), (0.8, lambda p: click(p, "random"))]),
 ("Módulo 5 · Box-counting. Koch: teórico 1,262, medido 1,264",
  "Y en el quinto módulo se mide la dimensión fractal contando cajas. Para la curva de Koch, el valor teórico es uno coma dos seis dos, y la aplicación mide uno coma dos seis cuatro.",
  "modulos/05-dimension-fractal/index.html", []),
 ("Sierpinski: teórico 1,585, medido 1,535 (error 3 %)",
  "Para el triángulo de Sierpinski, el valor teórico es uno coma cinco ocho cinco, y medimos uno coma cinco tres cinco: un error de alrededor del tres por ciento.",
  None, [(0.0, lambda p: sel(p, "fig", "sierpinski"))]),
 ("Reglas simples, estructuras complejas. Gracias.",
  "Reglas simples, estructuras complejas. Gracias.", "", []),
]

def sintetizar(modelo, texto, destino):
    import piper
    voz = sintetizar.voz = getattr(sintetizar, "voz", None) or piper.PiperVoice.load(modelo)
    with wave.open(str(destino), "wb") as w: voz.synthesize_wav(texto, w)
    with wave.open(str(destino)) as w: return w.getnframes() / w.getframerate()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("salida"); ap.add_argument("--voz"); ap.add_argument("--sin-voz", action="store_true")
    a = ap.parse_args()
    out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    # duración de cada escena
    dur, wavs = [], []
    for i, (_, nar, _, _) in enumerate(ESCENAS):
        if a.sin_voz or not a.voz: dur.append(max(6.0, len(nar.split()) / 2.4)); wavs.append(None)
        else:
            w = out / f"escena{i}.wav"; dur.append(sintetizar(a.voz, nar, w) + 1.0); wavs.append(w)
    h = http.server.ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ)))
    h.RequestHandlerClass.log_message = lambda *x: None
    threading.Thread(target=h.serve_forever, daemon=True).start()
    inicios = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        ctx = br.new_context(viewport={"width": 1280, "height": 720}, record_video_dir=str(out), record_video_size={"width": 1280, "height": 720})
        p = ctx.new_page(); t0 = time.time()
        for (cap, nar, ruta, acciones), d in zip(ESCENAS, dur):
            inicios.append(time.time() - t0)
            if ruta is not None: abrir(ruta)(p)
            try: p.evaluate(CAP, cap)
            except Exception: pass
            ini = time.time()
            for frac, fn in acciones:
                esp = ini + frac * d - time.time()
                if esp > 0: p.wait_for_timeout(esp * 1000)
                try: fn(p)
                except Exception as e: print("aviso:", str(e)[:70])
            esp = ini + d - time.time()
            if esp > 0: p.wait_for_timeout(esp * 1000)
        ctx.close(); br.close()
    webm = sorted(out.glob("*.webm"))[-1]
    mp4 = out / "demo-geometria-fractal.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(webm)]
    if all(wavs):
        for w in wavs: cmd += ["-i", str(w)]
        filtros = ";".join(f"[{k+1}:a]adelay={int(inicios[k]*1000+500)}:all=1[a{k}]" for k in range(len(wavs)))
        mezcla = "".join(f"[a{k}]" for k in range(len(wavs))) + f"amix=inputs={len(wavs)}:normalize=0[a]"
        cmd += ["-filter_complex", filtros + ";" + mezcla, "-map", "0:v", "-map", "[a]", "-c:a", "aac"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", str(mp4)]
    subprocess.run(cmd, check=True)
    print("OK", mp4)

if __name__ == "__main__": sys.exit(main())
