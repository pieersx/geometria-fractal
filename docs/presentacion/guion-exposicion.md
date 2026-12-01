# Guion de la exposición (20 minutos)

**Presentación:** [geometria-fractal-presentacion.pdf](geometria-fractal-presentacion.pdf) · 14 diapositivas · **Fecha: 02/12/2026**

Regla para todos: **explicar sin leer**. Cada idea sigue el mismo orden: *idea en una frase → ejemplo con números pequeños → qué se ve en la app*.

La historia de la exposición: **pregunta (la costa) → idea (reglas cortas) → cinco herramientas → medir → demostrar → cerrar**.

## Reparto de tiempo

| Diap. | Contenido | Quién | Informe | Tiempo |
|---|---|---|---|---|
| 1 | Portada | Camila | Portada | 0:30 |
| 2 | ¿Cuánto mide una costa? (gancho) | Camila | Cap. 1 | 1:00 |
| 3 | Reglas cortas, formas sin fin | Camila | Cap. 1 | 1:00 |
| 4 | Cinco técnicas, una aplicación | Camila | Descripción de la app | 0:30 |
| 5 | Módulo 1: Mandelbrot y Julia en la GPU | Pieers | Cap. 2 | 2:30 |
| 6 | Módulo 2: juego del caos | Emily | Cap. 3 | 1:30 |
| 7 | Módulo 3: L-systems | Valeria | Cap. 4 | 2:00 |
| 8 | Módulo 4: terreno fractal | Keyla | Cap. 5 | 1:30 |
| 9 | Módulo 5: box-counting | Rodrigo | Cap. 6 | 1:30 |
| 10 | Hilo conductor: la curva de Koch | Rodrigo | Cap. 8 | 1:00 |
| 11 | Demostración en vivo | Pieers | App | 2:00 |
| 12 | Qué medimos y qué límites tiene | Pieers | Cap. 8 | 1:00 |
| 13 | Conclusiones | Camila | Conclusión | 1:00 |
| 14 | Preguntas, QR y referencias | Todos | Bibliografía | resto |
| | **Total** | | | **≈ 17:00 + preguntas** |

📌 Quedan unos **3 minutos de margen** para preguntas. Ensayar con cronómetro. Si alguien se pasa, se recorta el módulo 2 o la diapositiva 12, **nunca la demo (11)**.

📌 Sin anexo: la teoría, los ejemplos numéricos y las referencias completas están en el informe.

---

## Diapositivas 1–4 · Camila

**Mensaje:** una costa no tiene una longitud única; depende de la regla con que se mide. De ahí nace la geometría fractal.

- **Gancho (2):** «¿Cuánto mide una costa?». Mandelbrot (1967): cuanto más corta la regla, más larga la costa. Lo medimos en la app con una **costa generada** (D ≈ 1,286, es una medición empírica, no tiene valor teórico).
- **Idea (3):** autosimilitud (Mandelbrot), iteración (árbol) y dimensión fraccionaria (terreno).
- **Mapa (4):** cinco técnicas, una aplicación, y el QR que abre la app. Cada módulo tiene su capítulo en el informe.

## Diapositiva 5 · Pieers (módulo 1)

**Mensaje:** se repite una fórmula sencilla y se pinta cada píxel según si «escapa» o no.

- **Ejemplo con números:** con $c = 1$: $0 \to 1 \to 2 \to 5 \to 26$ escapa. Con $c = -1$: $0 \to -1 \to 0 \to -1$ se queda acotado (detalle en el informe).
- **Por qué |z| > 2:** con $|c| \le 2$, si $|z|$ supera 2 la sucesión diverge con seguridad.
- **GPU:** cada píxel es independiente y se calcula en paralelo: ≈ 40× más rápido que en la CPU a 1080p (detalle en el informe).
- **Límite:** con `float32` el zoom profundo se pixela y la app lo avisa.

## Diapositiva 6 · Emily (módulo 2)

**Mensaje:** un punto que salta al azar acaba dibujando una figura exacta.

- **Juego del caos (Sierpinski):** tres vértices; el punto salta a la mitad del camino hacia uno elegido al azar. $D = \ln 3 / \ln 2 \approx 1{,}585$.
- **Helecho de Barnsley:** 4 transformaciones con probabilidades distintas (≈ 1 %, 85 %, 7 %, 7 %).
- **En la app:** elegir el fractal, la razón de contracción *r*, el número de puntos y colorear según la regla que dibujó cada punto.

## Diapositiva 7 · Valeria (módulo 3)

**Mensaje:** se reescribe un texto y luego se dibuja. Detalle de la demo y preguntas probables: [guion-modulo3.md](guion-modulo3.md).

- **Koch:** axioma `F`; regla `F → F+F−−F+F`. Generación 1: **4** `F`, 2: **16**, 3: **64** (crece como $4^n$).
- **Tortuga:** `F` avanza, `+` y `−` giran 60°, `[` y `]` guardan y recuperan la posición.
- **En la app:** subir las generaciones, mostrar el **paso a paso**, **Ver crecer** el árbol y girar el modo 3D.

## Diapositiva 8 · Keyla (módulo 4)

**Mensaje:** un solo parámetro, la rugosidad, controla qué tan áspero es el terreno.

- **Diamond-square:** el centro de cada cuadrado recibe el promedio de sus esquinas más un desplazamiento aleatorio, que se multiplica por *r* en la ronda siguiente.
- **Rugosidad y dimensión:** $H = -\log_2 r$ y $D = 3 - H$. Con $r = 0{,}59$: $D \approx 2{,}24$. Con $r = 0{,}80$: $D \approx 2{,}68$.
- **Aclarar siempre:** el valor de *D* del panel es una **estimación teórica**, no una medición.
- **Semilla:** la misma semilla reproduce el mismo terreno (por defecto 4817).

## Diapositivas 9–10 · Rodrigo (módulo 5 e hilo conductor)

**Mensaje:** se puede medir qué tan fractal es una imagen contando cajas.

- **Pasos:** binarizar, cubrir con cajas de lado ε, contar las ocupadas *N(ε)* y repetir con varios ε. La **pendiente** de log *N* frente a log(1/ε) es *D*.
- **Hilo conductor (10):** Koch se **genera** en el módulo 3 (teoría 1,262) y se **mide** en el módulo 5 (1,264, error 0,2 %).
- **Ser honestos:** el resultado depende de la binarización y del rango de ε; un objeto real no es autosimilar hasta el infinito (detalle en el informe).

## Diapositiva 11 · Pieers (demostración en vivo)

1. **Módulo 1:** una persona del público elige el punto de zoom; con **Vista dividida** se ve su Julia al instante.
2. **Módulo 4:** otra persona dicta la **semilla** del terreno.
3. **Módulos 3 y 5:** generar Koch y medir su dimensión.

⚠️ **Plan B:** si falla el proyector, WebGL o el navegador, reproducir `demo-geometria-fractal-con-voz.mp4` (o la versión sin voz) desde el USB, con el PDF abierto en otra pestaña. La app también funciona sin internet: `python3 -m http.server` y abrir <http://localhost:8000>.

## Diapositivas 12–14

- **Resultados y límites (12, Pieers):** tabla de validación (Koch 1,262 frente a 1,264; Sierpinski 1,585 frente a 1,535, error 3,2 %). Límites: precisión de 32 bits y dependencia del rango de cajas.
- **Conclusiones (13, Camila):** reglas simples producen complejidad; cada técnica tiene su perfil; la aplicación hace visible la teoría.
- **Preguntas (14, todos):** QR de la app y del informe, y las referencias en una línea.

---

## Preguntas probables del profesor

| Pregunta | Respuesta corta |
|---|---|
| ¿Por qué el conjunto de Mandelbrot es un fractal? | Su borde muestra estructura nueva a cualquier escala y se parece a sí mismo al ampliar (Figura 2.2 y 2.3). |
| ¿Por qué se usa la GPU? | Cada píxel es independiente, así que se calcula en paralelo. |
| ¿Por qué falla el zoom muy profundo? | La GPU usa números de 32 bits; al ampliar, dos píxeles vecinos dejan de distinguirse y la imagen se pixela. |
| ¿En el juego del caos, por qué sale la figura si es aleatorio? | Cada salto contrae el punto hacia el atractor; tras unos pocos pasos queda sobre él y los siguientes lo recubren. |
| ¿Qué diferencia hay entre IFS y L-system? | El IFS aplica transformaciones geométricas a un punto. El L-system reescribe texto y luego lo interpreta como dibujo. |
| ¿Por qué la cadena del L-system crece tanto? | Cada símbolo se reemplaza en paralelo: con Koch el número de segmentos se multiplica por 4 en cada generación. |
| ¿La dimensión que muestra el terreno es medida? | No. Es una estimación teórica a partir de la rugosidad ($D = 3 - H$). Medirla sería tarea del módulo 5. |
| ¿Cómo se valida el box-counting? | Con formas de dimensión conocida: Koch ≈ 1,262 y Sierpinski ≈ 1,585. |
| ¿Qué fuentes usaron? | Mandelbrot (1967), Lindenmayer (1968), Barnsley y Demko (1985), Fournier et al. (1982), Liebovitch y Toth (1989). Con DOI en el informe. |
| ¿La costa de la diapositiva 2 es real? | No: es una costa generada por la app. Sirve para mostrar el método; la idea histórica es de Mandelbrot (1967). |
| ¿Usaron IA? | Sí, está registrado con fecha, hora y herramienta en el anexo del informe (bitácora); el video de respaldo tiene voz sintética (Piper), también declarada. |

📌 Antes del ensayo, cada responsable revisa su sección con este guion y lo ajusta a su módulo terminado.

## Presentar con animaciones (opcional)

Abre `docs/build/slides.html` en Chrome (o <https://pieersx.github.io/geometria-fractal/docs/build/slides.html>) y pulsa **F** para pantalla completa.
Cada pulsación de **→ / espacio / clic** hace aparecer el siguiente elemento; **←** retrocede; **Inicio/Fin** saltan. Si algo falla en el aula, usa el PDF: es idéntico, sin animación.
El PDF se genera con `bash docs/build/build-slides.sh` (usa `?print`, que muestra todo).
