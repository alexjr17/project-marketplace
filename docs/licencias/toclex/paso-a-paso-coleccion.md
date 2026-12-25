# Paso a paso de una colección TOCLEX

Este es el camino completo de una colección, desde la idea hasta la campaña lista para publicar. Sale de lo que se hizo con la Colección 01 (CONSTRUCTED SPIRITS). Cada colección nueva sigue los mismos pasos. Solo cambian el tema, los diseños y el estilo visual de la campaña. Las piezas que se entregan son siempre las mismas.

Reglas que valen en todos los pasos:

- **Lo creativo y lo técnico lo deciden los agentes.** Al dueño solo se le pregunta lo de negocio (fechas, precios, canales) y se le piden las aprobaciones.
- **Antes de cada imagen nueva se pregunta si hacemos pruebas.** Si el dueño dice que sí: 2 pruebas con lo que menos consume (`gpt-image-2`, 1K, calidad baja: unos 34 créditos las dos) hasta que apruebe una; después la final con Nano Banana 3 en 2K. Si dice que no, se va directo a la de calidad. Las pruebas solo valen para imágenes **sin fotos de referencia** (como el arte de los diseños); si lleva fotos de los modelos o del set, cada referencia cuesta casi como una imagen y se hace una sola final bien descrita.
- **ElevenLabs nunca se usa sin preguntar.** Antes de cada generación se dice la cuenta (`elevenlabs-2` o la original), cuántos créditos cuesta y qué sale, y se espera un "sí" claro.
- **A producción no se entra con tokens.** Todo viaja como archivos en el repo `api` más un seeder. El dueño corre Artisan al final.
- **La IA nunca escribe textos ni el logo dentro de una imagen o un video.** Eso se pone después, en local, con el arte exacto.
- **No se inventan fotos ni opiniones de clientes.** Las piezas de clientes son plantillas que se llenan cuando haya fotos reales.

## Los agentes

| Agente | Qué hace | Archivo |
|---|---|---|
| `director-coleccion-toclex` | Tema, 12 diseños, arte para DTF, tonalidades, láminas | `.claude/agents/director-coleccion-toclex.md` |
| `fotografo-toclex` | Fotos en pareja (Mateo y Valentina) con el arte estampado | `.claude/agents/fotografo-toclex.md` |
| `campana-toclex` | Plan de campaña, estilo visual, textos comerciales, calendario | `.claude/agents/campana-toclex.md` |
| `estudio-video-toclex` | Clips con modelos en movimiento, reel con música y marca | `.claude/agents/estudio-video-toclex.md` |

Antes de lanzar un agente, se lee su archivo y se corrige si no sabe lo último. Si se cambia, se cambian las dos copias: la de `C:\Users\Kondory\.claude\agents\` y la del repo raíz en `.claude/agents/`.

## Paso 1. El tema y los diseños (director)

1. **Universo creativo.** Tema, historia, paleta, tipografía y referencias. Sale la "biblia" de la colección: un solo archivo `BIBLIA.md`.
2. **Doce conceptos.** Cada pieza es distinta: no se repite el personaje, y la figura es unisex. La prenda no lleva "COLLECTION 02" ni "NN / 12".
3. **Arte de cada pieza.** Un prompt por pieza que da la espalda y el pecho juntos en 16:9, con el nivel de un póster (como THE SIGNATURE), nunca vectores planos.
   - Las imágenes se generan en ElevenLabs con los créditos del dueño, o con ChatGPT o Gemini. Para ChatGPT o Gemini se arma un paquete: una carpeta por foto e imágenes numeradas.
4. **PNG para DTF.** Fondo transparente y medidas de la camiseta básica (pecho 9×9 cm, espalda 30×38 cm). Se revisan los bordes con zoom sobre fondo claro y sobre color, para que no quede el filo negro del fondo.
5. **Dos tonalidades.** Una para prenda oscura y su par para prenda blanca, tinta por tinta. En la app: menú de la colección → **Crear versión clara**, que deja en cada diseño la variante «Versión clara» sin tocar el original.
6. **Colores de prenda.** Menú de la colección → **Proponer colores de prenda**. El agente de color mide cada diseño, en su versión oscura y en la clara, sobre cada color de tela de la tienda. Propone hasta 3 colores, los que quedan bien y más se venden, y los guarda con el diseño.
   - Un color queda «con cuidado» si se lee menos del 90 % del arte o si se pierde la tinta de acento (por ejemplo, el cobalto sobre una tela azul).
   - Para lanzar conviene tener pocos colores, porque cada uno se multiplica por las tallas. En CS quedaron Negro (versión oscura), Blanco y Beige (versión clara) en los 12 diseños.
   - El dueño los cambia en cada diseño («Colores de prenda»). Esos colores salen marcados al crear el producto y son las telas del editor de arte.
7. **Láminas de la prenda.** Una lámina 4:5 por diseño.
8. **Subir a la app.** Crear la colección en **Administración → Colecciones** con el arte, las medidas y las tonalidades. Ahí el arte aprobado queda en la base de datos (`frontImage` / `backImage`), y desde ese momento esa es la fuente de verdad.

En la app, cada paso tiene su agente de IA con dos caminos: **Aquí mismo** y **Con ChatGPT, Gemini o Claude**.

**Aprueba el dueño:** el tema, los 12 diseños, las tonalidades y los colores de prenda.

## Paso 2. Fotos en pareja (fotógrafo)

1. **Primero se le pregunta al dueño qué modelos usar.** Puede elegir entre dos caminos:
   - usar la pareja que ya está en **Administración → Modelos** (en CS fueron Mateo y Valentina);
   - generar una pareja nueva que encaje con el tema de la colección. Antes se le muestra la cuota y se espera su aprobación. Los modelos nuevos quedan guardados en Administración → Modelos para usarlos en la campaña y en los videos.

   Siempre es una pareja, hombre y mujer, y la misma pareja en toda la colección.
2. ElevenLabs genera a los modelos con la camiseta lisa en el set de la colección (frente y espalda). Se pide la cuota antes de cada paso.
3. El arte aprobado se estampa en local con perspectiva, pliegues y sombra. El agente mide el cuello, las costuras, la columna y el giro de cada modelo, y valida el resultado antes de mostrarlo.
4. **Si un modelo queda delante del otro:**
   - En la pose se dejan libres las zonas del estampado.
   - Si se tapan, el arte va detrás de quien está adelante, recortado con una máscara.
   - La sombra que uno proyecta sobre el otro pasa sola al estampado, porque el arte toma la luz de la tela. Si es muy marcada, se ajusta a mano.
   - El centro de la espalda se mide con las costuras y los hombros, no con el cuello.
5. Salen tres fotos por diseño: `NN-modelo-frente.jpg`, `NN-modelo-espalda.jpg` y `NN-prenda.jpg`. Se guardan en `api/database/seeders/data/toclex/colecciones/<coleccion>/`.
6. **Mockup de la prenda por color (una vez por colección).** Con el mismo set, ElevenLabs hace la camiseta sola (sin modelo, tipo maniquí invisible), negra y blanca, de frente y de espalda: 4 imágenes, Nano Banana con la foto principal de referencia. Antes se pide la cuota; en CS costaron 1.144 créditos con el descuento.
   - En local se saca la silueta de cada una (PNG con alfa) y se mide con cuadrícula la caja del estampado: centro, borde de arriba y cuánto ocupa un cm de tela (sale del panel de 52 cm de la camiseta básica). El escudo va en el pecho izquierdo de quien la lleva, igual que en las fotos con modelo, nunca centrado. En CS: escudo con centro en 0,58 del ancho y arriba en 0,31 de la altura, espalda centrada arriba en 0,23, y 1 cm = 0,00767 del ancho. Antes de entregar se pintan los 12 diseños para revisarlos. El fotógrafo tiene estas reglas.
   - Se bajan a 1200 px y se guardan en `.../<coleccion>/mockup/`, con un seeder como `ToclexMockupsSeeder` que las deja en la colección.
   - La app pinta cada color de prenda del diseño. La camiseta negra sale de su foto; los demás colores tiñen la blanca sin perder sus sombras. Encima va la versión del arte que le toca a ese color, a la medida del diseño y con los pliegues de la tela. Se ve en **Variantes → En cada color de prenda**, y cada imagen se descarga.

**Aprueba el dueño:** qué modelos (los de siempre o nuevos), la pose y el set (una sola vez), las fotos finales y los mockups de la prenda.

## Paso 3. Imagen principal de la colección

Es la foto que muestra la colección entera en la tienda web: la portada de la página de inicio y de la página de la colección. Muestra **el concepto, no los diseños**.

1. La pareja de la colección en el set, con la idea del tema (en CS: bloques de mármol en bruto, luz de escultura).
2. **Sin ningún texto**: el nombre, el eslogan y los botones los pone la tienda encima.
3. Personas hacia la derecha y espacio libre abajo a la izquierda para el título y los botones.
4. Una toma 16:9 para computador y, si el corte de celular queda chico, una segunda en 4:5 con la misma escena; lo importante al centro.
5. Como lleva las fotos de la pareja y del set de referencia, se hace una sola imagen bien descrita con Nano Banana 3 en 2K (en CS: 382 créditos con 3 referencias).
6. Se guarda como `imagen-principal-16x9.jpg` y `imagen-principal-4x5.jpg` en la carpeta de la colección y se asigna en la app a la colección de la tienda.

**Aprueba el dueño:** la prueba elegida y la final.

## Paso 4. Plan de campaña (campaña)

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

## Paso 5. Imágenes de la campaña (app + local)

1. **En la app:** Campaña → cada pieza → **«Armar con lo que ya hay»**. Arma en el navegador el teaser, las historias, la portada, los carruseles, el catálogo, Marketplace, el lookbook, la invitación y las fotos de clientes. Lo hace con las fotos y el arte de la colección y con el estilo del plan. Se mira la vista previa y se guarda en la pieza.
2. **En local (lote completo):** `recursos/colecciones/<coleccion>/campana/piezas-fuente/` contiene `build.py`, `render.mjs`, `post.py` y `manifest.json`, y renderiza todas las piezas de una vez.
3. Las imágenes finales se copian a `api/.../<coleccion>/campana/<pieza>/`, con su `recursos.json` (16 piezas).

## Paso 6. Reels (Remotion, sin créditos)

1. Los reels 1 a 4 se hacen en `D:\Remotion\toclex` con el arte exacto, las fotos de la pareja, el logo oficial y **el eslogan de la marca** (se toma de Configuración → General → Slogan; hoy «Hazlo tuyo»), nunca escrito a mano.
2. El video se entrega en 1080×1920, a 30 fps y en menos de 20 MB.
3. Gancho en los primeros 0–2 s, el producto antes de los 3 s, el llamado a comprar al final y el logo en una esquina.
4. Sin voz, a menos que el dueño la pida (la locutora es Salomé).

## Paso 7. Reel con modelos en movimiento (estudio de video, con créditos)

1. El agente primero muestra el **guion y la cuota** y espera la aprobación.
2. Clips de **3 s, de frente**, con Kling 3 Pro, hechos a partir de las fotos reales. Después de unos 2 s Kling deforma el estampado y la cara, por eso los clips son cortos.
3. La espalda siempre sale de la foto real o del arte exacto en Remotion, nunca de la IA.
4. **La versión con música solo se hace si el dueño la pide.** En ese caso la canción de la colección se genera en ElevenLabs con aprobación previa (unos 24 s, instrumental), y los cortes se ajustan al ritmo. Sin ese pedido, el reel va con el ambiente y los efectos.
5. Se arma en Remotion: `src/campana/` y una composición por colección en `Root.tsx`.
6. Se revisa cuadro por cuadro antes de mostrarlo. El video va a `reel-2-lanzamiento/` y a su `recursos.json`.

**Costo de referencia (CS, cuenta `elevenlabs-2` con la promo del 50 %):** dos clips de 3 s ≈ 3.054 créditos; la música, solo si se pide, ≈ 180 créditos.

## Paso 8. Subir a producción

1. Se revisa todo: las pruebas de la API, y en la web `tsc`, `eslint`, `vitest` y el `build` sin `.map`.
2. Se hace commit y push a `main` en `api/` y en `web/`, solo cuando el dueño dice "sube todo".
3. Al final el dueño corre en el servidor:

```
php artisan db:seed --class=ToclexCampanaSeeder --force
php artisan db:seed --class=ToclexCampanaRecursosSeeder --force
```

## Lo que se guarda de cada colección

Lo que vive en la app y viaja a producción está en `api/database/seeders/data/toclex/colecciones/`:

```
<coleccion>/NN-modelo-frente.jpg, NN-modelo-espalda.jpg, NN-prenda.jpg   (×12)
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

- Crear los productos de la tienda desde las piezas de la colección, con precio y fecha de lanzamiento.
- Catálogo de WhatsApp y enlaces de Wompi.
- Etiqueta colgante y tarjeta de agradecimiento.
- Fotos en prenda blanca.
