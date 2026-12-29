# Campaña de lanzamiento: NO GRAVITY

> Propuesta del director de campaña, 2026-12-26; fecha y calendario replaneados el mismo día junto con CS. **No está aprobada**: el dueño decide la idea central, la frase y el calendario.
> Fuente de verdad: `design_collections` id 2 (NO GRAVITY · Collection 02), sus 12 `design_collection_pieces` (ids 13 a 24) y los 12 productos de la tienda (ids 80 a 91, base local).
> Lo que carga la app: `api/database/seeders/data/toclex/colecciones/no-gravity-campana.json` (dice lo mismo que este plan; lo carga `ToclexCampanaSeeder`, que ya incluye NO GRAVITY).
> Textos listos: `TEXTOS-Y-GUIONES.md`. Qué foto o arte usa cada slide: `MANIFIESTO-PIEZAS.md`.
> **Presupuesto de ElevenLabs: cero.** Todo sale de lo que ya existe y se arma en lote local o en la app y en Remotion. La única pieza con créditos (los modelos en movimiento del Paso 8) queda como **opcional**, con su cuota, para que el dueño decida después.
> El eslogan sale de Configuración → General → Slogan (se guarda en `settings.general_settings.slogan`, hoy «Hazlo tuyo»; la constante `BrandIdentityService::SLOGAN` no existe). En las piezas se escribe en mayúsculas: **HAZLO TUYO**. Si cambia allí, se cambia en todas las piezas, los textos y el hashtag.

**Lo que ya está decidido y cómo pesa en el plan**

| Tema | Dato | Qué cambia |
|---|---|---|
| Productos | 12 productos en la tienda, camiseta básica unisex, **$45.000** cada una, tallas S a XL | Los textos de venta (catálogo, Marketplace, carrusel Los 12) pueden decir precio y tallas. Ver pregunta 4 |
| Colores | **Negro en todos** (es el principal) y tres colores más que **cambian según el diseño** (ver tabla de la sección 0). No son los mismos cuatro para todos: THE VISITOR no tiene blanco, FROM HERE y TINTO tienen beige, otros tienen vinotinto, verde militar, verde botella o gris Oxford | Ningún texto general dice «en blanco, azul marino y beige». Se dice «en negro y tres colores más» y cada pieza por diseño nombra los suyos |
| Estado | Hoy están **agotados a propósito** (sin inventario y sin bajo pedido) hasta abrir la venta | Antes de D0 ningún texto promete compra: «muy pronto», «activa las notificaciones», «escríbenos y te avisamos». «Ya disponible» solo desde D0 |
| Pareja | **Samuel y Sara** (`photo_models` 4 y 5, fijos) | Son los únicos protagonistas de esta campaña. Mateo y Valentina son de CONSTRUCTED SPIRITS y no aparecen |
| Canales | Los mismos de CS: Instagram, TikTok, página de Facebook (más Marketplace y grupos), WhatsApp, toclex.com con carrito y links de pago de Wompi por chat | Igual que CS |
| Pauta | Cero | Todo orgánico |
| Fecha | El dueño quiere CS en enero; NO GRAVITY va después | **Propuesta (2026-12-26): D0 = viernes 26 de febrero de 2027, a las 12:00 (hora de Colombia)**, 6 semanas después de CS (15 de enero). `launchDate` y `scheduledTime` en el plan. Por qué no el 29 de enero: sección 4 |

**Qué cambió en la revisión del 2026-12-29**

La idea, las 16 piezas, sus títulos, la fecha y el calendario siguen igual. Revisé las 209 imágenes y los 17 videos que ya se subieron (detalle en `INVENTARIO-RECURSOS.md`). La mayoría están bien. Estas son las correcciones:

| Qué | Antes | Ahora |
|---|---|---|
| Catálogo de WhatsApp y Marketplace (piezas 9 y 10) | El plan decía «láminas a 1:1» | Abren con la **ficha**: la misma estructura de la lámina (espalda, frente y escudo en su planeta unidos por la órbita) con nombre, frase, colores y tallas. Las 12 fichas ya están subidas y cumplen |
| Marketplace, foto 3 (frente) | En 10 de los 12 diseños la otra persona queda cortada en el borde y el logo se pierde | Recorte a una sola persona y logo claro. Se rehace en el lote local |
| Catálogo y Marketplace, foto 2 (espalda) | Logo oscuro sobre camiseta negra | Logo claro. Se rehace en el lote local |
| Reels 1 y 2 | Títulos a unos 150 a 180 px del borde de arriba (zona que tapa la app); en el Reel 2 el logo choca con el título; a los 11 s el satélite tapa el estampado de MADE IT WORK | Texto desde y≥260, logo fuera de la línea del título, los elementos que flotan no pasan por encima del estampado. Lo corrige `videos-toclex` |
| Reel 4, las 12 portadas | Recorte rectangular borroso, sin la firma | Portada 4:5 dentro de 9:16 con el arte completo en su planeta, la órbita y dos o tres elementos que se escapan. Lo corrige `videos-toclex` |
| Reel 4, arranque | D+5 | D+4, para no tener dos piezas por diseño el mismo día |
| Lookbook, foto 6 (SPACE SIESTA, frente) | Sara queda cortada | Se rehace el recorte |
| Láminas de prenda v2 | Hay 7 de 12 | Faltan 5. La ficha no depende de ellas (sale de `build.py`); quedan como pendiente técnico, sin créditos |

**Lo que cuestiono (y cómo lo resolví)**

1. **¿La ficha del catálogo debe ser una pieza nueva o la lámina?** Ninguna de las dos: es la lámina con texto. Usa la misma composición (espalda, frente y escudo en su planeta unidos por la órbita) y suma lo que se necesita para comprar por chat: nombre, frase, colores y tallas. Quien vio la lámina en el carrusel Los 12 la reconoce en WhatsApp, y la ficha se entiende sola sin leer el mensaje.
2. **¿Sobra alguna pieza?** El Reel 3 (ruleta) es lo más cercano a relleno. Se queda porque es la pieza que más invita a comentar («¿cuál te tocó?») y no cuesta producirla. Si en D+2 no pasa de los comentarios del Reel 2, se cambia por un carrusel de los tres diseños que más guardan.
3. **¿El tono infantil de algunas ilustraciones (robot, perro con casco) resta para el público adulto joven?** El riesgo existe. Lo resuelvo con la foto: en la campaña siempre va la prenda puesta en Samuel o Sara, nunca solo el dibujo. Así la ilustración se lee como una camiseta con estilo y no como ropa de niño.
4. **¿Seis semanas entre CS y NG son demasiadas?** Son las justas: dan tiempo para ver qué diseños de CS se venden, para aprender de su calendario y para no cansar a la misma audiencia. Si CS pasa a su plan B (29 de enero), NG se corre al 12 de marzo para no pisar la serie de CS (sección 4).

---

## 0. Estrategia

**Objetivo.** En orden:
1. **Vender la primera tanda** de NO GRAVITY en toclex.com (carrito) y por WhatsApp (link de pago Wompi), sin pauta.
2. **Mostrar que TOCLEX ya tiene una segunda colección** y que cada una tiene su propio mundo. Quien compró o vio CONSTRUCTED SPIRITS encuentra aquí otro tono: humor y ternura.
3. **Abrir un público nuevo**: NO GRAVITY sirve para regalar (al futbolero, al del tinto, a la familia lejos, al que no perdona la siesta), algo que CS no tenía tan claro.

**Público.** Gente de 18 a 35 años de Sincelejo, Sampués y la costa que se viste con estilo urbano, ve ropa en Instagram, TikTok y Facebook y compra por chat. Se ríe de lo suyo: el tinto de la mañana, la siesta en hamaca, el partido del barrio, el rebusque, el paseo con el perro. Quiere una camiseta con dibujo grande que se vea de marca y no de catálogo. Segundo público: **quien busca un regalo** con personalidad para alguien concreto. Persona de referencia al escribir: una muchacha de 24 años de Sincelejo que trabaja, toma tinto antes de salir, juega o ve fútbol con sus amigos y compra ropa por WhatsApp cuando algo la hace sonreír.

**La verdad de la colección** (lo que solo ella tiene):
- **Lo de todos los días se va al espacio**: el tinto se vuelve galaxia, la luna hace siesta en hamaca, un cohete despega del patio de una casa de zinc, el satélite se arregla con cinta y una chancleta, un guayo mete un golazo contra un planeta.
- **Humor con ternura**: ningún diseño es serio ni oscuro; cada uno saca una sonrisa y tiene un mensaje (soltar, descansar, ir lejos sin olvidar de dónde sales, ser distinto, seguir aunque te caigas).
- **De aquí**: el patio de zinc entre palmas (FROM HERE), la atarraya de los pescadores (STAR FISHER), la hamaca (SPACE SIESTA), el tinto (TINTO), el rebusque (MADE IT WORK). Hecha en Sucre.
- **Dos caras**: escudo pequeño en el pecho y la escena completa en la espalda.
- **Color**: crema, mandarina, violeta, amarillo y teal sobre la tela, estilo portada retro de los 70. Es la colección más colorida de TOCLEX.
- **La sesión**: Samuel y Sara en un estudio color arena con una luna gris y una plataforma redonda; Sara salta y queda en el aire. La foto «sin gravedad» es la imagen de la campaña (la portada: Samuel la sostiene en el aire con una mano).

**Idea central: «LO DE TODOS LOS DÍAS, DE OTRO PLANETA.»**
NO GRAVITY toma lo de siempre y lo vuelve algo fuera de este mundo. En Colombia «de otro planeta» quiere decir buenísimo, y eso es lo que la campaña promete: tu tinto, tu siesta, tu golazo, tu rebusque, puestos en una camiseta que se ve de otro planeta. Se fotografía (Sara en el aire en el set de la luna, con la camiseta puesta), se filma (pasan las 12 espaldas con lo de todos los días: el tinto, la siesta, el patio, el fútbol…) y se escribe (cada diseño tiene su frase sencilla). Se une con HAZLO TUYO: lo de todos los días es tuyo, y lo llevas puesto.
- **Frase de campaña:** Lo de todos los días, de otro planeta.
- **Apoyo cuando hay que decir qué es:** 12 camisetas, cero gravedad.
- **Pregunta para conversar:** ¿Eres de tinto, de siesta o de golazo?
- **Cierre fijo:** NO GRAVITY · TOCLEX · HAZLO TUYO
- **Alternativas descartadas:**
  - «Acá arriba nada pesa» (la frase de la colección): bonita pero de póster; no dice que es ropa. Se queda en el arte y en la idea de LET IT FLOAT.
  - «Suelta lo que te pesa»: solo encaja con un diseño (01).
  - «12 portadas de ciencia ficción»: es el concepto interno de la dirección de arte; al cliente no le dice nada.
  - «Ponte en órbita»: cliché, y suena a gimnasio.
  - «12 diseños, uno es tuyo»: genérica, serviría para cualquier colección.
- **Regla de redacción de esta campaña:** el texto habla de cosas concretas y cotidianas (tinto, siesta, fútbol, patio, bus, familia, rebusque) y de la camiseta. Nada de «portadas», «editorial», «biblioteca imaginaria» ni «retrofuturismo»: eso se queda en el arte. En WhatsApp, Marketplace, la tarjeta de entrega y los botones se habla de **la camiseta** de forma directa.

**Las 12 frases de los diseños** (titular de carruseles, reels e historias; primera línea de cada caption; son las mismas de las descripciones de la tienda)

| # | Diseño | Frase (titular / *acento*) | Línea del detalle (slide 3 del carrusel por diseño) | Palabra del Reel 2 | Colores en la tienda (además de negro) |
|---|---|---|---|---|---|
| 01 | LET IT FLOAT | SUELTA LO QUE / *te pesa.* | De una mano abierta suben un yunque, una cadena y un ladrillo, y arriba se vuelven planetas. | LO QUE PESA | Blanco, Azul Marino, Vinotinto |
| 02 | SPACE SIESTA | HOY NO / *me molesten.* | Una luna dormida en su hamaca, colgada entre dos estrellas. Descansar también es parte del plan. | LA SIESTA | Blanco, Azul Marino, Verde Militar |
| 03 | FROM HERE | DE AQUÍ / *para el mundo.* | Un cohete despega del patio de una casa de techo de zinc, entre palmas. | EL PATIO | Blanco, Beige, Azul Marino |
| 04 | FLOATING TOWN | ARMA TU / *propio mundo.* | Un pueblo entero sobre una isla que flota, con cascadas que caen al vacío. | EL PUEBLO | Blanco, Azul Marino, Vinotinto |
| 05 | THE VISITOR | SER DISTINTO / *está bien.* | Un alien con maleta espera el bus de noche y dejó el platillo mal parqueado. | EL BUS | Azul Marino, Vinotinto, Verde Botella (sin blanco) |
| 06 | LONG DISTANCE | LEJOS, PERO / *conectados.* | Un astronauta habla con la Tierra por un teléfono de latas. | LA FAMILIA | Blanco, Gris Oxford, Azul Marino |
| 07 | GOLAZO | UN GOLAZO / *de otro planeta.* | Un guayo patea un planeta con anillos y el planeta rompe la última O. | EL FÚTBOL | Blanco, Azul Marino, Vinotinto |
| 08 | STAR FISHER | PESCA TU / *propia estrella.* | Desde un cayuco, alguien lanza la atarraya al cielo y recoge estrellas. | LA PESCA | Blanco, Azul Marino, Vinotinto |
| 09 | RIDE THE RING | TE CAES, / *te paras, sigues.* | Un robot de juguete patina el anillo de un planeta, con una curita en la rodilla. | LAS CAÍDAS | Blanco, Azul Marino, Vinotinto |
| 10 | TINTO | PRIMERO EL TINTO, / *después todo.* | El vapor de un pocillo de tinto se enrosca hasta volverse una galaxia. | EL TINTO | Blanco, Beige, Azul Marino |
| 11 | MADE IT WORK | CON CINTA Y GANAS, / *funciona.* | Un satélite viejo arreglado con cinta, alambre y una chancleta, que vuelve a dar señal. | EL REBUSQUE | Blanco, Azul Marino, Verde Militar |
| 12 | WINDOWS DOWN | VENTANA ABAJO / *y a disfrutar.* | Un perro con casco saca la cabeza por la ventana de un carro que vuela entre planetas. | EL PASEO | Blanco, Azul Marino, Vinotinto |

Nota: 08 usa «Pesca tu propia estrella» como titular corto (la descripción de la tienda abre con «Tus sueños se pescan con paciencia», que es larga para una placa); las dos dicen lo mismo.

**Ruta de compra (desde D0, igual en todas las piezas).**
1. **toclex.com** (carrito): enlace en el perfil de Instagram y TikTok, botón de la página de Facebook, sticker de enlace en historias y primera respuesta a cada comentario.
2. **WhatsApp**: catálogo, se resuelve talla y color, y se cierra con **link de pago de Wompi**.
Frase base: *Ya disponible en toclex.com. ¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.*

**Antes de D0 (expectativa).** Los productos están agotados: el llamado es **activar las notificaciones** (Instagram y TikTok) y **escribir por WhatsApp para que les avisemos**. Así se juntan contactos para el día D. A quien escriba se le guarda en una lista de difusión «NO GRAVITY» y el día D recibe los 12 diseños antes que nadie.

**Cómo crecer sin pauta** (lo mismo que funcionó en el plan de CS, más dos tácticas propias de esta colección)
- Reels nativos en las tres redes; audio en tendencia elegido en la app al publicar.
- Reels y posts que piden respuesta: «¿Eres de tinto, de siesta o de golazo?», «Comenta el número», «Etiqueta a…».
- **Etiquetar a alguien es natural aquí**: cada diseño tiene su persona (el futbolero, el que no perdona la siesta, el que todo lo arregla, la familia lejos). Los captions por diseño piden etiquetar a esa persona. Eso da alcance gratis y vende como **regalo**.
- **Lugares de aquí que ya son NO GRAVITY**: invitar sin pago a 3 a 5 cuentas de Sincelejo y Sampués que encajen con un diseño (un café o tienda de tinto para TINTO, una cancha o equipo de barrio para GOLAZO, una veterinaria o un perro conocido para WINDOWS DOWN, un taller para MADE IT WORK) a una colaboración de Instagram o una etiqueta.
- Responder todos los comentarios en la primera hora; estados de WhatsApp diarios; Marketplace y grupos de Facebook renovados cada semana; fotos de los primeros compradores.

---

## 1. Inventario: lo que ya existe y sirve

| Recurso | Dónde está | Formato | Uso en campaña |
|---|---|---|---|
| Set de estudio vacío (ciclorama arena, luna gris mate, plataforma redonda blanca, brillo suave al fondo) | `sceneImage` → `api/public/uploads/designs/no-gravity-collection-02-escenario-1798155120.jpg` | 2720×1530 (16:9) | Fondo de placas, historias, cierres de reels |
| Pareja Samuel y Sara (fijos, `isLocked`) | `photo_models` 4 y 5; `recursos/colecciones/no-gravity/modelos/` | — | Protagonistas de todas las piezas |
| **Imagen principal** (Samuel de espaldas con LET IT FLOAT sostiene a Sara en el aire; ella lleva el escudo) | `coverImage` / `coverImageMobile`; `api/database/seeders/data/toclex/colecciones/no-gravity/imagen-principal-16x9.jpg` y `-4x5.jpg` | 16:9 y 4:5 | **Es la portada web** (no se hace otra), Reel 2, portada del lookbook |
| 24 fotos con modelo (frente y espalda de los 12; 3 poses de frente y 3 de espalda que rotan) | `modelFrontImage` / `modelBackImage`; originales en `api/database/seeders/data/toclex/colecciones/no-gravity/NN-modelo-{frente,espalda}.jpg` | 1790×2238 (4:5) | Lookbook, carruseles, Marketplace, reels |
| Las mismas en 2K y en 9:16 | `recursos/colecciones/no-gravity/fotos-pareja/NN-slug/{01-principal,02-espalda}{,-9x16}.jpg` | 1817×2272 y 1278×2272 | Historias 9:16 y reels sin recortar a ciegas |
| Acercamientos con modelo | `api/database/seeders/data/toclex/colecciones/no-gravity/productos/NN-modelo-{frente,espalda}-zoom.jpg` | 1080×1350 | Slides de espalda y frente del carrusel por diseño |
| 6 poses en pareja | `recursos/colecciones/no-gravity/poses-pareja/{frente,espalda}-{a,b,c}-2k.jpg` | 4:5 | Apoyo del Reel 2 y del lookbook |
| 12 láminas de prenda con logo (espalda, frente y escudo, nombre y frase en español) | `mockupImage`; `recursos/colecciones/no-gravity/laminas-prenda/NN-slug-prenda-4x5.jpg` (también `NN-prenda.jpg` en la carpeta del seeder) | 2160×2700 | Carrusel Los 12, catálogo, Marketplace, Reel 3 |
| **Camisetas de color flotando en el set** (las 3 versiones de color de cada diseño, frente y espalda) | `api/database/seeders/data/toclex/colecciones/no-gravity/productos/NN-<color>-{frente,espalda}.jpg` | 1000×1250 | Slide de colores, historias de colores, Reels 2 y 4. **Encajan con la idea: la camiseta flota** |
| Arte aprobado (espalda y pecho) | `frontImage` / `backImage` → `api/public/uploads/designs/no-gravity-collection-02-NN-{espalda,frente}-1798155120.png` | PNG transparente, espalda ~3000×4700 | Recortes de detalle sobre el panel noche, teasers, Reel 1 y Reel 4 |
| Versión clara del arte (prenda blanca) | `recursos/colecciones/no-gravity/tonalidad-clara/` | PNG | Solo de referencia; las fotos de color ya la traen aplicada |
| Mockups base | `recursos/colecciones/no-gravity/mockup/` | — | No hace falta para la campaña |
| Descripciones de los 12 productos | `api/database/seeders/data/toclex/colecciones/no-gravity/productos/descripciones.json` | Texto | Base de las frases y captions |
| Biblia de la colección | `recursos/colecciones/coleccion-02/ETAPA-2-DESARROLLO-CONCEPTUAL.md` | Texto | Significado y elementos de cada diseño |
| Logos oficiales | `web/public/brand/` (y `v2/`) | SVG/PNG, claro y oscuro | Firma de todas las piezas (nunca redibujados) |

**Lo que hay que saber del inventario**
- LONG DISTANCE: en la biblia (ETAPA-2) figura una ilustración de dos planetas con guirnalda, pero **el arte aprobado y la base dicen otra cosa**: un astronauta con un teléfono de latas que baja a la Tierra. Manda el arte aprobado; todos los textos lo describen así.
- No hay video de la sesión ni fotos nuevas, y con presupuesto cero no se piden. Hay material de sobra: 24 fotos, 6 poses, la imagen principal y 72 fotos de camisetas de color.
- No hay fotos de backstage: no se finge un detrás de cámaras. En su lugar va «Del boceto a la prenda», que es verdad.

---

## 2. Sistema visual de campaña (guía corta)

Todo tiene que parecer de la misma sesión, y no confundirse nunca con CONSTRUCTED SPIRITS (gris piedra, condensada, cobalto y lima).

- **Set:** siempre el de la colección: ciclorama arena, luna gris, plataforma redonda, brillo suave al fondo. Nada de espacio de stock, estrellas de fondo, neón ni galaxias falsas: el espacio está **en las camisetas**, el set es tranquilo.
- **Luz:** suave, de lado a 45°, sombra blanda. Sin filtros, viñeta, brillos ni grano añadido.
- **Gente:** Samuel y Sara, juntos o alternados, camiseta de la colección, jean y tenis blancos. (Excepción: fotos reales de clientes.)
- **Encuadres repetibles:** (A) los dos de pie sobre la plataforma, uno señala arriba; (B) uno apoyado en la luna y otra sentada en la plataforma; (C) **Sara en el aire** (salto) y Samuel al lado: es el encuadre firma de la campaña; (D) **detalle** del arte sobre el panel noche, recortado del PNG aprobado; (E) **camiseta de color flotando** en el set.
- **Paleta de las piezas:** texto café oscuro `#231C18` sobre la arena; **mandarina tostado `#A63A12` solo para la palabra de acento**; **anillo violeta `#6B4EF0`** como firma pequeña; panel noche `#17132B` detrás de los recortes del arte (el arte se ve como sobre la tela). Crema `#F4EEDF` solo sobre el panel o sobre foto. Los colores vivos (mandarina claro, amarillo, teal) los pone el arte, no el texto.
- **Letra:** titular en **Unbounded** bold en mayúsculas (ancha y redondeada, de los 70); palabra de acento en **Instrument Serif** itálica mandarina; microtexto en la sans de la marca, mayúsculas espaciadas.
- **Firma:** un **anillo** (como el de un planeta) antes del microtexto. Nada de punto ni barra (el punto es de CS).
- **Alineación:** **centrada**, como la portada de un libro de bolsillo. (CS va a la izquierda.)
- **Movimiento (reels):** las cosas **flotan**: recortes, camisetas de color y textos suben y bajan despacio (6 a 10 px, ciclo de 3 s). Nada de golpes de zoom bruscos: la colección es liviana.
- **Logo:** TOCLEX + HAZLO TUYO abajo a la derecha, unos 48 px de alto en 1080 de ancho. Oscuro sobre la arena, claro sobre el panel o foto oscura.
- **Número del diseño:** sello pequeño con el número en carruseles e historias; en la prenda nunca va «NN / 12».
- **Márgenes:** 72 a 80 px en 1080 de ancho. Máximo 2 líneas de titular + 1 de apoyo.
- **Zonas seguras 9:16:** libres los 250 px de arriba, los 340 px de abajo y los 120 px de la derecha. Portada del reel 4:5 centrada.
- **Prohibido:** «eleva tu estilo», «descubre», «sumérgete», «más que una prenda», emojis de cohete o fuego, degradados, estrellas de stock, mockups ajenos, gente que no sea la pareja (salvo clientes reales), y las palabras «portada», «editorial» o «retrofuturista» en el texto.

**Estilo para la app** (`style` del JSON, lo usa «Armar con lo que ya hay»)

| Campo | NO GRAVITY | CONSTRUCTED SPIRITS (para comparar) |
|---|---|---|
| headingFont | **Unbounded** | Barlow Condensed |
| accentFont | **Instrument Serif** | Source Serif 4 |
| headingCase | upper | upper |
| paper | **#D8C3A5** (arena del set) | #B8B1A7 |
| ink | **#231C18** | #1E1E1E |
| accent | **#A63A12** (mandarina tostado) | #3A62F0 (cobalto) |
| mark | **#6B4EF0** (violeta) | #ACCF4D (lima) |
| panel | **#17132B** (noche) | #141414 |
| markShape | **ring** | dot |
| background | set | set |
| align | **center** | left |

Contraste comprobado: café sobre arena 9:1; mandarina tostado sobre arena 3,8:1 (titular grande, pasa); crema sobre el panel noche 15,7:1. El mandarina claro del arte (`#F07A2B`) no se usa en texto sobre la arena (1,6:1).

---

## 3. Piezas (16, todas a 0 créditos; la versión con modelos en movimiento es opcional)

| # | Pieza (título exacto) | Fase · día | Formato | Canales | Recurso | Quién |
|---|---|---|---|---|---|---|
| 1 | **Teaser 1 · El tinto** | Expectativa · D-2 | 4:5 (como estado) | WhatsApp (estado y mensaje a la lista y a clientes de CS) | Recorte del vapor que se vuelve galaxia (10 TINTO) sobre el panel noche | App o lote local |
| 2 | **Reel 1 · Teaser** (12 s) | Expectativa · D-2 | 9:16 | IG, TikTok, FB | Set + recortes de TINTO, SPACE SIESTA y GOLAZO + foto de Sara en el aire | `videos-toclex` (Remotion) |
| 3 | **Teaser 2 · La hamaca** | Expectativa · D-3 | 4:5 + estado 9:16 | IG, FB, WhatsApp | Recorte de la luna en su hamaca (02 SPACE SIESTA) | App o lote local |
| 4 | **Historias de cuenta regresiva · El despegue** | Expectativa · D-1 | 9:16 | IG, FB, WhatsApp | Set + cohete de 03 FROM HERE + encuesta | App o lote local |
| 5 | **Portada web de la colección** | Lanzamiento · D0 | 16:9 + 4:5 | Web | **La imagen principal que ya existe** (no se hace otra) | Ya está; la tienda pone nombre y botón |
| 6 | **Reel 2 · Lanzamiento** (25 s) | Lanzamiento · D0 | 9:16 | IG, TikTok, FB | Imagen principal + 12 espaldas + frentes + camisetas de color | `videos-toclex`; versión con modelos en movimiento: **opcional** (Paso 8) |
| 7 | **Carrusel Los 12** | Lanzamiento · D0 | 4:5, 13 slides | IG, FB (álbum) | Portada sobre el set + 12 láminas | App o lote local |
| 8 | **Historias del lanzamiento** | Lanzamiento · D0 | 9:16 | IG, FB, WhatsApp | Fotos 9:16 de 03, 10 y 07 + camisetas de color + CÓMO COMPRAR | App o lote local |
| 9 | **Catálogo de WhatsApp** | Lanzamiento · D0 | 1:1 | WhatsApp | Ficha 1:1 (estructura de la lámina con texto) + espalda con modelo + 1 color | Lote local; el dueño lo sube |
| 10 | **Marketplace y grupos de Facebook** | Lanzamiento · D+1, se renueva D+8 | 1:1 / 4:5 | FB | Ficha + espalda y frente con modelo (una persona) + 1 foto de color | El dueño publica; textos listos |
| 11 | **Lookbook de la sesión** | Lanzamiento · D+1 | 4:5, 10 en IG, 12 en la página | IG, FB, Web | Portada con la imagen principal + 24 fotos con modelo | App o lote local |
| 12 | **Reel 3 · ¿Cuál te toca?** (20 s) | Lanzamiento · D+2 | 9:16 | IG, TikTok, FB | Las 12 láminas en ruleta | `videos-toclex` |
| 13 | **Carrusel por diseño (plantilla x12)** | Sostenimiento · desde D+3 | 4:5, 5 slides | IG, FB | Espalda + frente + detalle + colores + cierre | App o lote local |
| 14 | **Reel 4 · Una historia (plantilla x12)** (12 s) | Sostenimiento · desde D+4 | 9:16 | IG, TikTok, FB | Detalle del arte + foto con modelo + camisetas de color + lámina | `videos-toclex` |
| 15 | **Los primeros en llevarla** | Sostenimiento · D+11 | 9:16, 4:5, tarjeta 1:1 | IG, FB, WhatsApp, TikTok | Fotos reales de clientes + colaboraciones locales sin pago | El dueño pide y republica |
| 16 | **Del boceto a la prenda** | Sostenimiento · D+7 | 4:5, 5 slides | IG, FB | 03 FROM HERE: idea, arte, escudo, lámina, foto | App o lote local |

Por qué esos teasers: el **tinto** es lo más cotidiano y reconocible de la colección y la imagen sola explica la idea (un pocillo que se vuelve galaxia); la **hamaca** saca la sonrisa; el **cohete del patio** es literalmente una cuenta regresiva. Los tres son de la tanda 1 de la biblia.

Textos, titular, descripción, captions y hashtags: en `TEXTOS-Y-GUIONES.md` (no son pieza aparte).

**Total: 0 créditos.** Sin pauta, sin voz en off, sin fotos nuevas y sin clips de IA.

**Opcional, para que el dueño decida después (Paso 8: modelos en movimiento)**
Una versión del Reel 2 (y la apertura del Reel 1) con la pareja moviéndose. Lo mínimo que se nota:

| Clip (3 s, de frente, Kling 3 Pro desde la foto real) | Foto de partida | Dónde se usa |
|---|---|---|
| Sara salta y queda en el aire; Samuel la mira con el pocillo | `03-modelo-frente.jpg` (pose C) | Reel 2 (apertura), Reel 1 (cierre) |
| Samuel sostiene a Sara en el aire con una mano | `imagen-principal-4x5.jpg` | Reel 2 (cierre) |
| Los dos sobre la plataforma; él señala arriba y ella sigue el gesto | `01-modelo-frente.jpg` (pose A) | Reel 2 (frentes) |

Cuota: **≈ 4.600 créditos** con la promo de mitad de precio de `elevenlabs-2` (≈ 1.527 por clip, si quedan cupos) o **≈ 9.200** a precio completo. Música propia solo si se pide (≈ 180). Las espaldas siguen saliendo de fotos reales (la IA deforma el estampado después de ~2 s). **No se hace nada sin un monto autorizado.**

---

## 4. Fecha y calendario de lanzamiento (D0 = día en que se abre la venta)

**Propuesta (replaneada el 2026-12-26): D0 = viernes 26 de febrero de 2027.** La primera publicación de cada día sale a las **12:00 (hora de Colombia)**. La app deja 3 horas entre publicaciones del mismo día, así que en D0 queda: reel a las 12:00, historias a las 15:00 y carrusel a las 18:00. Se revisó con los festivos de Colombia de 2027 (date.nager.at): no hay ninguno entre D-7 y D+14. El primero después del lanzamiento es el lunes 22 de marzo (San José, D+24), y la Semana Santa empieza el 25 de marzo, cuando la serie ya terminó. **No está aprobada: el dueño decide.**

### 4.1 Cómo se eligió la fecha

Se decidió después de fijar la fecha de CONSTRUCTED SPIRITS (viernes 15 de enero). La regla es que **una colección no pise a la otra**. En la app, la serie por diseño de CS (12 carruseles y 12 reels, uno por día) **sigue hasta el 10 de febrero**.

| Fecha (D0) | A favor | En contra |
|---|---|---|
| Viernes 29 de enero (la sugerida antes) | Quincena de fin de mes. Cumple a ras los 14 días después de CS | Su expectativa (del 22 al 28 de enero) cae en plena serie de CS. El feed mezclaría dos colecciones el mismo día, la gente no sabría cuál es la nueva y le quitaría ventas a CS en su segunda semana, que es cuando llegan las fotos de clientes. Además, un equipo de una o dos personas tendría que atender dos lanzamientos por WhatsApp a la vez. Y es la semana más cara del regreso a clases |
| Viernes 12 de febrero | San Valentín está cerca (el 14) y le sirve al público de regalo | La expectativa cae entera en el Carnaval de Barranquilla: D-7 es el 5 de febrero, D-5 el domingo de carnaval y D-3 el martes de carnaval. Es el evento que más atención se lleva en la costa. D-1 es el miércoles de ceniza. No es quincena, y la serie de CS terminó apenas dos días antes |
| Viernes 19 de febrero | Ya pasó el carnaval y la quincena del 15 fue 4 días antes | D-7 (12 de febrero) arranca solo 2 días después del último reel de CS. D-5 cae en San Valentín, y entre tantos mensajes de pareja el teaser se pierde |
| **Viernes 26 de febrero** | **Quincena de fin de mes** (el 28 es domingo, así que el pago llega el viernes 26). La serie de CS cerró el 10 de febrero y quedan 8 días de pausa antes del Teaser 1. Ya pasaron el carnaval, el regreso a clases y la cuesta de enero. Toda la expectativa cae en días normales. Las piezas con «FALTAN 7/5/3 DÍAS», «MAÑANA» y «HOY» quedaban bien sin rehacer nada (con la expectativa corta de 4.1b solo se rearman 2, sin créditos) | El Reel 1 cae en domingo (21 de febrero). Las dos colecciones salen con 6 semanas de distancia, y NO GRAVITY empieza a vender un mes después de lo sugerido. La serie se cruza con el 8 de marzo (Día de la Mujer) |

**Abogado del diablo contra el 26 de febrero**
- *«Un mes de espera es plata que no entra.»* Lanzar el 29 de enero no suma ventas: las reparte. Las dos colecciones se pelearían el mismo feed y el mismo chat. Con 6 semanas de distancia, cada una tiene su lanzamiento completo y la marca se ve con ritmo, no como una tienda que saca todo de una vez.
- *(Ya no aplica: con la expectativa corta de 4.1b, el Reel 1 pasa al miércoles 24.)* *«El Reel 1 en domingo.»* Es la pieza para llegar a más gente, y el domingo es el día de la siesta: le cae perfecto a una colección de tinto, hamaca y golazo. Dice «FALTAN 5 DÍAS», así que no se mueve.
- *«El 8 de marzo se llena de mensajes de marca.»* Ese día (D+10) solo sale un reel de la serie. «Los primeros en llevarla» se pasó al martes 9 para que no se pierda.

**Plan B**
- **Si NO GRAVITY se atrasa:** **viernes 16 de abril de 2027**. Es el día después de la quincena del 15, ya pasó la Semana Santa y no hay festivos hasta el 1 de mayo. Además, el Día de la Madre (domingo 9 de mayo) cae dentro de la serie y le sirve a LONG DISTANCE como regalo. Cae el mismo día de la semana, así que ninguna pieza se rehace.
- **Si CONSTRUCTED SPIRITS se pasa al 29 de enero** (su plan B): su serie termina el 24 de febrero, y NO GRAVITY se pasa al **viernes 12 de marzo** (expectativa desde el 5). La parte final de su serie (D+9 a D+16) caería en Semana Santa con menos alcance, pero se acepta para no irse hasta abril. Si se prefiere un lanzamiento limpio, la fecha es el 16 de abril.
- **Si todo está listo antes:** se puede adelantar al **viernes 19 de febrero** (expectativa desde el 12, recién cerrada la serie de CS). Tampoco hay que rehacer piezas.

**Cuándo darle «Programar en redes»:** se programa una sola vez y la app publica sola. **Último momento: martes 23 de febrero antes de las 12:00.** Recomendado: **lunes 22 de febrero**, junto con la confirmación de cómo se abre la venta. Si algo cambia, se usa «Volver a programar».

### 4.1b Decisiones de la segunda colección (tomadas el 2026-12-26, sin esperar a febrero)

**Dónde estamos:** es la segunda colección de una marca que sigue siendo pequeña. Llega con lo que deje CS: unos 30 a 50 contactos de WhatsApp, los primeros clientes con sus fotos y pocos seguidores. Las decisiones salen de esa realidad.

**1. Expectativa corta de 3 días, igual que CS.** Una semana de «FALTAN 7 DÍAS» le habla a la misma poca gente. La lista de espera ya existe (la deja CS), así que no hace falta una semana para armarla: basta con avisarles. *Abogado del diablo:* «la estrategia de agotados pedía una semana para juntar la lista». Esa lista se junta en enero con CS y en 3 días se le avisa a todos. *Respuesta:* 3 días. Queda así:
- **martes 23:** Teaser 2 · La hamaca (queda igual);
- **miércoles 24:** Reel 1, más el Teaser 1 · El tinto como estado y mensaje de WhatsApp (los dos se rearman a «FALTAN 2 DÍAS»);
- **jueves 25:** cuenta regresiva (queda igual).

**2. La fecha sigue el viernes 26 de febrero a las 12:00.** Con la expectativa corta se podría adelantar al 19, pero perdería la quincena y le quitaría al equipo las dos semanas entre el cierre de CS (10 de febrero) y la nueva expectativa (23 de febrero). Esas dos semanas sirven para leer los números de CS, imprimir la tanda de NO GRAVITY y entregar los pedidos atrasados de CS. *Abogado del diablo:* «una semana antes es una semana más de ventas». Sería una semana sin pago y con el equipo todavía cerrando CS. *Respuesta:* se queda el 26.

**3. Primero los de casa: acceso anticipado.** El jueves 25 a las 6:00 p. m., un mensaje por WhatsApp a la lista y a quienes compraron CS: «Mañana sale NO GRAVITY y a ti te la mostramos primero» (catálogo y link de pago de Wompi). El público general compra desde el viernes 26 a las 12:00. No lleva descuento ni se inventa ninguna oferta: el beneficio es verla y pedirla antes. Sirve para que el lanzamiento arranque con ventas reales y fotos de gente conocida. *Necesita el sí del dueño* (pregunta 2 de la sección 7). Si dice que no, todos compran el viernes.

**4. Los clientes de CS como prueba.** En la ronda del martes 23, a cada cliente de CS se le escribe uno por uno. Con su permiso, sus fotos con la camiseta de CS salen en historias de la semana de la expectativa, con el texto «Ya tienen su TOCLEX». Muestran que la marca entrega y que la gente la usa. Todo a mano y sin piezas nuevas.

**5. La serie de 12 diseños se mantiene.** La app la publica sola (un carrusel o un reel por día, del 1 al 24 de marzo), así que no le suma trabajo al equipo. Lo que se hace a mano es subir a TikTok el reel de cada diseño cada dos días (2 minutos), Marketplace los sábados y responder el chat. Se queda TikTok porque es donde una marca pequeña llega a gente que no la sigue. *Si el equipo no da abasto* (ver señales), lo primero que se suelta es TikTok en la serie, nunca el chat.

**6. Metas orientativas:**
- 50 a 80 contactos en la lista antes del D0, sumando los de CS;
- 15 a 20 ventas en los primeros 14 días;
- al menos 5 clientes de CS que repitan con NO GRAVITY;
- un tercio de las primeras ventas de la lista o del acceso anticipado;
- 5 fotos reales de clientes antes de «Los primeros en llevarla» (9 de marzo).

**7. Señales de CS y el ajuste ya decidido para cada una**

| Señal de CS | Cuándo se mira | Ajuste en NO GRAVITY |
|---|---|---|
| Menos de 5 ventas en sus primeros 14 días | 29 de enero | NO GRAVITY pasa al **viernes 16 de abril** (mismo calendario, sin rearmar nada) y febrero se usa para empujar los 3 diseños de CS que más se guardaron. Lanzar otra colección a la misma poca gente no arregla el alcance y gasta plata en impresión |
| Menos de 30 contactos en la lista | 15 de enero | Se mantiene la fecha. La ronda personal de WhatsApp arranca el **viernes 19 de febrero** (solo mensajes a mano, sin piezas) |
| La mayoría de las ventas de CS llegaron por Marketplace o WhatsApp, no por Instagram | 10 de febrero | «Marketplace y grupos» pasa de D+1 a **D0** (en el JSON: su `day` y sus filas del calendario a D0) y el acceso anticipado se vuelve el centro del lanzamiento |
| Las entregas de CS tardaron más de 7 días | 29 de enero | «Los primeros en llevarla» pasa de D+11 a **D+14 (viernes 12 de marzo)** |
| El equipo no alcanzó a responder el chat de CS | 10 de febrero | TikTok sale de la serie de Reel 4 (se quita `tiktok` de su `channels` y de su fila del calendario). Lo demás se publica solo |
| CS se corrió a su plan B (29 de enero) | 11 de enero | NO GRAVITY pasa al **viernes 12 de marzo** |
| CS superó las metas (12 ventas o más y 50 contactos o más) | 29 de enero | Nada cambia. Se confirma la impresión de una tanda más grande de los colores que más se pidieron en CS |

### 4.2 Calendario día por día

Lo que la app programa sola en Instagram y Facebook sale a la hora indicada. TikTok, WhatsApp, la web y Marketplace los publica a mano la persona de la tienda, el mismo día. Desde D+3 hay **una publicación al día**, y los carruseles por diseño se alternan con los reels por diseño.

| Fecha | Día | D | Qué sale (hora de Colombia) | Redes | Por qué ese día |
|---|---|---|---|---|---|
| 23-feb-2027 | martes | D-3 | Teaser 2 · La hamaca (12:00) + estado «en 3 días» · **Ronda personal** a la lista y a cada cliente de CS (historias con sus fotos, con permiso) | IG, FB, WhatsApp | Abre una expectativa corta. Un «HOY NO me molesten» en martes es justo el chiste |
| 24-feb-2027 | miércoles | D-2 | **Reel 1 · Teaser (12:00)** · Teaser 1 · El tinto como estado y mensaje de WhatsApp (a mano) | IG, FB, TikTok · WhatsApp | **Movido desde D-5.** El reel es lo que llega a gente que no te sigue y tiene 2 días para rodar. Los dos dicen «FALTAN 2 DÍAS» (rearmados) |
| 25-feb-2027 | jueves | D-1 | Historias de cuenta regresiva · El despegue (12:00) + estado «mañana». **Abrir la venta y mostrar la colección en la tienda.** **6:00 p. m.: acceso anticipado** por WhatsApp a la lista y a los clientes de CS (si el dueño lo aprueba) | IG, FB, WhatsApp · Web | Las historias duran 24 horas y se apagan cuando sale el lanzamiento. Los de casa piden primero |
| **26-feb-2027** | **viernes** | **D0** | Portada y colección visibles (a mano) · Catálogo + mensaje a la lista de difusión · **Reel 2 (12:00)** · Historias del lanzamiento (15:00) · Carrusel Los 12 (18:00) | Web · WhatsApp · IG, FB, TikTok · IG, FB, WhatsApp · IG, FB | **Quincena.** El reel sale a la hora del almuerzo, las historias con CÓMO COMPRAR en la tarde y el carrusel grande en la noche |
| 27-feb-2027 | sábado | D+1 | Lookbook (12:00) · Marketplace y grupos (a mano) | IG, FB, Web · FB | El sábado es el día en que más se busca ropa en Marketplace y grupos |
| 28-feb-2027 | domingo | D+2 | Reel 3 · ¿Cuál te toca? (12:00) | IG, FB, TikTok | Reel de juego para el fin de semana |
| 01-mar-2027 | lunes | D+3 | Carrusel por diseño 1 de 12 (12:00) | IG, FB | Arranca la serie, en días alternos hasta el 23 de marzo |
| 02-mar-2027 | martes | D+4 | Reel 4 · Una historia 1 de 12 (12:00) | IG, FB, TikTok | **Movido de D+5 a D+4** para que se alterne con el carrusel: un post al día. Sigue hasta el 24 de marzo |
| 05-mar-2027 | viernes | D+7 | Carrusel 3 de 12 (12:00) · **Del boceto a la prenda** (15:00) | IG, FB | **Movido de D+10 a D+7.** El paso a paso de FROM HERE no depende de nadie y llega cuando ya bajó la emoción del lanzamiento |
| 06-mar-2027 | sábado | D+8 | Reel 4 · 3 de 12 · Marketplace y grupos renovados (a mano) | IG, FB, TikTok · FB | Renovación semanal en sábado |
| 08-mar-2027 | lunes | D+10 | Reel 4 · 4 de 12 | IG, FB, TikTok | Día de la Mujer. Solo sale la serie |
| 09-mar-2027 | martes | D+11 | Carrusel 5 de 12 (12:00) · **Los primeros en llevarla** (15:00) | IG, FB, WhatsApp, TikTok | **Movido de D+7 a D+11.** Necesita fotos reales de clientes, y a D+7 las camisetas apenas se estarían entregando. Así también sale del 8 de marzo |
| 15-mar-2027 | lunes | D+17 | Carrusel 8 de 12 · **Catálogo de WhatsApp otra vez en estados** (a mano) | IG, FB · WhatsApp | **Nuevo día para una pieza que ya existe:** es la quincena de marzo. Recordatorio sin inventar ofertas |
| 16 al 24-mar | — | D+18 a D+26 | Sigue la serie: carrusel en días impares y reel en días pares | IG, FB (+ TikTok el día del reel) | Termina el 24 de marzo, antes del Jueves Santo (25) |

Todos los días: estados de WhatsApp con el diseño del día y la ruta de compra (desde D0), y respuesta a comentarios y mensajes. En TikTok, el Reel 4 se sube a mano los mismos días que en Instagram. Marketplace se renueva cada sábado.

**Se quitaron del calendario las filas sueltas de D+9, D+12 y D+14** (Reel 4 en TikTok, carrusel 02 y reel 12). La app ya programa las 12 entregas de cada serie desde su primer día, una cada dos días, así que esas filas repetían lo que ya estaba programado.

**Orden de la serie por diseño:** el de la app (el orden de los archivos del plan). El orden recomendado sigue siendo 10, 07, 05, 03, 02, 12, 06, 09, 11, 08, 01, 04, y después se reordena según guardados, etiquetas y ventas. **Fechas que ayudan después:** partidos de la Selección (GOLAZO), Día de la Madre y del Padre (LONG DISTANCE, regalos) y las quincenas.

**La hora:** antes se sugerían las 7:00 p. m., pero con 3 horas entre publicaciones el D0 terminaría pasada la medianoche. Con las 12:00, la última publicación del día más lleno sale a las 18:00. Se ajusta con las estadísticas de la primera semana («Volver a programar»).

### 4.3 Piezas con fecha escrita en el arte

| Pieza | Texto | Día en que sale | ¿Sirve? |
|---|---|---|---|
| Teaser 1 · El tinto | **NO GRAVITY · FALTAN 2 DÍAS** / «En 2 días sale» (antes 7) | D-2 (mié 24 de febrero), solo WhatsApp | **Rearmar** |
| Reel 1 · Teaser | **NO GRAVITY · FALTAN 2 DÍAS** (toma final y portada; antes 5) | D-2 (mié 24 de febrero) | **Rearmar** |
| Teaser 2 · La hamaca | FALTAN 3 DÍAS (post y estado); «HOY NO me molesten» es la frase del diseño, no una fecha | D-3 (mar 23 de febrero) | Sí |
| Historias de cuenta regresiva · El despegue | MAÑANA. / MAÑANA SALEN las 12. / MAÑANA sale. | D-1 (jue 25 de febrero) | Sí |
| Historias del lanzamiento | HOY. · YA DISPONIBLE | D0 (vie 26 de febrero) | Sí |

**Piezas que hay que rearmar por un texto de fecha (por la expectativa corta), todas sin créditos:**
1. **Reel 1 · Teaser**: en Remotion (`D:\Remotion\toclex\src\campana\`, composición `CampanaNG`), cambiar «NO GRAVITY · FALTAN 5 DÍAS» por «NO GRAVITY · FALTAN 2 DÍAS» en la toma final (10-12 s) y «Faltan 5 días» por «Faltan 2 días» en la portada 4:5. Lo hace `videos-toclex`, y se vuelven a subir el video y la portada a la pieza.
2. **Teaser 1 · El tinto**: en `piezas-fuente/build.py` (página `01-teaser` de teaser-1, línea `micro('NO GRAVITY · FALTAN 7 DÍAS', …)`), cambiar el texto por «NO GRAVITY · FALTAN 2 DÍAS». Se rearma el JPG y se reemplaza en la pieza.
El Teaser 2 («FALTAN 3 DÍAS»), las historias de «MAÑANA» y las de «HOY» quedan igual. Ninguno de los planes B obliga a rearmar nada más.

---

## 5. Qué medir por fase y qué cambiar

| Fase | Qué mirar | Si no funciona |
|---|---|---|
| Expectativa | Alcance, seguidores nuevos, recordatorios activados, **personas que escriben al WhatsApp para que les avisen** (meta orientativa: 30 en la lista de difusión) | Cambiar el teaser por la foto de Sara en el aire (la más llamativa) y probar otro audio en TikTok |
| Lanzamiento | **Visitas y compras en toclex.com** y **mensajes a WhatsApp**; reproducciones y guardados del Reel 2; votos de la encuesta tinto / siesta / golazo | Si hay alcance y no hay clics: fijar la historia CÓMO COMPRAR, poner toclex.com en la primera línea del caption y responder cada comentario con el enlace |
| Facebook | Mensajes de Marketplace y grupos por diseño | Cambiar el grupo que no responde; renovar Marketplace cada semana con otra foto (alternar modelo y camiseta de color) |
| Sostenimiento | Guardados, compartidos y **etiquetas** por diseño; ventas por diseño **y por color**; preguntas repetidas | Más reels para los 3 o 4 que más etiquetan; si un color vende más, ponerlo primero en sus fotos; las preguntas repetidas van a una historia destacada |
| Todo | Ventas por diseño, color, talla y canal (preguntar «¿por dónde nos viste?» y si es para regalo) | Mover el esfuerzo al canal que vende; si muchos compran para regalar, sumar el ángulo regalo en las fechas especiales |

Herramienta: estadísticas de Instagram, TikTok y Facebook, ventas de la tienda, pagos de Wompi y una hoja de pedidos por diseño, color y canal.

---

## 6. Autocrítica antes de entregar

- **¿La idea es memorable, vende y es de esta colección?** «Lo de todos los días, de otro planeta» sale del tema real (lo cotidiano se vuelve cósmico), usa una expresión que aquí todos dicen («de otro planeta» = buenísimo) y no sirve para CS ni para cualquier tienda. Dice qué hay en las camisetas (cosas de todos los días) y qué siente quien la lleva (que lo suyo se ve increíble).
- **¿Pasan la prueba de la calle?** Los textos nombran cosas concretas (tinto, siesta, golazo, patio, rebusque) y la prenda (camiseta, espalda, escudo, colores, tallas). Se quitaron «Acá arriba nada pesa» (póster), «portada de ciencia ficción» (concepto interno) y cualquier promesa de compra antes de D0.
- **¿Hay relleno?** Cada pieza vende o junta contactos. El slide de colores es nuevo frente a CS porque esta colección sí tiene colores y es una razón real de compra. No hay backstage inventado.
- **¿Se puede producir con cero pesos?** Sí: todo sale de fotos, arte, láminas y camisetas de color que ya existen. El único gasto posible (Paso 8) es opcional.
- **¿Se ve como esta colección y no como CS?** Arena y luna en vez de gris piedra y yeso; Unbounded centrada en vez de condensada a la izquierda; mandarina y anillo violeta en vez de cobalto y punto lima; movimiento que flota en vez de golpes.
- **Riesgos:** (1) que los productos se vean como «agotado» en la tienda durante la expectativa (la gente cree que ya se acabaron): ver pregunta 3. (2) Que D0 llegue sin inventario ni bajo pedido: el CTA queda sin destino; D0 se fija cuando la venta esté abierta. (3) Que se cruce con CS: resuelto con 6 semanas entre los dos lanzamientos y sin cruzar la serie de CS, que termina el 10 de febrero.

---

## 7. Pendiente del dueño (negocio)

1. **Aprobar D0 = viernes 26 de febrero de 2027, a las 12:00, con expectativa corta** (o decir otra fecha). Hay que confirmar a más tardar el **lunes 22 de febrero**, un día antes de la primera pieza: cómo se abre la venta (punto 3), que la impresión DTF por color y talla de la primera tanda llega, y quién publica y responde el viernes 26 y ese fin de semana. Si no llega: plan B, viernes 16 de abril (sección 4.1).
2. **Acceso anticipado:** ¿se abre la venta el jueves 25 a las 6:00 p. m. solo para la lista de WhatsApp y quienes compraron CS (por chat, con link de pago de Wompi y sin descuento), y para todos el viernes 26 a las 12:00?
3. **Cómo se abre la venta el día D**: inventario por color y talla, o bajo pedido (y en ese caso, el tiempo de entrega que se puede decir en el chat). Hoy están agotados a propósito.
4. **Mientras estén agotados, ¿se ocultan de la tienda hasta D0?** Si se ven como «agotado», el teaser pierde la sorpresa y parece que ya se vendieron. Recomendación: ocultar la colección y los 12 productos hasta el D-1.
5. **Precio en los textos:** confirmar que los $45.000 se publican en el carrusel Los 12, el catálogo y Marketplace (los demás textos no lo dicen).
6. **Paso 8 opcional:** autorizar o no los 3 clips de modelos en movimiento (≈ 4.600 créditos con promo, ≈ 9.200 sin promo).
7. **Ciudad que aparece en Marketplace** (Sincelejo o Sampués) y si hay envío a otras ciudades (ningún texto lo promete hasta que lo digas).

---

## 8. Cómo se produce (pasos 6 y 7)

- **Imágenes (Paso 6):** en la app, Colección → Campaña → pieza → «Armar con lo que ya hay», con el `style` de este plan. Lo que la app no cubre (slide de colores, historia de colores, portada del lookbook con la imagen principal, estados de WhatsApp) se arma en lote local siguiendo `MANIFIESTO-PIEZAS.md`. Si se arman en local, van en `api/database/seeders/data/toclex/colecciones/no-gravity/campana/<slug-de-la-pieza>/` con su `recursos.json` (título exacto de la pieza), y los carga `ToclexCampanaRecursosSeeder`, que ya incluye NO GRAVITY.
- **Reels (Paso 7):** `videos-toclex` con Remotion (`D:\Remotion\toclex\src\campana\`, una composición `CampanaNG` en `Root.tsx`), sin voz y sin clips de IA. Guiones en `TEXTOS-Y-GUIONES.md`, sección 6. Las letras (Unbounded, Instrument Serif) se cargan en Remotion igual que en la app.
- **En el servidor** (lo corre el dueño cuando se suba): `php artisan db:seed --class=ToclexCampanaSeeder --force` (el plan) y, cuando existan las piezas armadas, `php artisan db:seed --class=ToclexCampanaRecursosSeeder --force`.
