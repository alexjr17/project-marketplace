# Portada de TOCLEX: propuesta (28 dic 2026)

La hizo el agente estratega de tienda. Para hacerla revisó la marca (`contexto-marca.md`), los planes de campaña de CS y NG, las 16 partes de la portada, sus componentes y los datos reales de la base local y de producción. También sacó capturas de la portada local y de toclex.com, en celular (390×844) y en computador (1440×900).

Capturas (mesa de trabajo, no van al repo): `C:\Users\Kondory\AppData\Local\Temp\claude\s\391010480400\scratchpad\portada\`
- `prod-m-00.png`, `prod-m-02.png`, `prod-d-00.png`: toclex.com hoy.
- `local-m-00.png` … `local-m-07.png`, `local-d-00.png` … `local-d-08.png`: la local, con las dos colecciones ya a la venta (así se verá después del 26 de febrero).
- `assets-board.jpg`: fotos que ya hay (zoom con modelo, lámina, mockup por color).

---

## 1. Diagnóstico

### Datos reales que mandan

| Dato | Local | Producción (toclex.com) |
|---|---|---|
| Colecciones a la venta (`/catalogs/tags/stats`) | CS 12 y NG 12 | **ninguna** |
| Colección programada (`upcoming`) | ninguna | **ninguna**: CS todavía no tiene fecha de salida en la app |
| Productos de colección | 24, todos a $45.000 | 0 |
| Existencias / bajo pedido | stock 0 y `madeToOrder` apagado en los 24, así que **todos salen «AGOTADO»** | — |
| Descuentos, pedidos, reseñas | 0, 0, 0 | 0, 0, 0 |
| Categorías con productos | solo «Suéteres» | ninguna |

### Producción hoy: una portada de «Próximamente»

En el celular (`prod-m-00.png`, `prod-m-02.png`), el hero dice **PRÓXIMAMENTE** sobre una lámina con el logo. Debajo, «Lo que viene» tiene 4 láminas iguales y aparece la franja «Nueva colección: muy pronto anunciamos la fecha». La cinta repite «Próximamente · Nuevas temáticas · Muy pronto». «Para ti» trae 4 láminas «Próximamente», «Compra por temática» 2 más, el muro otras 4 y categorías un «PRÓXIMAMENTE». En total, unas **20 veces la misma lámina vacía**.

- **Lo que vende:** nada de la colección. El único llamado útil es «Diseña la tuya».
- **Lo que hace perder ventas:**
  - La campaña de CS empieza el 8 de enero en Instagram, TikTok, Facebook y WhatsApp, y cada pieza cierra con «toclex.com». Quien llega desde un teaser encuentra una tienda vacía: sin la foto de la pareja, sin la fecha, sin cuenta regresiva y sin forma de pedir que le avisen.
  - Todo eso ya existe: la portada de la colección en la base y `LaunchCountdown`. No sale porque la colección no está programada en producción, y porque el hero solo conoce las colecciones que ya salieron.
  - La lámina repetida dice «tienda abandonada», no «drop que viene».

### Local, después de los lanzamientos (`local-m-*`, `local-d-*`)

**Lo que funciona:**
- El hero con la foto de NO GRAVITY es fuerte. El nombre gigante y los 4 productos al lado, en computador, están bien resueltos (`local-d-00.png`).
- Las fotos de la pareja con el estampado se ven de marca grande.
- El personalizador con prenda en video y «Desde $70.000» se diferencia bien.

**Lo que hace perder ventas, de más a menos grave:**

1. **«AGOTADO» en los 24 productos.** Los mosaicos salen grises y con la etiqueta. Una portada no puede vender algo que dice agotado. Es una decisión de negocio que falta (inventario o bajo pedido), no algo de diseño, pero mata cualquier diseño.
2. **Botón «Ofertas» con 0 descuentos.** Está en el hero, en el menú y en la pestaña de «Para ti», y lleva a «No hay ofertas en este momento». Es un callejón sin salida en el lugar más visible.
3. **Lo mismo tres veces.**
   - El hero ya muestra las 2 colecciones con su foto. «Compra por temática» repite las dos mismas fotos en grande (`local-d-03.png`) y la cinta repite los dos nombres.
   - «Para ti» repite los productos del hero con tres pestañas, dos de ellas vacías o falsas: «Más vendidos» con 0 pedidos es igual a «Novedades», y «Ofertas» está vacía.
   - Con 2 colecciones y 1 categoría, la portada mide unos 7.700 px en el celular y la mitad es repetición.
4. **El producto no llena el cuadro en NO GRAVITY.** Las fotos de producto de NG muestran a los dos modelos de espaldas y de cuerpo entero (`p86-small.jpg`, `local-m-02.png`). En una tarjeta de 180 px de ancho, cada estampado mide unos 45 px: no se lee. Las de CS sí están recortadas de la cabeza a los muslos y funcionan (`p68-front.jpg`).
5. **Partes vacías que restan confianza.** «Lo que dicen nuestros clientes» dice «Muy pronto verás aquí las opiniones». «Por tipo de prenda» tiene una sola fila («Suéteres 24»). La franja «Nueva colección: muy pronto anunciamos la fecha» sale aunque no haya nada programado.
6. **No se explica qué se compra.** En ningún lugar dice «diseño completo en la espalda, escudo en el pecho, camiseta negra, DTF, hecha en Sucre». Es lo que hace que $45.000 se entienda, y la lámina de cada diseño lo muestra perfecto, pero la portada no la usa.
7. **El origen no aparece, y vende.** Para el público de 18 a 35 años de Sucre y la costa, «hecha cerca» es una razón de compra (plan de campaña). Hoy solo sale en el texto SEO del final.
8. **Detalles:**
   - En el celular, «HAZLO TUYO» queda encima de la foto, sobre los brazos del modelo.
   - El anillo que marca el cambio de colección usa siempre 7 s (`ROTATE_MS`), aunque la portada diga otro tiempo (`rotateSeconds`). Es un error menor en `HeroCollection.tsx`, línea 472.
   - `DESIGN_SYSTEM.md` §9 dice que sin colecciones a la venta el personalizador pasa a ser el hero. Hoy ya no es así: `studioFirst` llega pero la web no lo usa.

---

## 2. Lo que cuestiono

**De la portada actual**
- **Está hecha para un catálogo grande.** La estructura (cinta de temáticas, mosaico de temáticas, pestañas novedades/más vendidos/ofertas, índice de categorías) sirve para una tienda con 15 temáticas y 8 categorías. TOCLEX tiene 2 colecciones de 12 y una sola prenda. La tienda funciona por **drops**, y la portada no conoce el concepto de «lo que viene».
- **«La parte nunca desaparece»** (las láminas «Próximamente») sirvió para que una tienda vacía no se viera rota. Hoy hace lo contrario: llena la página de vacíos. Una parte sin datos debe esconderse, salvo la que anuncia el lanzamiento.

**De las reglas que me dieron**
- **«El producto llena el cuadro (65–80 %)».** Está bien para láminas y piezas. En la foto de producto en pareja es imposible: dos personas en un 4:5 dejan cada prenda en ~35 %. No lo resuelve la portada, lo resuelve la foto. Propongo que la **primera foto** de cada producto sea un recorte de **una sola persona de espaldas**: sale de las fotos que ya hay, sin créditos. La pareja queda como segunda foto y para el muro.
- **«El acento con clases `app-*`, nunca un color fijo».** Lo respeto en todo lo nuevo. Pero el hero actual tiene `bg-[#1F1D1E]` fijo en el botón «Ver los N productos» (`HeroCollection.tsx`, línea 310). Va a `bg-app-600` cuando se toque.
- **«Presupuesto ajustado».** Por eso la fase 1 no pide ni una foto nueva. Todo sale de lo que ya está en la base: portadas, láminas, fotos con zoom, arte en PNG.

**Del plan de campaña**
- El plan guarda el diseño completo para el día D. Pero la portada de la colección ya muestra THE SIGNATURE, y la página `/coleccion/...` en «Próximamente» ya la usa.
- En la web, quien llegó desde un teaser necesita algo concreto para decidir que vuelve: la foto, la fecha y el precio. Propongo mostrar **la portada de la colección (un diseño)** antes del lanzamiento y guardar **los 12** para el día D. En redes se conserva el misterio. La web es donde se convierte.

**De mis propias ideas (alternativas que descarté)**

| Alternativa | Por qué no |
|---|---|
| A. Personalizador como hero hasta el 15 de enero | Le habla a otro cliente (TU PRENDA) justo cuando toda la campaña empuja CS. Quien llega desde el teaser busca la colección, no un editor. |
| B. Página de captura de correo (waitlist con formulario) | El público cierra por chat y hoy no existe envío de correos masivos. Un formulario que nadie usa después es un costo. WhatsApp ya es el canal: un botón «Avísame por WhatsApp» con mensaje listo cuesta cero y le entrega al dueño una lista real de interesados. El formulario propio queda para la fase 2. |
| C. Rehacer la portada como una sola página de campaña por colección | Cada lanzamiento obligaría a rehacerla, y el dueño no lo puede hacer sin código. |
| D. Seguir rotando colecciones en el hero cada 7 s | Con 2 colecciones, la rotación esconde la nueva la mitad del tiempo, y un carrusel que pasa solo se lee menos (NN/g). Elegí que el hero se quede en la **más nueva** y que la otra esté a un toque. |
| **E. (elegida)** | Una sola portada, armada por estado, que cambia sola con los datos. «Lo que viene» manda mientras no haya nada a la venta. Al salir CS, CS manda y NG queda como franja con su cuenta. Al salir NG, NG manda y CS sigue debajo. Lo vacío se esconde y no hay que correr Artisan el día del lanzamiento. |

---

## 3. A quién le habla y qué tiene que pasar en 5 segundos

**Quién:** gente de 18 a 35 años de Sincelejo, Sampués y la costa. Viste urbano, llega desde un reel o un estado de WhatsApp en el celular y prefiere cerrar por chat. Compra cuando la camiseta dice algo de quien la lleva, se ve de marca grande y está hecha cerca (planes de CS y NG).

**En los primeros 5 segundos tiene que entender, sin hacer scroll:**
1. Qué es: una colección de camisetas con un diseño grande en la espalda.
2. Que se ve de marca: la foto de la pareja con el estampado.
3. Cuándo o cuánto: «Sale el viernes 15 de enero, 12:00 m.» con cuenta regresiva, o «$45.000».
4. Qué hacer: un solo botón principal. Antes del lanzamiento, «Avísame por WhatsApp»; después, «Ver las 12».

**Camino a la compra (celular):**
- Hero (colección + 4 productos) → los 12 en cuadrícula (cada uno con su virtud en una línea, en la ficha) → ficha del producto → talla y color → carrito o WhatsApp.
- Para quien todavía no se decide: la lámina «espalda + escudo» explica el producto, los beneficios quitan dudas (envío, chat), el muro de fotos da ganas y el personalizador le ofrece la alternativa «diseña la tuya».

---

## 4. La portada propuesta, sección por sección

El orden es el mismo para todas las etapas. Cada parte se muestra o se esconde sola según los datos.

| # | id | Tipo | Qué muestra | Por qué |
|---|---|---|---|---|
| 1 | `drop-a1` | **`toclexDrop` (nuevo)** | Antes de que salga cualquier colección: el hero completo de la próxima (portada 4:5 / 16:9, nombre, fecha, cuenta regresiva, «Avísame por WhatsApp»). Con algo ya a la venta: una franja compacta de la próxima. Sin nada programado: nada. | Reemplaza a `upcoming` y al hero vacío. Es la pieza que hoy falta para que la campaña tenga dónde aterrizar. |
| 2 | `hero-a1` | `hero` | La colección más nueva a la venta con sus 4 productos. Con nada a la venta se esconde (dato de código nuevo `whenEmpty`). | El hero que ya funciona, sin el «Ofertas» sin ofertas. |
| 3 | `grid-ng` | `productGrid` | Los 12 de NO GRAVITY (se ve solo desde el 26 de febrero: sin productos publicados, la parte no se muestra). | Lo más nuevo, completo. |
| 4 | `grid-cs` | `productGrid` | Los 12 de CONSTRUCTED SPIRITS. | Elegir «cuál te toca». |
| 5 | `anatomia-a1` | `imageText` | Lámina de THE SIGNATURE: espalda, escudo y cómo se lleva. | Explica qué se compra por $45.000. |
| 6 | `razones-a1` | `benefits` | 4 razones reales. | Quita las dudas antes de la ficha. |
| 7 | `muro-a1` | `streetWall` | Fotos con modelo de los productos más nuevos. Con menos de 4, se esconde (`whenEmpty`). | Deseo: cómo se ve puesta. |
| 8 | `studio-a1` | `studio` | TU PRENDA: personalizador con prenda en video. | La otra mitad del negocio, separada de las colecciones como pide la marca. |
| 9 | `faq-a1` | `faq` | Respuesta citable y preguntas frecuentes (SEO, con el H1). | Google y dudas. |
| — | ocultas | `showcase`, `tagBento`, `tagMarquee`, `categories`, `reviews` | Se quedan en el documento con `hidden: true` para encenderlas cuando tengan sentido (ver §8). | Hoy repiten o están vacías. |

### Textos y valores exactos

**1. `toclexDrop`** (nuevo; datos en §6)
- `title`: vacío (usa el nombre de la colección: CONSTRUCTED SPIRITS).
- `text`: «Doce camisetas, una virtud en cada espalda. Diseñadas y estampadas en Sucre.»
- `buttonLabel`: «Avísame por WhatsApp».
- `whatsappText`: «Hola TOCLEX, quiero que me avisen cuando salga {coleccion}.» El componente pone el nombre.
- `secondLabel`: «Mientras tanto, diseña la tuya» · `secondLink`: `/personaliza`.
- Al lado de la fecha va el precio, si el dueño lo confirma: «Desde $45.000». Por eso es un dato aparte, `showPrice` (`yes`/`no`), que por defecto queda en `no` hasta que el precio sea final.

**2. `hero`**
- `signature`: «Diseñadas y estampadas en Sucre» (31 de 40). Reemplaza al eslogan, que ya cierra el personalizador, y vende el origen.
- `buttonLabel`: «Ver las 12».
- `secondLabel`: «Diseña la tuya» · `secondLink`: `/personaliza`. Así se quita «Ofertas» mientras no haya descuentos.
- `rotate`: `no`.
- `tags` (código): `['no gravity', 'constructed spirits']`. NG no está a la venta hasta el 26 de febrero, así que hasta entonces el hero muestra solo CS. Ese día NG queda primera sin tocar nada.
- `rotateSeconds` (código): 8. Solo cuenta si el dueño vuelve a encender la rotación.
- `whenEmpty` (código, nuevo): `hide`.

**3. `productGrid` NO GRAVITY**
- `title`: «Lo de todos los días, de otro planeta.»
- `source` `tag`, `tag` `no gravity`, `count` 12, `layout` `grid`.
- `buttonLabel`: «Ver NO GRAVITY» · `link` `/coleccion/no-gravity`.

**4. `productGrid` CONSTRUCTED SPIRITS**
- `title`: «Lo que te construye, llévalo puesto.»
- `source` `tag`, `tag` `constructed spirits`, `count` 12, `layout` `grid`.
- `buttonLabel`: «Ver CONSTRUCTED SPIRITS» · `link` `/coleccion/constructed-spirits`.
- Los títulos son las frases de campaña aprobadas, no un genérico «Lo más nuevo».
- Las dos en cuadrícula de 2 columnas en el celular y 4 en computador, con la tarjeta única de la tienda (foto 4:5, al pasar el mouse la espalda, nombre, precio y los 4 colores en puntos). La cuadrícula le gana al carrusel para elegir entre 12: se ven todos con el pulgar y nada queda escondido a la derecha.
- Para que llenen el cuadro, la primera foto de cada producto de NG tiene que ser de una sola persona (§8).

**5. `imageText`**: cómo es la camiseta
- `image`: `/uploads/designs/toclex-constructed-spirits-01-prenda.jpg` (lámina 4:5 de THE SIGNATURE, ya en la base como `mockupImage`).
- `imageAlt`: «Lámina de THE SIGNATURE: camiseta negra con el diseño en la espalda y el escudo en el pecho.»
- `title`: «El diseño en la espalda. El escudo en el pecho.»
- `text`: «Cada camiseta lleva su diseño completo atrás y su escudo adelante. Camiseta básica unisex en negro y tres colores más, tallas S a XL, estampado DTF. La diseñamos y la estampamos en Sucre.»
- `buttonLabel`: «Ver THE SIGNATURE» · `link`: `/producto/the-signature`.
- `imageSide` `left`, `tone` `white`.
- La lámina es el único lugar donde el arte ocupa casi todo el cuadro y además explica las dos caras: es la regla del 65–80 % cumplida con lo que ya existe.

**6. `benefits`** (`tone` `paper`, sin título)
- `truck`: «Envíos a 6 departamentos» / «Sucre, Córdoba, Bolívar y tres más. El costo lo ves antes de pagar.»
- `chat`: «¿Prefieres el chat?» / «Escríbenos por WhatsApp y te mandamos el link de pago.»
- `sparkles`: «Diseño propio» / «Arte de TOCLEX hecho para cada colección, no imágenes bajadas de internet.»
- `brush`: «O hazla tuya» / «Sube tu foto o tu frase y mira cómo queda antes de pagar.»
- Las 6 zonas salen de la configuración de envíos. «Pago seguro» y «Cambios» no van mientras Wompi y los días para cambios no estén definidos: nada de promesas inventadas.

**7. `streetWall`**
- `title`: «Así se lleva».
- `subtitle`: «Toca una foto para ver el diseño.»
- El subtítulo de hoy («para tu marca, tu equipo, un evento») habla de personalización encima de fotos de colección: no encaja.

**8. `studio`**
- `title`: «Tu idea, en tu prenda.» · `highlight`: «Hazlo tuyo.» · `text`: el de `home-texts.php`.
- Baja al final a propósito. Es la segunda decisión del visitante, no la primera.

**9. `faq`**: sin cambios.

---

## 5. Cómo cambia en cada etapa (solo con los datos, sin correr Artisan ese día)

| Etapa | Qué se ve, en orden | Qué tiene que estar hecho antes |
|---|---|---|
| **Hasta el vie 15 ene 12:00** (expectativa CS) | `toclexDrop` en modo hero: portada de CS, «Sale el viernes 15 de enero, 12:00 m.», cuenta regresiva, «Avísame por WhatsApp» y «Mientras tanto, diseña la tuya». Hero, cuadrículas y muro escondidos (no hay nada a la venta). Luego la lámina, los beneficios, el personalizador y las preguntas. Una página corta, sin una sola lámina «Próximamente». | En producción, CS **programada** el 15/01 12:00 (Colecciones → Lanzamiento) con sus productos cargados por el seeder, y la fase 1 hecha (§6). |
| **Vie 15 ene 12:00: lanzamiento CS** | La cuenta llega a cero y la parte vuelve a pedir los datos. CS ya está a la venta, así que `toclexDrop` desaparece (NG todavía no está programada) o se vuelve franja si NG ya tiene fecha. Aparecen solos el hero de CS («Ver las 12»), la cuadrícula de los 12 y el muro. | Productos **a la venta**: existencias o «bajo pedido». Si no, la portada abre con 12 «AGOTADO». |
| **16 ene → 26 feb 12:00** (NG en camino) | Hero CS → cuadrícula CS → … y, en cuanto NG quede programada, la franja compacta de `toclexDrop` arriba del hero: «NO GRAVITY · Sale el viernes 26 de febrero» + cuenta + «Avísame por WhatsApp». La expectativa corta de NG (23 a 25 de feb) llega a una portada que ya la anuncia. | NG programada el 26/02 12:00 en producción. |
| **Desde el 26 feb** | Hero NG (primera en `tags`; CS a un toque en el selector) → los 12 de NG → los 12 de CS → lámina → beneficios → muro → personalizador. Sin franja hasta que haya una COLLECTION 03 programada. | NG a la venta, igual que CS. |
| **Después** | Cada colección nueva se agrega al principio de `tags` y con su `productGrid`. Con 3 o más colecciones se puede encender `tagBento` y quitar la cuadrícula de la más vieja. Las reseñas se encienden cuando haya 3 aprobadas. | Un cambio en `home-page.php` por colección, que viaja con su seeder. |

Se puede volver a la versión anterior en «Versiones» del editor si algo no gusta.

---

## 6. Secciones nuevas para TOCLEX

### 6.1 `toclexDrop`: «Lo que viene» (fase 1, la única imprescindible)

- **Definición:** `api/app/Services/Pages/sections/licencias/toclex/toclexDrop.php` · `max` 1.
- **Componente:** `web/src/pagebuilder/licencias/toclex/ToclexDrop.tsx` (con `lazy()` en `licencias/index.ts`).
- **Datos:**

| Dato | Clase | Máx. | Por defecto |
|---|---|---|---|
| `title` | text | 60 | vacío = nombre de la colección |
| `text` | text | 160 | «Doce camisetas, una virtud en cada espalda. Diseñadas y estampadas en Sucre.» |
| `buttonLabel` | text | 30 | «Avísame por WhatsApp» |
| `whatsappText` | text | 160 | «Hola TOCLEX, quiero que me avisen cuando salga {coleccion}.» |
| `secondLabel` | text | 40 | «Mientras tanto, diseña la tuya» |
| `secondLink` | link | — | `/personaliza` |
| `showPrice` | choice yes/no | — | `no` |
| `image`, `imageMobile` | image | — | vacío = la portada de la colección |

- **Fuente:**
  - `upcoming` del `RenderContext`, que ya llega desde `/catalogs/collections/storefront`.
  - `useTags()` para saber si hay algo a la venta.
  - El número de WhatsApp de Ajustes, el mismo del botón flotante. Nada nuevo en la API.
- **Comportamiento:**
  - **Nada a la venta + `upcoming`**: hero a pantalla completa.
    - En celular: foto 4:5 de lado a lado (`coverMobile`), nombre gigante con el mismo tamaño adaptable del hero, línea de fecha («Sale el viernes 15 de enero, 12:00 m.»), `LaunchCountdown tone="dark"` en 4 casillas, y los botones en columna a todo el ancho: el principal en `bg-accent text-accent-ink`, el segundo con borde.
    - En computador: la foto 16:9 a la izquierda (60 %) y el bloque de texto y cuenta a la derecha.
    - Nada se parte en 360 px: las casillas de la cuenta ya están en `grid-cols-4 gap-2`.
  - **Algo a la venta + `upcoming`**: franja de 1 fila sobre el carbón de la marca (`bg-app-900`).
    - Miniatura 4:5 de 72 px, «NO GRAVITY · viernes 26 de febrero», cuenta compacta y botón «Avísame».
    - En celular, en dos renglones y con el botón a todo el ancho.
  - **Sin `upcoming`**: no se pinta.
  - **Al llegar la hora** (`onDone` de `LaunchCountdown`): se invalidan `collections:storefront` y `tags:stats` en `useStoreData`, y la portada pasa sola al estado siguiente.
- **Medición:** evento `generate_lead` con `method: whatsapp` y la colección. Así el dueño sabe cuántos «Avísame» hubo.
- **Costo:** medio día. Reusa `LaunchCountdown`, `assetUrl`, el formato de fecha de `UpcomingBand` y las clases del hero. Más su prueba en `sections.test.tsx`.

### 6.2 `whenEmpty` en `hero` y `streetWall` (fase 1)

- Un dato solo de código (`'code' => true`, `choice` `placeholder|hide`, por defecto `placeholder` para no cambiar las otras licencias).
- Con `hide`, el hero sin colecciones ni productos y el muro con menos de 4 fotos devuelven `null` en vez de las láminas «Próximamente».
- **Costo:** 1–2 horas.
- De paso se corrigen dos cosas: el anillo con `rotateMs` (línea 472) y el botón con `#1F1D1E` fijo pasa a `bg-app-600` (línea 310).

### 6.3 `toclexDesigns`: «Los 12» (fase 2, después del lanzamiento de CS)

- Una cuadrícula de los 12 diseños de una colección con el **arte en PNG** (`backImage`) sobre el color del set, ocupando el ~80 % del cuadro. Debajo, nombre, la primera línea de su texto de campaña («Nadie firma por ti.», «Soy de aquí.») y el precio. Cada uno lleva a su producto.
- Es la versión web del carrusel «Los 12» y cumple la regla del cuadro mejor que cualquier foto en pareja.
- **Datos:** `collection` (kind `collection`), `title`, `showLine` (yes/no).
- **Necesita:** una lectura pública nueva, `GET /catalogs/collections/{slug}/pieces`, solo para colecciones ya salidas: nombre, `backImage`, `productId`, la línea corta y el precio del producto. La línea sale de `descripciones.json` (ya viaja con el seeder) y se guarda en la pieza.
- En celular, 2 columnas con el arte cuadrado; en computador, 4.
- **Costo:** ~1 día (servicio + controlador + ruta pública + componente + pruebas).
- Cuando exista, reemplaza a `grid-cs` / `grid-ng` o va encima de ellas.

### 6.4 Lista de espera propia (fase 2, solo si «Avísame por WhatsApp» funciona)

- Un campo de celular con «Avísame», guardado en Contactos con la etiqueta de la colección, y un aviso automático por WhatsApp a la hora del lanzamiento.
- Necesita la conexión de Meta por licencia, que está pendiente.
- **Costo:** 2–3 días. No antes de medir la fase 1.

---

## 7. Documento listo para `home-page.php`

Va en `api/database/seeders/data/toclex/home-page.php` en lugar del `return null;`. El archivo revisa si las partes nuevas ya existen:
- Mientras `toclexDrop` no esté hecho, usa la franja `upcoming` de siempre.
- Mientras `whenEmpty` no exista, no lo manda, para que el validador no rechace el documento.

Así se puede publicar hoy y mejora solo cuando se hagan las fases.

```php
<?php

/**
 * Portada de TOCLEX (docs/licencias/toclex/portada-propuesta.md). Una sola portada que cambia sola con
 * los datos: lo que viene (toclexDrop) manda mientras nada esté a la venta; después, la colección más
 * nueva en el hero y sus 12 productos. Las partes que hoy repiten o están vacías quedan ocultas.
 */
$sections = base_path('app/Services/Pages/sections');
// Parte nueva de TOCLEX (§6.1). Sin ella, la franja «upcoming» de siempre.
$hasDrop = is_file("$sections/licencias/toclex/toclexDrop.php");
// Dato de código nuevo (§6.2): esconder el hero y el muro cuando no hay nada que mostrar.
$heroDef = require "$sections/hero.php";
$hasWhenEmpty = isset($heroDef['settings']['whenEmpty']);
$whenEmpty = $hasWhenEmpty ? ['whenEmpty' => 'hide'] : [];

$section = fn (string $id, string $type, array $settings = [], bool $hidden = false, array $blocks = []) => [
    'id' => $id, 'type' => $type, 'hidden' => $hidden, 'settings' => $settings, 'blocks' => $blocks,
];

return [
    'schema' => 1,
    'sections' => [
        // 1. Lo que viene: hero completo antes del primer lanzamiento; franja después. [NUEVA §6.1]
        $hasDrop
            ? $section('drop-a1', 'toclexDrop', [
                'title' => '',
                'text' => 'Doce camisetas, una virtud en cada espalda. Diseñadas y estampadas en Sucre.',
                'buttonLabel' => 'Avísame por WhatsApp',
                'whatsappText' => 'Hola TOCLEX, quiero que me avisen cuando salga {coleccion}.',
                'secondLabel' => 'Mientras tanto, diseña la tuya',
                'secondLink' => '/personaliza',
                'showPrice' => 'no',
            ])
            : $section('upcoming-a1', 'upcoming'),

        // 2. La colección más nueva a la venta. NG va primero: no sale hasta el 26 de febrero.
        $section('hero-a1', 'hero', [
            'signature' => 'Diseñadas y estampadas en Sucre',
            'buttonLabel' => 'Ver las 12',
            'secondLabel' => 'Diseña la tuya',
            'secondLink' => '/personaliza',
            'rotate' => 'no',
            'tags' => ['no gravity', 'constructed spirits'],
            'rotateSeconds' => 8,
        ] + $whenEmpty), // whenEmpty: [NUEVO §6.2]

        // 3 y 4. Los 12 de cada colección (sin productos publicados, la parte no se ve).
        $section('grid-ng', 'productGrid', [
            'title' => 'Lo de todos los días, de otro planeta.',
            'source' => 'tag',
            'tag' => 'no gravity',
            'count' => 12,
            'layout' => 'grid',
            'buttonLabel' => 'Ver NO GRAVITY',
            'link' => '/coleccion/no-gravity',
        ]),
        $section('grid-cs', 'productGrid', [
            'title' => 'Lo que te construye, llévalo puesto.',
            'source' => 'tag',
            'tag' => 'constructed spirits',
            'count' => 12,
            'layout' => 'grid',
            'buttonLabel' => 'Ver CONSTRUCTED SPIRITS',
            'link' => '/coleccion/constructed-spirits',
        ]),

        // 5. Qué se compra: la lámina de THE SIGNATURE (espalda + escudo).
        $section('anatomia-a1', 'imageText', [
            'image' => '/uploads/designs/toclex-constructed-spirits-01-prenda.jpg',
            'focal' => [50, 40],
            'imageAlt' => 'Lámina de THE SIGNATURE: camiseta negra con el diseño en la espalda y el escudo en el pecho.',
            'title' => 'El diseño en la espalda. El escudo en el pecho.',
            'text' => 'Cada camiseta lleva su diseño completo atrás y su escudo adelante. Camiseta básica unisex en negro y tres colores más, tallas S a XL, estampado DTF. La diseñamos y la estampamos en Sucre.',
            'buttonLabel' => 'Ver THE SIGNATURE',
            'link' => '/producto/the-signature',
            'imageSide' => 'left',
            'tone' => 'white',
        ]),

        // 6. Razones reales (sin pago seguro ni cambios hasta que estén definidos).
        $section('razones-a1', 'benefits', ['title' => '', 'tone' => 'paper'], false, [
            ['id' => 'envio', 'type' => 'benefit', 'settings' => ['icon' => 'truck', 'title' => 'Envíos a 6 departamentos', 'text' => 'Sucre, Córdoba, Bolívar y tres más. El costo lo ves antes de pagar.']],
            ['id' => 'chat', 'type' => 'benefit', 'settings' => ['icon' => 'chat', 'title' => '¿Prefieres el chat?', 'text' => 'Escríbenos por WhatsApp y te mandamos el link de pago.']],
            ['id' => 'propio', 'type' => 'benefit', 'settings' => ['icon' => 'sparkles', 'title' => 'Diseño propio', 'text' => 'Arte de TOCLEX hecho para cada colección, no imágenes bajadas de internet.']],
            ['id' => 'tuya', 'type' => 'benefit', 'settings' => ['icon' => 'brush', 'title' => 'O hazla tuya', 'text' => 'Sube tu foto o tu frase y mira cómo queda antes de pagar.']],
        ]),

        // 7. Así se lleva (se esconde con menos de 4 fotos cuando exista whenEmpty).
        $section('muro-a1', 'streetWall', [
            'title' => 'Así se lleva',
            'subtitle' => 'Toca una foto para ver el diseño.',
        ] + $whenEmpty), // whenEmpty: [NUEVO §6.2]; no está en streetWall.php hasta la fase 1

        // 8. TU PRENDA.
        $section('studio-a1', 'studio', [
            'title' => 'Tu idea, en tu prenda.',
            'highlight' => 'Hazlo tuyo.',
            'text' => 'Sube una foto, tu logo o esa frase que te representa. Mira cómo queda en la prenda antes de pagar; nosotros la estampamos y te la enviamos.',
        ]),

        // 9. Preguntas frecuentes (SEO y H1).
        $section('faq-a1', 'faq'),

        // Ocultas hasta que tengan sentido (§8): con 2 colecciones repiten, y sin pedidos ni reseñas están vacías.
        $section('showcase-a1', 'showcase', ['title' => 'Para ti'], true),
        $section('bento-a1', 'tagBento', ['title' => 'Compra por colección'], true),
        $section('marquee-a1', 'tagMarquee', [], true),
        $section('categorias-a1', 'categories', ['title' => 'Por tipo de prenda'], true),
        $section('resenas-a1', 'reviews', ['title' => 'Lo que dicen quienes ya la tienen', 'subtitle' => 'Opiniones de compras verificadas'], true),
    ],
];
```

Notas del documento:
- Los ids cumplen `^[a-z][a-zA-Z0-9-]{0,39}$` y ninguno se repite.
- Todo dato es de su archivo `sections/*.php`, salvo los marcados `[NUEVO]` / `[NUEVA]`, que solo se mandan si existen.
- `whenEmpty` de `streetWall` también se manda según el hero. Si en la fase 1 se hace solo en el hero, hay que revisar `streetWall.php` aparte: cambiar `$whenEmpty` del muro por su propia revisión, como `$hasWhenEmpty`.
- La imagen de la lámina existe en local (`mockupImage` de la pieza 1). En producción llega con `ToclexFotosColeccionSeeder`: hay que confirmar que esa ruta exista allá antes de publicar.
- `/producto/the-signature` es la ruta de la ficha (`productUrl` usa el slug).
- Probado el 28 dic con `SectionValidator` en la base local: el documento pasa (14 partes; sin las fases hechas, la 1 es `upcoming`).
- Al publicarse, ToclexSeeder lo sube como versión nueva: `php artisan db:seed --class=ToclexSeeder --force`.

---

## 8. Lo que debe decidir el dueño (solo negocio) y lo que falta producir

**Decisiones de negocio (antes del 7 de enero, fecha del plan de CS):**
1. **¿Inventario o bajo pedido para CS y NG?** Hoy los 24 dicen «AGOTADO» y el seeder los deja así (`madeToOrder` en `false` para las dos). Sin esto, ninguna portada vende.
   - Si es bajo pedido: ¿qué tiempo de entrega decimos?
2. **Precio final de $45.000** (con el costo del empaque). Con eso se enciende `showPrice` en «Lo que viene».
3. **Programar los lanzamientos en producción:** CS el viernes 15 de enero a las 12:00 y NG el viernes 26 de febrero a las 12:00 (Administración → Colecciones → Lanzamiento). Hoy toclex.com no tiene nada programado y por eso no sale la cuenta regresiva.
4. **¿Habrá descuentos de lanzamiento?** Si no, «Ofertas» se va del hero (ya en la propuesta) y conviene quitarla del menú.
5. **Confirmar el número de WhatsApp** que recibe los «Avísame» (hoy +57 324 859 2330 en `brand.php`) y quién los responde el día del lanzamiento.

**Lo que falta producir (sin créditos):**
1. **Primera foto de producto de NO GRAVITY con una sola persona de espaldas.** Es un recorte 4:5 de `NN-modelo-espalda.jpg`, de la cabeza a los muslos, como el `-zoom` de CS. Queda como `NN-modelo-espalda-zoom.jpg` en `no-gravity/productos/` y entra con el seeder de productos. Hoy cada estampado de NG mide ~45 px en la tarjeta.
2. **La línea corta de cada diseño** («Nadie firma por ti.», «Suelta lo que te pesa.»…). Ya está en los planes de campaña; solo hay que llevarla a `descripciones.json` para la fase 2.
3. **Fase 1 de código** (sesión principal): `toclexDrop` (§6.1), `whenEmpty` en `hero` y `streetWall` y las dos correcciones (§6.2), y este documento en `home-page.php`. Medio día a un día con pruebas.
4. **Actualizar `DESIGN_SYSTEM.md` §9**: la estructura de la portada y lo de `studioFirst` ya no son así.

**Cuándo encender lo oculto:**
- `reviews`: con 3 o más reseñas aprobadas.
- `tagBento`: con 3 o más colecciones a la venta (y entonces quitar la cuadrícula de la más vieja).
- `categories`: con 3 o más tipos de prenda con productos (cuando salgan buzo y gorra de la colección).
- `showcase`: cuando haya pedidos y descuentos que hagan útiles «Más vendidos» y «Ofertas».

---

### Fuentes
- Baymard Institute, usabilidad de la portada en el celular: https://baymard.com/blog/mobile-homepage-usability y navegación por categorías: https://baymard.com/research-articles/ecommerce-navigation-best-practice
- Replo, páginas de drop: https://www.replo.app/blog/product-drop-page-how-to-run-a-successful-launch
- Trikko, guía de drops: https://nestmarketing.beehiiv.com/p/product-drop-guide-trikko
- Planes de campaña: `api/database/seeders/data/toclex/colecciones/*-campana.json` (público, idea, frases y calendario).

---

## Rediseño v2 (28 dic 2026, diseñador de la tienda)

El dueño rechazó la v1: «solo colocaste secciones». Tenía una cuadrícula de 12 por colección, la lámina de THE SIGNATURE, cuatro beneficios y el muro: 10.753 px en el celular, y más de la mitad eran productos repetidos.

**Estructura nueva (cuatro tiempos):**
1. `toclexDrop`: lo que viene. Antes del lanzamiento es el inicio; después, una franja corta.
2. `hero`: las colecciones. Pasan solas cada 8 s (`rotate: yes`) y el cliente puede elegir.
3. `toclexPicks` (nuevo): «Lo nuevo». Una sola cuadrícula que mezcla las colecciones (una de cada una por turno, desde el 5.º producto porque los 4 primeros ya están en el hero). Abre con una foto grande con modelo. Cada producto se muestra con **la lámina de su diseño** (`GET /api/img/sheet/{id}/front`, la casilla «Prenda» del diseño), donde la prenda llena el cuadro; al pasar el mouse sale la foto puesta. Debajo van 4 razones en una línea y «Ver todo el catálogo · N». La lámina explica lo que se compra (espalda, frente y escudo), así que sobran la lámina de THE SIGNATURE y los beneficios.
4. `studio` con `layout: compact` (dato de código): sin la fila de prendas y con la vitrina en 4:3 en el celular.
5. `faq` (SEO y H1).

El muro, las reseñas, el bento, la cinta, las categorías y «Para ti» quedan ocultos.

**Altura en el celular (390 px):** antes 10.753 px, ahora 5.418 px. Antes del lanzamiento: 3.677 px. En el computador (1440 px): antes 8.614 px, ahora 4.491 px.

## Hero v3 (2026-12-28)

Tres heroes propios de TOCLEX con los mismos datos (`api/app/Services/Pages/sections/licencias/toclex/toclexHero*.php`,
`web/src/pagebuilder/licencias/toclex/ToclexHero*.tsx`, lo común en `heroShared.ts`). Se cambia con `$hero` en
`api/database/seeders/data/toclex/home-page.php`:

- `toclexHeroStories` «Historias» (puesto): círculos de colecciones + «Diseña la tuya»; cada colección cuenta su portada
  y tres diseños puestos con precio y «Ver el diseño». Avanza sola, se pausa con el dedo y deja de avanzar tras el primer toque.
- `toclexHeroCover` «Portada»: foto de campaña a sangre, nombre como cabezote ajustado al ancho, idea de campaña, sumario numerado.
- `toclexHeroWall` «Muro»: las 12 espaldas corriendo sobre carbón (2 filas / 3 columnas), cada una a su producto.

Todos: solo colecciones con productos a la venta (cambian solos con la fecha); sin nada a la venta no se pintan y manda
`toclexDrop`. La frase de campaña y el número de cada colección van en `lines` («colección | 02 | frase»).
Lo nuevo: la foto grande con modelo solo en computador (`feature => 'desktop'`), 3 razones. La franja «Lo que viene» va sobre carbón.

## Hero v4 (2026-12-28): más tienda

El dueño, de «Historias»: le gusta, pero «no es muy tienda», el espacio está mal aprovechado (en el computador, huecos
y producto chico) y teme que lo raro incomode. Tres conceptos nuevos con los mismos datos (se cambia con `$hero`);
A, B y C siguen disponibles. Lo común de los tres: precio, colores y producto grande en el primer pantallazo; en el
celular nada pasa solo (Baymard: el cambio solo en el celular lleva a donde no se quería).

- `toclexHeroRack` «Perchero» (puesto): el nombre de la colección de lado a lado y, colgadas encima, la campaña, los
  12 diseños (foto puesta, nombre, precio, colores; al pasar el mouse, de frente) y «Ver los 12». Se corre de lado
  con el dedo o las flechas. Es la forma de comprar que el cliente ya conoce de las apps. Hero de 502 px en 390.
- `toclexHeroShowcase` «Vitrina»: «Historias» reordenada. La historia (campaña + 5 diseños) a la izquierda y la caja de
  compra a la derecha: nombre, frase (primera línea de la descripción), precio, colores que cambian la foto a la maqueta
  de ese color, tallas, «Comprar» y la fila de cuadros con nombre y precio. En el celular la caja va debajo de la foto.
- `toclexHeroIndex` «Lista del drop»: la colección entera numerada, una fila por diseño con nombre grande y precio; en
  el computador la foto de la izquierda cambia al diseño señalado; en el celular 6 filas con la lámina y «Ver los 12».

Pendiente del dueño: todos los productos tienen existencias 0 y no son «bajo pedido», así que todos dicen «Agotado» y
el botón dice «Ver el diseño». Hay que cargar el inventario o marcar la colección como bajo pedido.

## Encabezado (por código, 2026-12-28)

- Se define por licencia en `api/database/seeders/data/<clave>/header.php` (datos en `api/app/Services/Pages/header.php`), lo publica el seeder con `StoreHeaderService::publishFromCode` en `settings.header_settings` y la tienda lo recibe en `/settings/public` → `header`. Sin nada guardado: el clásico de siempre (la demo no cambia). El dueño no lo edita en el panel.
- TOCLEX usa `bar` en el color de marca: una línea carbón que sigue al hero (Perchero o Historias), plana arriba y con línea y sombra al bajar (`lift`). Menú: Tienda · No Gravity · Constructed Spirits (cada colección nueva se agrega después de «Tienda»). Sin banda de categorías (había una sola, «Suéteres», y «Ofertas» llevaba a una lista vacía).
- Sin barra de abajo en el celular (`mobileBar: none`): el carrito y la búsqueda quedan arriba a un toque, el menú lateral lleva cuenta, favoritos, carrito y «Diseña la tuya»; el hero gana ~60 px. Para volver a ella: `'mobileBar' => 'tabs'`.
- Se quitó «Diseña la tuya» del hero (`secondLabel` vacío): ya está en el encabezado, justo encima.
