# Colección 03 oversize · Dirección de arte (etapa 3)

> Versión 1 · 2026-12-29 · Estado: **Propuesta** (nada de esto está aprobado hasta que lo diga el dueño).
> Lo aprobado que no se reabre: la dirección «foto intervenida», los 7 diseños con sus frases, el frente con la
> frase en bloque abajo a la izquierda y la espalda con título y foto.
> Fuentes: `docs/licencias/toclex/colecciones/oversize-investigacion.md` (sección 7) y el agente director.

Hojas de esta etapa (todas en `recursos/colecciones/coleccion-03-oversize/`):

| Archivo | Qué muestra |
|---|---|
| `direccion-arte/21-paletas-v2.png` | Las dos paletas sobre cada color de prenda, con el contraste medido (sale de `paletas-v2.json`) |
| `direccion-arte/22-tipografia-titulo-real.png` | Las 3 tipografías probadas con el título y la frase reales, en las dos tonalidades |
| `piloto-los-de-siempre/24-lamina-piloto-los-de-siempre-v1.jpg` | El piloto en camiseta oversize negra y blanca, espalda y frente a escala |
| `piloto-los-de-siempre/25-piloto-por-color-de-prenda-v1.jpg` | La espalda sobre los 6 colores de prenda que quedan |
| `piloto-los-de-siempre/v6/` | Los PNG DTF del piloto (300 ppp) y su control (`control-dtf.json`) |

---

## 1. Paletas

La tela es la base y la tinta más grande de la colección. Cada tinta tiene un trabajo; ninguna se usa «porque sí».

### Prenda oscura (Negro, Azul Marino, Vinotinto)

| Tinta | Hex | Qué dibuja | Cómo va | Uso medido en el piloto |
|---|---|---|---|---|
| Tela | (la prenda) | Las sombras y la noche | No se imprime | 80 % del rectángulo |
| Violeta eléctrico | **#AA72FF** | Los medios tonos de la foto: el volumen | Solo en trama | 6,9 % |
| Hueso | **#EEE8DC** | Las luces de la foto y el título | Trama en luces medias, sólido en lo más claro y en el título | 8,1 % |
| Lima | **#B7E33A** | La mano que interviene: el marcador | Siempre sólido | 4,9 % |

Proporción objetivo para las 7 espaldas: tela 70–80 %, violeta 6–12 %, hueso 6–10 %, lima ≤ 5 %.

**Cambio frente a la propuesta: el violeta pasa de #9D5CFF a #AA72FF.** El #9D5CFF da 2,96:1 sobre Azul Marino y
2,91:1 sobre Vinotinto: por debajo del 3:1 que pide la regla para la tinta principal, en dos de los tres colores
que se venden. El #AA72FF da 5,4 / 3,6 / 3,5 y sigue siendo un violeta eléctrico. Además, una tinta en trama
se ve más apagada de lo que mide (la tela entra entre los puntos), así que el margen hace falta.

### Prenda clara (Blanco, Beige, Rosa Palo)

| Tinta | Hex | Qué dibuja | Cómo va | Uso medido en el piloto |
|---|---|---|---|---|
| Tela | (la prenda) | Las luces y el aire | No se imprime | 77 % del rectángulo |
| Violeta noche | **#3B1A78** | Las sombras de la figura y el título | Trama en sombras, sólido en el título | 11,5 % |
| Violeta medio | **#7C4DDB** | Los medios tonos | Solo en trama | 6,6 % |
| Lima noche | **#3F7A00** | El marcador | Siempre sólido | 4,9 % |

**Cambio frente a la propuesta: la lima noche pasa de #4A8C00 a #3F7A00.** El #4A8C00 da 2,55:1 sobre Beige y
2,6:1 sobre Rosa Palo. El #3F7A00 da 5,3 / 3,2 / 3,3 sobre Blanco, Beige y Rosa Palo y sigue leyéndose como un
marcador verde, no como un oliva sucio.

La versión clara **no es la oscura invertida**: en tela oscura la tinta dibuja la luz; en tela clara dibuja la
sombra, como una foto de periódico. La escena se abre hacia la tela alrededor de las figuras, la noche no se
imprime como masa (la tinta baja en el negro más profundo) y la figura siempre trae su punto mínimo para que la
silueta se lea. Detalle en el punto 5.

### Contraste medido (WCAG, `direccion-arte/21-paletas-v2.png`)

| Prenda | Tinta principal | Segunda | Marcador | Decisión |
|---|---|---|---|---|
| Negro #1A1A1A | Violeta 5,4 | Hueso 14,3 | Lima 11,7 | Se vende |
| Azul Marino #1E3A5F | Violeta 3,6 | Hueso 9,4 | Lima 7,7 | Se vende |
| Vinotinto #6B1F2E | Violeta 3,5 | Hueso 9,3 | Lima 7,6 | Se vende. Es el más débil: la foto pierde profundidad (ver hoja 25) |
| Blanco #FFFFFF | Violeta noche 13,1 | Violeta medio 5,3 | Lima noche 5,3 | Se vende |
| Beige #D9C9A8 | 8,0 | 3,3 | 3,2 | Muestra |
| Rosa Palo #E8C4C4 | 8,2 | 3,3 | 3,3 | Muestra |
| Lila #C4B5FD | 7,1 | **2,9** | **2,8** | **Sale de la colección**: el medio tono y el marcador no llegan a 3:1, y violeta sobre lila es tono sobre tono: la foto se pierde |
| Gris Oxford | — | — | — | Ya estaba fuera (violeta 1,9:1) |

---

## 2. Tipografía

Probé tres condensadas pesadas con licencia OFL (en `herramientas-arte/fuentes/`), con «LOS DE SIEMPRE» sobre la
foto real y la frase del frente, en las dos tonalidades (`direccion-arte/22-tipografia-titulo-real.png`):

- **A. Anton.** Es la que se lee primero a 3 m y a 360 px. Tiene el peso de un afiche de calle pegado en un poste.
- **B. Big Shoulders Display Black.** Tiene más carácter, pero la M y la N de letrero de Chicago le dan un aire
  deportivo y de estadio que no es esta historia.
- **C. Archivo Extra Condensed Black.** Es la más editorial, pero el espacio entre palabras se cierra
  («LOSDESIEMPRE») y en la frase pequeña se empasta.

**Decisión: Anton**, en una sola familia para el título de espalda y la frase del frente. Es la letra del afiche
de barrio, se lee con la foto detrás y aguanta la reducción del frente. Así va igual en las 7 piezas.

- **Título de espalda:** Anton, en mayúsculas, una sola línea, del **80 % del ancho de la foto** y centrado. Se monta
  **12 mm** sobre la foto, con un **calado de 2 mm** (la trama se abre alrededor de las letras para que se lean).
  Va en sólido: hueso en tela oscura y violeta noche en tela clara. Sin desgaste: lo probé con huecos de 1 a 2,5 mm
  (es lo que sale en la hoja 22) y en la prenda se veía sucio, no gastado. La textura ya la pone la trama.
- **Frase del frente:** Anton, en bloque (cada línea escalada al mismo ancho), interlínea del 12 %. Va en sólido:
  violeta eléctrico en tela oscura y violeta noche en tela clara. Las tildes se respetan (NACÍ, QUEDÓ, ATRÁS).
- La IA no escribe ningún texto: todo lo compone `foto_intervenida.py` en local.

---

## 3. Retícula y medidas (oversize talla M: 60 cm de axila a axila, 74 cm de largo)

**Espalda** (igual en las 7):
- Campo máximo de 32 × 42 cm, centrado, que empieza **9 cm bajo la costura del cuello**.
- El título va arriba, con 25,6 cm de ancho (80 % de 32) y una altura de 3,5 a 4 cm según la palabra.
- La foto va debajo, a 32 cm de ancho y con el alto que pida la escena: hasta 39 cm, para no pasar de 42 con el título.
- En el piloto el bloque mide **32 × 32,4 cm** (la foto es cuadrada).
- La luna lima va escondida en la escena, a **8 mm o más** del título.

**Frente:**
- La frase va en bloque abajo a la izquierda, mirando la prenda de frente (el lado derecho de quien la lleva).
- El borde de abajo de la caja queda **10 cm sobre el ruedo** y el borde izquierdo **a 8 cm de la costura lateral**.
- El texto mide **8,8 cm** de ancho y el gesto lima lo rodea, así que la caja queda en unos **12,8 × 8,7 cm** (en el piloto).
- Las frases de 3 líneas suben de alto, no de ancho.
- El gesto lima del frente es **el mismo trazo de la foto**, sacado del arte de la espalda: la misma mano en los dos lados.

**Sin escudo de pecho** en esta colección (decisión aprobada). El Icon Mark oficial, si va, va en la manga y desde
`web/public/brand/`; nunca en el estampado.

---

## 4. Técnica e impresión

- **DTF**, con PNG RGBA de 300 ppp, alfa binario, solo los hex de la paleta y la medida exacta.
- **Trama propia en local**, con el motor de CONSTRUCTED SPIRITS (`constructed-spirits/tools/trama.py`): punto
  redondo a 45°, punto y hueco mínimos de 0,4 mm, e islas menores que el punto mínimo fuera.
- **Celda de 2,0 mm (12,7 lpi).** Es la oversize de calle: el punto se tiene que ver como serigrafía a un metro, no
  como una foto fina (la básica va en 1,27 mm). Es más gruesa y más segura para el DTF que la de CS.
- **Punto dentro de punto:** las dos tintas de la foto comparten la misma trama. Sobre tela oscura, el hueso nace
  dentro del punto violeta; sobre tela clara, el violeta noche nace dentro del violeta medio. No hay registro
  que se corra y el tono sube sin sumar tinta.
- **Cobertura objetivo:** menos del 50 % del rectángulo del estampado y al menos el 45 % de tela dentro de la figura.
  En el piloto (`v6/control-dtf.json`, medido sobre la silueta real):

  | | Tinta en el bloque 32 × 32,4 | Tinta en el campo 32 × 42 | Tela libre dentro de las figuras |
  |---|---|---|---|
  | Oscura | 19,9 % | 15,4 % | 69,5 % |
  | Clara | 23,0 % | 17,8 % | 46,9 % |

- **Prueba física obligatoria** antes de producir: se plancha un parche de la zona más densa (las capuchas en hueso)
  y se lava 3 veces. Si se pierden puntos, la celda sube a 2,2 mm (`celda_mm`) o el punto mínimo a 0,5 mm.

---

## 5. Semitono: qué va en trama y qué va sólido

| Elemento | Prenda oscura | Prenda clara | Por qué |
|---|---|---|---|
| Volumen de la foto (medios tonos) | Violeta, en trama | Violeta medio, en trama | Es el volumen: la luz y la sombra de las figuras |
| Luces altas | Hueso, en trama que se cierra a sólido | Tela | La luz más alta se lee mejor sólida |
| Sombras profundas | Tela | Violeta noche en trama, con tope (≤ 75 %) | En clara la sombra es tinta, pero sin volverse una mancha |
| Negro de la noche (cielo, calle lejana) | Tela | Casi no se imprime (la tinta baja un 45 %) | En tela blanca una noche impresa es una masa pesada |
| Fondo (cortinas, poste) | Trama al 45 % de peso y más suave | Trama al 13 % de peso | Profundidad: el protagonista nítido, el fondo se abre |
| Borde de la escena | Se deshace en puntos (máscara orgánica) | Lo mismo, más cerrado sobre las figuras | Nunca un recuadro |
| Silueta de las figuras | Se lee por las luces | Lleva siempre un punto mínimo (12 %) | Para que en blanco la figura no se pierda en la tela |
| Marcador (círculo, coronas, luna) | Lima, sólido | Lima noche, sólido | Es la firma de la colección y nunca se trama |
| Título y frase | Sólido | Sólido | El texto se lee siempre |
| Halo de spray de la IA | No se imprime | No se imprime | Sería semitransparencia o ruido fino |

**Masas:** ningún sólido pasa de 10 × 10 cm. El área sólida más grande del piloto son las capuchas en hueso, de unos
5 × 8 cm, que además quedan partidas por los huecos de la trama.

---

## 6. Flujo de cada pieza (sin saltar pasos)

1. **Ficha aprobada** (`FICHAS-7-DISENOS.md`).
2. **Generación en ElevenLabs** (Nano Banana 3, resolución normal, ≈ 204 créditos y solo con autorización): UNA
   imagen 16:9 con la escena para prenda negra a la izquierda y la misma escena para prenda blanca a la derecha,
   cada una con su paleta en hex, en **tono continuo** (sin trama: la trama es nuestra) y **sin texto**. Modelo de
   prompt: `prompts/piloto-los-de-siempre-nb3-v1.txt`.
3. **Separar los paneles y sacar la silueta del protagonista** con rembg (`isnet-general-use`).
4. **`herramientas-arte/foto_intervenida.py config.json`**, con el panel izquierdo en `foto` y el derecho en
   `foto_clara`. Hace la trama de las dos tonalidades, el marcador sólido, el título, el frente y el control DTF.
5. **`herramientas-arte/lamina_oversize.py`**: lámina en camiseta negra y blanca. Se revisa con zoom y a 360 px.
6. Prueba física de la trama y entrega al dueño para aprobar.

---

## 7. Lo que cuestiono

- **El violeta como color principal.** En la investigación (punto 5) se advirtió no dejar el violeta dominante,
  porque violeta, auto japonés, K y tuning juntos parecen merch oficial. Aquí no hay auto, ni K, ni tuning, ni nada
  del disco, y en el piloto el violeta es solo el 7–12 % del área (manda la tela). Por eso lo mantengo. Pero si la
  campaña lo vuelve el color de todo (fondos, empaques, redes), el riesgo vuelve. En la campaña, el violeta va
  como tinta, nunca como fondo.
- **La versión clara sacada de una foto de noche siempre es un arreglo.** El piloto local funciona porque la
  silueta real de las figuras (rembg) manda la tinta a las figuras y abre el fondo. Aun así, en blanco las figuras
  se leen más planas que en negro. La pieza definitiva tiene que traer la escena **diseñada para blanco** desde la
  generación, y por eso el prompt la pide así.
- **La foto actual de LOS DE SIEMPRE no cuenta toda la ficha:** faltan los de los bordes tachados (los falsos), y
  las cortinas tienen grafiti, que la regla de marca prohíbe (en la trama casi no se ve, pero está). El prompt
  definitivo agrega dos figuras borrosas que entran por los bordes con el celular en alto, tachadas con una X
  lima, y pide cortinas lisas.
- **SIN RUIDO:** una estrella de cinco puntas encerrada en un círculo se puede leer como un pentáculo. La estrella
  elegida va con corona y dos flechas, nunca encerrada en un círculo (ver su ficha).
- **Vinotinto:** cumple el 3:1, pero es donde la foto se ve más apagada. Sigue en venta. Si en las fotos de
  producto no convence, es el primero que pasaría a muestra.
