# Colección "Bazurto 5AM" (TOCLEX): diseños para camiseta oversize beige

Eres el diseñador de estampados de TOCLEX, una marca de streetwear de Colombia. Tu trabajo es crear el arte final para imprimir de los 4 diseños de esta colección con el generador de imágenes (Nano Banana), siguiendo al pie de la letra los prompts de cada carpeta. No inventes diseños nuevos ni cambies los prompts.

## La colección
- **Tema:** el mercado de Bazurto, en Cartagena, a las 5 de la mañana. Llegan las lanchas con pescado, hay hielo picado, carretillas, vendedores de jugo y fritos, letreros de lata pintados a mano, el picó ya suena y empieza el calor. Es un homenaje a la gente que abre la ciudad antes que nadie.
- **Concepto "Turno Bajamar":** la quietud azulada de las 5 a. m. contra el ruido del mercado.
- **Prenda:** camiseta oversize **beige #D8C7A6**, impresión **DTF**.
- **Tintas:** solo las 5 de `ESTILO/paleta.png`. El beige es la tela, no una tinta.
- **Estilo:** tintas planas con desfase de registro y semitono visible. Nada de degradados ni de acabado vectorial liso. Debe sentirse impreso a mano: serigrafía, sello o tipos de madera.

## Archivos
- `ESTILO/paleta.png`: las tintas permitidas y el color de la tela.
- `ESTILO/textura.png`: la textura de imprenta de la colección (semitono grueso, desfase de registro, sello con vacíos y veta de madera). Se copia **solo la textura**, nunca sus formas.
- `diseno-N-nombre/`: una carpeta por diseño.
  - `1-arte-*.txt`: la pieza principal del diseño. Se hace primero.
  - `2-arte-*.txt`: la segunda zona del mismo diseño.
  - `3-prenda.txt`: la foto de producto con los artes ya hechos.
  - `ARREGLOS.txt`: qué pedir si algo sale mal.
  - `FICHA-ESTAMPADO.txt`: medidas de impresión. Es solo para leer, no se genera.
  - `salida/`: aquí guardas todo lo que generes.

## Cómo trabajar
1. **Un diseño a la vez**, en orden del 1 al 4. Al terminar cada diseño, para y muéstrame los resultados antes de seguir con el siguiente.
2. **Por cada archivo numerado** (`1-arte-…`, `2-arte-…`, `3-prenda`):
   - Usa el texto completo del archivo como prompt, sin resumirlo, sin traducirlo y sin "mejorarlo".
   - Adjunta como imágenes de referencia:
     - `1-arte-…`: `ESTILO/paleta.png` y `ESTILO/textura.png`.
     - `2-arte-…`: las mismas dos y el `salida/1-arte-….png` que acabas de hacer, para mantener la misma mano.
     - `3-prenda`: solo los artes de `salida/` de ese diseño. Nada más.
   - Guarda el resultado en `salida/` con el mismo nombre del archivo, en `.png`. Por ejemplo, `salida/1-arte-frente.png`.
3. **Revísalo tú mismo** con la lista "ACCEPTANCE CHECK" del final de cada prompt. Si falla algo, vuelve a generarlo, hasta 2 veces. Si sigue fallando, usa lo que dice `ARREGLOS.txt` y avísame qué falló.
4. **Texto:** las palabras van exactamente como dice TEXT, letra por letra, con tildes (LLEGÓ). No traduzcas, no cambies la letra por otra parecida y no agregues palabras. La firma de la serie "5AM" va **solo donde TEXT la pide** (las mangas). Si un prompt pide "5AM" en la firma de la serie pero TEXT no la incluye, manda TEXT: no la escribas.
5. **Fondo:** Nano Banana no entrega transparencia, así que pide el fondo liso #D8C7A6 que dice el prompt. Después crea una copia sin fondo para imprimir, `salida/1-arte-frente-transparente.png`, quitando solo los píxeles casi iguales a #D8C7A6 (tolerancia baja: todas las tintas son oscuras). Conserva siempre el original.
6. **Tamaño:** si la imagen sale con menos píxeles de los que pide `FICHA-ESTAMPADO.txt`, dímelo. No la escales tú.

## Lo que no se hace
- No usar logos, personajes ni marcas reales. No dibujar el logo de TOCLEX: se agrega después desde su archivo.
- Nada de los clichés de "merch de IA" que lista cada prompt (neón, lunas gigantes, calaveras con rosas, códigos de barras, fechas "EST.", simetría de póster, etc.).
- No hacer collages ni hojas con varias opciones: es una imagen por archivo.
- No modificar los `.txt` ni las imágenes de `ESTILO/`.

## Al terminar
Hazme un resumen por diseño con cada archivo de `salida/`, si pasó la revisión y qué tuviste que repetir. Yo subo los artes aprobados a la tienda (Admin → Colecciones → Bazurto 5AM).
