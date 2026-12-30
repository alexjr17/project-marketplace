# Paso a paso de una colección TOCLEX

Este es el camino completo de una colección, desde la idea hasta la campaña lista para publicar. Sale de lo que se hizo con la Colección 01 (CONSTRUCTED SPIRITS). Cada colección nueva sigue los mismos pasos. Las piezas que se entregan son siempre las mismas, pero cada colección las cuenta a su manera.

## Cómo se arranca (después de MARKED, 30-dic-2026)

La Colección 03 MARKED tuvo 7 diseños y costó 26.328 créditos, más que CS y NG con 12: se botó un 33 % y el dueño hizo 45 correcciones. Casi todo vino del orden roto y de que la sesión principal hizo el trabajo de los agentes sin sus reglas. El análisis completo está en `retrospectiva-coleccion-03.md`. Desde ahora:

- **El dueño dice «hagamos una colección» y se usa la skill `coleccion-toclex`.** La skill conduce los pasos en orden y en cada uno dice qué se necesita del dueño para empezar, qué deciden los agentes, qué cuesta y con qué se cierra.
- **Paso 0 primero, con una sola pregunta al dueño que lo pide todo:**
  - prenda y referencia real del proveedor;
  - número de diseños, cerrado;
  - inspiración;
  - precio;
  - colores de venta;
  - fecha tentativa;
  - inventario o bajo pedido;
  - pareja;
  - cuenta de ElevenLabs y presupuesto total de créditos.

  En MARKED el precio, los colores y la referencia de la prenda llegaron al final, y eso obligó a rehacer.
- **Orden fijo:** concepto → dirección de arte y piloto → arte final, DTF y tonalidades → productos y 7 colores → pareja y set → poses y estampado → mockups → portada → campaña → reels y clips → producción.
- **Cada colección lleva su `recursos/colecciones/<coleccion>/ESTADO.md`.** Ahí se anota el paso actual, lo que aprobó el dueño, los créditos gastados contra el presupuesto y lo que falta. Un paso no empieza si el anterior no está cerrado ahí.
- **Los agentes hacen el trabajo y el revisor lo cuestiona.**
  - Antes de cada gasto y al cerrar cada paso, la sesión principal pasa el plan o la entrega a `revisor-coleccion-toclex`.
  - Si el revisor dice «corregir» o «parar», se corrige antes de mostrarle nada al dueño.
  - Los subagentes pueden quedar bloqueados por el permiso del modo automático al usar ElevenLabs. En ese caso dejan el prompt listo y la generación la lanza la sesión principal.
- **Una sesión dedicada por colección.** En MARKED el resumen automático de la conversación borró reglas 16 veces porque la sesión mezclaba otros temas.
- **Tope de vueltas:** si algo se rechaza 2 veces con la misma técnica, se cambia de técnica o de idea.
- **Las lecciones van al archivo del agente y a este documento.** Las dos copias de cada agente (`.claude/agents/` del repo y `C:\Users\Kondory\.claude\agents\`) se mantienen iguales, comprobado con `diff`.

Reglas que valen en todos los pasos:

- **Lo creativo y lo técnico lo deciden los agentes.** Al dueño solo se le pregunta lo de negocio (fechas, precios, canales) y se le piden las aprobaciones.
- **Antes de cada imagen nueva se pregunta si hacemos pruebas.** Si el dueño dice que sí: 2 pruebas con lo que menos consume (`gpt-image-2`, 1K, calidad baja: unos 34 créditos las dos) hasta que apruebe una; después la final con Nano Banana 3 en 2K. Si dice que no, se va directo a la de calidad. Las pruebas solo valen para imágenes **sin fotos de referencia** (como el arte de los diseños); si lleva fotos de los modelos o del set, cada referencia cuesta casi como una imagen y se hace una sola final bien descrita.
- **ElevenLabs nunca se usa sin preguntar.** Antes de cada generación se dice la cuenta (`elevenlabs-2` o la original), cuántos créditos cuesta y qué sale, y se espera un "sí" claro.
- **A producción no se entra con tokens.** Todo viaja como archivos en el repo `api` más un seeder. El dueño corre Artisan al final.
- **La IA nunca escribe textos ni el logo dentro de una imagen o un video.** Eso se pone después, en local, con el arte exacto.
- **Cada colección es creativa con lo que representa.** Láminas de la prenda, piezas de campaña y reels llevan composición, gráfica y ritmo propios del tema. De la colección anterior solo se reusa lo técnico (recortes, estampado, render, tamaños, seeders), nunca la maqueta. Antes del lote se hacen 2–3 maquetas de prueba y se comparan contra la colección anterior. En NO GRAVITY las láminas salieron con la plantilla de CS y hubo que rehacerlas.
- **Buena proporción en toda imagen y video.** La prenda o el arte que se vende ocupa del 65 al 80 % del ancho. El aire va con intención, arriba o alrededor del objeto, nunca como piso vacío (como mucho un 15 % del alto). Los elementos se agrupan y el titular tiene peso. Antes de entregar, cada pieza se mira reducida a 360 px de ancho, como en el feed del celular. El detalle está en la sección «Proporción y uso del espacio» de los agentes.
- **Cuando se revela un diseño, se entiende.** El arte que se muestra va completo, con margen dentro de su círculo o marco. Los recortes de detalle son solo para los teasers o para slides rotulados «detalle». El frente se enseña con la foto real del pecho, nunca con una tarjeta suelta. Los rótulos técnicos («ESPALDA · 30 × 38 CM», «FRENTE · ESCUDO 9 × 9 CM») van solo en la lámina de la prenda, no en las piezas de campaña. La firma gráfica de la colección (en NO GRAVITY, la órbita alrededor del círculo planeta) no se quita al corregir.
- **No se inventan fotos ni opiniones de clientes.** Las piezas de clientes son plantillas que se llenan cuando haya fotos reales.

## Los agentes

| Agente | Qué hace | Archivo |
|---|---|---|
| `director-coleccion-toclex` | Tema, 12 diseños, arte para DTF, tonalidades, láminas | `.claude/agents/director-coleccion-toclex.md` |
| `fotografo-toclex` | Fotos en pareja (Mateo y Valentina) con el arte estampado | `.claude/agents/fotografo-toclex.md` |
| `campana-toclex` | Plan de campaña, estilo visual, textos comerciales, calendario | `.claude/agents/campana-toclex.md` |
| `estudio-video-toclex` | Clips con modelos en movimiento, reel con música y marca | `.claude/agents/estudio-video-toclex.md` |
| `revisor-coleccion-toclex` | Cuestiona cada plan antes de gastar y cada entrega antes de mostrarla | `.claude/agents/revisor-coleccion-toclex.md` |

Antes de lanzar un agente, se lee su archivo y se corrige si no sabe lo último. Si se cambia, se cambian las dos copias: la de `C:\Users\Kondory\.claude\agents\` y la del repo raíz en `.claude/agents/`.

## Paso 1. El tema y los diseños (director)

1. **Universo creativo.** Tema, historia, paleta, tipografía y referencias. Sale la "biblia" de la colección: un solo archivo `BIBLIA.md`.
2. **Doce conceptos.** Cada pieza es distinta: no se repite el personaje, y la figura es unisex. La prenda no lleva "COLLECTION 02" ni "NN / 12".
3. **Arte de cada pieza.** Un prompt por pieza que da la espalda y el pecho juntos en 16:9, con el nivel de un póster (como THE SIGNATURE), nunca vectores planos.
   - Las imágenes se generan en ElevenLabs con los créditos del dueño, o con ChatGPT o Gemini. Para ChatGPT o Gemini se arma un paquete: una carpeta por foto e imágenes numeradas.
4. **PNG para DTF.** Fondo transparente y medidas de la camiseta básica (pecho 9×9 cm, espalda 30×38 cm). Se revisan los bordes con zoom sobre fondo claro y sobre color, para que no quede el filo negro del fondo.
5. **Dos tonalidades.** Una para prenda oscura y su par para prenda blanca, tinta por tinta. En la app: menú de la colección → **Crear versión clara**, que deja en cada diseño la variante «Versión clara» sin tocar el original.
6. **Colores de prenda (siempre 7 por diseño: 4 a la venta y 3 de muestra; en MARKED se cargaron 4 y el dueño lo reclamó dos veces).** Menú de la colección → **Proponer colores de prenda**. El agente de color mide cada diseño, en su versión oscura y en la clara, sobre cada color de tela de la tienda. Propone 7 colores para ver el diseño en el editor de arte, repartidos entre las dos versiones. De esos 7, marca 4 como variantes, que son las que se venden: 2 con la versión oscura y 2 con la clara. Primero los que quedan bien y después los más comerciales. Todo se guarda con el diseño, en la base de datos.
   - En cada color el dueño elige qué versión del diseño lleva, porque a veces la oscura queda mejor en una tela clara. También elige cuáles son variantes. Las variantes salen en «Variantes» y al crear el producto.
   - Un color queda «con cuidado» si se lee menos del 90 % del arte o si se pierde la tinta de acento (por ejemplo, el cobalto sobre una tela azul).
   - Siempre son 2 oscuros y 2 claros. Si ningún otro oscuro pasa la medición, entra la tela que mejor conserva el arte y sus acentos. En CS todos los diseños llevan Negro, Blanco y Beige. El segundo oscuro es Azul Marino en seis diseños (02, 05, 06, 07, 08 y 09). En los otros seis es Vinotinto: ningún oscuro pasaba la medición, y en vinotinto es donde mejor se conservan el arte y el cobalto.
   - El color principal (el de la prenda de la colección, Negro en CS) usa las fotos con modelo; los demás se ven en el mockup de la prenda.
   - El dueño los cambia en cada diseño («Colores de prenda»). Esos colores salen marcados al crear el producto y son las telas del editor de arte.
7. **Láminas de la prenda.** Una lámina 4:5 por diseño.
8. **Subir a la app.** Crear la colección en **Administración → Colecciones** con el arte, las medidas y las tonalidades. Ahí el arte aprobado queda en la base de datos (`frontImage` / `backImage`), y desde ese momento esa es la fuente de verdad.

En la app, cada paso tiene su agente de IA con dos caminos: **Aquí mismo** y **Con ChatGPT, Gemini o Claude**.

**Aprueba el dueño:** el tema, los 12 diseños, las tonalidades y los colores de prenda.

## Paso 2. Fotos en pareja (fotógrafo)

**Antes del primer crédito (lección de OVERSIZE, 29-dic-2026).** Se escribe la lista de todo lo que sale de la sesión y para qué sirve cada imagen: fotos de producto, portada de la página (16:9 y 4:5), set de la colección, mockups por color y redes. Se busca qué imagen sirve para varias cosas, se suma el total con margen para una repetición y el dueño aprueba ese presupuesto una vez. El orden no se salta: pareja → escenografía elegida por el dueño (que sirve para las fotos, la portada y los mockups) → poses una por una → portada → mockups. En OVERSIZE se hizo una pose antes de elegir el set y se perdieron 764 créditos. El detalle está en el agente `fotografo-toclex` («Orden de la sesión de fotos»).

1. **Primero se le pregunta al dueño qué modelos usar.** Puede elegir entre dos caminos:
   - usar la pareja que ya está en **Administración → Modelos** (en CS fueron Mateo y Valentina);
   - generar una pareja nueva que encaje con el tema de la colección. Antes se le muestra la cuota y se espera su aprobación. Los modelos nuevos quedan guardados en Administración → Modelos para usarlos en la campaña y en los videos.

   Siempre es una pareja, hombre y mujer, y la misma pareja en toda la colección.
2. ElevenLabs genera a los modelos con la camiseta lisa en el set de la colección (frente y espalda). Se pide la cuota antes de cada paso.
3. El arte aprobado se estampa en local siguiendo la tela: brazo levantado, giro del torso, profundidad del busto, pliegues, luz y grano. El agente marca los puntos de la camiseta de cada modelo y valida el resultado con zoom antes de mostrarlo.
   - Si una ubicación no queda bien, el dueño la ajusta a mano en el **editor de ubicación** (`recursos/colecciones/herramientas-fotos/editor-tela`, http://127.0.0.1:8766). Ahí mueve y escala el diseño encima de cada modelo, el sistema lo ajusta a la tela en vivo y las fotos se generan con lo que él guardó. Método completo y cómo agregar una colección: `editor-tela/README.md`.
4. **Si un modelo queda delante del otro:**
   - En la pose se dejan libres las zonas del estampado.
   - Si se tapan, el arte va detrás de quien está adelante, recortado con una máscara.
   - La sombra que uno proyecta sobre el otro pasa sola al estampado, porque el arte toma la luz de la tela. Si es muy marcada, se ajusta a mano.
   - El centro de la espalda se mide con las costuras y los hombros, no con el cuello.
5. Salen tres fotos por diseño: `NN-modelo-frente.jpg`, `NN-modelo-espalda.jpg` y `NN-prenda.jpg`. Se guardan en `api/database/seeders/data/toclex/colecciones/<coleccion>/`.
6. **Mockup de la prenda por color (una vez por colección).** Con el mismo set, ElevenLabs hace la camiseta sola (sin modelo, tipo maniquí invisible), negra y blanca, de frente y de espalda: 4 imágenes, Nano Banana con la foto principal de referencia. Antes se pide la cuota; en CS costaron 1.144 créditos con el descuento.
   - En local, `python -I recursos/colecciones/herramientas-fotos/mockup_tela.py <carpeta>` saca la silueta de cada una (PNG con alfa), baja las bases a 1200 px para el seeder y mide la caja del estampado en `mockup/cajas.json`.
   - **La caja tiene la misma proporción de las fotos con modelo**, que usan un patrón de 40 cm de axila a axila y 68 cm del cuello al ruedo. En la camiseta plana el ancho del cuerpo bajo las mangas equivale a 40 cm y el largo del cuello al ruedo a 68 cm. Con la escala de 52 cm de la camiseta plana el arte queda chico, y el dueño lo rechazó en NO GRAVITY.
     - Escudo: 9 × 9 cm en el pecho izquierdo de quien la lleva (nunca centrado), con centro en 0,598 del ancho y arriba en 0,307 de la altura, como lo ajustó el dueño en CS.
     - Espalda: 30 × 38 cm centrada, arriba a 7,5 cm del cuello (el dueño la pidió más arriba que en las fotos, donde va a 11 cm).
     - Las cajas quedan en `ToclexMockupsSeeder` (`COLLECTIONS`). Antes de entregar se pintan los 12 diseños con el pintor real de la app y se comparan con una foto de la pareja. El fotógrafo tiene estas reglas.
   - Se bajan a 1200 px y se guardan en `.../<coleccion>/mockup/`, con un seeder como `ToclexMockupsSeeder` que las deja en la colección.
   - La app pinta cada color de prenda del diseño. La camiseta negra sale de su foto; los demás colores tiñen la blanca sin perder sus sombras. Encima va la versión del arte que le toca a ese color, a la medida del diseño y **estampada en la tela, no pegada encima** (`fabricPrint.ts`, el mismo método de las fotos con modelo): sigue los pliegues, toma la luz y deja ver el grano. Se ve en **Variantes → En cada color de prenda**, y cada imagen se descarga.

**Aprueba el dueño:** qué modelos (los de siempre o nuevos), la pose y el set (una sola vez), las fotos finales y los mockups de la prenda.

## Paso 3. Imagen principal de la colección

Es la foto que muestra la colección entera en la tienda web: la portada de la página de inicio y de la página de la colección. Muestra el concepto **y lleva el diseño principal de la colección**: uno de los modelos de espaldas con el diseño principal y el otro de frente con su escudo (en CS, THE SIGNATURE; en NO GRAVITY, LET IT FLOAT).

1. La pareja de la colección en el set, con la idea del tema (en CS: bloques de mármol en bruto, luz de escultura).
2. **Sin ningún texto** aparte del estampado: el nombre, el eslogan y los botones los pone la tienda encima.
   - Las camisetas se generan lisas y el arte exacto se estampa en local con `estampar_tela.py`, con los puntos de la camiseta marcados en esa foto (`imagen-principal/puntos-16x9.json`). Si el cuerpo está de espaldas recto o acostado, se fija `"giro": 0`: medido solo, el giro sale falso y corre el arte.
3. Personas hacia la derecha y espacio libre abajo a la izquierda para el título y los botones.
4. Una toma 16:9 para computador y, si el corte de celular queda chico, una segunda en 4:5 con la misma escena; lo importante al centro.
5. Primero dos pruebas baratas de composición (gpt-image-2 1K low, ~126 créditos cada una) y después una sola final con Nano Banana 3 en 2K, con la foto de la pareja en el set y la prueba elegida de referencia (en CS: 382 créditos con 3 referencias; en NO GRAVITY: 305 con 2).
   - La de celular 4:5 sale recortando la 16:9 (1224 × 1530) si la escena cabe; solo si no cabe se genera otra.
   - Las referencias van juntas en **una sola lámina chica** (unos 1536 × 1024): en MARKED, tres referencias sueltas estimaban 689 créditos por prueba y la lámina, 252 (se cobraron 126). La luz de la final se toma de las fotos con modelo ya aprobadas (en MARKED, flash directo y luz blanca), no de la prueba.
   - Con camiseta y pantalón negros, `detectar_camiseta.py` puede pegar la camiseta al pantalón: revisar el `--ver` y, si pasa, marcar a mano el ruedo y cortar la máscara bajo el ruedo.
6. Se guarda como `imagen-principal-16x9.jpg` y `imagen-principal-4x5.jpg` en la carpeta de la colección (mesa de trabajo).
7. **Se sube en la app:** Administración → Colecciones → la colección → acordeón **«Portada de la colección»**: una para computador (16:9) y otra para celular (4:5); si falta la de celular, se usa la de computador. Se puede subir directo en producción, sin seeder (en CS se subió con `ToclexImagenPrincipalSeeder`, antes de que existiera el botón).
8. **El inicio de la tienda solo muestra lo que está en la base de datos:** la portada de la colección arriba (si no hay, la foto del producto más nuevo) y el muro «Hecho para usarse» con las fotos con modelo de los productos (se oculta si hay menos de 4). Nada de fotos de stock.

**Aprueba el dueño:** la prueba elegida y la final.

## Paso 4. Productos de la tienda (sesión principal + dueño)

Los agentes no tocan la base de datos: los productos los crea la sesión principal (o el dueño en la app) cuando las fotos y los mockups están aprobados.

1. **En cada diseño, botón «Crear producto»** (Colecciones → la colección → el diseño). Propone todo y se revisa antes de guardar:
   - **Nombre:** el título del diseño, sin el número (en CS: «LEAP», «HORIZON»).
   - **Tipo de producto y tallas:** en CS, Suéter Básico, tallas S a XL.
   - **Colores:** los 4 de venta del diseño (paso 1.6).
   - **Fotos, hasta 2 por color:** el color principal lleva las fotos con modelo (la espalda primero, con zoom); los otros colores, el mockup de espalda y de frente en ese color.
   - **La colección queda como etiqueta** y el diseño enlazado a su producto.
2. **Descripción comercial.** El gancho y el texto de cada diseño se escriben con las reglas «Cómo escribes» del agente `campana-toclex` (prueba de la calle) y se guardan en `<coleccion>/productos/descripciones.json`. Debajo va, igual en todos: qué es la camiseta (el diseño en la espalda y el escudo en el pecho, DTF, hecha en Sucre), los otros colores, las tallas y «¿Dudas con la talla? Escríbenos por WhatsApp».
3. **Precio:** se pide en el paso 0, nunca al crear el producto (en MARKED se creó con $50.000 provisional y el real era $60.000). Lo decide el dueño (en CS y en NO GRAVITY, $45.000 de lanzamiento, pendiente de ajustar con el costo real del empaque).
4. **Inventario o bajo pedido:** es decisión de negocio, se le pregunta al dueño.
   - Con inventario: el producto queda sin existencias y sale como AGOTADO hasta que se cargue stock (así quedó CS).
   - Bajo pedido: el producto tiene prendido «Vender bajo pedido (sin inventario)». Se compra aunque tenga 0 existencias, lleva la etiqueta «Bajo pedido», la descripción dice «Se estampa al recibir tu pedido» y al pagar no descuenta inventario. El POS y Fábrica siguen con su control de stock. Así quedó NO GRAVITY.
5. **Guía de tallas:** va por tipo de producto (Administración → Catálogos → Guías de tallas) y se puede cambiar por producto. En la colección se ve y se cambia en el acordeón **«Guía de tallas»**. La ficha del producto solo muestra las tallas que tiene el producto. Para una prenda nueva se crea su guía con su dibujo (hay dibujos de camiseta, buso, hoodie, gorra, bolso, taza, plancha y pantalón).
6. **Categorías de la tienda:** solo quedan activas las categorías que tienen productos de alguna colección. Al subir una colección se vuelve a correr `ToclexCategoriasSeeder` (o se activan a mano en Catálogos → Categorías).
7. Para producción, los productos viajan con `ToclexProductosSeeder`, que corre después de `ToclexVersionesColoresSeeder`. Si el producto ya existe, solo pone al día el nombre y la descripción. Cada colección se agrega en su `COLLECTIONS` con su carpeta, el ordinal («la segunda colección»), el prefijo de las fotos y si va bajo pedido. Los datos van en `data/toclex/colecciones/<carpeta>/productos/`:
   - `descripciones.json`;
   - `NN-modelo-{espalda,frente}-zoom.jpg`: recorte 4:5 de la cabeza a los muslos, sacado con los puntos de la camiseta de cada pose;
   - `NN-<color>-{espalda,frente}.jpg`: los colores de venta que no son el principal, pintados con el pintor real de la app (`versionArt` + `renderMockup` en el navegador sin interfaz). Antes se revisa en la hoja que cada color claro tenga asignada su versión clara: en NO GRAVITY, el blanco del 06 no la tenía y el arte salía invisible.

**Aprueba el dueño:** el precio, cómo se vende (inventario o bajo pedido) y las descripciones.

## Paso 5. Plan de campaña (campaña)

1. El agente `campana-toclex`, o el agente de Campaña dentro de la app, arma el plan:
   - la idea central y la frase de la campaña;
   - el público;
   - el **estilo visual propio** de la colección (distinto al de las anteriores);
   - las 16 piezas, los textos y el calendario.
2. Los textos pasan la sección «Cómo escribes» del agente y la **prueba de la calle**:
   - son comerciales, pero hablan de la colección;
   - la metáfora se queda en el arte;
   - el texto dice qué es, por qué lo quieres y qué hacer.
3. El plan se guarda en `api/database/seeders/data/toclex/colecciones/<coleccion>-campana.json`.

**Aprueba el dueño:** la idea central, la frase y el calendario.

### Las 16 piezas (son las mismas en cada colección)

| # | Pieza | Formato | Quién la hace |
|---|---|---|---|
| 1 | Teaser 1 (un detalle del arte) | Post 4:5 | App o lote local |
| 2 | Reel 1 · Teaser | Video 9:16 | Remotion |
| 3 | Teaser 2 | Post 4:5 | App o lote local |
| 4 | Historias de cuenta regresiva | 9:16 | App o lote local |
| 5 | Portada web de la colección | 16:9 + recorte 4:5 | App o lote local |
| 6 | Reel 2 · Lanzamiento + versión con modelos y música | Video 9:16 | Remotion + estudio de video |
| 7 | Carrusel «Los 12» | 4:5, 13 slides | App o lote local |
| 8 | Historias del lanzamiento | 9:16 | App o lote local |
| 9 | Catálogo de WhatsApp | 1:1 | App o lote local |
| 10 | Marketplace y grupos de Facebook | Lámina 4:5 + fotos | App o lote local |
| 11 | Lookbook de la sesión | 4:5 | App o lote local |
| 12 | Reel 3 · ¿Cuál te toca? | Video 9:16 | Remotion |
| 13 | Carrusel por diseño (plantilla ×12) | 4:5, 5 slides | App o lote local |
| 14 | Reel 4 · Una virtud (plantilla ×12) | Video 9:16 | Remotion |
| 15 | Los primeros en llevarla (invitación y fotos de clientes) | 9:16 y 4:5 | App, con fotos reales |
| 16 | Del boceto a la prenda | 4:5, 5 slides | App o lote local |

Los títulos cambian según el tema (en CS: «La grieta», «La luz»). El total de piezas y el tipo de cada una se mantienen.

## Paso 6. Imágenes de la campaña (app + local)

1. **En la app:** Campaña → cada pieza → **«Armar con lo que ya hay»**. Arma en el navegador el teaser, las historias, la portada, los carruseles, el catálogo, Marketplace, el lookbook, la invitación y las fotos de clientes. Lo hace con las fotos y el arte de la colección y con el estilo del plan. Se mira la vista previa y se guarda en la pieza.
2. **En local (lote completo):** `recursos/colecciones/<coleccion>/campana/piezas-fuente/` contiene `build.py`, `render.mjs`, `post.py` y `manifest.json`, y renderiza todas las piezas de una vez.
3. Las imágenes finales se copian a `api/.../<coleccion>/campana/<pieza>/`, con su `recursos.json` (16 piezas).

## Paso 7. Reels (Remotion, sin créditos)

1. Los reels 1 a 4 se hacen en `D:\Remotion\toclex` con el arte exacto, las fotos de la pareja, el logo oficial y **el eslogan de la marca**, nunca escrito a mano: hoy «Hazlo tuyo», guardado en `general_settings.slogan` y copiado en `src/campana/marca.ts`. (En MARKED `tools/slogan.mjs` falló y `BrandIdentityService::SLOGAN` ya no existe: si el eslogan cambia, se actualiza `marca.ts` antes de renderizar.)
2. El video se entrega en 1080×1920, a 30 fps y en menos de 20 MB.
3. Gancho en los primeros 0–2 s, el producto antes de los 3 s, el llamado a comprar al final y el logo en una esquina.
4. Sin voz, a menos que el dueño la pida (la locutora es Salomé).

## Paso 8. Reels con modelos en movimiento (estudio de video, con créditos)

1. **Primero se reusa lo ya pagado.** Los clips crudos viven en `D:\Remotion\toclex\public\cs\ia\` (nunca en `web/public`, que se sube a producción). Un clip pagado sirve en varios reels: en CS, 5 clips dan movimiento al teaser, al lanzamiento (sus dos versiones) y a la apertura de THE SIGNATURE.
2. El plan propone **lo mínimo que se note**, con el guion y la cuota, y espera la aprobación con un monto tope. En CS el dueño preguntó «¿eso es mucho?» ante 6 clips (9.200 créditos) y aprobó 2 nuevos reusando los 3 que había (3.054).
3. Clips de **3 s, de frente**, con Kling 3 Pro, hechos a partir de las fotos reales. Después de unos 2 s Kling deforma el estampado y la cara, por eso los clips son cortos.
4. La espalda siempre sale de la foto real o del arte exacto en Remotion, nunca de la IA.
5. **La versión con música solo se hace si el dueño la pide.** En ese caso la canción de la colección se genera en ElevenLabs con aprobación previa (unos 24 s, instrumental), y los cortes se ajustan al ritmo. Sin ese pedido, el reel va con el ambiente y los efectos.
6. Se arma en Remotion: `src/campana/` y una composición por colección en `Root.tsx`.
7. Se revisa cuadro por cuadro antes de mostrarlo; si una cara deriva o el estampado se deforma, se recorta el clip a la parte buena antes de pagar otro. Los videos van a su carpeta de pieza (`reel-1-teaser/`, `reel-2-lanzamiento/`, `reel-4-…/`) y a `recursos.json`.

**Costo de referencia (CS, cuenta `elevenlabs-2` con la promo del 50 %):** cada clip de 3 s ≈ 1.527 créditos cobrados (3.054 a precio completo); CS lleva 5 clips. La música, solo si se pide, ≈ 180 créditos.

## Paso 9. Subir a producción

1. Se revisa todo: las pruebas de la API, y en la web `tsc`, `eslint`, `vitest` y el `build` sin `.map`.
2. Se hace commit y push a `main` en `api/` y en `web/`, solo cuando el dueño dice "sube todo".
3. Al final el dueño corre en el servidor la licencia completa, que llama a todos en el orden correcto y se puede correr otra vez sin duplicar:

```
php artisan db:seed --class=ToclexSeeder --force
```

Si solo cambió una parte, se puede correr el seeder suelto, en este orden (qué pone al día cada uno: `docs/seeders-licencias.md`):

```
php artisan db:seed --class=ToclexModelosSeeder --force           # la pareja de la colección
php artisan db:seed --class=ToclexFotosColeccionSeeder --force    # fotos con modelo y láminas
php artisan db:seed --class=ToclexTonalidadesSeeder --force       # versión clara
php artisan db:seed --class=ToclexMockupsSeeder --force           # mockup por color
php artisan db:seed --class=ToclexVersionesColoresSeeder --force  # colores de prenda y versión por color
php artisan db:seed --class=ToclexProductosSeeder --force         # productos de la tienda
php artisan db:seed --class=ToclexCategoriasSeeder --force        # categorías activas
php artisan db:seed --class=ToclexImagenPrincipalSeeder --force   # portada (o subirla con el botón)
php artisan db:seed --class=ToclexCampanaSeeder --force           # plan de campaña
php artisan db:seed --class=ToclexCampanaRecursosSeeder --force   # imágenes y reels de la campaña
```

Si hay migraciones nuevas, antes va `php artisan migrate --force`. Al terminar se le dice al dueño exactamente cuáles correr.

## Lo que se guarda de cada colección

Lo que vive en la app y viaja a producción está en `api/database/seeders/data/toclex/colecciones/`:

```
<coleccion>/NN-modelo-frente.jpg, NN-modelo-espalda.jpg, NN-prenda.jpg   (×12)
<coleccion>/mockup/  +  productos/descripciones.json  +  imagen-principal-16x9.jpg / -4x5.jpg
<coleccion>/campana/<pieza>/...  +  campana/recursos.json
<coleccion>-campana.json
```

La mesa de trabajo, que se queda en el repo raíz, está en `recursos/colecciones/<coleccion>/`:

```
BIBLIA.md                     tema, paleta, tipografía, reglas
NN-nombre/                    prompts de la pieza + salida/ (solo los PNG finales: oscura y clara)
laminas-prenda/               las 12 láminas 4:5
tonalidad-clara/              el par para prenda blanca
poses-pareja/                 las bases de los modelos en el set
campana/PLAN-CAMPANA.md, TEXTOS-Y-GUIONES.md
campana/piezas-fuente/        build.py, render.mjs, post.py, manifest.json (sin los PNG intermedios)
```

Esto **no** se guarda, porque se rehace o ya quedó en la app:

- las iteraciones;
- los respaldos (`*-original-respaldo`, `*.bak`);
- los paquetes para ChatGPT ya usados;
- los PNG intermedios de los renders;
- los cuadros sueltos de los clips;
- las propuestas descartadas.

## Pendiente para cuando se lance (año próximo)

- CS: el inventario (existencias por talla y color, o venta bajo pedido) y el precio final con el costo del empaque.
- Fecha de lanzamiento.
- Catálogo de WhatsApp y enlaces de Wompi.
- Etiqueta colgante y tarjeta de agradecimiento.
- Fotos en prenda blanca.
