# Guion del video demo (2:45)

**Para qué sirve:** es el plan B de la demostración en vivo (diapositiva 14) y el material multimedia que pide la rúbrica. Se graba con la pantalla del equipo y la voz de **una sola persona** (Pieers), sin leer: cada escena tiene una frase para decir y una acción para mostrar.

## Antes de grabar

1. Abrir los módulos con `python3 -m http.server 8000` y entrar a <http://localhost:8000>. Sin internet.
2. Navegador en pantalla completa, ventana de 1920×1080, zoom 100 %.
3. Cerrar notificaciones. Probar el micrófono.
4. Grabar con OBS o con la grabación del sistema. Exportar `.mp4`. Guardar una copia en el USB y otra fuera del repositorio (pesa demasiado para git).

## Escenas

| Tiempo | Pantalla | Qué decir (una frase) | Qué hacer |
|---|---|---|---|
| 0:00–0:10 | Portada | «Cinco algoritmos de geometría fractal, en tiempo real, en el navegador.» | Mostrar la portada y pasar el cursor sobre las cinco tarjetas |
| 0:10–0:45 | Módulo 1 | «Se repite z² + c y se pinta cada píxel según si escapa. La GPU calcula todos a la vez.» | **Modo presentación** (P): avanzar escenas, órbita que escapa, zoom; luego **Vista dividida** con la Julia del punto elegido |
| 0:45–1:10 | Módulo 2 | «Un punto que salta al azar dibuja una figura exacta.» | Elegir Sierpinski, subir puntos; cambiar a helecho de Barnsley |
| 1:10–1:40 | Módulo 3 | «Se reescribe un texto y la tortuga lo dibuja.» | Koch: subir generaciones (4, 16, 64 `F`); **Paso a paso**; **Ver crecer** el árbol; girar el árbol 3D |
| 1:40–2:10 | Módulo 4 | «Un solo parámetro, la rugosidad, decide qué tan áspero es el terreno.» | Cambiar la rugosidad de 0,40 a 0,59 y 0,80; cambiar la semilla |
| 2:10–2:35 | Módulo 5 | «Contando cajas se mide la dimensión: Koch debe dar cerca de 1,262.» | Elegir Koch, mostrar la recta log-log y el valor medido |
| 2:35–2:45 | Portada | «Reglas simples, estructuras complejas. Gracias.» | Volver a la portada |

## Después de grabar

- Verificar que el audio se escucha y que ningún panel tapa el fractal.
- Si la duración pasa de 3:00, recortar el módulo 2 o el 4.
- Agregar el enlace o el QR a la diapositiva de referencias y regenerar los PDF **una sola vez** (junto con las correcciones de Camila).
- Anotar en `docs/bitacora-ia.md` el uso de IA para este guion, con la hora real.
