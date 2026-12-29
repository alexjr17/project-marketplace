# Inventario de recursos ya subidos: CONSTRUCTED SPIRITS

> Revisión del director de campaña, 2026-12-29 (encargo nocturno). Miré las 159 imágenes y los 16 videos que viajan en el seeder (`api/database/seeders/data/toclex/colecciones/constructed-spirits/campana/<pieza>/`) en hojas de contacto, y bajé cada pieza a 360 px de ancho, que es como se ve en el celular. De los videos saqué un cuadro cada 2 s. **Cero créditos.** No toqué la base de datos, la web ni git. **No está aprobado: el dueño decide.**
> El sistema visual nuevo (la veta, el bloque, las lascas) está en `PLAN-CAMPANA.md` §2. Los textos, en `TEXTOS-Y-GUIONES.md`.

## Veredicto en una línea

La colección 1 se armó con una plantilla genérica: foto en un rectángulo, titular arriba y mucho papel gris vacío. Casi nada usa el tema. No hay veta, ni bloque partido, ni lascas, y el halo cobalto solo aparece cuando viene dentro del arte. Además, cuatro errores afectan la venta:
1. **Las piezas dicen «camisetas negras» y nunca muestran los colores.** La tienda vende cada diseño en negro y tres colores más (Blanco y Beige en todos, más Vinotinto o Azul Marino), tallas S a XL, a $45.000 (base local, `product_variants`). Las fotos de las camisetas de color ya existen: `productos/NN-<color>-{espalda,frente}.jpg`.
2. **Los rótulos técnicos aparecen en piezas de campaña** («ESPALDA 30 × 38 CM · PECHO 9 × 9 CM · DTF»), en el catálogo, el carrusel Los 12, la ruleta del Reel 3 y el slide 4 del carrusel por diseño. Esos rótulos son solo de la lámina.
3. **Hay frases viejas que el plan ya había descartado**, en las láminas v1 del carrusel Los 12: «La disciplina te eleva», «Mira más allá de la superficie», «Una decisión clara», «Mira lejos», «Salta antes de sentirte listo».
4. **La portada web lleva texto y un botón dibujado encima.** La portada va sin texto: el nombre y el botón los pone la tienda. Ya existe la imagen principal sin texto (`imagen-principal-16x9.jpg` y `-4x5.jpg`).

**Resultado:** de 159 imágenes quedan bien 12, las portadas del Reel 4. Una pieza ya está rehecha en prueba: las 12 fichas del catálogo. Todo lo demás se rehace, y casi todo con lote local en Python, sin créditos.

## Rutas que usa la especificación

| Clave | Ruta (desde la raíz del repo) | Tamaño |
|---|---|---|
| `SET` | `api/public/uploads/designs/constructed-spirits-collection-01-escenario-1798155117.jpg` (papel gris piedra + bloques de yeso) | 2720×1530 |
| `PAPEL` | El mismo set sin bloques, como lo saca `laminas_prenda_v2.fondo()` (recorte x 560–1400 de la pared, desenfoque 2,5) | al formato |
| `BLOQUE` | El bloque de yeso grande del `SET`, recortado con su sombra (recortarlo una vez a PNG transparente: `piezas-fuente/img/bloque.png`; lascas: `img/lasca-1..6.png`, del piso del set) | — |
| `LAMV2(NN)` | `recursos/colecciones/constructed-spirits/laminas-prenda-v2/NN-slug-prenda-4x5.jpg` (aprobada hoy) | 2160×2700 |
| `FICHA(NN)` | `recursos/colecciones/constructed-spirits/campana/pruebas/ficha-v2/NN-slug-1-ficha.jpg` (**hecha esta noche**) | 1080×1080 |
| `TOMAS(NN)` | Espalda y frente estampados de la pose A y el escudo en alta sobre tela real: `laminas_prenda_v2.tomas(n)` + `escudo()` (lo usa `ficha_v2.py`) | 2K |
| `ZOOM-E/F(NN)` | `api/database/seeders/data/toclex/colecciones/constructed-spirits/productos/NN-modelo-{espalda,frente}-zoom.jpg` | 1080×1350 |
| `MOD-E/F(NN)` | `api/database/seeders/data/toclex/colecciones/constructed-spirits/NN-modelo-{espalda,frente}.jpg` | 1790×2240 |
| `COLOR(NN,c)` | `api/database/seeders/data/toclex/colecciones/constructed-spirits/productos/NN-<color>-espalda.jpg` (camiseta de color junto al bloque) | 800×1000 |
| `HERO` | `api/database/seeders/data/toclex/colecciones/constructed-spirits/imagen-principal-16x9.jpg` (2560×1440) y `-4x5.jpg` (1224×1530): pareja con THE SIGNATURE entre bloques de mármol, sin texto | — |
| `ARTE-E/P(NN)` | `backImage` / `frontImage` de la base (`lote_pareja.arte_bd(n)`), nunca de `recursos/dtf-v5` | PNG |
| `LOGO` | `web/public/brand/toclex-logo.png` (oscuro, sobre el papel) / `toclex-logo-light` (sobre negro); nunca redibujado | — |
| Eslogan | `settings.general_settings.slogan` (hoy «Hazlo tuyo»), en mayúsculas en las piezas; lo lee `ficha_v2.py` | — |

**Colores por diseño (los que vende la tienda, además de negro):**
- 01, 03, 04, 10, 11 y 12: Blanco · Beige · Vinotinto.
- 02, 05, 06, 07, 08 y 09: Blanco · Azul Marino · Beige.
- Foto de color principal: Vinotinto en los primeros y Azul Marino en los segundos (contrastan mejor con el gris del set que el blanco o el beige).

**Quién hace qué:**
- **Lote local**: Python en `recursos/colecciones/constructed-spirits/campana/piezas-fuente/`. Se reusa lo técnico: `render.mjs`, `post.py` y las funciones `Veta`, `halo`, `pegar`, `escudo` y `tomas` de `herramientas-fotos/laminas_prenda_v2.py`.
- **Remotion**: `videos-toclex`, en `D:\Remotion\toclex\src\campana\CampanaCS.tsx`.
- La sesión principal copia los archivos aprobados al seeder y arma su `recursos.json`, con el mismo título de la pieza.

---

## Pieza por pieza

### 1. Teaser 1 · La grieta (1 imagen) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `teaser-1-la-grieta/01-teaser.jpg` (4:5) | rehacer | Es un recorte cuadrado plano encima del papel. El arte trae la grieta lima, pero la pieza no la aprovecha. Va solo por WhatsApp, donde el estado es 9:16, y no tiene versión 9:16 |

**Especificación:** 1080×1350 y estado 1080×1920.
- **Fondo:** `PAPEL`.
- **Protagonista:** un **fragmento de mármol** de borde partido (máscara irregular, un solo lado quebrado) con el recorte del rostro de 08 MENDED (`ARTE-E(08)`, caja 20–80 % ancho, 8–62 % alto). Ocupa el 78 % del ancho; arriba, y=90–860.
- **El gesto propio:** la costura lima del arte **sale del fragmento** y sigue como veta lima por el papel hasta el microtexto. La grieta del dibujo se vuelve la firma de la campaña.
- Tres lascas se desprenden del borde quebrado, con sombra de escultura.
- **Texto:**
  - abajo a la izquierda: ¿QUÉ TE / *construye a ti?*;
  - microtexto con punto lima: CONSTRUCTED SPIRITS · FALTAN 2 DÍAS;
  - `LOGO` abajo a la derecha.
- **Estado 9:16:** la misma composición. El fragmento va de y=300 a 1150, el titular debajo y el microtexto «FALTAN 2 DÍAS · ESCRÍBENOS Y TE AVISAMOS». Nada en los 250 px de arriba ni en los 340 de abajo.
- **Quién:** lote local.

### 2. Reel 1 · Teaser (portada + mp4) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `reel-1-teaser/01-teaser.mp4` | rehacer | Planos del set vacío; dos tomas casi negras (4–6 s y 8–10 s); la pareja aparece oscurecida, chica, en el centro. Nada se mueve con el tema |
| `reel-1-teaser/01-teaser-portada.jpg` | rehacer | Arte de THE WATCHER sobre negro y «12 VIRTUDES para llevar puestas». Se entiende, pero no tiene la veta ni el bloque, y repite la portada del Reel 4 |

**Especificación:** 12 s, 9:16. Guion completo en `TEXTOS-Y-GUIONES.md` §6. El reel va de golpe en golpe: cada golpe parte el bloque y deja ver más.
- 0–1,5 s: `BLOQUE` en primer plano (75 % del ancho). Una grieta lima lo recorre de arriba abajo, con un golpe seco.
- 1,5–4 s: el bloque se parte en dos. Dentro, el rostro de MENDED con la costura lima, más un empuje lento de la cámara. Texto: ¿QUÉ TE / *construye?*
- 4–6,5 s: caen lascas. Por la grieta asoma el farol de THE WATCHER, con el halo cobalto que crece. Texto: *12 virtudes.*
- 6,5–9 s: el bloque se abre del todo. La espalda de 11 LEAP de cerca (`ZOOM-E(11)`, 75 % del ancho) **cae y se asienta** con polvo. Texto: CONSTRUCTED SPIRITS.
- 9–12 s: el `PAPEL`, la veta grafito que se vuelve lima y llega al texto FALTAN 2 DÍAS, y el `LOGO`.
- **Portada 4:5:** fragmento con MENDED + ¿QUÉ TE / *construye a ti?* + FALTAN 2 DÍAS.
- **Quién:** Remotion.

### 3. Teaser 2 · La luz (2 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-teaser.jpg` (4:5) | rehacer | El mismo cuadro plano que el teaser 1. «UNA VIRTUD en cada detalle» no dice qué es |
| `02-estado-whatsapp.jpg` (9:16) | rehacer | El protagonista llena solo el 47 % del alto. Debajo quedan unos 600 px de papel vacío |

**Especificación:** 4:5 y 9:16.
- **Protagonista:** el fragmento de mármol con la figura de capucha y el farol de 03 THE WATCHER (`ARTE-E(03)`, caja 0–100 % ancho, 20–80 % alto).
- **El gesto propio:** la luz del farol **se sale del fragmento**. El halo de semitono cobalto se derrama sobre el papel, y donde cae se lee el titular. La luz descubre el texto, igual que en el diseño descubre el título.
- **Texto:**
  - VES LO QUE / *otros no ven.*: es la frase del diseño y sirve de gancho;
  - microtexto: CONSTRUCTED SPIRITS · FALTAN 3 DÍAS;
  - en el estado: … · ESCRÍBENOS Y TE AVISAMOS.
- **Estado 9:16:** fragmento de y=300 a 1250 (85 % del ancho), titular de y=1270 a 1480 y logo encima de y=1580.
- **Quién:** lote local.

### 4. Historias de cuenta regresiva (4 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-manana.jpg` | rehacer | Solo el set y la palabra. Sirve para el sticker, pero no muestra nada |
| `02-pedestal.jpg` | rehacer | La pluma de THE SIGNATURE cortada: la mano y el título salen del cuadro y queda «NATU». Ya no es un teaser (es D-1) y se ve como un error |
| `03-preguntas.jpg` | rehacer | Un escudo pequeño en una isla negra, con el 80 % del lienzo vacío |
| `04-estado-whatsapp.jpg` | rehacer | Párrafo largo encima del bloque; no muestra ninguna camiseta |

**Especificación:** 1080×1920. En las cuatro, la zona del sticker queda libre y marcada en la etiqueta.
- **1 · MAÑANA.** `BLOQUE` grande (78 % del ancho, y=760–1500) atravesado por una veta lima que sube hasta el hueco del sticker de cuenta regresiva (y=520–700). Microtexto: CONSTRUCTED SPIRITS.
- **2 · El muro de los 12.** Los 12 escudos, cada uno en un **bloque cuadrado de mármol** (sillar de 230 px, tela negra con el escudo completo en el centro), apilados en un muro de 4-4-4 que llena el 85 % del ancho. Una veta grafito los cruza todos y se vuelve lima en el bloque 01. Texto: MAÑANA SALEN / *las 12.*
- **3 · Encuesta.** Tres escudos en círculo con su halo cobalto, que se tocan: 09 KINDRED, 05 ROOTED y 11 LEAP. Texto: ¿QUÉ TE / *construye a ti?* La encuesta de la app va debajo, con tres opciones: Mi gente, Mi tierra, Mis ganas.
- **4 · Estado de WhatsApp.** El muro de los 12, más chico (70 % del ancho). Texto: MAÑANA / *sale.* + una línea: «Mañana salen las 12 camisetas de CONSTRUCTED SPIRITS. Escríbenos y te las mandamos primero.»
- **Quién:** lote local. El muro se arma con `TOMAS(NN)`.

### 5. Portada web de la colección (2 imágenes) · **rehacer (copiar)**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-portada-16x9.jpg`, `02-portada-movil-4x5.jpg` | rehacer | Llevan titular, párrafo y un botón dibujado. En la tienda saldrían dos titulares y un botón que no funciona. La pareja ocupa el 25 % del ancho |

**Especificación:**
- Copiar tal cual `HERO` 16:9 y 4:5. Es la imagen principal que ya está en `coverImage` y `coverImageMobile`: la pareja con THE SIGNATURE entre bloques de mármol, sin texto. Igual que en NO GRAVITY.
- **Quién:** sesión principal (copia).

### 6. Reel 2 · Lanzamiento (portada + 2 mp4) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `02-lanzamiento-modelos.mp4` y `03-lanzamiento-modelos-musica.mp4` | rehacer | Fotos de cuerpo entero metidas en un rectángulo: la camiseta ocupa el 20 % del ancho y el diseño no se lee en el celular. El texto va arriba, dentro de la zona que tapa la interfaz. El cierre es texto sobre papel vacío. No aparecen los colores |
| `02-lanzamiento-modelos-portada.jpg` | rehacer | La pareja de frente y chica; el escudo no se ve |

**Especificación:** 25 s, 9:16. Guion en `TEXTOS-Y-GUIONES.md` §6.
- **Idea del reel:** «se construye a la vista». La pareja sale del bloque (`HERO` 4:5) y las 12 espaldas entran **de cerca** (`ZOOM-E(NN)`, 75–80 % del ancho), cada una con un corte de cincel en diagonal y lascas que caen.
- A los 18 s caen tres camisetas de color que **aterrizan con peso** sobre bloques de alturas distintas. Es lo contrario de NO GRAVITY, donde todo flota.
- Los textos van desde y=260.
- **Portada 4:5:** `HERO` 4:5 recortada a la pareja + LO QUE TE CONSTRUYE, / *llévalo puesto.* en grafito sobre la pared del set.
- **Quién:** Remotion. Se publica una sola versión; la de «música» se borra.

### 7. Carrusel Los 12 (13 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-portada.jpg` | rehacer | Bloques de yeso solos y el titular. No muestra ninguna camiseta |
| `02…13-*.jpg` | rehacer | Son las láminas v1: rótulos técnicos, escudo en un rectángulo negro separado del pecho y frases viejas descartadas. La estructura no es la v2 aprobada |

**Especificación:** 1080×1350.
- **Slide 1:** el muro de los 12 (ver la cuenta regresiva, cuadro 2) a todo el ancho + ¿QUÉ TE / *construye a ti?* + DESLIZA Y ESCOGE LA TUYA.
- **Slides 2 a 13 (revelación):** la estructura de la lámina v2 en 4:5.
  - Espalda grande (63 % del ancho), frente arriba a la derecha y escudo completo en su círculo con halo, unido al pecho por la veta que se vuelve lima.
  - Arriba: sello lima con el número + NOMBRE + *frase*.
  - **Sin rótulos técnicos.**
- **El gesto propio (panorámico):** la veta grafito sale por el borde derecho de cada slide y entra por el izquierdo del siguiente a la misma altura. Al deslizar, las 13 son una sola losa de mármol y la veta se enciende en lima en cada escudo.
- **Quién:** lote local (`revelacion_v2.py`, misma base que `ficha_v2.py` a 1080×1350; la veta con los puntos de entrada y salida encadenados).

### 8. Historias del lanzamiento (5 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-hoy.jpg` | rehacer | Set vacío + HOY. |
| `02-mended.jpg`, `03-rooted.jpg`, `04-leap.jpg` | rehacer | Pareja de cuerpo entero en un rectángulo: la espalda llena el 22 % del ancho y el diseño no se lee. Debajo quedan 600 px de papel muerto |
| `05-como-comprar.jpg` | rehacer | Solo texto, sin producto. El paso 2 no dice color ni talla |

**Especificación:** 1080×1920, seis cuadros, con el Reel 2 compartido entre el 1 y el 3.
- **1 · HOY.** El bloque partido en dos: entre las mitades sale la espalda de 01 (`ZOOM-E(01)`, 75 % del ancho), con lascas en el aire. Texto: HOY. + CONSTRUCTED SPIRITS · YA DISPONIBLE.
- **3, 4 y 5 · Un diseño por cuadro** (08 MENDED, 05 ROOTED, 11 LEAP):
  - `ZOOM-E(NN)` recortada de la cadera a la nuca, 78 % del ancho, apoyada en un borde de `BLOQUE` como pedestal (≤ 12 % del alto) con la sombra pegada;
  - su escudo en un círculo con halo, que se cruza con la foto abajo a la derecha, unido al pecho por la veta lima;
  - la frase arriba (desde y=260).
- **6 · NUEVO: colores.** Las tres camisetas de color de 08 (`COLOR(08, azul-marino|beige|blanco)`), sobre tres bloques de alturas distintas, como la escalera de ASCEND. La del frente llena el 65 % del ancho. Texto: EN NEGRO / *y tres colores más.* + CADA DISEÑO TIENE LOS SUYOS.
- **7 · CÓMO COMPRAR.** Mini ficha de 02 (espalda + escudo) arriba, al 60 % del ancho, y tres pasos con sello lima:
  1. Escoge el número.
  2. Escoge color y talla (S a XL) en **toclex.com**.
  3. ¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.
- **Quién:** lote local.

### 9. Catálogo de WhatsApp (12 imágenes → 36) · **rehacer — la foto 1 ya está hecha**
| Archivo | Estado | Por qué |
|---|---|---|
| `catalogo-de-whatsapp/NN-slug.jpg` (12) | rehacer | Estructura vieja: espalda y frente en rectángulos, ficha a la derecha, rótulos técnicos y ningún color. No es la lámina v2. Una sola foto por diseño |

**Especificación:** 1080×1080, tres fotos por diseño, como NO GRAVITY.
- **Foto 1 · ficha. HECHA (prueba):** `recursos/colecciones/constructed-spirits/campana/pruebas/ficha-v2/NN-slug-1-ficha.jpg`, las 12, más `_hoja-contacto.jpg` y `_comparacion-360px.jpg` (vieja, nueva y la de NO GRAVITY a 360 px).
  - **Es la estructura de la lámina v2 más el texto:** espalda grande, frente arriba a la derecha, escudo completo en su círculo de tela con el halo cobalto y la veta grafito que se vuelve lima al entrar al escudo.
  - **Texto:**
    - sello lima con el número, el NOMBRE y la *frase*;
    - NEGRO · y los tres colores reales;
    - CAMISETA UNISEX · TALLAS S A XL;
    - `LOGO` + eslogan leído de la base.
  - Sin rótulos técnicos. Fuente: `piezas-fuente/ficha_v2.py` (`python -I ficha_v2.py`, 2 min las 12).
- **Foto 2 · espalda con modelo:** recorte 1:1 de `MOD-E(NN)`, de la cintura a la cabeza, con las dos espaldas completas, como el `MODC(n,'espalda','11')` de NG. Si algún cuerpo queda cortado en el borde, se recorta a una sola persona. Sin logo encima de la tela negra.
- **Foto 3 · color:** `COLOR(NN, vinotinto|azul-marino)` recortada a 1:1 con foco vertical al 40 %, escalada de 800 a 1080. Revisar que no se vea blanda; si se ve, se deja en 1000×1000.
- Archivos: `NN-slug-1-ficha.jpg`, `NN-slug-2-espalda.jpg`, `NN-slug-3-<color>.jpg`.
- **Quién:** lote local. La sesión principal copia la foto 1 desde `pruebas/`.

### 10. Marketplace y grupos de Facebook (24 imágenes → 48) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `NN-slug-espalda.jpg` (12) | rehacer | Pareja de cuerpo entero a 1:1: el diseño ocupa el 15 % del ancho y no se lee en la vista previa de Marketplace |
| `NN-slug-frente.jpg` (12) | rehacer | El escudo no se ve (mide unos 8 px a 360) |

**Especificación:** cuatro fotos 1:1 por diseño.
1. **Ficha:** la misma de `FICHA(NN)`.
2. **Espalda:** la del catálogo, con `LOGO` claro abajo a la derecha, solo si cae sobre el papel del set y no sobre la tela.
3. **Frente:** recorte 1:1 de `ZOOM-F(NN)` centrado en una persona, del pecho a la cabeza. El escudo debe llenar al menos el 9 % del ancho, y la otra persona no queda cortada en el borde.
4. **Color:** la del catálogo.

- **Grupos:** se publica el carrusel Los 12 nuevo.
- **Quién:** lote local.

### 11. Lookbook de la sesión (13 imágenes) · **ajustar**
| Archivo | Estado | Por qué |
|---|---|---|
| `00-portada.jpg` | rehacer | La foto está en un rectángulo con papel vacío alrededor. «12 VIRTUDES, puestas.» se queda corto |
| `01…12` (fotos de la sesión) | ajustar | Son buenas fotos de moda, pero las 12 son de cuerpo entero y la camiseta nunca llena el cuadro. En un lookbook se alternan planos |

**Especificación:**
- **Portada:** `HERO` 4:5 a sangre (todo el lienzo) + LO QUE TE CONSTRUYE, / *llévalo puesto.* en grafito sobre la pared, arriba a la izquierda + microtexto LOOKBOOK · CONSTRUCTED SPIRITS. La veta entra desde el borde y se vuelve lima en el pecho de Valentina, donde está el escudo.
- **Las 12, en orden:**
  1. 01 espalda entero
  2. 01 espalda de cerca (`ZOOM-E`)
  3. 02 frente entero
  4. 11 espalda de cerca
  5. 05 frente de cerca (`ZOOM-F`)
  6. 08 espalda entero
  7. 06 frente entero
  8. 09 espalda de cerca
  9. 04 frente entero
  10. 07 espalda de cerca
  11. 12 espalda entero (cierre en redes)
  12. 03 y 10 espalda de cerca (solo en la página)
- Las de cuerpo entero se quedan tal cual. Las de cerca se recortan a 4:5 desde `ZOOM-E/F` sin cortar cabezas a medias.
- **Quién:** lote local.

### 12. Reel 3 · ¿Cuál te toca? (portada + mp4) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-cual-te-toca.mp4` | rehacer | Ruleta de láminas v1 con rótulos técnicos, y la lámina llena el 50 % del ancho. Los últimos 4 s son set vacío |
| `01-cual-te-toca-portada.jpg` | rehacer | Cuadrícula de 12 miniaturas: a 360 px no se lee ninguna |

**Especificación:** 20 s, 9:16.
- **La ruleta:** el muro de los 12 sillares con escudo baja como una torre, cada vez más despacio.
- **Al frenar:** un golpe de cincel parte el sillar que quedó y sale su ficha v2 (`FICHA(NN)` a 960 px de ancho), con el sello lima.
- Textos: PAUSA / *la pantalla.* → LA QUE TE TOCÓ / *dice algo de ti.* → COMENTA / *el número.* + toclex.com, sobre la ficha y no sobre set vacío.
- **Portada 4:5:** el muro de los 12 + ¿CUÁL / *te toca?*
- **Quién:** Remotion.

### 13. Carrusel por diseño (plantilla x12) (60 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `NN/01-espalda.jpg` | rehacer | Pareja de cuerpo entero en un rectángulo; el diseño no se lee |
| `NN/02-frente.jpg` | rehacer | Pareja de frente; el escudo es invisible |
| `NN/03-detalle.jpg` | bien en contenido, rehacer en forma | El arte completo sobre negro con la línea del detalle se lee bien, pero repite la portada del Reel 4 y no tiene la firma |
| `NN/04-lamina.jpg` | rehacer | Lámina v1: rótulos técnicos y frase vieja |
| `NN/05-cierre.jpg` | rehacer | Bloques de yeso vacíos + CÓMPRALA EN toclex.com: no se ve el producto que se compra |

**Especificación:** cinco slides de 1080×1350. En espejo según el número: pares a la izquierda, impares a la derecha.
1. **Espalda:** `ZOOM-E(NN)` al 72 % del ancho, apoyada en un borde de `BLOQUE` (≤ 12 % del alto). Arriba, la frase del diseño. Firma: sello + nombre abajo.
2. **Frente:** `ZOOM-F(NN)` al 60 % + el escudo en círculo con halo (300 px), que se cruza con la foto, unido al pecho por la veta que se vuelve lima. Texto: ESCUDO EN / *el pecho.*
3. **Detalle:** el recorte del arte dentro de un **fragmento de mármol** de borde partido (80 % del ancho) + la línea del detalle (tabla del plan) + DETALLE. Recortes por diseño en `PLAN-CAMPANA.md` §2.
4. **NUEVO · colores:** las tres `COLOR(NN, …)` sobre tres bloques escalonados. La principal al 62 %; las otras dos detrás, más chicas, tocándola. Texto: EN NEGRO Y / *tres colores más.* + los nombres.
5. **Cierre:** la ficha del diseño (`FICHA(NN)` al 80 % del ancho, girada 2°) + CÓMPRALA EN / *toclex.com* + o escríbenos por WhatsApp.

- **Quién:** lote local.

### 14. Reel 4 · Una virtud (plantilla x12) (12 portadas + 12 mp4) · **portadas: bien · videos: rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `NN-portada.jpg` (12) | **bien** | El arte completo sobre negro, la frase grande y el halo del propio arte. A 360 px se lee. Opcional: sumar la veta lima que entra al número |
| `NN.mp4` (12) | rehacer | De los 12 s, 6 son la pareja de cuerpo entero en un rectángulo y el cierre es la lámina v1 con rótulos |

**Especificación:** 12 s.
- 0–2 s: el detalle dentro del fragmento.
- 2–5 s: el fragmento se parte y queda el arte completo.
- 5–8 s: `ZOOM-E(NN)` con empuje de cámara hasta el 80 % del ancho.
- 8–9,5 s: el frente y el escudo con la veta.
- 9,5–11 s: los tres colores aterrizan en sus bloques.
- 11–12 s: `FICHA(NN)` + `LOGO`.
- **Quién:** Remotion.

### 15. Los primeros en llevarla (3 imágenes → 4) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-tarjeta-entrega.jpg` (1:1) | rehacer | Bloques de yeso y texto, sin camiseta; un tercio del cuadro está vacío |
| `02-historia-invitacion.jpg`, `03-post-invitacion.jpg` | ajustar | Se entienden, pero la pareja va chica en un rectángulo y no lleva la firma |
| *(falta)* plantilla para la foto del cliente | nueva | NO GRAVITY la tiene; CS no |

**Especificación:**
- **Tarjeta 1:1:** espalda de cerca de 01 en su pedestal + escudo con halo + GRACIAS POR / *tu compra.* + el texto de la tarjeta (`TEXTOS` §4).
- **Historia y post:** la foto en un **marco de mármol** (borde de piedra pulida de 26 px, con su veta) + ¿YA TIENES LA TUYA? / *Muéstranos.* + ETIQUÉTANOS Y TE COMPARTIMOS.
- **Plantilla 9:16 para la foto del cliente:** el mismo marco de mármol vacío, con el rótulo FOTO REAL DEL CLIENTE, sobre un bloque-pedestal + YA TIENE / *la suya.* Al cliente se le pone «en su pedestal» solo con la imagen; el texto no lo dice.
- **Quién:** lote local.

### 16. Del boceto a la prenda (5 imágenes) · **rehacer**
| Archivo | Estado | Por qué |
|---|---|---|
| `01-asi-nace.jpg` | rehacer | Set vacío + titular |
| `02-la-idea.jpg` | ajustar | Texto bien, pero el escudo va chico y suelto en una esquina |
| `03-el-arte.jpg` | rehacer | Lleva el rótulo técnico «ESPALDA · 30 × 38 CM · TINTA CREMA…» |
| `04-la-prenda.jpg` | rehacer | Lámina v1 |
| `05-hazlo-tuyo.jpg` | ajustar | La pareja en un rectángulo; bien de texto |

**Especificación:** el diseño es 06 UNFINISHED. Es el diseño de la colección que más habla de construir: una figura que todavía sale del bloque.
1. El arte de UNFINISHED **saliendo de un bloque real** (`BLOQUE` abajo, el arte encima, unidos por lascas) al 80 % del ancho + ASÍ NACE / *un diseño.*
2. La idea en texto + el escudo grande (420 px) con halo.
3. El arte completo dentro de un fragmento de mármol, sin rótulos.
4. La estructura v2: espalda, frente y escudo con la veta, sin rótulos.
5. `ZOOM-F(06)` al 70 % + ¿TIENES UNA / *idea propia?* + La diseñamos contigo. Escríbenos por WhatsApp. + el eslogan.

- **Quién:** lote local.

---

## Resumen de la producción

| Prioridad | Qué | Cuántas | Quién | Créditos |
|---|---|---|---|---|
| 1 (antes del 11 de enero) | Catálogo de WhatsApp (foto 1 **hecha**, fotos 2 y 3) | 36 | Lote local | 0 |
| 1 | Marketplace | 48 | Lote local | 0 |
| 1 | Portada web (copiar el `HERO`) | 2 | Sesión principal | 0 |
| 1 | Carrusel Los 12 | 13 | Lote local | 0 |
| 1 | Historias del lanzamiento | 6 | Lote local | 0 |
| 1 | Reel 2 · Lanzamiento | 1 + portada | Remotion | 0 |
| 2 | Teasers 1 y 2, cuenta regresiva | 4 + 4 | Lote local | 0 |
| 2 | Reel 1 | 1 + portada | Remotion | 0 |
| 3 (antes del 18 de enero) | Carrusel por diseño | 60 | Lote local | 0 |
| 3 | Reel 3 y Reel 4 (videos; las portadas del Reel 4 se quedan) | 1 + 12 | Remotion | 0 |
| 3 | Lookbook, Los primeros, Del boceto | 13 + 4 + 5 | Lote local | 0 |

**Antes del lote:** tres maquetas de prueba, comparadas a 360 px con NO GRAVITY: la revelación del carrusel Los 12, la historia de un diseño y el slide de colores. La ficha ya pasó esa prueba (`pruebas/ficha-v2/_comparacion-360px.jpg`).

**Fase 2, opcional y sin gastar** (decide el dueño): tres clips de la pareja en movimiento para el Reel 2, de 3 s cada uno y de frente (Kling desde la foto real):
- Mateo se levanta del bloque;
- Valentina apoya la mano en el mármol;
- los dos se dan la vuelta y muestran la espalda.

Cuota: unos 4.600 créditos con la promo de mitad de precio, o unos 9.200 a precio completo. Es la misma cuota de NO GRAVITY. No hace falta para lanzar.

---

## Producción v2 hecha el 2026-12-29 (lote local, cero créditos)

**Dónde está:** `recursos/colecciones/constructed-spirits/campana/salida-v2/`. Tiene la misma estructura de carpetas que `api/database/seeders/data/toclex/colecciones/constructed-spirits/campana/` y su `recursos.json` nuevo: 226 entradas, con los títulos exactos de `plan-app-propuesto.json`.
- Se ve a 360 px en `pruebas/_salida-v2-360px.jpg`.
- No se copió nada al seeder, no se tocó la base de datos y no se hizo git.

**Cómo se rehace:** `python -I piezas-fuente/lote_v2.py` hace todo y al final arma `recursos.json`. Para una sola pieza: `python -I piezas-fuente/lote_v2.py diseno recursos`.
- El código está en `base_v2.py`, `piezas_v2.py` y `piezas_resto.py`.
- El bloque recortado y la textura de mármol están en `piezas-fuente/img/`.

| Pieza | Archivos | Qué cambió frente a lo subido |
|---|---|---|
| Teaser 1 · La grieta | 2 | El rostro de MENDED va en un fragmento de borde quebrado, con lascas. La costura lima sale de la piedra y baja hasta la marca. Ahora tiene también el estado 9:16 (`02-estado-whatsapp.jpg`, nuevo) |
| Teaser 2 · La luz | 2 | El farol de THE WATCHER va en un fragmento y su halo se sale de la piedra. VES LO QUE / *otros no ven.* |
| Historias de cuenta regresiva | 4 | MAÑANA. con el bloque y la veta que sube al hueco del sticker · el muro de los 12 escudos · la encuesta con KINDRED, ROOTED y LEAP (Mi gente · Mi tierra · Mis ganas) · el estado con el muro. Los nombres de archivo no cambian |
| Portada web | 2 | Es la imagen principal, sin texto (16:9 tal cual y 4:5 a 1080×1350) |
| Carrusel Los 12 | 13 | Portada con el muro de los 12. Los 12 slides siguen la estructura de la lámina v2, sin rótulos técnicos, con sello, nombre y frase nueva. La veta sale por la derecha de cada slide y entra por la izquierda del siguiente a la misma altura |
| Historias del lanzamiento | 6 | HOY. con el bloque partido y THE SIGNATURE · MENDED, ROOTED y LEAP de espalda de cerca, en su base y con el escudo · **nuevo** `05-colores.jpg` · `06-como-comprar.jpg` con la ficha de ASCEND y los tres pasos. **Cambió el nombre:** antes `05-como-comprar.jpg` |
| Catálogo de WhatsApp | 36 | Por diseño, tres fotos: `NN-slug-1-ficha.jpg`, `-2-espalda.jpg` (la pareja con aire a los lados, nadie cortado) y `-3-<color>.jpg`. **Cambian los nombres** frente a los 12 `NN-slug.jpg` de antes |
| Marketplace y grupos | 48 | Por diseño: ficha, espalda con logo, frente de cerca (cabeza y pecho de Mateo, escudo en el tercio de abajo, logo a la izquierda, lejos del escudo) y color. **Cambian los nombres** |
| Lookbook | 14 | La portada es la imagen principal a sangre, con LO QUE TE CONSTRUYE, / *llévalo puesto.* y la veta que pasa por detrás de la pareja (solo pinta sobre la pared). Van 13 fotos en el orden nuevo, alternando planos enteros y de cerca. **Cambian los nombres** (`NN-slug-lado-plano.jpg`) |
| Carrusel por diseño | 60 | Espalda de cerca en su base con el escudo y la veta lima · frente con la veta lima del pecho al círculo · DETALLE en fragmento · colores (**nuevo**, sustituye a la lámina v1) · cierre con la ficha. El slide 4 pasa de `04-lamina.jpg` a `04-colores.jpg` |
| Reel 4 · Una virtud | 12 portadas | Se copiaron tal cual, porque estaban bien. Los 12 mp4 los pone el estudio con los mismos nombres de antes |
| Los primeros en llevarla | 4 | La tarjeta con la espalda en su base y el escudo · la historia y el post con la foto en un marco de mármol · **nueva** `04-plantilla-foto-cliente.jpg` |
| Del boceto a la prenda | 5 | UNFINISHED: sale del bloque · la idea con el escudo grande · el arte completo en un fragmento · la lámina v2 con colores · ¿TIENES UNA / *idea propia?* |

**Reels (los hace el estudio de video; ya están en `recursos.json` con estos nombres):**
- `reel-1-teaser/01-teaser.mp4` y `01-teaser-portada.jpg`
- `reel-2-lanzamiento/01-lanzamiento.mp4` y `01-lanzamiento-portada.jpg`: una sola versión; las de «modelos» y «música» se retiran
- `reel-3-cual-te-toca/01-cual-te-toca.mp4` y `01-cual-te-toca-portada.jpg`
- `reel-4-una-virtud-plantilla-x12/NN-slug.mp4`: las portadas ya están en `salida-v2`

**Revisión hecha:** las 196 piezas nuevas se miraron en hojas de contacto y en zoom, y las clave a 360 px. En la revisión se corrigió:
- el lote de recortes de detalle que partían texto del arte;
- un escudo que tapaba el estampado de Valentina en las historias;
- el brazo de Valentina cortado en el borde de los frentes;
- un bloque con la esquina partida a la vista;
- un texto encima del pie en el detalle de UNFINISHED.

**Límites que quedan (para que el dueño los vea mañana):**
- El frente de cerca sale siempre de la misma pose (Mateo, pose A, estampado con el arte aprobado). Es la única toma del pecho con resolución suficiente para que el escudo se lea. Las fotos reales de frente de la sesión salen en el lookbook.
- La letra es Bahnschrift y Sitka, que sustituyen a Barlow Condensed y Source Serif 4. Si se bajan esas dos letras, el lote se vuelve a correr igual.
- La tarjeta de Los primeros y la plantilla del cliente son plantillas: la foto real del cliente la pone el dueño.
