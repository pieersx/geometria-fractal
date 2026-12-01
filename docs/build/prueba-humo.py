#!/usr/bin/env python3
"""Prueba de humo: abre la portada y los 5 módulos en Chrome y avisa de errores de consola,
de WebGL ausente y de lienzos en blanco. Uso: python prueba-humo.py  (necesita playwright y Google Chrome)."""
import pathlib, http.server, threading, functools, sys
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PAGS = [("portada", "", False), ("módulo 1", "modulos/01-conjuntos-escape/", True), ("módulo 2", "modulos/02-ifs-chaos-game/", False),
        ("módulo 3", "modulos/03-l-systems/", True), ("módulo 4", "modulos/04-terreno-fractal/", True), ("módulo 5", "modulos/05-dimension-fractal/", False)]
h = http.server.ThreadingHTTPServer(("127.0.0.1", 8766), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ)))
h.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=h.serve_forever, daemon=True).start()
fallos = 0
with sync_playwright() as pw:
    br = pw.chromium.launch(channel="chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    for nombre, ruta, webgl in PAGS:
        p = br.new_page(viewport={"width": 1280, "height": 720}); errs = []
        p.on("pageerror", lambda e: errs.append(str(e))); p.on("console", lambda m: m.type == "error" and errs.append(m.text))
        p.goto(f"http://127.0.0.1:8766/{ruta}"); p.wait_for_timeout(2500)
        gl = p.evaluate("()=>!!document.createElement('canvas').getContext('webgl2')||!!document.createElement('canvas').getContext('webgl')")
        png = p.screenshot(); distintos = len(set(png[::997]))
        ok = not errs and (gl or not webgl) and distintos > 30
        fallos += not ok
        print(("✅" if ok else "❌"), nombre, "| WebGL:", "sí" if gl else "NO", "| errores:", len(errs), "| contenido:", "ok" if distintos > 30 else "EN BLANCO", *errs[:2])
        p.close()
    br.close()
sys.exit(1 if fallos else 0)
