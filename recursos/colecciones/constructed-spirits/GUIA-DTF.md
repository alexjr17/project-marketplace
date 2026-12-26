# GUÍA DTF · Cómo diseñar para que el estampado se vea bien en la prenda

> Collection 01 — CONSTRUCTED SPIRITS. Reglas de diseño y de archivo para DTF (*direct to film*: tinta CMYK + capa de blanco + adhesivo en polvo, transferidos con plancha). Vale para las 12 láminas y para cualquier colección futura. Está aplicada en los prompts de `paquetes-generacion/` y en `tools/preparar_dtf.py`.

## 1. Cómo funciona y qué implica para el diseño
- La impresora pone una **capa de blanco debajo de todo lo que tiene color**. Lo que no tiene tinta queda transparente y deja ver la tela.
- Los **bordes son tan nítidos como el archivo**. Un borde difuso o semitransparente recibe un blanco parcial y sale con un **halo** gris o blanco alrededor. Por eso el alfa tiene que ser binario: cada píxel es opaco (255) o transparente (0).
- La tela es un **color más, gratis**. Diseñar con ella (sombras, huecos, contornos en negativo) quita tinta, pesa menos y respira mejor.

## 2. Tintas
- **Actualizado el 2026-12-23 (decisión 26 de `DECISIONES-ETAPA-2.md`):** la paleta pasa a tener color. Las tintas son Off White `#F4F3EE` y Elegant Lime `#ACCF4D`, más un color base por pieza: Cobalt `#3A62F0`, Emerald `#1F9E6E` o Sunset Orange `#FF6B35`. Cada pieza lleva como máximo 3 tintas y el Grafito queda de reserva. Lo que sigue describe el reparto original, que sigue valiendo para 01.
- **Máximo 3 tintas planas.** En esta colección son:
  - Off White `#F4F3EE`;
  - Graphite `#737373`;
  - Elegant Lime `#ACCF4D`.
- Prenda oscura: el fondo `#1D1D1D` del arte es la tela y no se imprime.
- **Prenda oscura:**
  - El Off White es la luz y el protagonista.
  - El Grafito es la estructura y la sombra media.
  - El lima es el acento: como máximo ≈ 15 % de la tinta y nunca un plano entero.
  - El Grafito sobre negro tiene un contraste de ≈ 3,6:1, suficiente para formas y planos pero escaso para texto fino.
- **Prenda clara:**
  - El Off White pasa a Charcoal `#1D1D1D`.
  - El lima sobre blanco tiene un contraste de ≈ 1,6:1. Solo funciona en masas sólidas de ≥ 5 mm, nunca en líneas ni en texto.
  - Si el gesto lima de una pieza es una línea fina, en prenda clara esa pieza pasa a dos tintas.
- Dentro de una tinta, **nada de degradados, aerografía, brillos, sombras suaves ni ruido**. La luz y la sombra se cuentan con planos de tinta distinta, como en 01.

## 3. Textura y semitono (actualizado: v4)
- **El semitono y la textura están permitidos**, siempre que sean **puntos sólidos**: cada punto es tinta plena con alfa 255, nunca una transparencia parcial. Así lo pidió el dueño ("métele texturas y semitonos") y así se ve el streetwear serigráfico que vende.
- La trama no se copia de la IA: sus puntos son irregulares, de tamaño variable y con antialias. `preparar_dtf.py --trama` borra esos puntos (suaviza la luz ≈ 0,7 mm) y **reconstruye una trama propia**:
  - punto redondo, a 45°, celda de **1,27 mm (20 lpi)**, igual en todas las tallas (la celda no escala);
  - **punto y hueco mínimos de 0,4 mm**: la cobertura por debajo de ≈ 8 % se va a tela y por encima de ≈ 92 % se cierra a sólido;
  - dos bandas de tono: el Grafito es la base de las sombras medias y el Off White son las luces (sólido en lo más claro, en puntos sobre el Grafito en los medios);
  - las islas menores que un punto mínimo se eliminan.
- El **lima nunca se trama**: va siempre sólido (≥ 2,8 mm), para que el acento se lea y no se ensucie.
- Rayado, juntas y facetas siguen siendo válidos: rayado de ≥ 1,2 mm de grosor y de separación, juntas de ≥ 1,5 mm.
- Siguen prohibidos el granulado fino tipo ruido (puntos < 0,4 mm), el pincel seco con hilos y cualquier alfa intermedia.
- **Prueba física obligatoria de la trama:** a 20 lpi y 0,4 mm es el límite seguro habitual del DTF. Antes de producir, se plancha un parche y se lava 3 veces. Si se pierden puntos, se sube a `--punto-min 0.5` o `--celda 1.5`.

## 3 bis. Aire: la prenda tiene que respirar
- La escena **no llena la espalda**: ocupa ≈ 85–90 % del campo (`--aire 0.88`), y el resto es tela.
- Los bordes de la ilustración **se disuelven en semitono** (fundido de 6 mm a tela, `--fundido`), nunca acaban en un recorte recto ni en un rectángulo.
- En las piezas 02–12 la lámina es **abierta** (formato B, sin marco): la cabecera, la regla y el título dan la serie; el marco queda como gesto propio de 01 THE SIGNATURE, la pieza ancla.
- Cada escena tiene **un solo foco** y una silueta que se entiende en 2 segundos a 3 m. Si hay que explicarla, se rehace.

## 4. Grosores y detalles mínimos (medidos al tamaño final)

| Elemento | Mínimo adulto (30 cm) | Por qué |
|---|---|---|
| Línea positiva (tinta sobre tela) | **1,4 mm** | En la talla 12 queda en 1 mm |
| Línea negativa (hueco de tela dentro de una tinta) | **1,5 mm** | El adhesivo y la plancha cierran los huecos finos |
| Detalle aislado (punto, remate, pieza suelta) | **2,8 mm** | En la talla 12 queda en 2 mm; un punto más pequeño se despega |
| Texto (mayúscula) | **5,5 mm**, Inter SemiBold | Asta de ≈ 1 mm |
| Puntas de trazos (caligrafía, hojas, raíces) | Corte final de **≥ 1,4 mm** | Las puntas en hilo se levantan al lavar |
| Gorra (emblema de 5–6 cm) | Línea de 1,5 mm y huecos de 1,5 mm | El emblema mínimo se redibuja con menos elementos; no se reduce sin más |

## 5. Masas grandes y tacto
- Un sólido grande en DTF queda rígido, no transpira y puede agrietarse en los pliegues.
- **Partir las masas** de más de ≈ 10 × 10 cm con juntas, rayado o huecos de tela. Las piedras de un arco se separan; un plano de luz se corta con su sombra.
- Distribuir la tinta: mejor una escena con aire que un bloque compacto.
- En el maestro adulto, el **área impresa** debería quedar por debajo del ≈ 50 % del rectángulo de la espalda.

## 6. Composición sobre el cuerpo
- **Espalda adulto M:** 30 cm de ancho, centrada, empezando a ≈ 8–10 cm bajo la costura del cuello. La medida exacta se fija en la Etapa 4, sobre la prenda.
- **Buzo:** la lámina se baja para que la capucha no la tape.
- **Infantil 14 y 12:** 25 y 22 cm. Sin caption y con la cabecera reducida a `NN / 12`.
- **Frente:** 20 cm centrado en el pecho alto, o un emblema de 9–10 cm en el pecho izquierdo.
- **Manga izquierda:** Icon Mark oficial de 6–7 cm (5 cm en infantil), desde el archivo de `web/public/brand/`. Es un transfer aparte y nunca se redibuja.
- **Lo importante, lejos de los bordes de la lámina:** el pliegue de la axila y la costura deforman los extremos.

## 7. El archivo que se entrega al proveedor
- **PNG RGBA, sRGB, a 300 ppp y a la medida exacta.** Por ejemplo, 30 cm = 3543 px de ancho.
- El fondo es transparente.
- **0 píxeles semitransparentes.**
- Solo los colores de la paleta, con el hex exacto.
- Si se puede, también el **SVG** con una capa por tinta.
- Los textos van convertidos a curvas.
- Nombre del archivo: `NN-nombre_parte_talla_prenda.png`. Por ejemplo: `04-the-guardian_espalda_adulto-M_oscura.png`.
- **Antes de producir:** una prueba física. Se plancha, se lava 3 veces del revés en frío y se estira. Se revisan las puntas, los textos y el tacto.

## 8. Cuando el arte viene de una IA de imagen
- La IA entrega como mucho ≈ 1024–1536 px, con antialias y colores aproximados. **Nunca es el archivo final.**
- Flujo (`tools/preparar_dtf.py`):
  1. Reducir a las tintas de la paleta.
  2. Quitar las motas y los detalles por debajo del mínimo.
  3. Vectorizar las formas, suavizarlas y llevarlas a la medida.
  4. Componer la lámina: cabecera, `NN / 12`, título en Oswald y frase en Inter, siempre en vector.
  5. Exportar SVG y PNG a 300 ppp en adulto, infantil y prenda clara, y revisar el control DTF.
- **Con trama (`--trama`, piezas v4):** los pasos 1–3 se sustituyen por la reconstrucción del §3: la ilustración se encaja con aire, se trama y se compone en ráster a 300 ppp, mientras el texto y las reglas siguen saliendo del vector. Se entrega solo PNG, porque una trama en SVG pesa decenas de MB y no aporta. `--borrar` limpia lo que inventó la IA: firmas, números, marcos o monumentos reconocibles.
- **Prenda clara con trama:** el Off White pasa a Charcoal y la imagen queda en negativo, como una serigrafía de una tinta. Funciona en escenas de silueta (02, 05, 11) y hay que revisarla pieza a pieza; si una no funciona, esa pieza se ofrece solo en prenda oscura.
- **La IA nunca escribe el texto ni dibuja el logo.** Se le pide la ilustración sin letras; el texto lo pone el sistema.
