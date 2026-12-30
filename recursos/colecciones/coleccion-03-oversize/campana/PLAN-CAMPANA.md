# Campaña de lanzamiento: MARKED · Collection 03

> Propuesta del director de campaña, 2026-12-30. **No está aprobada**: el dueño decide la fecha, el precio y lo que gasta créditos.
> Fuente de verdad: `design_collections` id 3 (MARKED · Collection 03, camiseta oversize, `photoModelIds` [6,7] = Joel y Keila), sus 7 `design_collection_pieces` (ids 25 a 31) y el manifiesto `api/resources/collections/marked-03/manifest.json`.
> Lo que carga la app: `plan-app-propuesto.json` (en esta carpeta). Dice lo mismo que este plan. Las piezas armadas están en `salida/` con su `recursos.json`.
> **Fase 1 = 0 créditos.** Todo sale de lo que ya existe: fotos de la pareja, arte aprobado, set y fotos de color. La IA (fase 2) va aparte, con cantidades, y no se gasta nada sin un monto autorizado.
> El eslogan sale de Configuración → General → Slogan (`settings.general_settings.slogan`, hoy «Hazlo tuyo»). La constante `BrandIdentityService::SLOGAN` no existe. El motor de las piezas (`piezas-fuente/mk.py`) lo lee de la base al armar. En las piezas va en mayúsculas (**HAZLO TUYO**) y en el hashtag #HazloTuyo. Si cambia, se vuelve a correr `build.py` y se cambia el hashtag.

**Lo que ya está decidido y cómo pesa en el plan**

| Tema | Dato | Qué cambia |
|---|---|---|
| Productos | 7 camisetas oversize unisex, **$50.000 (provisional)**, Negro, Azul Marino, Vinotinto y Blanco, tallas S a XL | Solo 3 textos llevan precio (Las 7, catálogo, Marketplace) y lo hacen con el marcador `[PRECIO]` hasta que el dueño lo confirme. Ninguna imagen lleva precio, así que si cambia no hay que rearmar nada |
| Colores | Los mismos 4 en los 7 diseños (`versiones-y-colores.json`); la blanca lleva la versión clara del arte | Aquí sí se puede decir «en 4 colores» en todo |
| Pareja | **Joel y Keila** (`photo_models` 6 y 7, fijos) | Son los únicos protagonistas. Sus nombres no salen en las piezas públicas |
| Medidas | Talla M: 60 cm de axila a axila y 74 cm de largo; espalda de 32 cm de ancho (`DIRECCION-ARTE.md` §3) | Van en Marketplace y en las respuestas de atención, nunca en las piezas de campaña |
| Fechas | CS el viernes 15-ene-2027 y NG el viernes 26-feb-2027, a las 12:00. La serie de NG termina el 24-mar | MARKED va después: **viernes 16-abr-2027, 12:00** (sección 4) |
| Canales | Instagram, TikTok, página de Facebook (con Marketplace y grupos), WhatsApp y toclex.com, con links de pago de Wompi por chat | Igual que CS y NG |
| Pauta | Cero | Todo orgánico |

---

## 0. Estrategia

**Objetivo.** En orden:
1. **Vender la primera tanda** de las 7 en toclex.com y por WhatsApp, sin pauta.
2. **Abrir la línea oversize.** CS y NG son camisetas básicas con ilustración. MARKED es otra cosa: oversize de calle, con foto y frase. Esto le habla a un público que todavía no le había comprado a TOCLEX.
3. **Juntar comunidad.** Esta colección se presta para etiquetar a alguien (a los de siempre, al que va a su ritmo, al que cumple su palabra), y eso da alcance gratis.

**Público.** Gente de 18 a 35 años de Sincelejo, Sampués y la costa que se viste oversize, sale de noche con su gente, ve ropa en Instagram y TikTok y compra por chat. Quiere una camiseta grande que diga algo de quien la lleva sin gritarlo. **Persona de referencia:** un muchacho de 22 años de Sincelejo que sale los viernes con los mismos amigos de siempre, se viste oversize y negro y compra por WhatsApp cuando algo le queda bien en la foto. Segundo público: **quien regala** a su amigo, a su pareja o a su mamá (mayo).

**La verdad de la colección** (lo que solo ella tiene):
- **Cada camiseta es una escena de la calle de noche** (un paradero, una intersección vacía, una esquina con poste, una azotea), pasada a puntos violeta y hueso.
- **Una mano la marca con marcador lima**: un círculo que gotea, una corona, una flecha, una X. Lo marcado es lo que importa: lo propio, lo elegido, lo que se queda.
- **Foto en la espalda, frase adelante** (abajo a la izquierda) y una lunita escondida en cada una.
- **Oversize, unisex, hechas en Sucre.** Es la primera oversize de la marca.

**Idea central: «MARCA LO TUYO.»**
Es lo mismo que hace el arte: una mano marca lo que es suyo en medio de la calle. Y es lo mismo que pide la marca (HAZLO TUYO), dicho con el verbo de esta colección. «Marca» se entiende de dos maneras, las dos buenas: señalar lo tuyo y llevar una marca. Se puede fotografiar y filmar: en todas las piezas una mano marca a pulso, en lima, el número, la palabra o el lugar. Y se escribe en cada diseño con «tu…»: tu estilo, tu ritmo, tu gente, tu brillo, tu paso, tu calma, tu palabra.
- **Frase de campaña:** Marca lo tuyo.
- **Cuando hay que decir qué es:** 7 camisetas oversize con escenas de la calle de noche, marcadas a mano.
- **Pregunta para conversar:** ¿Cuál marcas tú? / ¿Qué marcas tú: tu ritmo, tu gente o tu palabra?
- **Cierre fijo:** MARKED · TOCLEX · HAZLO TUYO
- **Alternativas descartadas:**
  - «Lo que importa, se marca»: está bien dicha, pero suena a póster y no pide nada.
  - «No nací para ser copia»: es muy buena, pero es la frase de un solo diseño (01). Se queda como gancho de ese diseño.
  - «Personalizar es una forma de ver el mundo»: es el concepto interno y no se entiende en 3 segundos.
  - «7 diseños, uno es tuyo»: genérica, serviría para cualquier colección.
  - «La calle es nuestra»: choca con la calma de la colección y suena a pandilla.
- **Regla de redacción de esta campaña:** se habla de la camiseta (espalda, frase adelante, oversize, colores) y de lo que marca de quien la lleva. Las palabras «trama», «semitono», «intervención» y «DTF» se quedan en el taller. En WhatsApp, Marketplace, la tarjeta y los botones no va la idea, solo la camiseta.

**Los 7 diseños en la campaña** (los títulos de las espaldas mandan; la escena se describe como está en el **arte aprobado**)

| # | Diseño | Frase del frente | Lo que marca (palabra del Reel 2 y titular de la serie) | Escena (línea de detalle) |
|---|---|---|---|---|
| 01 | PIEZA ÚNICA | No nací para ser copia | TU ESTILO | Un paradero lleno de gente igual y uno solo marcado con corona y llamas |
| 02 | A MI RITMO | Nadie me apura | TU RITMO | Las 3 a. m., la intersección vacía y alguien que la cruza a su tiempo, en un círculo |
| 03 | LOS DE SIEMPRE | Los mismos de la foto | TU GENTE | Cinco amigos abrazados en la esquina, con corona; los que llegan para la foto, tachados |
| 04 | SIN RUIDO | Una de cien | TU BRILLO | Veinte estrellas tachadas en el piso de la calle y una sola con corona |
| 05 | SIN MIEDO | El miedo se quedó atrás | TU PASO | Alguien sigue caminando y su sombra se queda atrás, encerrada |
| 06 | EN PAZ | De lo que se fue, algo nace | TU CALMA | Un papel quemado y, de la ceniza, un brote |
| 07 | LA PROMESA | Que no falte nada | TU PALABRA | Dos meñiques enganchados bajo el poste, uno grande y uno pequeño, con nudo y corona |

Nota: la ficha de SIN RUIDO (`FICHAS-7-DISENOS.md`) habla de una mesa de taller, pero **el arte aprobado es una calle con las estrellas en el piso**. Manda el arte, y todos los textos lo describen así.

**Ruta de compra (desde D0, igual en todas las piezas).**
1. **toclex.com**: enlace en el perfil de Instagram y TikTok, botón de la página de Facebook, sticker de enlace en historias y primera respuesta a cada comentario.
2. **WhatsApp**: catálogo; allí se resuelven la talla y el color y se cierra con el link de pago de Wompi.
Frase base: *Ya disponible en toclex.com. ¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.*

**Antes de D0:** nada se promete como compra. El llamado es activar las notificaciones y escribir por WhatsApp para que les avisemos. Cada contacto entra a la lista de difusión «MARKED».

**Cómo crecer sin pauta**
- Reels nativos en las tres redes, con el audio en tendencia elegido en la app al publicar.
- **Etiquetar es natural aquí:** LOS DE SIEMPRE pide etiquetar al grupo, A MI RITMO al que nunca se apura y LA PROMESA a quien te cumplió. Por eso la serie abre con LOS DE SIEMPRE.
- **La esquina es de aquí:** invitar sin pago a 3 a 5 cuentas de Sincelejo que vivan de noche y de calle (una barbería, un spot de comida de noche, un grupo de baile o de skate, un fotógrafo de calle) a una colaboración de Instagram con LOS DE SIEMPRE o PIEZA ÚNICA.
- Responder todo en la primera hora, estados de WhatsApp todos los días, Marketplace renovado cada sábado y fotos de los primeros compradores.

---

## 1. Inventario: lo que ya existe y sirve (0 créditos)

| Recurso | Dónde está | Formato | Uso |
|---|---|---|---|
| Set de la colección: esquina con poste y cortina, y calle mojada | `recursos/.../coleccion-03-oversize/set/set-esquina-2k.jpg`, `set-calle-mojada-2k.jpg`; `sceneImage` | 1817×2272 | Fondo de placas, historias y cierres de reels (pasado a trama) |
| Imagen principal 4:5 (la pareja de espaldas con PIEZA ÚNICA) | `api/database/seeders/data/toclex/colecciones/marked/imagen-principal-4x5.jpg`; `coverImageMobile` | 1224×1530 | Portada en el celular y Reel 2 |
| **Imagen principal 16:9** | No existe (`coverImage` = NULL) | — | Provisional sin IA en `salida/`; la definitiva es fase 2 |
| 14 fotos con la pareja (espalda y frente de los 7) | `data/.../marked/NN-modelo-{espalda,frente}.jpg` | 1817×2272 (4:5) | Las 7, lookbook, serie por diseño |
| Las mismas en 9:16 | `recursos/.../fotos-pareja/NN-slug/{01-principal,02-espalda}-9x16.jpg` | 1278×2272 | Historias y reels |
| Acercamientos con la pareja | `data/.../marked/productos/NN-modelo-{espalda,frente}-zoom.jpg` | 1080×1350 | Slide del frente, colores, catálogo, Marketplace |
| Camisetas de color (azul marino, vinotinto, blanco; espalda y frente) | `data/.../marked/productos/NN-<color>-{espalda,frente}.jpg` | 1000×1250 | Slide de colores, catálogo, Reel 2 |
| Arte aprobado DTF (espalda y frente, oscura y clara) | `recursos/.../final/dtf-final/NN-slug/*.png` | PNG RGBA 300 ppp | Recortes de la escena (teasers, detalle, reels) |
| Láminas en 4 colores | `recursos/.../final/NN-*-lamina-4-colores-v3.jpg` | 2509×4920 | «De la foto a la camiseta» |
| Foto de la prenda (lámina con logo) | `data/.../marked/NN-prenda.jpg` (`mockupImage`) | 1800×3530 | Fotos de la tienda (no hace falta en campaña) |
| Escena de prueba del piloto | `recursos/.../piloto-los-de-siempre/foto-base-nb3.jpg` | 1024×1024 | Slide 1 de «De la foto a la camiseta» |
| Logos oficiales | `web/public/brand/v2/toclex-logo-light.png` | PNG | Firma de todas las piezas (no se redibujan) |

No hay video de la sesión ni backstage real. No se finge un detrás de cámaras: en su lugar va «De la foto a la camiseta», que es verdad.

---

## 2. Sistema visual de campaña: «la mano que marca»

Cada pieza tiene que parecer de la misma noche y no confundirse nunca con CS (gris piedra, mármol, cobalto, punto lima, a la izquierda) ni con NG (arena, luna, todo flota, anillo violeta, centrado).

- **Fondo:** siempre la noche de la colección (la esquina con poste y cortinas, la calle mojada) o las fotos de la pareja. No van fondos planos ni de stock.
- **La trama:** el texto se apoya en una banda de **puntos de noche** que se deshace hacia la foto, igual que el estampado se deshace en la tela (punto redondo a 45°). Cuando el fondo es el set vacío, toda la noche va pasada a trama. Sin degradados lisos ni viñeta.
- **La mano:** son trazos de **marcador lima #B7E33A** hechos a pulso (`mk.Mano`): un círculo que no cierra igual y gotea, una flecha, una corona, un subrayado, una X. Marcan el número, la palabra o el lugar (el charco de luz de la esquina). **Nunca cruzan el estampado ni la cara.**
- **Letra:** el titular va en **Anton** en mayúsculas, hueso #EEE8DC con **sombra violeta #AA72FF desplazada**, que es la misma letra de las espaldas. El acento va en **Permanent Marker** lima, girado unos 4°, como escrito encima. El microtexto va en Archivo, en mayúsculas espaciadas, con la **barra violeta** delante.
- **Firma:** la barra violeta (un tachón). Ni punto (CS) ni anillo (NG).
- **Alineación:** a la izquierda, como la frase del frente de las camisetas.
- **Número del diseño:** escrito a mano en lima y encerrado en un círculo, arriba a la izquierda. En la prenda nunca va.
- **Proporción:** la pareja va a sangre y la prenda llena del 75 al 90 % del ancho. Los recortes de arte van al 84 % del ancho. Los colores van en grupo y se tocan (la pareja de negro grande y los otros 3 en columna). El piso nunca es una franja muerta.
- **Logo:** el logo oficial claro, abajo a la derecha (46 px de alto en 1080 de ancho), con el eslogan debajo.
- **Movimiento (reels):** la marca **se dibuja sola** (un trazo de 0,4 s) y la cámara **empuja despacio** hacia el estampado (3 a 5 %), con cortes secos al compás. Nada flota ni golpea.
- **Zonas seguras 9:16:** libres los 250 px de arriba, los 340 px de abajo y los 120 px de la derecha.
- **Prohibido:** «eleva tu estilo», «descubre», «más que una prenda», «icónico», emojis de fuego, neón falso, grafiti de stock, gente que no sea la pareja (salvo clientes reales) y precios en las imágenes.

**Estilo para la app** (`style` del JSON, para «Armar con lo que ya hay»)

| Campo | MARKED | NO GRAVITY | CONSTRUCTED SPIRITS |
|---|---|---|---|
| headingFont | **Anton** | Unbounded | Barlow Condensed |
| accentFont | **Permanent Marker** | Instrument Serif | Source Serif 4 |
| headingCase | upper | upper | upper |
| paper | **#15121C** (noche) | #D8C3A5 | #B8B1A7 |
| ink | **#EEE8DC** (hueso) | #231C18 | #1E1E1E |
| accent | **#B7E33A** (lima del marcador) | #A63A12 | #3A62F0 |
| mark | **#AA72FF** (violeta) | #6B4EF0 | #ACCF4D |
| panel | **#0E0C12** | #17132B | #141414 |
| markShape | **bar** | ring | dot |
| background | set | set | set |
| align | left | center | left |

Contraste: hueso sobre noche 15:1; lima sobre noche 12:1; violeta sobre noche 5,6:1 (solo en la firma y la sombra). Es la primera colección **oscura**: las otras dos son de papel claro. Ojo: el lima del acento se parece al `mark` de CS (#ACCF4D), pero cumple otro papel (en CS es un punto chiquito, aquí es la letra a mano) y es el color propio de esta colección. Ver «Lo que cuestiono», punto 7.

---

## 3. Piezas (16): fase 1 a 0 créditos

| # | Pieza (título exacto) | Fase · día | Formato | Canales | Recurso | Quién | Estado |
|---|---|---|---|---|---|---|---|
| 1 | **Teaser 1 · Todos iguales** | Expectativa · D-3 | 4:5 + estado 9:16 | IG, FB, WhatsApp | Escena de 01 sin título sobre la calle en trama | Lote local | **Hecha** (2) |
| 2 | **Reel 1 · Teaser** (12 s) | Expectativa · D-2 | 9:16 | IG, TikTok, FB, WhatsApp | Set + recortes de 01, 02, 03 + espalda de 01 | `videos-toclex` (Remotion) | Guion listo |
| 3 | **Historias de cuenta regresiva · La esquina** | Expectativa · D-1 | 9:16 ×3 + estado | IG, FB, WhatsApp | La esquina con el círculo lima, recortes de 03, 02, 05 | Lote local | **Hecha** (4) |
| 4 | **Portada web de la colección** | Lanzamiento · D0 | 16:9 + 4:5 | Web | 4:5 que ya existe + díptico 16:9 provisional | Lote local; definitiva fase 2 (`fotografo-toclex`) | **Provisional** (2) |
| 5 | **Reel 2 · Lanzamiento** (22 s) | Lanzamiento · D0 | 9:16 | IG, TikTok, FB | 7 espaldas 9:16 + frentes + colores | `videos-toclex` | Guion listo |
| 6 | **Historias del lanzamiento** | Lanzamiento · D0 | 9:16 ×5 | IG, FB, WhatsApp | Fotos 9:16 de 01, 03, 07 + colores + CÓMO PEDIR | Lote local | **Hecha** (5) |
| 7 | **Carrusel Las 7** | Lanzamiento · D0 | 4:5, 9 slides | IG, FB | Portada + 7 espaldas + cierre con colores | Lote local | **Hecha** (9) |
| 8 | **Catálogo de WhatsApp** | Lanzamiento · D0 | 1:1 ×7 | WhatsApp | Ficha: espalda con la pareja + 4 colores | Lote local; el dueño sube | **Hecha** (7) |
| 9 | **Lookbook de la sesión** | Lanzamiento · D+1 | 4:5, portada + 12 | IG, FB, Web | Portada + 12 fotos en orden | Lote local | **Hecha** (13) |
| 10 | **Marketplace y grupos de Facebook** | Lanzamiento · D+1 (renueva cada sábado) | 1:1 / 4:5 | FB | Ficha + acercamientos + 1 color | El dueño publica; textos listos | Textos listos |
| 11 | **Reel 3 · ¿Cuál marcas tú?** (15 s) | Lanzamiento · D+2 | 9:16 | IG, TikTok, FB | 7 espaldas + círculo que salta | `videos-toclex` | Guion listo |
| 12 | **Carrusel por diseño (plantilla x7)** | Sostenimiento · desde D+3 | 4:5, 4 slides ×7 | IG, FB | Espalda, detalle, frente, colores | Lote local | **Hecha** (28) |
| 13 | **Reel 4 · Una historia (plantilla x7)** (10 s) | Sostenimiento · desde D+4 | 9:16 ×7 | IG, TikTok, FB | Detalle + espalda + frente + colores | `videos-toclex` | Guion listo |
| 14 | **De la foto a la camiseta** | Sostenimiento · D+7 | 4:5, 5 slides | IG, FB | Escena de prueba → puntos → marca → 4 colores → puesta (03) | Lote local | **Hecha** (5) |
| 15 | **Los primeros en llevarla** | Sostenimiento · D+11 | 9:16, 4:5, tarjeta | IG, FB, WhatsApp, TikTok | Fotos reales de clientes, con permiso | `community-toclex` + el dueño | Textos listos |
| 16 | **La promesa · Día de la Madre** | Sostenimiento · D+20 | 4:5 + 9:16 | IG, FB, WhatsApp | Slides de 07 ya hechas | Se reusa (0 piezas nuevas) | Textos listos |

**Total fase 1: 0 créditos.** Hay 75 imágenes armadas en local y 10 videos por montar en Remotion (Reel 1, 2 y 3, y los 7 del Reel 4), sin voz ni clips de IA.

**Lo que se quitó por relleno:** un «Teaser 2» (con 3 días de expectativa, el Reel 1 y las historias ya cubren la intriga) y una slide de «la luna escondida». La luna es un detalle bonito para quien ya compró: va en «Los primeros en llevarla» como pregunta («¿Ya encontraste la luna de la tuya?»), no como pieza.

### Fase 2: con IA (aparte, nada sin un monto autorizado)

| Qué | Cantidad | Para qué | Quién | Cuota estimada |
|---|---|---|---|---|
| **Portada web 16:9 definitiva** | **1 imagen final** (Nano Banana 3, 4K), antes **1 o 2 pruebas baratas** (gpt-image-2, 1K, calidad baja) | Que el inicio de toclex.com tenga una foto ancha de verdad: la pareja en la esquina, con aire a los lados para el nombre y el botón. La IA hace la escena con **camisetas lisas**, y el estampado se pone en local con el editor de tela, como en las fotos. Así el arte no se deforma | `fotografo-toclex` | ≈ **687 créditos** la final, a **precio completo** (el descuento de imágenes del MCP se acabó el 29-dic: `image_left` = 0), más las pruebas. La cifra exacta sale con `estimate_only` antes de generar |
| **Clips de la pareja en movimiento** (opcional) | **3 clips de 3 s, de frente** (Kling deforma el estampado de espalda después de unos 2 s) | Apertura del Reel 2 y cierre del Reel 1: Keila y Joel caminando hacia la cámara (05), la risa contra la cortina (06) y Joel con los brazos cruzados (01) | `estudio-video-toclex` | ≈ **9.200 créditos** a precio completo, o ≈ **4.600** si queda descuento de video (`video_left` en `mcp_promotion`; hay que mirarlo al cotizar) |

**Recomendación:** si se autoriza algo, que sea **solo la portada 16:9**. Los clips no cambian las ventas de una marca con pocos seguidores, y los reels de la fase 1 se sostienen con las fotos.

---

## 4. Fecha y calendario de lanzamiento

**Propuesta: D0 = viernes 16 de abril de 2027.** La primera publicación de cada día sale a las **12:00 (hora de Colombia)**, y la app deja 3 horas entre las publicaciones del mismo día. Los festivos de 2027 los revisé en date.nager.at: **no hay ninguno entre D-7 (9 de abril) y D+14 (30 de abril)**. El sábado 1 de mayo (D+15) es festivo pero cae en sábado, así que no hay puente.

### 4.1 Cómo se eligió

Lo que manda: CS sale el 15 de enero, NG el 26 de febrero, y **la serie de NG termina el miércoles 24 de marzo**. La Semana Santa va del 21 al 28 de marzo (Jueves y Viernes Santo, 25 y 26). Entre lanzamientos tiene que haber al menos dos semanas.

| Fecha (D0) | A favor | En contra (abogado del diablo) |
|---|---|---|
| Viernes 9 de abril | Es la primera fecha limpia después de Semana Santa: hay 16 días desde el fin de la serie de NG | **No es día de pago.** La plata del 31 de marzo se fue en Semana Santa, y la gente vuelve de viaje con el bolsillo flaco. La expectativa (6 al 8) cae en la semana del regreso, cuando la gente está en otra cosa. Tampoco deja tiempo para leer los números de NG ni para imprimir |
| **Viernes 16 de abril** | **Es el día después de la quincena** (el 15 es jueves y el pago llega jueves o viernes). Hay 3 semanas de pausa desde la serie de NG, que sirven para descansar la audiencia, entregar los pedidos de NG e imprimir. No hay festivos ni puentes en todo el ciclo. Abril empieza la temporada de lluvias en la costa, y la colección ya vive en el asfalto mojado. El ritmo de la marca queda parejo: 6 semanas entre CS y NG, 7 entre NG y MARKED. El Día de la Madre (domingo 9 de mayo) cae justo después de la serie y deja un empujón natural para LA PROMESA | **Es el plan B de NG** (si NG se atrasa, se va al 16 de abril). Las dos no pueden salir el mismo día: ver el plan B. La serie termina el domingo 2 de mayo, un fin de semana con festivo el sábado |
| Viernes 30 de abril | Quincena de fin de mes | El sábado 1 de mayo es festivo y la gente sale. D+9 es el Día de la Madre, cuando el feed se llena de mensajes de marca y la plata del regalo se va para mamá. Dentro de la serie cae además el puente de la Ascensión (lunes 10 de mayo). La serie se pierde en la temporada más ruidosa del comercio |
| Viernes 14 de mayo | Quincena (el 15 es sábado y el pago llega el viernes). Ya pasó el Día de la Madre | La expectativa arranca el martes 11, después del puente de la Ascensión (la gente vuelve tarde a las redes). Quedan 11 semanas sin lanzamiento, demasiadas para una marca que necesita ritmo. Y se pierde el Día de la Madre para LA PROMESA |

**Por qué ganó el 16 de abril:** es la única fecha que junta quincena, cero festivos en el ciclo, pausa suficiente después de NG y un empujón comercial al final (el Día de la Madre), sin meterse en él.

**Abogado del diablo contra el 16 de abril, otra vez:**
- *«Si NG se corre a su plan B, las dos chocan.»* Entonces MARKED pasa al **viernes 14 de mayo** (plan B de abajo). Cae el mismo día de la semana, así que no se rehace ninguna pieza. Se decide a más tardar el 11 de febrero, cuando se sepa si NG sale el 26 de febrero.
- *«Abril es mitad de semestre y la gente está en parciales.»* El público también trabaja, y el viernes de quincena sale igual. La hora de las 12:00 pega con el almuerzo.
- *«El domingo 18 (D+2) puede ser flojo.»* Ese día sale el Reel 3, que es un juego de comentarios: va bien con un domingo en el celular.

**Plan B**
- **Si MARKED se atrasa (o NG ocupa el 16 de abril):** **viernes 14 de mayo de 2027**. Es quincena; la serie (17 al 30 de mayo) termina antes del puente de Corpus (lunes 31). La pieza 16 (Día de la Madre) sale del plan. Ninguna otra se rehace.
- **Si todo está listo antes:** no se adelanta. El 9 de abril pierde la quincena y no deja tiempo para cerrar NG. Esa semana se usa para la ronda personal de WhatsApp.

**Cuándo darle «Programar en redes»:** como tarde, el **martes 13 de abril antes de las 12:00**. Lo recomendado es el **lunes 12 de abril**, junto con la confirmación de cómo se abre la venta.

### 4.2 Los días reales (D-7 a D+16)

| Fecha | Día | D | Qué sale (hora de Colombia) | Canales | Por qué ese día |
|---|---|---|---|---|---|
| 09-abr | viernes | D-7 | Nada publicado. Se confirman la impresión por color y talla y los productos en la tienda | — | Es la última semana para tener la tanda |
| 12-abr | lunes | D-4 | **Programar en redes** y armar la lista de difusión «MARKED» con los contactos de CS y NG | App · WhatsApp | Lunes tranquilo, sin festivo |
| 13-abr | martes | D-3 | **Teaser 1 · Todos iguales** (12:00) + estado · **Ronda personal**: mensaje uno por uno a quienes compraron CS y NG | IG, FB, WhatsApp | Abre una expectativa corta (3 días, como NG) |
| 14-abr | miércoles | D-2 | **Reel 1 · Teaser** (12:00), también como estado de WhatsApp (a mano) | IG, TikTok, FB, WhatsApp | El reel llega a gente que no te sigue y tiene 2 días para rodar. Dice «FALTAN 2 DÍAS» |
| 15-abr | jueves | D-1 | **Historias de cuenta regresiva · La esquina** (12:00) + estado «mañana». Mostrar la colección en la tienda. **6:00 p. m.: acceso anticipado** por WhatsApp (si el dueño lo aprueba) | IG, FB, WhatsApp · Web | Es la quincena: los de casa piden primero, con la plata en la mano |
| **16-abr** | **viernes** | **D0** | Portada visible (a mano) · Catálogo + mensaje a la lista (12:05) · **Reel 2 (12:00)** · Historias del lanzamiento (15:00) · **Carrusel Las 7 (18:00)** | Web · WhatsApp · IG, FB, TikTok · IG, FB, WhatsApp · IG, FB | Día después del pago. El reel sale al almuerzo, CÓMO PEDIR en la tarde y el carrusel grande en la noche |
| 17-abr | sábado | D+1 | **Lookbook** (12:00) · **Marketplace y grupos** (a mano) | IG, FB, Web · FB | El sábado es el día en que más se busca ropa en Marketplace |
| 18-abr | domingo | D+2 | **Reel 3 · ¿Cuál marcas tú?** (12:00) | IG, TikTok, FB | Juego de comentarios para el domingo |
| 19-abr | lunes | D+3 | **Carrusel por diseño 1/7: LOS DE SIEMPRE** (12:00) | IG, FB | Arranca la serie con el que más se etiqueta (lunes de volver a ver a los de siempre) |
| 20-abr | martes | D+4 | **Reel 4 · 1/7: LOS DE SIEMPRE** (12:00) | IG, TikTok, FB | Se alterna con el carrusel: una publicación al día |
| 21-abr | miércoles | D+5 | Carrusel 2/7: PIEZA ÚNICA | IG, FB | — |
| 22-abr | jueves | D+6 | Reel 4 · 2/7: PIEZA ÚNICA | IG, TikTok, FB | — |
| 23-abr | viernes | D+7 | Carrusel 3/7: LA PROMESA (12:00) · **De la foto a la camiseta** (15:00) | IG, FB | Una semana después: cuando baja la emoción, se cuenta cómo se hizo |
| 24-abr | sábado | D+8 | Reel 4 · 3/7: LA PROMESA · Marketplace renovado (a mano) | IG, TikTok, FB · FB | Renovación semanal |
| 25-abr | domingo | D+9 | Carrusel 4/7: A MI RITMO | IG, FB | «Nadie me apura» en domingo |
| 26-abr | lunes | D+10 | Reel 4 · 4/7: A MI RITMO | IG, TikTok, FB | — |
| 27-abr | martes | D+11 | Carrusel 5/7: SIN MIEDO (12:00) · **Los primeros en llevarla** (15:00) | IG, FB · IG, FB, WhatsApp, TikTok | Ya se entregaron los pedidos de la primera semana |
| 28-abr | miércoles | D+12 | Reel 4 · 5/7: SIN MIEDO | IG, TikTok, FB | — |
| 29-abr | jueves | D+13 | Carrusel 6/7: SIN RUIDO | IG, FB | — |
| 30-abr | viernes | D+14 | Reel 4 · 6/7: SIN RUIDO · **Catálogo otra vez en estados** (a mano) | IG, TikTok, FB · WhatsApp | Quincena de fin de mes: recordatorio, sin inventar ofertas |
| 01-may | sábado | D+15 | Carrusel 7/7: EN PAZ · Marketplace renovado | IG, FB · FB | Festivo en sábado (sin puente); EN PAZ le va a un día de descanso |
| 02-may | domingo | D+16 | Reel 4 · 7/7: EN PAZ | IG, TikTok, FB | Cierra la serie |
| 06-may | jueves | D+20 | **La promesa · Día de la Madre** (12:00) | IG, FB, WhatsApp | Tres días antes del domingo 9: alcanza para pedir por chat |
| 14-may | viernes | D+28 | Catálogo en estados (a mano) | WhatsApp | Quincena de mayo |

Todos los días desde D0 van estados de WhatsApp con el diseño del día y la ruta de compra, y se responden los comentarios y los mensajes. TikTok y WhatsApp los sube a mano la persona de la tienda, el mismo día.

**La app y la serie:** el programador agrupa las imágenes por diseño y publica uno cada dos días, en el orden de `recursos.json` (03, 01, 07, 02, 05, 04, 06). En el JSON el calendario lleva una fila por canal y por pieza (41 filas), y cada pieza sale en todos los canales de su `channels`.

### 4.3 Piezas con fecha escrita en el arte

| Pieza | Texto | Día en que sale | ¿Sirve? |
|---|---|---|---|
| Teaser 1 · Todos iguales | MARKED · FALTAN 3 DÍAS | D-3 (martes 13) | Sí |
| Reel 1 · Teaser | MARKED · FALTAN 2 DÍAS | D-2 (miércoles 14) | Sí (va así en el guion) |
| Historias de cuenta regresiva | MAÑANA. / MAÑANA SALEN las 7. / MAÑANA sale. | D-1 (jueves 15) | Sí |
| Historias del lanzamiento | HOY SALE MARKED. · YA DISPONIBLE | D0 (viernes 16) | Sí |
| Caption del Teaser 1 | «El viernes sale MARKED» | D-3 | Sí (el plan B también cae en viernes) |

**Piezas que hay que rehacer por un texto de fecha: ninguna**, ni con el plan B.

---

## 5. Textos listos para copiar

### 5.1 Titular, descripción y botón
- **Titular:** Marca lo tuyo.
- **Descripción corta:** MARKED es la nueva colección de TOCLEX: 7 camisetas oversize con escenas de la calle de noche marcadas a mano en verde lima. Cada una marca algo tuyo: tu estilo, tu ritmo, tu gente, tu brillo, tu paso, tu calma y tu palabra. Foto en la espalda, frase adelante. Unisex, tallas S a XL, en negro, azul marino, vinotinto y blanco. Hechas en Sucre.
- **Botones:** Ver las 7 camisetas · Pedir por WhatsApp · Comprar en toclex.com
- **Hashtags:** #TOCLEX #HazloTuyo #Marked #StreetwearColombia #Sincelejo #Oversize (3 a 5 por post)

### 5.2 Expectativa

**D-3 · Teaser 1 · Todos iguales (IG, FB)**
> Todos iguales. Menos uno.
> El viernes sale MARKED, la nueva colección de TOCLEX: 7 camisetas oversize con escenas de la calle de noche, marcadas a mano en verde lima. Faltan 3 días.
> Escríbenos por WhatsApp y te avisamos primero.
> #TOCLEX #HazloTuyo #Marked

**D-3 · Estado de WhatsApp:** En 3 días sale MARKED, la nueva colección de TOCLEX. ¿Quieres verla antes? Respóndeme este estado y te aviso.

**D-3 · Ronda personal (a quienes compraron CS o NG, uno por uno):** ¡Hola, [nombre]! ¿Cómo te ha ido con tu camiseta de TOCLEX? El viernes sacamos MARKED, nuestra primera colección oversize. Si quieres, el jueves en la tarde te la muestro antes que a nadie.

**D-2 · Reel 1 (IG, TikTok, FB)**
> Todos iguales. Menos uno.
> En 2 días sale MARKED: 7 camisetas oversize de TOCLEX, cada una con una escena de calle marcada a mano. Hechas en Sucre.
> Activa las notificaciones o escríbenos por WhatsApp y te avisamos.
> #TOCLEX #HazloTuyo #Marked

**D-1 · Historias:** 1) MAÑANA. / sale MARKED. + sticker de cuenta regresiva «Sale MARKED» · 2) MAÑANA SALEN / las 7. · 3) ¿QUÉ MARCAS TÚ? + encuesta «Tu ritmo / Tu gente / Tu palabra».
**D-1 · Estado:** Mañana a las 12 sale MARKED: 7 camisetas oversize de TOCLEX. Respóndeme y te mando las 7 apenas salgan.
**D-1 · Acceso anticipado (6:00 p. m., si se aprueba):** ¡Hola! Mañana sale MARKED y a ti te la mostramos primero. Te dejo las 7 camisetas. Si alguna es tuya, dime color y talla y te mando el link de pago desde ya.

### 5.3 Lanzamiento

**D0 · Reel 2 (IG, TikTok, FB)**
> Marca lo tuyo.
> Ya salió MARKED, la nueva colección de TOCLEX: 7 camisetas oversize con escenas de la calle de noche marcadas a mano. Tu estilo, tu ritmo, tu gente, tu palabra: cada una marca algo tuyo. Foto en la espalda, frase adelante. Hechas en Sucre.
> Pídela en toclex.com (enlace en el perfil) o escríbenos por WhatsApp.
> #TOCLEX #HazloTuyo #Marked #StreetwearColombia #Sincelejo

**D0 · Carrusel Las 7 (IG, FB)**
> ¿Cuál marcas tú?
> 01 Pieza única · 02 A mi ritmo · 03 Los de siempre · 04 Sin ruido · 05 Sin miedo · 06 En paz · 07 La promesa.
> Camiseta oversize unisex, foto en la espalda y frase adelante. [PRECIO], tallas S a XL, en negro, azul marino, vinotinto y blanco. Comenta el número de la tuya.
> Ya disponible en toclex.com o por WhatsApp.
> #TOCLEX #HazloTuyo #Marked

**D0 · Historias:** HOY SALE / MARKED. · ETIQUETA A / los de siempre. (sticker de mención) · PARA QUIEN / cumple su palabra. · EN 4 COLORES / y de S a XL. · CÓMO PEDIR (sticker de enlace a toclex.com).
**D0 · Estado de WhatsApp:** Ya salió MARKED, la nueva colección de TOCLEX. Dime cuál te gustó y te mando colores, tallas y el link de pago.
**D0 · Mensaje a la lista (12:05):** ¡Hola! Ya salió MARKED, la nueva colección de TOCLEX: 7 camisetas oversize. Te dejo el catálogo. Dime cuál te gustó, en qué color y talla, y te mando el link de pago.

**Catálogo de WhatsApp (descripción de cada producto):** [NOMBRE] · camiseta oversize unisex TOCLEX. En la espalda, [escena de la tabla de la sección 0]. Adelante, la frase «[FRASE]». Negro, azul marino, vinotinto y blanco. Tallas S a XL. [PRECIO]. Escríbenos y te mandamos el link de pago.

**D+1 · Lookbook (IG, FB)**
> De noche, en la esquina.
> Así se llevan las 7 de MARKED: oversize, foto en la espalda y frase adelante. Las fotos son de nuestra sesión en la calle.
> Guarda la que te guste y pídela en toclex.com o por WhatsApp.
> #TOCLEX #HazloTuyo #Marked #Oversize

**D+1 · Marketplace (una publicación por diseño)**
- Título: Camiseta oversize [NOMBRE] TOCLEX · negro, azul marino, vinotinto y blanco
- Descripción: Camiseta oversize unisex de TOCLEX, colección MARKED. Espalda: [escena], estampado de 32 cm de ancho. Frente: la frase «[FRASE]». Tallas S a XL (la M mide 60 cm de axila a axila y 74 cm de largo). [PRECIO]. [CIUDAD]. Escríbeme por aquí o por WhatsApp y te mando el link de pago.

**D+2 · Reel 3**
> ¿Cuál marcas tú? Comenta el número.
> 01 Pieza única · 02 A mi ritmo · 03 Los de siempre · 04 Sin ruido · 05 Sin miedo · 06 En paz · 07 La promesa. Las 7 están en toclex.com.
> #TOCLEX #HazloTuyo #Marked

### 5.4 Sostenimiento: un caption por diseño (carrusel y reel de la serie)

Todos cierran con: *Pídela en toclex.com (enlace en el perfil) o escríbenos por WhatsApp.* + #TOCLEX #HazloTuyo #Marked #StreetwearColombia #Sincelejo

- **03 LOS DE SIEMPRE:** Etiqueta a los de siempre. / LOS DE SIEMPRE: cinco amigos abrazados en la esquina, cada uno con su corona, y los que solo aparecen para la foto, tachados. Adelante, «Los mismos de la foto». Camiseta oversize de TOCLEX, hecha en Sucre.
- **01 PIEZA ÚNICA:** No naciste para ser copia. / PIEZA ÚNICA: en la espalda, un paradero lleno de gente igual y uno solo marcado con corona y llamas. Adelante, la frase «No nací para ser copia». Camiseta oversize de TOCLEX, hecha en Sucre.
- **07 LA PROMESA:** Que no falte nada. / LA PROMESA: dos meñiques enganchados bajo el poste de la esquina, uno grande y uno pequeño, con un nudo y una corona. Para quien cumple su palabra. Camiseta oversize de TOCLEX, hecha en Sucre. Etiqueta a quien te la cumplió.
- **02 A MI RITMO:** Nadie te apura. / A MI RITMO: las 3 de la mañana, la calle vacía y alguien que la cruza a su tiempo, encerrado en un círculo de marcador. Adelante, «Nadie me apura». Camiseta oversize en negro, azul marino, vinotinto y blanco. Etiqueta a quien va a su paso y nadie lo cambia.
- **05 SIN MIEDO:** El miedo se quedó atrás. / SIN MIEDO: alguien sigue caminando de noche y su sombra se queda atrás, encerrada en un círculo lima. Adelante, «El miedo se quedó atrás». Para quien ya dio el paso. Camiseta oversize de TOCLEX, hecha en Sucre.
- **04 SIN RUIDO:** Una de cien. / SIN RUIDO: veinte estrellas tachadas en el piso de la calle y una sola con corona. Para quien brilla sin hacer bulla. Adelante, «Una de cien». Camiseta oversize en 4 colores.
- **06 EN PAZ:** De lo que se fue, algo nace. / EN PAZ: un papel quemado en el piso y, de la ceniza, un brote verde. Para cerrar un ciclo con calma. Adelante, la frase completa. Camiseta oversize en 4 colores.

**D+7 · De la foto a la camiseta**
> Así se hizo LOS DE SIEMPRE.
> Primero la escena: cinco amigos abrazados en la esquina. Después la pasamos a puntos violeta y hueso, y la marcamos a mano en lima: el círculo, las coronas y la X a los que solo llegan para la foto. Así queda en la camiseta oversize.
> Etiqueta a los tuyos. Está en toclex.com.
> #TOCLEX #HazloTuyo #Marked

**D+11 · Los primeros en llevarla**
- Historia: YA LA MARCARON. + mención al cliente. Segunda historia: ¿Ya encontraste la luna de la tuya? (cada camiseta tiene una lunita escondida).
- Post: Ya la tienen. / Gracias a los primeros que se llevaron su MARKED. Si tienes la tuya, tómate una foto y etiquétanos: te compartimos. / Las 7 siguen en toclex.com. / #TOCLEX #HazloTuyo #Marked
- **Tarjeta de entrega:** Gracias por tu compra. Si te tomas una foto con tu camiseta y nos etiquetas en Instagram, TikTok o Facebook, te compartimos. HAZLO TUYO.

**D+20 · La promesa · Día de la Madre**
> Para la que nunca dejó que faltara nada.
> LA PROMESA: dos meñiques enganchados bajo el poste de la esquina, uno grande y uno pequeño. Adelante, «Que no falte nada». Camiseta oversize de TOCLEX para regalar el domingo, o para llevarla tú por ella.
> Si es para regalo, escríbenos por WhatsApp y te decimos si llega a tiempo.
> #TOCLEX #HazloTuyo #Marked

**Prueba de la calle (hecha):** todos dicen qué es (camiseta oversize, foto en la espalda, frase adelante), dónde se compra (toclex.com, WhatsApp) y nombran algo concreto de la escena. Quité «intervenida», «trama» y «la calle es nuestra». Ningún texto promete precio, envío ni existencias.

### 5.5 Guiones de los reels (para `videos-toclex`)

Todos en Remotion (una composición `CampanaMarked` en `D:\Remotion\toclex\src\campana\`), sin voz y con el audio en tendencia puesto al publicar. Las letras son Anton y Permanent Marker (están en `piezas-fuente/fonts/`). El trazo lima se anima con el mismo trazo de `mk.Mano`: se exporta como SVG o se redibuja con `stroke-dashoffset`. Zona segura: texto entre y=260 e y=1580; ningún trazo cruza el estampado; la palabra y la foto cambian en el mismo cuadro.

**Reel 1 · Teaser (12 s)**

| Tiempo | Imagen | Texto en pantalla |
|---|---|---|
| 0–1,5 s | Calle mojada vacía (set), empuje lento | TODOS IGUALES. |
| 1,5–4 s | Escena de PIEZA ÚNICA sin título; el marcador dibuja la corona y las flechas | MENOS UNO. |
| 4–6 s | A MI RITMO: el círculo se dibuja alrededor del que cruza | A SU RITMO. |
| 6–8 s | LOS DE SIEMPRE: el círculo abraza a los cinco y las X tachan a los de la foto | LOS DE SIEMPRE. |
| 8–10 s | La pareja de espaldas con PIEZA ÚNICA (9:16); la cámara se acerca al estampado | MARCA LO TUYO. |
| 10–12 s | La esquina del set + logo | MARKED · FALTAN 2 DÍAS |

Portada 4:5: `salida/teaser-1-todos-iguales/01-teaser.jpg`, con «Faltan 2 días» en vez de 3 (o el primer cuadro del reel).

**Reel 2 · Lanzamiento (22 s)**

| Tiempo | Imagen | Texto |
|---|---|---|
| 0–2 s | La pareja con PIEZA ÚNICA, 9:16 | HOY SALE MARKED. |
| 2–16 s | Las 7 espaldas 9:16, 2 s cada una (01 a 07). Al entrar, un círculo lima se dibuja **alrededor** del estampado y la cámara se acerca | TU ESTILO · TU RITMO · TU GENTE · TU BRILLO · TU PASO · TU CALMA · TU PALABRA |
| 16–18 s | Frentes de SIN MIEDO (caminando) y EN PAZ (la risa) | Y ADELANTE, LA FRASE. |
| 18–20 s | Las 4 camisetas de color (PIEZA ÚNICA), en grupo | EN 4 COLORES. |
| 20–22 s | La esquina + logo | MARCA LO TUYO. + toclex.com |

Portada 4:5: `salida/carrusel-las-7/01-portada.jpg`.

**Reel 3 · ¿Cuál marcas tú? (15 s):** 0–2 s ¿CUÁL MARCAS TÚ? sobre la esquina · 2–11 s las 7 espaldas pasan en fila y un círculo lima salta de una a otra, cada vez más lento, hasta quedarse en una · 11–13 s la elegida a pantalla completa, el círculo gotea, ¿TE TOCÓ LA TUYA? · 13–15 s logo + COMENTA EL NÚMERO. Portada: `salida/carrusel-las-7/09-cierre.jpg`.

**Reel 4 · Una historia (×7, 10 s cada uno, orden 03, 01, 07, 02, 05, 04, 06):** 0–2 s la escena del diseño sin título, el trazo lima se dibuja; texto TU GENTE (o el «tu…» del diseño) · 2–6 s la pareja de espaldas 9:16, la cámara se acerca al estampado; texto el nombre del diseño · 6–8 s el frente con la frase (acercamiento); texto «la frase» · 8–10 s los 4 colores + logo; texto toclex.com. Portada de cada uno: su slide `NN-*-1-espalda.jpg`. La etiqueta de cada video en `recursos.json` empieza por «NN NOMBRE · …» para que la app lo agrupe por diseño.

---

## 6. Qué medir y qué cambiar

| Fase | Qué mirar | Si no funciona |
|---|---|---|
| Expectativa | Alcance del Reel 1, contactos que piden aviso por WhatsApp (meta: 50 en la lista sumando CS y NG), recordatorios | Cambiar la primera toma del Reel 1 por la pareja de LOS DE SIEMPRE y probar otro audio en TikTok |
| D0 a D+2 | Visitas y compras en toclex.com, mensajes de WhatsApp, guardados del Reel 2, comentarios con número en Las 7 y en el Reel 3 | Si hay alcance y no hay clics: fijar CÓMO PEDIR, poner toclex.com en la primera línea y responder cada comentario con el enlace en la primera hora |
| Facebook | Mensajes por diseño en Marketplace y grupos | Cambiar el grupo que no responde y renovar cada sábado con otra foto |
| Sostenimiento | Guardados, compartidos y **etiquetas** por diseño; ventas por diseño, color y talla | Los 2 diseños que más etiquetan suben de turno («Volver a programar»); el color que más vende va primero en sus fotos |
| Vinotinto | Su parte de las ventas | Si es menos del 10 % en 14 días, sale de la próxima tanda |
| Todo | «¿Por dónde nos viste?» y si es para regalo | El esfuerzo se mueve al canal que vende |

**Metas orientativas:** de 15 a 25 ventas en 14 días (son 7 diseños y oversize, y llega con la lista de CS y NG); al menos 5 clientes que repitan de CS o NG; 5 fotos reales antes del 27 de abril.

---

## 7. Lo que el público va a preguntar (para `atencion-toclex`)

| Pregunta | Respuesta (o quién la da) |
|---|---|
| ¿Cuándo sale? | Viernes 16 de abril a las 12:00 (si se aprueba). La lista de WhatsApp la ve el jueves 15 a las 6:00 p. m. (si se aprueba) |
| ¿Cuánto vale? | [PRECIO]: pendiente del dueño (hoy $50.000 provisional) |
| ¿Qué tallas hay y cómo queda? | S a XL. Es oversize: queda holgada a propósito. La M mide 60 cm de axila a axila y 74 cm de largo. Si te gusta más ajustada, pide una talla menos |
| ¿Es unisex? | Sí |
| ¿Qué colores? | Negro, azul marino, vinotinto y blanco, en los 7 diseños. La blanca lleva el mismo diseño en tintas más oscuras para que se lea en tela clara |
| ¿Cómo compro? | En toclex.com, o por WhatsApp: escoges diseño, color y talla y te mandamos el link de pago de Wompi |
| ¿Hacen envíos? ¿Cuánto tarda? | Pendiente del dueño (ningún texto lo promete) |
| ¿Cómo la lavo? | Pendiente del dueño, según el proveedor de DTF (lo normal: al revés, agua fría, sin planchar sobre el estampado) |
| ¿Qué significa el diseño? | La escena y la frase de la tabla de la sección 0 |
| ¿Qué es la luna? | Cada camiseta esconde una lunita lima en un lugar distinto: es la firma de la colección |
| ¿Hay XXL o de niño? | Hoy no. El arte está listo para la XXL (va al 100 %) si el dueño la abre |

---

## 8. Lo que cuestiono

1. **El precio de $50.000.** La oversize gasta más tela y su estampado es más grande (32 × 42 cm contra 30 × 38 de la básica), pero cuesta solo $5.000 más que CS y NG ($45.000). Hay tres caminos:
   - (a) $50.000, que es un número redondo y fácil de decir en el chat;
   - (b) $55.000, si el costo de la tela y del DTF grande se come el margen;
   - (c) un precio de lanzamiento que después sube, que descarto porque parece truco y es una oferta que no está definida.
   **Lo mejor:** (a) si el margen con impresión y empaque queda por encima del de la básica; si no, (b). Lo decide el dueño con su costo real; yo no invento datos del mercado.
2. **Vinotinto.** La dirección de arte ya dijo que en vinotinto «la foto pierde profundidad» (contraste del violeta: 3,5:1). Hay tres caminos:
   - (a) venderlo igual que los demás;
   - (b) dejarlo solo bajo pedido;
   - (c) quitarlo.
   **Lo mejor:** (a) en la tienda, pero la campaña nunca abre con vinotinto (siempre va negro primero y blanco segundo), la primera tanda se imprime con menos vinotinto y se mide (sección 6).
3. **El orden de los diseños.** La base va del 01 al 07. Para la serie propongo **03, 01, 07, 02, 05, 04, 06**: primero el que más se etiqueta (los amigos), luego el más fuerte (PIEZA ÚNICA) y el de regalo (LA PROMESA), y al final los más íntimos (SIN RUIDO, EN PAZ). La otra opción es el orden de la base, que es más ordenado pero arranca la serie con el héroe, que ya salió en el Reel 2 y en la portada. Así quedó en `recursos.json`. En Las 7 y en el catálogo se queda el orden 01 a 07, porque ahí es un menú.
4. **SIN RUIDO se puede leer «UÑA DE CIEN».** En el frente, la corona lima va justo encima de la N, y a tamaño de celular (y a dos metros) parece una tilde. Es un riesgo de burla en una prenda. Hay tres caminos:
   - (a) correr la corona sobre la U;
   - (b) subirla para que quede claramente separada;
   - (c) dejarla.
   **Lo mejor: (a), antes de imprimir.** Es un cambio local en `foto_intervenida.py`, sin créditos, y lo hace el director de colección.
5. **La portada 16:9.** El díptico provisional (PIEZA ÚNICA + LOS DE SIEMPRE) cumple y no tiene texto, pero son dos fondos distintos pegados. Hay tres caminos:
   - (a) usar el díptico;
   - (b) recortar una sola foto 4:5 a 16:9, que no sirve porque corta a la pareja;
   - (c) hacer 1 imagen con IA con camisetas lisas y estampar el arte en local.
   **Lo mejor: (c)**, con unos 700 créditos (fase 2). Mientras tanto va (a).
6. **La serie se llama «plantilla x7», pero la app solo reconoce «x12».** `CollectionCampaignScheduler.php` (línea 268) decide si una pieza es serie con `str_contains($title, 'x12')`. Con «x7», «Programar en redes» publicaría el carrusel y el reel por diseño como **una sola** publicación. Hay tres caminos:
   - (a) cambiar esa línea por una expresión que acepte cualquier número (`/\bx\d+\b/`);
   - (b) llamar las piezas «x12» aunque sean 7;
   - (c) dividirlas en 7 piezas sueltas.
   **Lo mejor: (a)**, que lo hace la sesión principal, porque es un cambio de código y yo no lo toco. (b) confunde al dueño.
7. **El lima como acento.** CS usa un lima parecido (#ACCF4D) como punto de firma. Hay tres caminos:
   - (a) dejar el lima como acento, porque aquí es la tinta de la colección y en CS es un puntito;
   - (b) usar el violeta como acento y el lima como firma, que rompe la idea porque el marcador es lima;
   - (c) cambiar el lima del arte, que no se toca.
   **Lo mejor: (a).** El conjunto (fondo noche, Anton, marcador) no se confunde con CS, que es gris piedra con serif.
8. **La expectativa corta (3 días).** Se puede hacer más larga, pero la audiencia todavía es pequeña y ya conoce la marca. Si CS y NG no llegan a 50 contactos en la lista, la ronda personal de WhatsApp arranca el viernes 9 de abril (solo mensajes a mano, sin piezas nuevas).
9. **Los nombres de los modelos.** En el borrador del lookbook iba «JOEL Y KEILA». Lo quité: los nombres no salen en las piezas públicas mientras no haya un permiso explícito.
10. **El nombre en inglés.** «MARKED» con textos en español funciona porque la idea en español («Marca lo tuyo») lo traduce sola. No lo cambiaría.

---

## 9. Pendiente del dueño (negocio)

1. **Aprobar D0 = viernes 16 de abril de 2027, 12:00**, con expectativa del 13 al 15 (plan B: viernes 14 de mayo). Hay que confirmar a más tardar el lunes 12 de abril.
2. **El precio final** (hoy $50.000 provisional). Con eso se cambia `[PRECIO]` en 3 textos.
3. **Acceso anticipado:** ¿el jueves 15 a las 6:00 p. m. solo para la lista y los clientes de CS y NG, sin descuento?
4. **Cómo se abre la venta:** inventario por color y talla, o bajo pedido (y con qué tiempo de entrega). ¿Se oculta la colección hasta el D-1?
5. **Fase 2:** ¿se autoriza la portada 16:9 con IA (unos 700 créditos a precio completo)? ¿Y los 3 clips (unos 9.200, o 4.600 si queda descuento de video)? Recomiendo solo la portada.
6. **La ciudad de Marketplace** y si hay envíos a otras ciudades.
7. **El arreglo de la corona de «UNA DE CIEN»** antes de imprimir (punto 4 de «Lo que cuestiono»).

---

## 10. Cómo se produce y cómo llega a la app

- **Imágenes (fase 1, hechas):** `piezas-fuente/build.py` (motor en `mk.py`, letras en `piezas-fuente/fonts/` con su licencia). Para rearmar todo: `python build.py`. Para una sola: `python build.py teaser cuenta las7 historias catalogo diseno lookbook portada proceso`. La salida va a `salida/<slug>/` y a `salida/recursos.json` (título exacto de la pieza + archivo + etiqueta). La hoja de contacto es `salida/_hoja-de-contacto.jpg`.
- **Revisión hecha:** medí el protagonista en cada pieza (del 74 al 89 % del ancho), miré todas a 360 px, saqué los pedazos del título de los recortes (el corte se calcula solo, justo debajo del título), y comprobé que ningún trazo lima toca un estampado ni una cara. En las 10 piezas 9:16, todo texto y el logo quedan entre y=262 e y=1580, y el logo sale de los 120 px de la derecha.
- **Reels:** los hace `videos-toclex` con los guiones de la sección 5.5. Los videos van con la etiqueta «NN NOMBRE · reel 9:16» en la pieza de la serie.
- **Lo que hace la sesión principal (yo no toco código, base ni git):**
  1. Copiar `plan-app-propuesto.json` a `api/database/seeders/data/toclex/colecciones/marked-campana.json` y agregar `'MARKED' => 'marked'` en `ToclexCampanaSeeder::COLLECTIONS`.
  2. Copiar `salida/` (sin la hoja de contacto) a `api/database/seeders/data/toclex/colecciones/marked/campana/` y sumar MARKED a `ToclexCampanaRecursosSeeder`.
  3. Arreglar la detección de series (punto 6 de «Lo que cuestiono»).
  4. En el servidor, el dueño corre: `php artisan db:seed --class=ToclexCampanaSeeder --force` y `php artisan db:seed --class=ToclexCampanaRecursosSeeder --force`.

---

## 11. Autocrítica antes de entregar

- **¿La idea es memorable y es de esta colección?** «Marca lo tuyo» sale del gesto que repiten las 7 camisetas (una mano que marca en lima) y del nombre de la colección. Se dice en tres palabras y en cada pieza se ve una mano marcando. No sirve para CS ni para NG.
- **¿Hay relleno?** Quité el segundo teaser y la pieza de la luna. Cada pieza junta contactos o lleva a comprar. La del Día de la Madre no cuesta nada: reusa las slides de LA PROMESA.
- **¿Se puede producir con este equipo?** Sí: 75 imágenes ya están hechas, los 10 reels salen de Remotion con fotos que existen y el resto es publicar y responder. La app programa IG y FB; lo manual es TikTok, WhatsApp y Marketplace (unos 15 minutos al día).
- **¿Se ve como esta colección?** Noche, trama de puntos, Anton con sombra violeta y marcador lima: es la misma mano de las espaldas. CS es piedra y NG es arena; esta es la primera oscura.
- **¿Pasan la prueba de la calle?** Revisé cada texto: dice qué es y dónde se compra, nombra algo concreto de la escena y no usa la jerga del taller. Los textos con género los pasé a «quien» (salvo el del Día de la Madre, que es para la mamá).
- **Riesgos:** (1) que NG se corra a su plan B, que está cubierto con el 14 de mayo; (2) la corona de UNA DE CIEN, que hay que arreglar antes de imprimir; (3) que la app no programe la serie hasta que se arregle «x12».
