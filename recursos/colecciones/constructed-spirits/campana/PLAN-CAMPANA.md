# Campaña de lanzamiento: CONSTRUCTED SPIRITS

> Propuesta del director de campaña. La versión 1 es del 2026-12-25 y la fecha se replaneó el 2026-12-26. **Versión 2, del 2026-12-29:** sistema visual propio de la colección, colores y tallas reales, piezas rehechas y catálogo con la estructura de la lámina v2. **No está aprobada: el dueño decide.**
> **Fuentes de verdad:** `design_collections` id 1, sus 12 piezas y los 12 productos de la tienda (base local: $45.000, tallas S a XL, negro y tres colores por diseño, existencias en 0).
> **Lo que carga la app:** `api/database/seeders/data/toclex/colecciones/constructed-spirits-campana.json`. La propuesta para reemplazarlo está en `plan-app-propuesto.json`, con la misma forma; la aplica la sesión principal.
> **Otros documentos:** textos en `TEXTOS-Y-GUIONES.md`; estado y especificación de cada recurso subido en `INVENTARIO-RECURSOS.md`; tipos de recurso del panel en `TIPOS-RECURSO-PANEL.md`.
> **Eslogan:** sale de Configuración → General → Slogan, que se guarda en `settings.general_settings.slogan` (hoy «Hazlo tuyo»). En las piezas va en mayúsculas: **HAZLO TUYO**. Si cambia allí, cambia en todas: `ficha_v2.py` ya lo lee de la base.

## Qué cambió en esta versión (y por qué)

| Antes | Ahora | Por qué |
|---|---|---|
| Plantilla genérica: foto en un rectángulo, titular arriba y papel vacío | **Sistema propio: «se construye a la vista»** (veta, bloque, lascas, halo; ver §2) | El dueño lo pidió: la colección 1 no tuvo la creatividad de NO GRAVITY. Ahora cada pieza cuenta el tema con la imagen |
| «12 camisetas negras» | **En negro y tres colores más** (Blanco y Beige en todos, más Vinotinto o Azul Marino según el diseño), **tallas S a XL** | Es lo que vende la tienda. Los colores son una razón de compra y las fotos ya existen |
| Catálogo con la estructura vieja | **La ficha es la lámina v2 más el texto**, como en NO GRAVITY. Las 12 ya están hechas en prueba | Lo pidió el dueño; así el catálogo, Marketplace y la lámina se ven de la misma colección |
| Rótulos técnicos (30 × 38 cm) en el catálogo, Los 12 y la ruleta | Solo en la lámina de la prenda | Regla del dueño |
| Portada web con texto y botón dibujados | La imagen principal sin texto | La tienda pone el nombre y el botón |
| Frases viejas en las láminas v1 | Las 12 frases de la tabla de §0 en todas las piezas | Ya se habían descartado |
| Precio y tallas en ningún texto | Tallas en las piezas de venta. El precio ($45.000) solo si el dueño lo aprueba | Pregunta 1 de §7 |

---

## 0. Estrategia

**Objetivo.** En orden:
1. **Vender la primera tanda** en toclex.com (carrito) y por WhatsApp (link de pago de Wompi), sin pauta.
2. **Juntar comunidad local** en Sincelejo, Sampués y la costa.
3. **Dejar claro que TOCLEX tiene colecciones propias.** La personalización (HAZLO TUYO) entra como segunda puerta.

**Público.** Gente de 18 a 35 años de Sucre y la costa que se viste con estilo urbano, ve ropa en Instagram, TikTok y Facebook (también en Marketplace y grupos) y prefiere cerrar por chat. Le importa que la camiseta diga algo de quien la lleva. Siente orgullo por lo suyo y desconfía de la ropa de catálogo.

**Persona de referencia al escribir:** un muchacho de 22 años de Sincelejo que entrena, estudia y trabaja. Está armando su vida a pulso y quiere una camiseta que lo diga sin gritarlo.

**La verdad de la colección:**
- Doce **estatuas de mármol con ropa de calle**. No están quietas: firman, suben, protegen, se rompen y se reparan, saltan. Cada una es una virtud con su frase.
- El título hace parte del dibujo: es cornisa, muro, suelo, bloque o banco.
- Dos caras: escudo pequeño en el pecho y la escena completa en la espalda.
- Hecha en Sucre: la ceiba de ROOTED y los Montes de María de HORIZON.
- En negro y tres colores más, tallas S a XL.
- La firma que se repite en todas: el halo cobalto de puntos y la chispa lima.

**Idea central: «LO QUE TE CONSTRUYE, LLÉVALO PUESTO.»** (se mantiene; es la mejor y ya funciona)
CONSTRUCTED SPIRITS quiere decir espíritus construidos: doce virtudes que construyen a una persona.
- **En la imagen** (nueva en esta versión): **una estatua no nace, se talla**. La campaña muestra la camiseta *construyéndose*: el bloque de mármol se parte a golpes y adentro está el diseño. La grieta del arte se vuelve la veta de la campaña y se enciende en lima donde está lo que se compra.
- **En el texto** sigue la regla de siempre: se habla de lo que te construye y de la camiseta, nunca de mármol, pedestales ni tallado.
- Frase de campaña: **Lo que te construye, llévalo puesto.**
- Apoyo: **12 virtudes para llevar puestas.**
- Pregunta: **¿Qué te construye a ti?**
- Cierre fijo: **CONSTRUCTED SPIRITS · TOCLEX · HAZLO TUYO**.

**Las 12 frases** (titular de las piezas y primera línea de cada caption)

| # | Diseño | Frase (titular / *acento*) | Línea del detalle | Palabra del Reel 2 | Colores (además de negro) | Recorte del detalle (% del PNG de la espalda: x0, y0, x1, y1) |
|---|---|---|---|---|---|---|
| 01 | THE SIGNATURE | NADIE FIRMA / *por ti.* | Una mano escribe el título y la tinta todavía corre. Lo que haces lleva tu firma. | FIRMAR | Blanco, Beige, Vinotinto | La mano con la pluma: 45, 0, 100, 40 |
| 02 | ASCEND | SUBIR ES / *disciplina.* | Tres bloques, uno encima del otro, hasta llegar arriba. Nadie sube de un salto. | SUBIR | Blanco, Azul Marino, Beige | Los tres bloques bajo el pie: 15, 45, 85, 85 |
| 03 | THE WATCHER | VES LO QUE / *otros no ven.* | Un farol alumbra solo una parte del título. Para quien se fija en lo que otros no ven. | MIRAR | Blanco, Beige, Vinotinto | El farol y su halo: 20, 26, 100, 78 |
| 04 | THE GUARDIAN | LA FUERZA QUE / *no grita.* | Cubre la llama con el manto para que el viento no la apague. Cuidar a los tuyos sin hacer ruido. | PROTEGER | Blanco, Beige, Vinotinto | Las manos con la llama: 28, 30, 82, 66 |
| 05 | ROOTED | SOY DE / *aquí.* | Las piernas se vuelven raíces de ceiba y abrazan las letras. Para quien no olvida de dónde viene. | DE AQUÍ | Blanco, Azul Marino, Beige | Las raíces sobre las letras: 0, 48, 100, 88 |
| 06 | UNFINISHED | EN PROCESO, / *y está bien.* | La figura sale del bloque con las últimas letras sin terminar. Todavía no has terminado, y está bien. | EN PROCESO | Blanco, Azul Marino, Beige | El cincel y el bloque: 45, 22, 100, 68 |
| 07 | BOUNDARY | MIS LÍMITES / *los pongo yo.* | El título es un muro y una mano lo sostiene: el caos se queda del otro lado. | MIS LÍMITES | Blanco, Azul Marino, Beige | La mano contra el muro: 35, 10, 90, 55 |
| 08 | MENDED | MÁS FUERTE POR / *la cicatriz.* | Rota y reparada con costuras lima. Lo que pasaste también se lleva con orgullo. | REPARARSE | Blanco, Azul Marino, Beige | El rostro con la costura lima: 18, 31, 66, 66 |
| 09 | KINDRED | NADIE SE CONSTRUYE / *solo.* | Dos figuras espalda con espalda, unidas por una cinta. Para llevarla con tu gente. | JUNTOS | Blanco, Azul Marino, Beige | La cinta que las une: 22, 14, 82, 58 |
| 10 | SIGNAL | CUANDO DECIDO, / *se nota.* | Parte la palabra en dos y levanta una bengala. Cuando decides, se nota. | DECIDIR | Blanco, Beige, Vinotinto | La bengala: 28, 0, 72, 40 |
| 11 | LEAP | SALTA SIN / *esperar permiso.* | Salta mientras la base se agrieta bajo sus pies. Para quien no espera permiso. | SALTAR | Blanco, Beige, Vinotinto | La base que se agrieta: 15, 50, 85, 88 |
| 12 | HORIZON | VOY / *por más.* | De espaldas frente al sol, con los Montes de María al fondo. Para quien va por más. | IR POR MÁS | Blanco, Beige, Vinotinto | Los Montes de María y el sol: 0, 0, 100, 50 |

Los recortes se comprobaron a ojo sobre el PNG el 2026-12-29 (ninguno parte una línea de texto del arte por la mitad) y viven en `piezas-fuente/base_v2.py` (`DETALLE`).

**Ruta de compra (desde D0).**
1. toclex.com (carrito).
2. WhatsApp: se resuelven la talla y el color y se cierra con link de pago de Wompi.

Frase base: *Cómprala en toclex.com. ¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.*

**Cómo crecer sin pauta.** Igual que en la versión 1:
- reels nativos con audio en tendencia;
- reels que piden respuesta;
- responder todo en la primera hora;
- Marketplace y grupos locales los sábados;
- estados diarios de WhatsApp;
- colaboraciones locales sin pago;
- las fotos de los primeros compradores.

**Nuevo:** la encuesta «¿Qué te construye: tu gente, tu tierra o tus ganas?» (KINDRED, ROOTED, LEAP) da conversación, como el «¿tinto, siesta o golazo?» de NO GRAVITY.

---

## 1. Inventario (resumen; el detalle pieza por pieza está en `INVENTARIO-RECURSOS.md`)

**Lo que sirve tal cual:**
- La imagen principal (`imagen-principal-16x9.jpg` y `-4x5.jpg`: la pareja con THE SIGNATURE entre bloques de mármol, sin texto).
- La lámina «Prenda» v2 (12, aprobada hoy).
- Las 24 fotos de la sesión y sus 24 acercamientos (`productos/NN-modelo-*-zoom.jpg`).
- Las 72 fotos de color (`productos/NN-<color>-*.jpg`).
- El arte aprobado de la base y el set.
- Las 12 portadas del Reel 4.

**Lo que se hizo esta noche:** las 12 fichas del catálogo en la estructura v2 más el texto (`pruebas/ficha-v2/`, fuente `piezas-fuente/ficha_v2.py`).

**Lo que se rehace:** 147 de las 159 imágenes y los 16 videos (todo a 0 créditos). La razón de cada una está en el inventario.

---

## 2. Sistema visual: «se construye a la vista»

**Tres versiones que consideré:**
- **A · La galería:** cada camiseta en su pedestal, con una cartela de museo (nombre y frase).
- **B · Se talla a la vista:** el bloque se parte a golpes y adentro aparece la camiseta. En video, las lascas caen y todo se asienta con peso.
- **C · Una sola veta:** una veta continua recorre todas las piezas, y en el carrusel Los 12 pasa de un slide al siguiente: al deslizar, el carrusel es una sola losa.

**Elegida: B como movimiento y lenguaje, más C en los carruseles, más el pedestal de A como base de las fotos.** B nace del verbo de la colección (construir, tallar), se hace con lo que hay (máscaras y recortes en Remotion y en el lote) y es lo contrario de NO GRAVITY: allá todo flota y acá todo cae y se asienta. A sola se vería como una vitrina quieta, y C sola no se lee en una pieza suelta.

**Los elementos propios (no se usan en ninguna otra colección)**

| Elemento | Qué es | Reglas |
|---|---|---|
| **La veta** | Línea de mármol grafito `#4E4945` con quiebres y ramas que se afinan (la de `laminas_prenda_v2.Veta`). **Se vuelve lima `#ACCF4D` cuando llega a lo que se vende**: el escudo, el número o el CTA | Va siempre por detrás de las fotos y nunca encima del arte. Una sola por pieza, con 2 a 4 ramas |
| **El bloque** | El bloque de yeso del set, recortado. Sirve de pedestal de la foto (≤ 12 % del alto) o de contenedor que se parte | La sombra de escultura va larga, abajo a la derecha (la luz viene de arriba a la izquierda) |
| **El fragmento** | El recorte de un detalle del arte dentro de una forma de piedra con **un solo borde quebrado** | El borde quebrado nunca corta el producto. Se usa en teasers y en slides rotulados DETALLE |
| **Las lascas** | Tres a seis esquirlas de mármol recortadas del piso del set | Tocan el borde de donde salen; no hay islas sueltas. En video caen y rebotan una vez |
| **El halo** | Semitono cobalto `#3A62F0` de puntos que se achican, descentrado hacia la luz (`laminas_prenda_v2.halo`) | Detrás del escudo o de un recorte; nunca detrás del texto |
| **El muro** | Los 12 escudos, cada uno en un sillar cuadrado de tela negra, apilados 4-4-4 y cruzados por la veta | En la portada de Los 12, la cuenta regresiva y el Reel 3 |

**Lo común (se mantiene):**
- **Set:** el papel gris piedra del set y sus bloques. Nada de calle ni stock.
- **Gente:** Mateo y Valentina, con camiseta de la colección, pantalón negro y tenis blancos. Las fotos reales de clientes se publican tal cual.
- **Letra:** Barlow Condensed bold en mayúsculas, alineada a la izquierda; acento en Source Serif 4 itálica cobalto; microtexto en la sans con mayúsculas espaciadas.
  - En el lote local hoy se usan Bahnschrift Condensed y Sitka Italic como sustitutas.
  - Decisión técnica de esta versión: bajar Barlow Condensed y Source Serif 4 (licencia OFL) a `piezas-fuente/fonts/`, para que el lote y la app usen la misma letra.
- **Paleta:**
  - texto grafito `#1E1E1E` sobre el papel `#B8B1A7`;
  - crema `#F4F3EE` solo sobre la tela negra;
  - cobalto para una palabra y lima para la veta encendida, el punto y el sello;
  - nunca cobalto y lima en el mismo bloque de texto.
- **Logo:** TOCLEX + eslogan, abajo a la derecha, unos 48 px de alto en 1080 de ancho. Oscuro sobre el papel; claro solo si cae sobre negro.
- **Proporción:**
  - el protagonista ocupa del 65 al 80 % del ancho;
  - el piso visible es como mucho el 15 % del alto;
  - los secundarios (escudo, frente, colores) se tocan con el principal;
  - el escudo va completo, en su círculo, con margen, y unido al pecho por la veta;
  - sin rótulos técnicos.
- **Zona segura 9:16:** libres los 250 px de arriba, los 340 de abajo y los 120 de la derecha.
- **Movimiento (reels):**
  - golpe de cincel, polvo y asentamiento;
  - la cámara empuja hacia la prenda (de 1,00 a 1,08 en 2 s);
  - los planos abiertos duran 1 s como mucho;
  - los títulos se revelan con un barrido diagonal, como un corte de cincel;
  - nada flota (flotar es de NO GRAVITY).
- **Prohibido:** «eleva tu estilo», «descubre», «sumérgete», «más que una prenda», emojis de fuego, brillos, degradados, mockups de stock, y las palabras mármol, estatua, pedestal, tallar o esculpir en el texto.

**Estilo para la app** (`style` del JSON, para «Armar con lo que ya hay»)

| Campo | CONSTRUCTED SPIRITS | NO GRAVITY (para comparar) |
|---|---|---|
| headingFont / accentFont | Barlow Condensed / Source Serif 4 | Unbounded / Instrument Serif |
| headingCase | upper | upper |
| paper / ink | #B8B1A7 / #1E1E1E | #D8C3A5 / #231C18 |
| accent / mark | #3A62F0 cobalto / #ACCF4D lima | #A63A12 / #6B4EF0 |
| panel | #141414 | #17132B |
| markShape / background / align | dot / set / left | ring / set / center |

En `notes` va qué recortar: los de la tabla de §0, la veta que se vuelve lima en el escudo, el bloque como pedestal y las lascas. Contraste: grafito sobre papel 8,6:1; cobalto sobre papel 3,6:1 (solo titular grande); crema sobre negro 17:1.

---

## 3. Piezas (16, todas a 0 créditos; mismos títulos, porque el seeder empareja por título)

| # | Pieza | Fase · día | Formato | Canales | Qué cuenta (composición propia) | Quién |
|---|---|---|---|---|---|---|
| 1 | Teaser 1 · La grieta | Expectativa · D-2 | 4:5 + estado 9:16 | WhatsApp | La costura lima de MENDED sale del fragmento y se vuelve la veta | Lote local |
| 2 | Reel 1 · Teaser (12 s) | D-2 | 9:16 | IG, TikTok, FB | El bloque se parte a golpes; adentro, MENDED, el farol y LEAP | Remotion |
| 3 | Teaser 2 · La luz | D-3 | 4:5 + estado 9:16 | IG, FB, WhatsApp | La luz del farol se sale del fragmento y descubre el titular | Lote local |
| 4 | Historias de cuenta regresiva | D-1 | 9:16 ×4 | IG, FB, WhatsApp | El bloque con la veta hacia el sticker, el muro de los 12 y la encuesta | Lote local |
| 5 | Portada web de la colección | Lanzamiento · D0 | 16:9 + 4:5 | Web | La imagen principal, sin texto | Copia |
| 6 | Reel 2 · Lanzamiento (25 s) | D0 | 9:16 | IG, TikTok, FB | La pareja sale del bloque; 12 espaldas de cerca con corte de cincel; los colores aterrizan | Remotion |
| 7 | Carrusel Los 12 | D0 | 4:5 ×13 | IG, FB | El muro y 12 revelaciones v2; la veta pasa de un slide al siguiente | Lote local |
| 8 | Historias del lanzamiento | D0 | 9:16 ×6 | IG, FB, WhatsApp | HOY con el bloque partido, tres diseños en su pedestal, colores y cómo comprar | Lote local |
| 9 | Catálogo de WhatsApp | D0 | 1:1 ×36 | WhatsApp | La ficha v2 con texto (**hecha**), la espalda con modelo y el color | Lote local |
| 10 | Marketplace y grupos de Facebook | D+1, se renueva D+8 | 1:1 ×48 | FB | Ficha, espalda, frente de cerca y color | Lote local; publica el dueño |
| 11 | Lookbook de la sesión | D+1 | 4:5 | IG, FB, Web | Portada a sangre con la veta; se alternan planos enteros y de cerca | Lote local |
| 12 | Reel 3 · ¿Cuál te toca? (20 s) | D+2 | 9:16 | IG, TikTok, FB | El muro baja como ruleta, un golpe parte el sillar y sale la ficha | Remotion |
| 13 | Carrusel por diseño (plantilla x12) | Sostenimiento · desde D+3 | 4:5 ×5 | IG, FB | Espalda en su pedestal, escudo con la veta, detalle en el fragmento, **colores** y cierre con la ficha | Lote local |
| 14 | Reel 4 · Una virtud (plantilla x12, 12 s) | desde D+4 | 9:16 | IG, TikTok, FB | El fragmento se abre, empuje a la espalda, el escudo, los colores y la ficha | Remotion (las portadas se quedan) |
| 15 | Los primeros en llevarla | D+10 | 1:1, 9:16, 4:5 + plantilla | IG, FB, WhatsApp, TikTok | Marco de mármol y bloque para la foto real del cliente | Lote local |
| 16 | Del boceto a la prenda | D+7 | 4:5 ×5 | IG, FB | UNFINISHED sale de un bloque real: el diseño que mejor dice «construir» | Lote local |

**Por qué estos detalles en la expectativa:**
- MENDED: su grieta lima es la firma de la campaña.
- THE WATCHER: la luz que revela es la idea del teaser.
- LEAP: es el golpe gráfico más fuerte.

**No hay relleno:** cada pieza vende, junta contactos o es prueba social. Los colores no son pieza aparte: viven en el slide 4 del carrusel por diseño, en la historia 6 del lanzamiento y en los Reels 2 y 4.

**Total: 0 créditos.** El opcional de fase 2 (modelos en movimiento, unos 4.600 créditos con promo) está en `INVENTARIO-RECURSOS.md` y no hace falta.

**Antes del lote:** tres maquetas de prueba comparadas a 360 px contra NO GRAVITY:
- la revelación del carrusel Los 12 con la veta panorámica;
- la historia de un diseño;
- el slide de colores.

La ficha ya pasó esa prueba (`pruebas/ficha-v2/_comparacion-360px.jpg`).

---

## 4. Fecha y calendario (sin cambios de fecha; aprobado por el dueño)

**D0 = viernes 15 de enero de 2027, 12:00 (hora de Colombia).** `launchDate` 2027-01-15 y `scheduledTime` 12:00.

**Por qué esa fecha** (el análisis completo está en la versión 1):
- es día de quincena;
- la expectativa corta (martes 12 a jueves 14) cae después del puente de Reyes (lunes 11, festivo; date.nager.at);
- sale 5 días antes de las Fiestas del 20 en Sincelejo;
- deja limpio el camino a NO GRAVITY (26 de febrero).

**Plan B:** viernes 29 de enero, también quincena y el mismo día de la semana, así que no se rehace nada. En ese caso NO GRAVITY pasa al 12 de marzo.

| Fecha | Día | D | Qué sale (hora de Colombia) | Redes | Por qué ese día |
|---|---|---|---|---|---|
| 12-ene-2027 | martes | D-3 | Teaser 2 · La luz (12:00) + estado | IG, FB, WhatsApp | Primer día hábil después del puente. Arranca la ronda personal de WhatsApp |
| 13-ene-2027 | miércoles | D-2 | Reel 1 (12:00) · Teaser 1 como estado y mensaje | IG, FB, TikTok · WhatsApp | El reel tiene 2 días para rodar antes del D0 |
| 14-ene-2027 | jueves | D-1 | Historias de cuenta regresiva (12:00) + estado «Mañana» | IG, FB, WhatsApp | Las historias duran 24 h y se apagan cuando sale el lanzamiento |
| **15-ene-2027** | **viernes** | **D0** | Portada web y catálogo (a mano, antes de las 12:00) · **Reel 2 (12:00)** · Historias (15:00) · Carrusel Los 12 (18:00) | Web · WhatsApp · IG, FB, TikTok · IG, FB, WhatsApp · IG, FB | Quincena |
| 16-ene-2027 | sábado | D+1 | Lookbook (12:00) · Marketplace y grupos (a mano) | IG, FB, Web · FB | Sábado de compra en Marketplace |
| 17-ene-2027 | domingo | D+2 | Reel 3 (12:00) | IG, FB, TikTok | Juego de fin de semana; ayuda a escoger pinta para las fiestas |
| 18-ene-2027 | lunes | D+3 | Carrusel por diseño 1 de 12 | IG, FB | Arranca la serie; un día carrusel y otro reel |
| 19-ene-2027 | martes | D+4 | Reel 4 · 1 de 12 | IG, FB, TikTok | Se alterna con el carrusel: una publicación al día |
| 20-ene-2027 | miércoles | D+5 | Carrusel 2 de 12 | IG, FB | Fiestas del 20: solo la pieza más liviana |
| 22-ene-2027 | viernes | D+7 | Carrusel 3 (12:00) · Del boceto a la prenda (15:00) | IG, FB | Sostiene el interés después de las fiestas |
| 23-ene-2027 | sábado | D+8 | Reel 4 · 3 · Marketplace renovado (a mano) | IG, FB, TikTok · FB | Renovación semanal |
| 25-ene-2027 | lunes | D+10 | Reel 4 · 4 (12:00) · Los primeros en llevarla (15:00) | IG, FB, WhatsApp, TikTok | Ya hay fotos de las entregas del 15 al 17 |
| 29-ene-2027 | viernes | D+14 | Reel 4 · 6 · Catálogo otra vez en estados | IG, FB, TikTok · WhatsApp | Quincena de fin de mes |
| 30-ene al 10-feb | — | D+15 a D+26 | Sigue la serie | IG, FB (+ TikTok el día del reel) | Cierra 9 días antes de la expectativa de NO GRAVITY |

**Cuándo darle «Programar en redes»:** el lunes 11 de enero. Si ya se programó, usar «Volver a programar».

**Piezas con fecha escrita en el arte:**

| Pieza | Texto | Día en que sale | ¿Sirve? |
|---|---|---|---|
| Teaser 1 | FALTAN 2 DÍAS | D-2 | Sí |
| Reel 1 | FALTAN 2 DÍAS | D-2 | Sí |
| Teaser 2 | FALTAN 3 DÍAS | D-3 | Sí |
| Cuenta regresiva | MAÑANA | D-1 | Sí |
| Historias del lanzamiento | HOY · YA DISPONIBLE | D0 | Sí |

Como estas piezas se rehacen de todos modos, no hay nada extra que rearmar por fecha. Con el plan B sigue igual.

---

## 5. Qué medir por fase y qué cambiar

| Fase | Qué mirar | Si no funciona |
|---|---|---|
| Expectativa | Alcance, seguidores nuevos y mensajes al WhatsApp (meta: 30 a 50 contactos) | Cambiar el teaser por la espalda entera de LEAP de cerca y probar otro audio |
| Lanzamiento | Visitas y compras en toclex.com, mensajes a WhatsApp, guardados del Reel 2 y votos de la encuesta gente / tierra / ganas | Si hay alcance y no hay clics: fijar CÓMO COMPRAR y poner toclex.com en la primera línea |
| Facebook | Mensajes de Marketplace y grupos por diseño | Renovar con la foto de color en vez de la ficha |
| Sostenimiento | Guardados y compartidos por diseño; ventas por diseño **y por color** | Adelantar en la serie los 3 o 4 que más guardan. Si un color vende más, ponerlo primero en sus fotos |
| Todo | Ventas por diseño, color, talla y canal | Mover el esfuerzo al canal que vende |

---

## 6. Autocrítica antes de entregar

- **¿Es memorable y de esta colección?**
  - La idea ya lo era.
  - Lo que faltaba era la imagen, y ahora la tiene: el bloque que se parte y la veta que se enciende donde está lo que se compra. Eso solo lo puede hacer una colección de estatuas, y se ve opuesto a NO GRAVITY (allá flota, acá cae).
- **¿La veta se vuelve un adorno?**
  - El riesgo existe. Por eso la regla: una sola veta por pieza, siempre detrás de las fotos, y solo se enciende en lima donde se vende.
- **¿Prueba de la calle?**
  - Los textos siguen sin mármol.
  - Se cambió «Una virtud en cada detalle», que no decía qué es, por la frase del diseño en el teaser 2.
  - Se cambió «12 camisetas negras» por lo que de verdad hay: negro y tres colores, S a XL.
- **¿Se puede producir con este equipo?**
  - Sí: todo es lote local y Remotion, y lo de mayor volumen (fichas, Marketplace y el carrusel por diseño) sale de un solo script por pieza.
  - Las fichas ya están hechas.
- **¿Qué no me convence todavía?**
  - Las fotos de color de CS se hicieron con la misma técnica que las de NO GRAVITY: la camiseta parece suspendida junto al bloque.
  - En CS se arreglan **con la imagen**: en las piezas nuevas la camiseta de color se monta sobre un bloque, como en un pedestal, y no flotando en el aire. La foto suelta del catálogo se deja como está: es foto de producto.

---

## 7. Lo que cuestiono (y la mejor solución)

1. **El plan v1 tenía buena estrategia y un arte sin tema.** Solución: el sistema de §2, con un elemento propio (la veta que se enciende) que se repite en todo, como la órbita en NO GRAVITY.
2. **Vender camisetas de color diciendo «camisetas negras» pierde ventas.** Solución: los colores van en las fichas, en un slide por diseño, en una historia y en dos reels.
3. **Que la app y el lote usen letras distintas** (Barlow y Source Serif contra Bahnschrift y Sitka). Solución: bajar las OFL al repo antes del lote.
4. **Lo que estaba en el encargo y no cuadra:**
   - El eslogan no está en `BrandIdentityService::SLOGAN`: esa constante no existe. Vive en `settings.general_settings.slogan`, y de ahí lo leen las piezas.
   - La lámina v2 lleva «COLLECTION 01» abajo. En una pieza de campaña está permitido; en la prenda no aparece.
5. **El rearmado de los reels por fecha ya no aplica**, porque los reels se rehacen.

## 8. Pendiente del dueño (solo negocio)

1. **Precio en los textos:** ¿se publican los **$45.000** en el catálogo, Marketplace y el carrusel Los 12? Hoy las fichas no lo dicen.
2. **Existencias o venta bajo pedido** a más tardar el **lunes 11 de enero**. Hoy los 12 productos tienen existencias en 0 y sin bajo pedido; sin una de las dos, el botón «Comprar» no funciona el día D. Si es bajo pedido, ¿qué tiempo de entrega se puede decir en el chat?
3. **Ciudad que aparece en Marketplace** (Sincelejo o Sampués) y si hay envíos a otras ciudades. Ningún texto los promete.
4. **Fase 2 opcional:** ¿se autorizan los clips de la pareja en movimiento (unos 4.600 créditos con promo)? No hace falta para lanzar.

## 9. Cómo se produce

- **Imágenes:** lote local en `piezas-fuente/`. Lo técnico de antes sirve (`render.mjs`, `post.py`, `bbox.py`), y las funciones de la lámina v2 se importan de `herramientas-fotos/laminas_prenda_v2.py`. La ficha ya está: `python -I ficha_v2.py`.
- **Reels:** `videos-toclex`, en `D:\Remotion\toclex\src\campana\CampanaCS.tsx`, sin voz. Los guiones están en `TEXTOS-Y-GUIONES.md` §6.
- **A la página:** la sesión principal copia los aprobados a `api/database/seeders/data/toclex/colecciones/constructed-spirits/campana/<pieza>/`, actualiza `recursos.json` y aplica `plan-app-propuesto.json` al JSON del plan.
- **En el servidor** (lo corre el dueño):
  - `php artisan db:seed --class=ToclexCampanaSeeder --force`
  - `php artisan db:seed --class=ToclexCampanaRecursosSeeder --force`
