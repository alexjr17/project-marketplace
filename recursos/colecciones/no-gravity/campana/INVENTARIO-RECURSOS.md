# NO GRAVITY: inventario de los recursos ya subidos (revisión 2026-12-29)

> Revisé, una por una en hojas de contacto, las 209 imágenes y los 17 videos que hay en `api/database/seeders/data/toclex/colecciones/no-gravity/campana/` (los que carga el seeder de recursos de campaña por el título exacto de cada pieza). En los videos revisé cuadros sueltos cada medio segundo.
> Veredictos: **bien** (se queda), **ajustar** (se corrige sobre el mismo archivo o el mismo lote) y **rehacer** (sale un archivo nuevo). Nada de esto gasta créditos de ElevenLabs.
> Quién lo hace: **lote local** = `recursos/colecciones/no-gravity/campana/piezas-fuente/build.py` (Python, PIL), o la app con «Armar con lo que ya hay»; **Remotion** = `videos-toclex`. Después la sesión principal vuelve a correr el seeder.
> Al día de esta revisión no se ha rehecho ningún archivo de NG: esta tabla es la lista de trabajo.

## Resumen

La colección 2 está bien hecha en lo grueso: la órbita, los planetas y los elementos que se escapan aparecen en las piezas, la prenda llena el cuadro y los textos pasan la prueba de la calle. El catálogo de WhatsApp ya usa la **ficha** (la estructura de la lámina con texto), que es lo que pidió el dueño. Los problemas son de acabado: recortes que cortan a una persona, el logo oscuro sobre camiseta negra, la zona segura de los reels y las portadas del Reel 4.

| Veredicto | Archivos |
|---|---|
| Bien | 159 imágenes y 14 videos |
| Ajustar o rehacer | 50 imágenes (24 fotos de espalda del catálogo y Marketplace, 10 frentes de Marketplace, 12 portadas del Reel 4, 1 del lookbook y 3 portadas de los Reels 1 y 2) y 3 videos (Reel 1 y las dos versiones del Reel 2) |

## Pieza por pieza

| # | Pieza (carpeta) | Archivos | Veredicto | Qué está mal | Especificación del arreglo | Quién |
|---|---|---|---|---|---|---|
| 1 | Teaser 1 · El tinto (`teaser-1-el-tinto`) | 1 jpg | Bien | Recorte del vapor que se vuelve galaxia, se entiende sin revelar el diseño | Nada | — |
| 2 | Reel 1 · Teaser (`reel-1-teaser`) | 1 jpg + 1 mp4 | Ajustar | El título queda a unos 150 a 180 px del borde de arriba, debajo de la barra de Instagram y TikTok | Todo texto desde y ≥ 260 y por encima de y ≤ 1580 en 1080×1920. Regenerar la portada con el mismo cuadro | Remotion |
| 3 | Teaser 2 · La hamaca (`teaser-2-la-hamaca`) | 2 jpg | Bien | Feed y estado bien encuadrados | Nada | — |
| 4 | Historias de cuenta regresiva · El despegue | 4 jpg | Bien | Textos relativos («faltan…») coinciden con su día en el calendario | Si la fecha cambia, rehacer los 4 (los textos dependen del día) | Lote local |
| 5 | Portada web de la colección | 2 jpg | Bien | Sin texto encima; es la imagen principal | Nada | — |
| 6 | Reel 2 · Lanzamiento (`reel-2-lanzamiento`) | 2 jpg + 2 mp4 | Ajustar | Título en la zona insegura; el logo choca con el título («TOCLEX EL PATIO»); a los 11 s el satélite pasa por encima del estampado de MADE IT WORK; en algunos cortes la palabra cambia un cuadro antes que la foto | Texto desde y ≥ 260; logo en su propia línea, abajo dentro de la zona segura; los elementos que flotan rodean la prenda y no la cruzan; palabra y foto cambian en el mismo cuadro. Aplica a la versión simple y a la de modelos | Remotion |
| 7 | Carrusel Los 12 | 13 jpg | Bien | Portada + 12 láminas, se leen a 360 px | Nada | — |
| 8 | Historias del lanzamiento | 5 jpg | Bien | Una idea por cuadro, «Cómo comprar» claro | Nada | — |
| 9 | Catálogo de WhatsApp | 36 jpg (3 por diseño) | 1-ficha: **bien** (12). 2-espalda: **ajustar** (12). 3-color: **bien** (12) | La ficha cumple: arte completo, órbita del escudo al pecho, nombre, frase, colores, tallas, logo y HAZLO TUYO; el grupo ocupa más del 80 % del ancho. En la foto de espalda el logo es oscuro sobre camiseta negra y no se ve; en 01, 06 y 08 la mano o el pelo tocan el borde | Foto de espalda: logo claro abajo a la derecha, 40 px de margen; recorte 1:1 con foco vertical al 30 % y 4 % de aire a cada lado de la persona (en 01, 06 y 08, correr el recorte hasta que nada toque el borde) | Lote local |
| 10 | Marketplace y grupos de Facebook | 48 jpg (4 por diseño) | 1-ficha: **bien** (12). 2-espalda: **ajustar** (12), igual que el catálogo. 3-frente: **rehacer** (10: 02, 03, 04, 05, 06, 08, 09, 10, 11 y 12; 01 y 07 están bien). 4-color: **bien** (12) | En el frente, la otra persona de la pareja queda cortada en el borde y el logo se pierde contra ella | Recorte 1:1 a **una sola persona** (la que lleva el escudo más nítido), de la cintura para arriba, el escudo en el tercio superior; logo claro abajo a la derecha | Lote local |
| 11 | Lookbook de la sesión | 13 jpg | 12 bien, **rehacer 06-space-siesta-frente** | A Sara la corta el borde | Recorte 4:5 que deje a los dos completos de la cabeza a la cadera, o solo a Samuel si no caben | Lote local |
| 12 | Reel 3 · ¿Cuál te toca? | 1 jpg + 2 mp4 | Bien | Ruleta legible, arte completo cuando se detiene | Nada | — |
| 13 | Carrusel por diseño (plantilla x12) | 60 jpg (5 × 12) | Bien | Espalda, frente con el escudo unido al pecho por la órbita, detalle rotulado «DETALLE», colores y cierre. Prenda del 65 al 80 % del ancho | Nada | — |
| 14 | Reel 4 · Una historia (plantilla x12) | 12 jpg + 12 mp4 | Portadas: **rehacer** (12). Videos: bien | Las portadas son un recorte rectangular borroso y sin la firma de la colección | Portada 4:5 dentro de 9:16 (1080×1920, cuadro útil 1080×1350 centrado): el arte de la espalda completo dentro de su planeta, la órbita violeta cruzándolo y dos o tres elementos del mismo arte escapándose hacia arriba; nombre del diseño arriba, en y ≥ 300 | Remotion (o lote local con el mismo `style`) |
| 15 | Los primeros en llevarla | 4 jpg | Bien | Plantillas para fotos reales de clientes | Nada; se llenan cuando haya compras | El dueño |
| 16 | Del boceto a la prenda | 5 jpg | Bien | Idea, arte, escudo, lámina y foto de FROM HERE | Nada | — |

## Orden de trabajo (sin créditos)

1. **Marketplace, frente (10 archivos)** y **catálogo y Marketplace, espalda (24 archivos)**: es lo que el cliente ve cuando pregunta por chat. Lote local.
2. **Portadas del Reel 4 (12)**: son la miniatura en el perfil durante tres semanas. Remotion.
3. **Reel 1 y Reel 2**: zona segura, logo y estampado libre. Remotion.
4. **Lookbook 06**. Lote local.

## Notas

- `MANIFIESTO-PIEZAS.md` §9 y §10 se actualizaron hoy para decir «ficha» en lugar de «lámina encajada», y §10 pide el frente con una sola persona y el logo claro.
- Las láminas de prenda v2 de NG están hechas en 7 de 12. La ficha no depende de ellas, porque sale de `build.py`.
- Nada de esto pide fotos nuevas. La única pieza con créditos sigue siendo la opcional de modelos en movimiento (Paso 8), de unos 4.600 créditos con la promo o unos 9.200 sin ella, y solo se hace si el dueño autoriza el monto.
