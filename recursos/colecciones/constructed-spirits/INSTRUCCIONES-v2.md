# COLLECTION 01 — CONSTRUCTED SPIRITS · Instrucciones v2 (Etapa 3)

> Sustituye a `INSTRUCCIONES.md`, que se conserva como histórico. Mandan `DECISIONES-ETAPA-1.md` y `DECISIONES-ETAPA-2.md`.

## Qué cambió
- **Paleta:** es la paleta **de la colección** (#1D1D1D, #F4F3EE, #737373, #ACCF4D) y solo vale para estos diseños. La web y los logos conservan los colores de la marca.
- **Etiqueta bordada:** HAZLO TUYO.
- **Numeración:** `NN / 12` es el lugar en la serie de 12. No es una edición numerada.
- **Orden:**
  - 01 THE SIGNATURE
  - 02 ASCEND
  - 03 THE WATCHER
  - 04 THE GUARDIAN
  - 05 ROOTED
  - 06 UNFINISHED
  - 07 BOUNDARY
  - 08 MENDED
  - 09 KINDRED
  - 10 SIGNAL
  - 11 LEAP
  - 12 HORIZON

  STILLPOINT, WEIGHT y TRUE FORM están en `_reserva-collection-02/`.
- **Tipografía:** Oswald Medium para el título y Inter SemiBold de 5,5 mm para la cabecera, `NN / 12` y la frase. Están en `tools/fonts/` (OFL).

## Flujo vigente (desde el 2026-12-23): ilustración generada + preparación DTF
Los artes vectoriales geométricos (v2) de 02, 04, 09, 10 y 11 los **rechazó el dueño**. Ahora:
1. Cada imagen se genera con su paquete de `paquetes-generacion/NN-nombre/{espalda,frente}/`. Ahí van las imágenes sueltas y numeradas, el prompt para ChatGPT o Recraft y un `LEEME.txt`. Para regenerar los paquetes: `python tools/armar_paquetes.py`.
2. La imagen generada se guarda en `NN-nombre/salida/generado/`.
3. Se prepara con `python tools/preparar_dtf.py espalda|frente ...`. Salen SVG y PNG a 300 ppp, las tallas, la versión clara y el control DTF en `NN-nombre/salida/dtf/`.
4. Reglas: `GUIA-DTF.md`. Escenas: `ETAPA-3-DIRECCION-ARTISTICA.md`.

## Flujo anterior: vector en local (histórico)
Las piezas geométricas se dibujan en vector con scripts y no necesitan una IA de imagen.

```powershell
pip install pillow numpy shapely fonttools uharfbuzz opencv-python
cd recursos/colecciones/constructed-spirits
python tools/build_lote1.py              # 02, 04, 09, 10, 11 (o pasa los números: 02 10)
python tools/build_lote1.py --quick <carpeta> 02   # solo vista previa rápida
python tools/build_01.py                 # 01 THE SIGNATURE (espalda provisional y frente)
python tools/write_texts_lote1.py .      # vuelve a escribir fichas y textos v2 con las medidas reales
```

- `tools/lamina.py` tiene el sistema común: retícula, cabecera, filetes, título, caption y exportación.
- **Salida en `NN-nombre/salida/v2/`.** Por cada archivo se generan:
  - `.svg`: el maestro, con una capa por tinta;
  - `.png`: 300 ppp con alfa binario;
  - `-clara.svg` y `-clara.png`: la versión para prenda clara;
  - las vistas previas `.jpg`.
- **Control DTF** en `tools/qa-lote1.json` y `tools/qa-01.json`: píxeles semitransparentes (debe ser 0), tintas usadas y pérdida con trazo de 1 mm.

## Cuándo hace falta un generador externo
- Para las ilustraciones que no son geometría: hoy, la espalda final de 01 y del segundo lote (05, 08 y 12 sobre todo).
- **Herramienta:** Recraft en modo vector, exportando SVG.
- **Prompts:** los `-v2` de cada carpeta.
- **ChatGPT:** las imágenes de referencia se suben sueltas y numeradas, nunca dentro de un .zip.
- **Si sale un PNG:** se limpia con `tools/make_dtf_png.py`, como antes.
- **El texto nunca lo escribe la IA.** Se compone con `lamina_base`.

## Reglas que no cambian
- El Icon Mark va siempre desde `web/public/brand/` y nunca se dibuja.
- Máximo 3 tintas planas.
- Líneas de ≥ 1,4 mm y detalles de ≥ 2,8 mm en el maestro adulto, para que la talla 12 cumpla 1 mm y 2 mm.
