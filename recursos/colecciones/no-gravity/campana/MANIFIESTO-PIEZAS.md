# Manifiesto de piezas: NO GRAVITY

> Para quien arme las imágenes (app, lote local o Remotion): qué archivo usa cada slide de cada pieza, cómo se recorta y qué texto lleva. Los textos completos y los captions están en `TEXTOS-Y-GUIONES.md`; el sistema visual, en `PLAN-CAMPANA.md` sección 2. **Cero créditos: nada se genera con IA.**

## Abreviaturas de rutas (desde la raíz del repo)

| Clave | Ruta |
|---|---|
| `SET` | `api/public/uploads/designs/no-gravity-collection-02-escenario-1798155120.jpg` (2720×1530) |
| `ARTE-E(NN)` | `api/public/uploads/designs/no-gravity-collection-02-NN-espalda-1798155120.png` (PNG transparente, ancho ~2700–3550 px) |
| `ARTE-P(NN)` | `api/public/uploads/designs/no-gravity-collection-02-NN-frente-1798155120.png` (escudo del pecho) |
| `MOD-E(NN)` / `MOD-F(NN)` | `api/database/seeders/data/toclex/colecciones/no-gravity/NN-modelo-espalda.jpg` / `NN-modelo-frente.jpg` (1790×2238, 4:5) |
| `ZOOM-E(NN)` / `ZOOM-F(NN)` | `api/database/seeders/data/toclex/colecciones/no-gravity/productos/NN-modelo-espalda-zoom.jpg` / `-frente-zoom.jpg` (1080×1350) |
| `V916-E(NN)` / `V916-F(NN)` | `recursos/colecciones/no-gravity/fotos-pareja/NN-slug/02-espalda-9x16.jpg` / `01-principal-9x16.jpg` (1278×2272) |
| `LAM(NN)` | `recursos/colecciones/no-gravity/laminas-prenda/NN-slug-prenda-4x5.jpg` (2160×2700) |
| `COLOR(NN, color, lado)` | `api/database/seeders/data/toclex/colecciones/no-gravity/productos/NN-color-lado.jpg` (1000×1250; camiseta flotando en el set) |
| `HERO-169` / `HERO-45` | `api/database/seeders/data/toclex/colecciones/no-gravity/imagen-principal-16x9.jpg` (2400×1350) / `imagen-principal-4x5.jpg` (1224×1530) |
| `LOGO` | `web/public/brand/toclex-logo.svg` (sobre arena) / `toclex-logo-light.svg` (sobre panel o foto oscura); nunca redibujado |

Slugs: 01-let-it-float, 02-space-siesta, 03-from-here, 04-floating-town, 05-the-visitor, 06-long-distance, 07-golazo, 08-star-fisher, 09-ride-the-ring, 10-tinto, 11-made-it-work, 12-windows-down.

## Estilo (igual que el `style` del JSON)

Fondo: `SET` recortado al formato (centrado), o papel plano `#D8C3A5`. Titular Unbounded 700 mayúsculas, centrado, café `#231C18`. Acento Instrument Serif itálica `#A63A12` (sobre arena) o crema `#F4EEDF` (sobre foto o panel). Firma: anillo violeta `#6B4EF0` antes del microtexto. Panel noche `#17132B` detrás de todo recorte de arte. Logo abajo a la derecha (~48 px de alto en 1080 de ancho). Márgenes 72–80 px. En 9:16, nada en los 250 px de arriba, los 340 px de abajo ni los 120 px de la derecha.

## Recortes de detalle por diseño (del PNG de la espalda)

Caja en **porcentaje del ancho y alto del PNG** (x0, y0, x1, y1), comprobada a ojo sobre el arte. Se compone sobre el panel noche `#17132B`; el recorte se escala para llenar el panel con 6 % de aire. Recorte alterno cuando una pieza necesita dos.

| # | Detalle | Caja principal | Alterno |
|---|---|---|---|
| 01 LET IT FLOAT | El yunque sobre la mano abierta | 14, 45, 85, 82 | — |
| 02 SPACE SIESTA | La luna dormida en su hamaca entre dos estrellas | 15, 0, 85, 62 | — |
| 03 FROM HERE | Las casas de zinc y las palmas bajo el humo | 5, 62, 95, 97 | **El cohete** con FROM HERE en el costado: 30, 0, 72, 58 |
| 04 FLOATING TOWN | El pueblo, el tanque y la cascada sobre la isla | 15, 8, 85, 58 | — |
| 05 THE VISITOR | El alien con su maleta y el platillo mal parqueado | 0, 30, 82, 85 | — |
| 06 LONG DISTANCE | El astronauta con la lata al oído | 5, 25, 60, 72 | — |
| 07 GOLAZO | El planeta rompiendo la última O | 55, 0, 100, 45 | **El guayo** en su nube: 0, 35, 90, 88 |
| 08 STAR FISHER | La atarraya llena de estrellas | 35, 0, 97, 52 | — |
| 09 RIDE THE RING | El robot con la curita en la rodilla | 15, 22, 62, 68 | — |
| 10 TINTO | El vapor que se vuelve galaxia | 5, 0, 95, 52 | **El pocillo**: 10, 45, 88, 82 |
| 11 MADE IT WORK | La chancleta amarrada de contrapeso | 70, 40, 100, 82 | La cinta en X sobre el panel solar: 0, 15, 42, 48 |
| 12 WINDOWS DOWN | El perro con casco por la ventana | 22, 0, 62, 60 | — |

---

## Pieza por pieza

### 1. Teaser 1 · El tinto (4:5, 1080×1350)
- Panel noche arriba (72 px de margen, 720 px de alto) con `ARTE-E(10)` recorte principal (el vapor-galaxia).
- Debajo, sobre `SET`: LO DE TODOS LOS DÍAS, / *de otro planeta.*
- Microtexto con anillo: NO GRAVITY · FALTAN 2 DÍAS. `LOGO` oscuro.
- En la app: plantilla Teaser, diseño 10, línea 1 «Lo de todos los días,», línea 2 «de otro planeta.», microtexto «NO GRAVITY · FALTAN 2 DÍAS».
- TikTok: la misma imagen como foto con audio.

### 2. Reel 1 · Teaser (9:16, 12 s)
Remotion. Tomas y textos en `TEXTOS-Y-GUIONES.md` §6.
| Toma | Archivo |
|---|---|
| 0–2 s | `SET` recortado a 9:16 por la izquierda (la luna en el tercio inferior) |
| 2–4 s | `ARTE-E(10)` sobre panel: arranca en el pocillo (alterno) y sube al vapor-galaxia (principal) |
| 4–6 s | `ARTE-E(02)` recorte principal, flotando |
| 6–8 s | `ARTE-E(07)` alterno (guayo) y luego principal (la O rota) |
| 8–10 s | `V916-E(03)` (Sara en el aire) |
| 10–12 s | `SET` + `LOGO` |
| Portada 4:5 | `SET` + titular de la frase de campaña + «Faltan 2 días» |

### 3. Teaser 2 · La hamaca (4:5 + estado 9:16)
- 4:5: panel con `ARTE-E(02)` recorte principal + HOY NO / *me molesten.* + NO GRAVITY · FALTAN 3 DÍAS.
- Estado 9:16: la misma composición en 1080×1920 (panel de 936×900 desde y=300) + microtexto FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS.

### 4. Historias de cuenta regresiva · El despegue (9:16 ×4)
| Cuadro | Fondo / imagen | Texto |
|---|---|---|
| 1 | `SET` | NO GRAVITY (micro) + MAÑANA. (sticker de cuenta regresiva en la app, zona media) |
| 2 | `SET` + panel con `ARTE-E(03)` alterno (el cohete) | MAÑANA SALEN / *las 12.* |
| 3 | `SET` | ¿ERES DE TINTO, / *de siesta o de golazo?* (encuesta Tinto / Siesta / Golazo en la app) |
| 4 (estado WhatsApp) | `SET` | MAÑANA / *sale.* + NO GRAVITY |

### 5. Portada web de la colección
- **No se arma nada nuevo**: es `HERO-169` (escritorio) y `HERO-45` (celular), ya cargadas en `coverImage` / `coverImageMobile`. Sin texto encima; el nombre, el subtítulo y el botón los pone la tienda.

### 6. Reel 2 · Lanzamiento (9:16, 25 s)
| Toma | Archivo |
|---|---|
| 0–2 s | `HERO-169` recortado a 9:16 en x 1230–1989 px, alto completo (la pareja) |
| 2–4 s | `SET` 9:16 |
| 4–16 s | `V916-E(01)` … `V916-E(12)`, 1 s cada uno, número del diseño abajo a la izquierda dentro de zona segura |
| 16–18 s | `SET` |
| 18–21 s | Cuadrícula 2×2: `MOD-F(01)`, `MOD-F(02)`, `MOD-F(06)`, `MOD-F(12)` |
| 21–23 s | `COLOR(10, beige, espalda)`, `COLOR(07, vinotinto, espalda)`, `COLOR(02, verde-militar, espalda)`, `COLOR(06, gris-oxford, espalda)` entrando y flotando |
| 23–25 s | `SET` + `LOGO` |
| Portada 4:5 | `HERO-45` + LO DE TODOS LOS DÍAS, / *de otro planeta.* (crema sobre la parte alta de la foto) |

### 7. Carrusel Los 12 (4:5, 13 slides)
- Slide 1: `SET` + ¿ERES DE TINTO, / *de siesta o de golazo?* + micro DESLIZA Y ESCOGE LA TUYA.
- Slides 2–13: `LAM(01)` … `LAM(12)` escaladas a 1080×1350, con el número del diseño en un sello pequeño arriba a la izquierda (anillo violeta + número café). La lámina ya trae logo: no se agrega otro.

### 8. Historias del lanzamiento (9:16 ×6)
| Cuadro | Imagen | Texto |
|---|---|---|
| 1 | `V916-E(03)` | HOY. + NO GRAVITY · YA DISPONIBLE |
| 2 | (Reel 2 compartido) | — |
| 3 | `V916-E(10)` | PRIMERO EL TINTO, / *después todo.* + encuesta |
| 4 | `V916-E(07)` | UN GOLAZO / *de otro planeta.* |
| 5 | `SET` + `COLOR(10, beige, espalda)`, `COLOR(07, vinotinto, espalda)`, `COLOR(02, verde-militar, espalda)` en columna, escalonadas | EN NEGRO / *y tres colores más.* + micro CADA DISEÑO TIENE LOS SUYOS |
| 6 | `SET` | CÓMO COMPRAR (3 pasos, ver textos) + sticker de enlace |

### 9. Catálogo de WhatsApp (1:1, 1080×1080)
- Foto 1 por diseño: la **ficha** 1:1 (la estructura de la lámina con texto): espalda grande a la izquierda, frente con modelo a la derecha y el escudo en su planeta unido al pecho por la órbita; arriba nombre del diseño y su frase; abajo colores, «CAMISETA UNISEX · TALLAS S A XL», logo y HAZLO TUYO (del Slogan de Configuración). La genera `piezas-fuente/build.py` (`ficha`). Ajuste 2026-12-29: antes decía «la lámina encajada».
- Foto 2: `MOD-E(NN)` recortada a 1:1 centrada en la espalda (foco vertical 30 %).
- Foto 3: una `COLOR(NN, …, espalda)` (el primer color no blanco del diseño; en 05, vinotinto) recortada a 1:1.

### 10. Marketplace y grupos de Facebook
- Por diseño, 4 fotos 1:1: la ficha (como el catálogo), `MOD-E(NN)`, `MOD-F(NN)` recortada a **una sola persona** (nadie cortado en el borde) y una `COLOR(NN, …, espalda)`, con `LOGO` **claro** abajo a la derecha en las fotos de modelo (sobre camiseta negra el logo oscuro no se ve). En la app: plantilla Marketplace.
- Grupos: el carrusel Los 12 tal cual.
- Renovación semanal: se cambia la foto 1 por la de color o la de modelo.

### 11. Lookbook de la sesión (4:5)
- Portada (solo redes): `HERO-45` + 12 CAMISETAS, / *cero gravedad.* (crema) + micro LOOKBOOK · NO GRAVITY.
- Fotos, en orden: `MOD-E(03)`, `MOD-F(01)`, `MOD-E(10)`, `MOD-F(06)`, `MOD-E(08)`, `MOD-F(02)`, `MOD-E(07)`, `MOD-F(04)`, `MOD-E(09)`, `MOD-E(12)`; solo en la página: `MOD-E(05)`, `MOD-E(11)`.
- En redes: portada + las 9 primeras (10). En la página: las 12 limpias, sin portada.

### 12. Reel 3 · ¿Cuál te toca? (9:16, 20 s)
- `SET` de fondo; las 12 `LAM(NN)` a 900 px de ancho, centradas, en ruleta vertical que frena. La que queda cambia en cada publicación (primera: 02).
- Portada 4:5: `SET` + ¿CUÁL / *te toca?*

### 13. Carrusel por diseño (plantilla x12) (4:5, 5 slides)
| Slide | Imagen | Texto |
|---|---|---|
| 1 | `ZOOM-E(NN)` (o `MOD-E(NN)`) | Frase del diseño (tabla del plan), crema sobre la foto, arriba |
| 2 | `ZOOM-F(NN)` | ESCUDO EN / *el pecho.* |
| 3 | Panel noche con `ARTE-E(NN)` recorte principal | Línea del detalle (tabla del plan), en la sans, crema, abajo |
| 4 | **Colores:** `SET` + las 3 `COLOR(NN, …, espalda)` del diseño en fila, flotando a distinta altura | EN NEGRO Y / *tres colores más.* + micro con los nombres (ej.: BLANCO · AZUL MARINO · VINOTINTO) |
| 5 | `SET` | CÓMPRALA EN / *toclex.com* + o escríbenos por WhatsApp. + NO GRAVITY · TOCLEX · HAZLO TUYO |
- Orden de publicación: 10 (D+3), 02 (D+12), luego el ciclo del plan.
- Colores de cada diseño (archivos que existen): 01 blanco, azul-marino, vinotinto · 02 blanco, azul-marino, verde-militar · 03 blanco, beige, azul-marino · 04 blanco, azul-marino, vinotinto · 05 azul-marino, vinotinto, verde-botella · 06 blanco, gris-oxford, azul-marino · 07 blanco, azul-marino, vinotinto · 08 blanco, azul-marino, vinotinto · 09 blanco, azul-marino, vinotinto · 10 blanco, beige, azul-marino · 11 blanco, azul-marino, verde-militar · 12 blanco, azul-marino, vinotinto.
- La app hoy arma 5 slides (gancho, espalda, frente, lámina, cierre): el slide 4 de colores se arma en local y reemplaza el de la lámina.

### 14. Reel 4 · Una historia (plantilla x12) (9:16, 12 s)
| Toma | Archivo |
|---|---|
| 0–2 s | Panel noche + `ARTE-E(NN)` recorte principal, flotando |
| 2–5 s | Zoom hacia atrás hasta `ARTE-E(NN)` completo sobre el panel |
| 5–8 s | `V916-E(NN)` |
| 8–9 s | `V916-F(NN)` |
| 9–10,5 s | `SET` + las 3 `COLOR(NN, …, espalda)` |
| 10,5–12 s | `LAM(NN)` + `LOGO` |
| Portada 4:5 | Panel + recorte principal + frase + nombre |

### 15. Los primeros en llevarla
- Tarjeta de entrega 1:1, historia 9:16 y post 4:5 de invitación: `SET` + ¿YA TIENES LA TUYA? / *Muéstranos.* + ETIQUÉTANOS Y TE COMPARTIMOS. En la app: plantilla «Invitación a los clientes».
- Fotos de clientes: solo reales y con permiso; plantilla «Fotos de clientes» con YA TIENE / *la suya.* Si no hay fotos, se aplaza.

### 16. Del boceto a la prenda (4:5, 5 slides; diseño 03 FROM HERE)
| Slide | Imagen | Texto |
|---|---|---|
| 1 | `SET` + panel con `ARTE-E(03)` alterno (cohete) | Micro FROM HERE · DE LA IDEA A LA PRENDA + ASÍ NACE / *un diseño.* |
| 2 | `SET` + `ARTE-P(03)` (escudo) pequeño | LA IDEA: Un cohete que despega del patio de una casa de techo de zinc, como las de los pueblos de Sucre. + *De aquí para el mundo.* |
| 3 | Panel noche + `ARTE-E(03)` completo | — |
| 4 | `LAM(03)` | — |
| 5 | `MOD-F(03)` | ¿TIENES UNA / *idea propia?* + La diseñamos contigo. Escríbenos por WhatsApp. HAZLO TUYO. |

---

## Si se arman en local

Carpeta por pieza: `api/database/seeders/data/toclex/colecciones/no-gravity/campana/<slug>/` con imágenes numeradas (`01-….jpg`), y un `recursos.json` en `campana/` con el **título exacto** de cada pieza (los de la tabla del plan) y la lista de archivos con su etiqueta, igual que en CONSTRUCTED SPIRITS. Slugs sugeridos: `teaser-1-el-tinto`, `reel-1-teaser`, `teaser-2-la-hamaca`, `cuenta-regresiva-el-despegue`, `reel-2-lanzamiento`, `carrusel-los-12`, `historias-lanzamiento`, `catalogo-whatsapp`, `marketplace-grupos`, `lookbook`, `reel-3-cual-te-toca`, `carrusel-por-diseno`, `reel-4-una-historia`, `los-primeros`, `del-boceto-a-la-prenda`. La portada web no lleva carpeta: ya es la imagen principal.

Antes de entregar cada imagen: revisar que no haya filo negro alrededor del arte sobre la arena (el PNG va siempre sobre el panel noche, nunca suelto sobre la arena) y que ninguna prenda muestre «COLLECTION 02» ni números de serie.
