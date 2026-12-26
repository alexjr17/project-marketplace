# Empaque de TOCLEX

**Versión en uso: V1 Económica** (`v1-economica/`).

| Versión | Estado | Qué es |
|---|---|---|
| `v1-economica/` | **EN USO** | Nada se imprime a medida. Se compran **bolsas de mensajería** (30 × 40 y 40 × 50 cm) y **cajas kraft genéricas** (gorra, mug, cuadro), y **papel seda blanco**. La marca la ponen **una tarjeta de 10 × 15 cm** (gracias + cuidados + QR) y **3 stickers** (sello Ø 5 cm, logo de 10 × 10 cm y Frágil de 7 × 3 cm), en CMYK digital. |
| `v2-caja-premium/` | No se usa todavía | **Caja mailer impresa a medida** (FEFCO 0427), con un solo diseño que escala por tamaño (prendas, abrigo, gorra, mug, cuadro, tote), insertos, papel seda impreso, tarjetas y 5 stickers. Para cuando haya volumen o presupuesto. |

Cada carpeta trae su **LEEME**, su **hoja general** en `previas/` y se puede entregar sola a la imprenta. La tarjeta y los stickers están repetidos dentro de cada versión a propósito.

Además:
- `empaque.json`: el manifiesto que lee la app (las versiones, cuál está en uso, sus piezas y su hoja general). Se regenera con `python plantillas/manifiesto.py`, y también al correr cualquiera de los dos builds.
- `plantillas/`: los scripts. `build_v1.py` hace la V1 y `build_empaque.py` hace la V2 (por ejemplo, `--cuadro 30x40x4`). Las fuentes Inter y su licencia OFL están en `plantillas/fonts`.
