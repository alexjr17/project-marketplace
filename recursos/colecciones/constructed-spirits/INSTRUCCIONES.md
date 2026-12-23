# COLLECTION 01 — CONSTRUCTED SPIRITS · TOCLEX

> **Estándar visual aprobado (revisión 2026-12-20):** Dirección de **póster editorial de galería vestible** (calibre Studio Nicholson / Aimé Leon Dore / COS Atelier / ARKET / Monocle / Patagonia) pensada para público unisex de **25 a 40 años**, usando `01-the-signature/salida/1-arte-espalda-poster-v2-transparente.png` como listón visual. Cada arte incorpora **capas simbólicas elaboradas** que dialogan 1-a-1 con su `DESCRIPCION-PRENDA.md`.


> **PALETA OFICIAL ACTUALIZADA (Brand Identity System TOCLEX):**
> - **Charcoal Black** `#1D1D1D` (prenda oscura / tinta principal en prenda clara)
> - **Off White** `#F4F3EE` (tinta protagonista en prenda oscura / prenda clara)
> - **Graphite Gray** `#737373` (planos estructurales, retícula fina, metadata)
> - **Elegant Lime** `#ACCF4D` (**acento quirúrgico** ~5–15 %, eco directo del arco lima del Icon Mark oficial)
> - Nota ortográfica del Brand Board: la etiqueta bordada debe decir `MADE WITH INTENTION` (con **N** final).

## 1. Documentos principales
- **`DESCRIPCION-COLECCION.md`:** Manifiesto, versión corta para banner/hero en `toclex.com`, tabla de las 12 piezas, especificaciones comerciales y copy de lanzamiento para Instagram / WhatsApp.
- **`NN-nombre/DESCRIPCION-PRENDA.md`:** Copy de tienda listo para pegar + **lectura visual elemento por elemento** de la espalda y del frente + caption social.
- **`INSTRUCCIONES.md`:** Guía operativa de generación, paleta y posproceso DTF.
- **`tools/make_dtf_png.py`:** Script de recorte DTF (`0` píxeles semitransparentes y tintas planas exactas).

## 2. Estado de decisiones
- **Aprobado:** Marca e identidad oficial, Icon Mark oficial **en manga izquierda** (nunca dibujado por IA), nombre de la colección, 4 pilares conceptuales (`01–04`), paleta técnica DTF propuesta (Charcoal Black, Off White, Graphite Gray y acento quirúrgico Elegant Lime), prendas de referencia (~180 GSM, tipo Gildan G5000) y dimensiones iniciales.
- **Propuesta / en evaluación:** Desarrollo conceptual y visual de `05–12` y pulido final de cada lámina antes de imprenta.

## 3. Mapa de la colección (12 piezas con narrativa y variedad artística)

| # | Nombre | Estado | Lenguaje visual | Tintas (prenda oscura) |
|---|---|---|---|---|
| 01 | **THE SIGNATURE** | Aprobado (pilar insignia) | Atelier Still-Life / Estudio caligráfico y arquitectónico | Off White `#F4F3EE`, Elegant Lime `#ACCF4D`, Graphite Gray `#737373` |
| 02 | **ASCEND** | Aprobado (pilar) | Arquitectura brutalista / Patio de terrazas, pausa y umbral | Off White `#F4F3EE`, Graphite Gray `#737373`, Graphite Gray `#737373` |
| 03 | **THE WATCHER** | Aprobado (pilar — sin ojos, búho ni rostro) | Cine arquitectónico / Umbral, profundidad y haz de luz | Off White `#F4F3EE`, Graphite Gray `#737373`, Graphite Gray `#737373` |
| 04 | **THE GUARDIAN** | Aprobado (pilar — sin agresividad ni clichés) | Escultura monumental / Pórtico clásico, piedra clave y refugio | Off White `#F4F3EE`, Elegant Lime `#ACCF4D`, Graphite Gray `#737373` |
| 05 | **STILLPOINT** | Propuesta conceptual (pendiente de aprobación final) | Estudio orgánico / Topografía del agua y centro inmóvil | Off White `#F4F3EE`, Elegant Lime `#ACCF4D`, Graphite Gray `#737373` |
| 06 | **UNFINISHED** | Propuesta conceptual (pendiente de aprobación final) | Bodegón de cerámica / Taller y escultura en proceso | Off White `#F4F3EE`, Graphite Gray `#737373`, Elegant Lime `#ACCF4D` |
| 07 | **BOUNDARY** | Propuesta conceptual (pendiente de aprobación final) | Cartografía nórdica / Dos territorios, canal y faro | Off White `#F4F3EE`, Graphite Gray `#737373`, Elegant Lime `#ACCF4D` |
| 08 | **ROOTED** | Propuesta conceptual (pendiente de aprobación final) | Botánica nórdica / Lámina de herbario y corte subterráneo | Off White `#F4F3EE`, Elegant Lime `#ACCF4D`, Graphite Gray `#737373` |
| 09 | **WEIGHT** | Propuesta conceptual (pendiente de aprobación final) | Diseño industrial / Lámina técnica tipo Braun y MUJI | Off White `#F4F3EE`, Graphite Gray `#737373`, Graphite Gray `#737373` |
| 10 | **TRUE FORM** | Propuesta conceptual (pendiente de aprobación final) | Escultura plegada / Objeto arquitectónico y sombra verdadera | Off White `#F4F3EE`, Graphite Gray `#737373`, Graphite Gray `#737373` |
| 11 | **SIGNAL** | Propuesta conceptual (pendiente de aprobación final) | Gráfica suiza moderna / Retícula y claridad focal | Off White `#F4F3EE`, Elegant Lime `#ACCF4D`, Graphite Gray `#737373` |
| 12 | **HORIZON** | Propuesta conceptual (pendiente de aprobación final) | Lámina de paisaje minimalista / Observatorio y visión lejana | Off White `#F4F3EE`, Graphite Gray `#737373`, Elegant Lime `#ACCF4D` |

## 4. Estructura por carpeta (`NN-nombre/`)
- `1-arte-espalda.txt`: prompt principal elaborado (póster editorial vertical `3:4` / `4:5` con capas simbólicas 1-a-1).
- `2-arte-frente.txt`: emblema frontal conectado conceptualmente (`1:1`, apto también para gorra).
- `3-prenda.txt`: mockup de estudio frente/espalda en prenda negra ~180 GSM.
- `DESCRIPCION-PRENDA.md`: historia, significado por elemento, detalles de prenda y copy corto social.
- `ARREGLOS.txt`: correcciones exactas si el generador se desvía.
- `FICHA-ESTAMPADO.txt`: tintas oscuras/claras, medidas Adulto M / Infantil 12–14 / manga izquierda.
- `salida/`: originales y PNG transparentes DTF (nunca se sobrescriben por este script).

## 5. Flujo de generación y limpieza DTF
1. **Mejor salida lista para imprenta:** **Recraft** (descargar **SVG nativo** y exportar PNG a **300 ppp** ≈ `3543 px` de ancho para 30 cm).
2. **Alternativas:** **Ideogram** (*Design*, *Magic Prompt* apagado, fondo transparente) o **ChatGPT / Gemini / Nano Banana** con fondo `#1D1D1D` sólido.
3. **Limpieza automática a PNG DTF sin halo:**
   ```powershell
   python tools/make_dtf_png.py "01-the-signature/salida/1-arte-espalda.jpg" "01-the-signature/salida/1-arte-espalda-transparente.png" --bg "#1D1D1D" --inks "#F4F3EE" "#737373" "#ACCF4D" --alpha-cutoff 0.42
   ```
