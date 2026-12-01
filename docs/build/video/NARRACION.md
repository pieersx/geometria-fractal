# Narración del video demo

Texto que se dice en cada escena. Sirve para dos cosas: lo lee la voz sintética (`build-video.py`) y es el guion si quieres grabar **tu propia voz**.

| # | Pantalla | Qué decir |
|---|---|---|
| 1 | Geometría fractal: cinco algoritmos en tiempo real, en el navegador | Esta es nuestra aplicación de geometría fractal: cinco algoritmos que se ejecutan en tiempo real, directamente en el navegador, sin instalar nada. |
| 2 | Módulo 1 · Se repite z² + c y se pinta según si el punto escapa (GPU) | En el primer módulo se repite una fórmula sencilla, z al cuadrado más c, y cada píxel se pinta según si el punto escapa o no. La tarjeta gráfica calcula todos los píxeles a la vez. Al acercarnos al borde aparece estructura nueva en cada escala. |
| 3 | Vista dividida: cada punto c de Mandelbrot define un conjunto de Julia | Con la vista dividida, cada punto del conjunto de Mandelbrot define un conjunto de Julia distinto. |
| 4 | Módulo 2 · Un punto que salta al azar dibuja una figura exacta | En el segundo módulo, un punto que salta al azar hacia los vértices de un triángulo acaba dibujando el triángulo de Sierpinski. Con otras reglas, el mismo método dibuja el helecho de Barnsley. |
| 5 | Módulo 3 · Se reescribe un texto y la tortuga lo dibuja (Koch: ×4 por generación) | En el tercer módulo, un sistema de Lindenmayer reescribe un texto y una tortuga gráfica lo dibuja. Cada generación multiplica los segmentos; en la curva de Koch, por cuatro. Aquí vemos crecer un árbol. |
| 6 | Módulo 4 · La rugosidad decide qué tan áspero es el terreno | En el cuarto módulo, un solo parámetro, la rugosidad, decide qué tan áspero es el terreno. Con otra semilla obtenemos otro paisaje. |
| 7 | Módulo 5 · Box-counting. Koch: teórico 1,262, medido 1,264 | Y en el quinto módulo se mide la dimensión fractal contando cajas. Para la curva de Koch, el valor teórico es uno coma dos seis dos, y la aplicación mide uno coma dos seis cuatro. |
| 8 | Sierpinski: teórico 1,585, medido 1,535 (error 3 %) | Para el triángulo de Sierpinski, el valor teórico es uno coma cinco ocho cinco, y medimos uno coma cinco tres cinco: un error de alrededor del tres por ciento. |
| 9 | Reglas simples, estructuras complejas. Gracias. | Reglas simples, estructuras complejas. Gracias. |

## Cómo grabar tu propia voz

1. Genera el video sin voz: `python docs/build/video/build-video.py salida/ --sin-voz` (dura unos 2 minutos).
2. Reprodúcelo y graba tu voz leyendo, sin prisa, la columna «Qué decir» al ritmo de las escenas (OBS o Audacity). Exporta `voz.wav`.
3. Únelos: `ffmpeg -i salida/demo-geometria-fractal.mp4 -i voz.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest demo-con-mi-voz.mp4`.

📌 Si usas la voz sintética, anótalo en `docs/bitacora-ia.md` (ya está registrado el uso de Piper).

## Requisitos

Entorno virtual con `pip install playwright piper-tts`, Google Chrome, `ffmpeg` y el modelo de voz `es_MX-claude-high.onnx` de Piper. Nada de esto va dentro del repositorio.
