# Retrospectiva: Colección 03 «MARKED · Collection 03» (oversize, Joel y Keila)

Hecha el 30-dic-2026 a partir del historial de la sesión principal (`c7ee7980…`), de sus subagentes (director `a7c18e64`, `af61db5a`; fotógrafo `a3bfa4d0`; campaña `a1365a41`; estudio `ac6a6dae`; investigación `ac51dc54`) y de la memoria. Las horas van en hora de Colombia (UTC-5). Los créditos salen del `credit_costs` que devolvió cada llamada a ElevenLabs. Ninguna cifra es estimada, salvo donde se dice.

**Resumen.** La colección tomó unas 37 horas seguidas (29-dic 01:22 → 30-dic 14:56) y se cobraron **26.328 créditos** en 84 generaciones. De esos, **≈ 8.730 (33 %) se botaron** y otros **≈ 2.940 fueron pruebas**. El número de diseños casi no pesa en el costo: las fotos, los mockups, la portada y los videos se hacen una vez por colección, sea de 7 o de 12. Lo que encareció MARKED fue el orden de los pasos, que se rompió, y que el trabajo creativo y fotográfico lo hizo casi entero la sesión principal, sin los agentes ni sus reglas. A eso se sumó que el descuento del 50 % ya se había agotado.

---

## 1. Línea de tiempo por etapa

| Etapa | Cuándo | Qué pasó |
|---|---|---|
| Encargo e investigación | 29-dic 01:22–01:28 | El dueño pide una colección oversize inspirada en el álbum KUSTOM de LIT killah: «solo 3 diseños», y un minuto después «son 6». El agente de investigación entrega el informe y 6 ideas. Después la sesión se va 8 horas a revisar las campañas de CS y NG. |
| Concepto (pruebas de tablero) | 29-dic 09:14–11:24 | La sesión principal genera ella misma 15 tableros (gpt-image-2 low) y 2 tableros en Nano Banana 3 (NB3) 2K. El estilo cambia: costeño, escudos, violeta-cromo, vectorial y por último «foto intervenida» en semitono. A las 10:52 el dueño pasa de 6 a 7 diseños. El director entra solo para un prompt (10:23). |
| Dirección de arte | 29-dic 11:44–12:58 | El dueño reclama que la versión clara salió con un filtro y que se saltaron las etapas («no se puede saltar sus propios pasos»). Se actualiza el agente y el director cierra paletas, tipografía, retícula, semitono por elemento y piloto en local, con 0 créditos. |
| Arte final | 29-dic 13:06–15:45 | Las finales salen en NB3 4K, una por una. LOS DE SIEMPRE falla y se repite, la tipografía se rechaza 6 veces, y las 4 finales v1 se botan («se cambió mucho el diseño urbano») y se rehacen con referencia (4 × 859). |
| Tonalidades y separación DTF | 29-dic 15:55–16:16 y 21:20–22:58 | Hay muchas vueltas con el semitono de la versión clara (SIN RUIDO): «Solo estás dando vueltas». Se quita el fondo detrás de las letras y queda un cuadro en 3 diseños. LO HICE YO urbano se genera en 4K sin prueba (430) y se bota. El diseño 2 se cambia entero por A MI RITMO. |
| Láminas en 4 colores | 29-dic 14:00 y 22:58 | El dueño pide verlas en los 4 colores de venta y no solo en negro y blanco (regla nueva). |
| Casting y hojas de la pareja | 29-dic 16:18–16:50 | Se proponen Joel y Keila. Las hojas salen con oversize aunque se pidió la básica. La referencia del proveedor de la camiseta la pasa el dueño a mitad de camino (16:32). |
| Sesión de fotos (sets y poses) | 29-dic 17:06–21:16 | Se genera Frente A antes de elegir el set. Se eligen y botan sets (calle mojada). Las fotos se ven «pegadas encima». Frente B sale con una barra flotante y una profundidad imposible, y se bota dos veces. La cuenta 1 se queda sin créditos y se conecta la cuenta 2, con descuento. Quedan 3 frentes y 3 espaldas. |
| Estampado en las fotos | 29-dic 23:18 → 30-dic 00:43, y 09:18–09:38 | Se hace la ubicación automática (SAM y puntos) y el dueño corrige las cuadrículas una por una. Después pide el editor dentro del proyecto. |
| Colección en el panel | 30-dic 09:38–10:17 | Se crean MARKED (id 3) y los seeders de las fotos. |
| Mockups por color | 30-dic 10:17–11:50 | Primero se propone componer en la calle y el dueño pide un set armado. No se usó la referencia de la camiseta del proveedor hasta que el dueño la recordó. Los bordes del teñido quedan mal 3 veces. Sin pedirlo, se re-tiñen las 98 fotos de CS y NG. Se hacen 4 bases NB3. |
| Commit | 30-dic 12:02 | Se suben API 70de9a9 y web bee8d44f, y la raíz a `entorno-dev`. |
| Productos | 30-dic 12:26–12:30 | Se crean recién aquí, con un precio provisional de $50.000. El precio real ($60.000) llega a las 13:38. Se cargan solo los 4 colores de venta (faltan los 3 de muestra). |
| Portada 16:9 | 30-dic 12:59–13:30 | La primera tiene a los dos de espaldas y rompe la regla del paso 3. Al final se cambia la composición B que el dueño había elegido («Que queri está») y se repite. |
| Campaña | 30-dic 12:38–13:07 | El agente de campaña entrega «Marca lo tuyo.»: lanzamiento el 16-abr-2027 y 75 piezas, con 0 créditos. |
| Reels | 30-dic 13:36–14:29 | El estudio arma 10 reels en Remotion con 0 créditos. Los 2 clips de IA no salen porque el permiso del modo automático bloquea al subagente. |
| Clips | 30-dic 14:39–14:45 | Se generan los 2 clips Kling 3 Pro de 3 s desde la sesión principal (2 × 1.527). La cuenta queda con 42 créditos hasta el 23-ene. |
| Siete colores | 30-dic 14:30 | El dueño reclama por segunda vez los 7 colores por diseño («por regla»). Se corrige. |

---

## 2. Gasto de créditos por etapa

Solo cuenta lo cobrado. Las `estimate_only` (67 llamadas) no cobran. «Botado» es lo que se generó y no se usó, o se tuvo que rehacer.

| Etapa | Generaciones | Pruebas | Botado / rehecho | Cobrado |
|---|---|---|---|---|
| Concepto (tableros) | 18 (15 gpt low, 3 NB3) | 18 (todo es prueba) | Los 3 de NB3 (814) fueron pruebas en el modelo caro y los rechazó | **1.297** |
| Arte final (7 diseños + rediseños) | 28 | 13 gpt low (306 + 68) + 1 prueba con referencia mal cotizada (470 en vez de 34) | LOS DE SIEMPRE v1 4K (687), LO HICE YO 4K (687), las 4 finales v1 (2.748), LO HICE YO urbano 4K sin prueba (430). **≈ 4.552** | **10.435** |
| Casting y hojas | 3 | 1 (76) | 0, aunque las hojas salieron con oversize y no con la básica | **992** |
| Sesión de fotos (sets y poses) | 21 | 4 sets (164) + 3 pruebas (246) | Frente A v1 en otro set (764), set de la calle mojada (305), frente en la calle (611), frente en la esquina 1K «pegada» (611), Frente B v1 y v2 (764 + 764). **≈ 3.819** | **8.353** |
| Mockups por color | 7 | 3 (60) | 0 | **1.357** |
| Portada 16:9 | 5 | 2 (252) | Outpaint de la primera, con los dos de espaldas (130), final v1 con la composición cambiada (229). **≈ 359** | **840** |
| Clips de video | 2 | 0 | 0 (1 llamada bloqueada, sin cobro) | **3.054** |
| **Total MARKED** | **84** | **≈ 2.940** | **≈ 8.730** | **26.328** |

**Lo que empujó el precio, además de los errores:**
- **Descuento agotado.** Hasta las 20:06 del 29-dic todo fue a precio completo: NB3 2K con 3 referencias a 764 y NB3 4K a 687. Con la cuenta 2 volvió el 50 % y la misma pose costó 382.
- **4K donde bastaba 2K.** Fueron 9 finales de arte en 4K. La memoria ya decía que «el dueño no ve necesario 4K».
- **Fotos a 2K directo.** En CS se usó NB3 1K (255 con 3 referencias) y luego un upscale (153) solo para las elegidas. En MARKED todas fueron a 2K desde el primer intento, también las que se botaron.

**Comparación con CS y NG.** Los datos salen del mismo historial. El arte de CS y NG lo generó el dueño en la web de ElevenLabs, así que su costo no consta y no se puede comparar.

| | CS (25-dic) | NG (26-dic) | MARKED |
|---|---|---|---|
| Casting, hojas y fotos en pareja | ≈ 3.927 | ≈ 3.284 | 9.345 (992 + 8.353) |
| Mockups por color | 1.144 | 916 | 1.357 |
| Portada | ≈ 611 | ≈ 557 | 840 |
| **Imágenes sin contar el arte** | **≈ 5.682** | **≈ 4.757** | **≈ 11.542 (2 a 2,4 veces)** |
| Clips de video | 8.653 (5 clips, uno de prueba de 5 s) + música 180 | 4.581 (3 clips) | 3.054 (2 clips) |
| Arte (concepto y finales) | no consta (lo hizo el dueño) | no consta | 11.732 |

Conclusión: las fotos y los mockups costaron el doble por los descartes y por el precio completo. El arte, que en las otras colecciones no pasó por la API, sumó 11.700 créditos más. Los videos, en cambio, salieron más baratos que en CS y NG.

---

## 3. Correcciones y quejas del dueño, con su causa raíz

Leyenda: **[R]** había una regla y no se siguió · **[F]** faltaba la regla · **[O]** se hizo en mal orden · **[P]** se preguntó lo que no tocaba, o no se preguntó lo que sí.

| # | Fecha | Cita corta del dueño | Causa raíz |
|---|---|---|---|
| 1 | 29-dic 09:36 | «No armamos como si fuera una nueva colección ni me gusto esta» | **[O]** La sesión principal empezó con tableros sueltos, sin el director y sin su etapa de concepto. |
| 2 | 29-dic 09:37 | «no se por qué no se tomó la inspiración del disco… colores y diseños propios supongo que sí» | **[F]** Faltaba la regla de cómo usar una referencia externa: actitud, color y estilo sí; nombre, letras y portada no. Por exceso de cuidado se quitó todo. |
| 3 | 29-dic 10:11 | «las ilustraciones… no reflejan casi el significado de la pieza como las otras dos colecciones» | **[R]** El método de concepto de CS (ficha, significado y metáfora) existía en el director, pero no se le pasó el trabajo. |
| 4 | 29-dic 10:32 / 14:30 (30-dic) | «los 7 colores fijos que me debes mostrar como las demás colecciones… revisa el módulo» / «No veo que me hayas dado los 7 colores que por regla debe estar» | **[R]** Pasó dos veces. Las reglas de `CollectionGarmentColorsService` y de `versiones-y-colores.json` (≈ 7 por diseño, 4 a la venta) no estaban en la lista de lo que debe entregar la etapa de productos. |
| 5 | 29-dic 10:35 | «ese puede pegar con las básicas pero no con las oversize… urbano y en semitono» | **[F]** No había un criterio por tipo de prenda (oversize: urbano, semitono, tela libre). Ya se agregó. |
| 6 | 29-dic 10:38 | «créame en una sola imagen los dos diseños para prendas claras y oscuras» | **[F]** La regla de tonalidades solo servía para tintas planas. En semitono o foto, la clara no se saca con filtro. |
| 7 | 29-dic 10:42 / 10:46 | «Pieza única usaste unos tenis de Nike» / «que no sean tenis tampoco» | **[R]** No se revisaron las marcas en la imagen antes de mostrarla. Había reglas de propiedad intelectual, pero ningún chequeo visual. |
| 8 | 29-dic 10:42 | «las pruebas las estás haciendo en modelo económico ¿no?» | **[P]** No se dijo en cada entrega qué modelo y cuánto costó. |
| 9 | 29-dic 11:24 | «lo del semitono lo quitaste… los elementos tipo vectorizados funcionaban en suéter básico» | **[O]** La «final con el modelo bueno» se hizo con un prompt que perdió lo ya aprobado. |
| 10 | 29-dic 11:44–11:49 | «revisa el blanco no queda bien… no es solo metele un filtro» / «no se puede saltar sus propios pasos» | **[R][O]** Existía la regla «la clara se diseña» (toclex-tonalidades). Se pasó de pruebas a final sin paleta clara, sin tipografía y sin piloto aprobados. |
| 11 | 29-dic 12:08 | «guarda las herramientas que tienes porque dices que no usaste algo que tenías que usar» | **[F]** No había un catálogo de herramientas. Se escribió un semitono nuevo en vez de usar `preparar_dtf.py --trama`. |
| 12 | 29-dic 13:14–13:30 | «queda muy plano y muy poco inmersivo», «muy cuadrada para ser un catálogo urbano», «el tipo de letra no encaja» | **[F]** Se pegó una tipografía plana encima de la foto. Faltaba la regla de que la letra va dentro de la imagen (rótulo). Se rechazaron 6 letras seguidas. |
| 13 | 29-dic 14:00 | «No sólo pruebes en los dos suéteres sino en los 4 tonos» | **[F]** Regla nueva: la lámina en los 4 colores de venta. |
| 14 | 29-dic 14:09 | «No me gustó que sea tipo en una pared» | Gusto del dueño, sin causa de proceso. Lo que falló fue el siguiente paso (#15). |
| 15 | 29-dic 15:34 | «Ay por dios se cambió mucho el diseño urbano que veníamos trabajando» | **[F][O]** Se generaron 4 finales a la vez sin la pieza piloto como referencia de estilo: 2.748 botados. |
| 16 | 29-dic 15:44 | «Ahora por qué tan caro? antes era 600 algo» | **[R]** Se cotizó una prueba con referencias usando la cifra sin referencias (34 contra 470). La memoria ya advertía el costo de las referencias. |
| 17 | 29-dic 16:12 | «Solo estás dando vueltas, busca otra técnica» | **[F]** No había límite de iteraciones: tras 2 intentos fallidos con la misma técnica, había que cambiar de técnica o parar. |
| 18 | 29-dic 16:34–16:48 | «tómalos con el suéter básico», «debe quedar como el producto real», «le tapaste el tatuaje», «tapaste a todo el hombre» | **[P][O]** La referencia del producto real del proveedor no se pidió al empezar la etapa. Se describió la camiseta solo con texto. |
| 19 | 29-dic 17:38 | «Este paso: mostrarme la escenografía y decidir cuál era» | **[R][O]** El orden era pareja → set → poses y se generó Frente A (764) antes de elegir el set. |
| 20 | 29-dic 18:03 | «No es guardar en memoria… al agente se le guarda esa parte, a mí también dame pasos» | **[R]** Las lecciones se guardaban en la memoria de la sesión y no en el archivo del agente ni en el paso a paso. |
| 21 | 29-dic 18:20 | «Ojo, debe ser también para la de la página» | **[F]** El set no se pensó para todos sus usos (portada 16:9, mockups y página). |
| 22 | 29-dic 18:21 / 30-dic 12:16 | «Se ha tenido muchos errores en esta colección… se estaría consumiendo más» / «la colección que más nos ha costado, siendo menos diseños» | Es la queja general. Ver la causa de fondo en el punto 4. |
| 23 | 29-dic 18:30–18:42 | No le gustó el set con los modelos. «Esa no es la escenografía de las opciones que me diste» | **[O]** Se eligió el set vacío sin una previsualización local con la pareja, y se confundió el set elegido con otro. |
| 24 | 29-dic 18:48 | «usa luz blanca… por falta de luz no se van a ver los diseños» | **[F]** Faltaba la regla de que la luz no tiña las tintas (luz neutra y suficiente sobre la zona del estampado). |
| 25 | 29-dic 18:56 | «solo se ve como que los modelos encima… no se tiene nada en cuenta de luz» | **[F]** El prompt decía «add the people» sobre el set y no describía la luz física, las sombras ni la escala. Lo corrigió el diagnóstico del fotógrafo. |
| 26 | 29-dic 19:24–19:35 | «¿una barra flotante?», «mucho cuidado a los detalles», «está muy lejos para poder abrir la persiana» | **[F]** Las poses se escribieron sin un plano de planta (distancias y alturas) ni un chequeo de manos y objetos. Además, el «Espera» del dueño llegó tarde y se cobraron 764. |
| 27 | 29-dic 19:49 | «Hagamos todas las poses primero… que no sean tan rígidas» | **[O]** Se iban haciendo poses sueltas, sin la lista completa de poses aprobada de una vez. |
| 28 | 29-dic 20:06 | «¿No estábamos haciendo estas imágenes en él? ¿3K?» | **[P]** No se avisó a tiempo que se acababa el saldo de la cuenta 1. |
| 29 | 29-dic 21:22–21:52 | «Esos no son los originales», «le cortaste lo que iba atrás en la letra», «les quitaste el fondo… no revisaste todos los diseños» | **[R]** Se mostró la separación como si fuera el diseño y se corrigió una pieza sin revisar las otras 6. No había una hoja de control de los 7 contra el original. |
| 30 | 29-dic 21:37 / 21:46 | «mejor dejémoslo como estaba» | **[F]** Se iteró sobre una clara que ya estaba aprobada. |
| 31 | 29-dic 22:18–22:20 | «¿gastaste crédito sin decirme o hacer una prueba?» / «primero me pasas una cotización y siempre se hace una prueba primero, ¿cuándo se quitaron esas reglas?» | **[R]** La regla de la prueba barata primero (memoria del 25-dic) existía. Se copió el formato 4K de un prompt viejo y no se ofreció la prueba. |
| 32 | 29-dic 22:23–22:38 | «no va con la sincronía de toda la colección», «¿por qué siempre todo lo relacionado con ropa?», «te estás metiendo en un concepto… no tan simples ni cliché» | **[F]** Se pidió un rediseño suelto, sin la fórmula de la colección. Faltaba el filtro de clichés y de «literal de ropa». |
| 33 | 29-dic 23:03 | «revísalos: son SIN MIEDO, PROMESA y PAZ» (el cuadro) | **[R]** Igual que en el #29: el dueño encontró el fallo antes que el control de calidad. |
| 34 | 29-dic 23:31 | «tienes que tener la capacidad de ubicar los diseños, ya que siempre los tengo que colocar a mano» | **[F]** La ubicación automática no existía. Se construyó con SAM y puntos. |
| 35 | 30-dic 00:06–00:26 | «En algunos no ubicaste bien el cuello», «esa explicación es de la imagen anterior» | **[F]** No se confirmó a qué imagen se refería la corrección y se aplicó a otra pose. |
| 36 | 30-dic 10:19–10:27 | «ponlo en un set de fotografía… tematizado», «no se va a ver bien, hagámoslo en un set armado» | **[R]** La regla del mockup (set de la colección, igual a los modelos) existía desde el 25-dic. |
| 37 | 30-dic 10:35 | «usa mi referencia de suéter oversize, ya te la había pasado» | **[R]** La referencia del proveedor ya estaba y no se reusó en las pruebas del mockup. |
| 38 | 30-dic 10:58 / 11:18 | «solo te dije las otras colecciones para que no falles en lo mismo» / «¿Teñiste de nuevo los suéteres de las dos colecciones anteriores?» | **[P]** Se cambió el alcance sin preguntar: se re-tiñeron 98 fotos de CS y NG. |
| 39 | 30-dic 11:19 | «Los bordes del suéter quedaron muy mal» | **[R]** La regla de revisar bordes sobre fondo claro existía. Se arregló en 3 pasadas (escalón, halo, filo oscuro). |
| 40 | 30-dic 11:50 | «El diseño sería un poco más grande, ¿no?» | **[F]** La escala se tomó en cm literales sobre una camiseta de IA más larga que la real. Faltaba calibrar con las fotos con modelo. |
| 41 | 30-dic 12:01 | «se supone que el diseño se va con la tela a una parte que no se ve en la cámara» | **[R]** Se movió una ubicación que el dueño había ajustado a mano a propósito. Lo que el dueño ajusta a mano no se toca. |
| 42 | 30-dic 13:07 | «uno muestra la espalda y otro el frente… se había guardado la parte creativa cuando se hizo la segunda colección» | **[R]** El paso 3 de `paso-a-paso-coleccion.md` lo decía. La portada se hizo como «arreglo rápido», sin prueba ni aprobación. |
| 43 | 30-dic 13:28 | «¿Qué querías esta?» (encerró la B) | **[R]** Se cambió la composición que el dueño había aprobado. |
| 44 | 30-dic 13:38 | «Ah, el precio serían 60 mil» | **[P][O]** El precio se preguntó al final y los productos se crearon con uno provisional. Es dato de negocio y va al inicio. |
| 45 | 30-dic 14:10–14:26 | «¿Cómo vas?», «¿Y los videos?», «¿Ya están los reels?» | **[P]** No hubo avisos de avance. Además, el subagente quedó bloqueado por el permiso y eso se supo al final. |

---

## 4. Retrabajos: lo que se hizo dos o más veces y por qué

1. **Estilo de la colección (5 direcciones).** Fue costeño, escudos, violeta-cromo, vectorial y foto intervenida, en 15 tableros más 3 en NB3. No había un brief de prenda (oversize) ni una ficha por pieza antes de generar.
2. **LOS DE SIEMPRE, la final (2 veces en 4K).** El frente se montó sobre la espalda y la letra quedó plana. Faltaban las cajas y las calles en el prompt, y la tipografía no estaba aprobada.
3. **Tipografía (6 rechazos).** Se probó letra por letra sobre la imagen, en vez de pedir la letra integrada en la generación.
4. **Cuatro finales (SIN RUIDO, SIN MIEDO, EN PAZ, LA PROMESA), 2 veces.** La v1 salió sin la pieza piloto como referencia de estilo (2.748 botados).
5. **Diseño 2: LO HICE YO, LO HICE YO urbano, bloques y A MI RITMO (4 versiones).** Se parchó en vez de cambiarlo entero al segundo rechazo. Además, la versión urbana se hizo en 4K y sin prueba.
6. **Separación DTF de las claras (decenas de pasadas).** No había un criterio de parada ni una hoja de control de los 7 contra el original. Al final se volvió a la clara v2.
7. **El cuadro y el fondo detrás de las letras.** Se arreglaba en un diseño y seguía en los demás, porque el control se hacía pieza por pieza.
8. **Hojas de la pareja.** Se pidieron con básica y salieron con oversize. La referencia real del proveedor llegó después.
9. **Frente A (2 veces).** La primera se hizo antes de elegir el set.
10. **Sets (calle, esquina y set repetido).** Se eligió el set vacío sin verlo con la pareja, y se confundió la esquina elegida con la de Frente A.
11. **Frente B (2 veces y botada).** No hubo plano de planta ni chequeo de manos y objetos.
12. **Bordes del teñido (3 pasadas), y 98 fotos de CS y NG re-teñidas cada vez.**
13. **Ubicación del estampado.** Se corrigieron las cuadrículas una por una, se aplicó la corrección a la pose equivocada y luego se restauró el ajuste manual del dueño.
14. **Portada (2 finales y 1 outpaint).** Se rompió la regla guardada y se cambió la composición aprobada.
15. **Colores por diseño (2 veces).** Se cargaron 4 y no 7, en el concepto y otra vez en productos.
16. **Clips.** El subagente se bloqueó por el permiso y hubo que relanzar desde la sesión principal.

**Causa de fondo, común a casi todo:**
- **Los agentes casi no hicieron el trabajo.** La sesión principal generó 80 de las 84 imágenes y videos. Así, las reglas de `director-coleccion-toclex.md`, `fotografo-toclex.md` y `paso-a-paso-coleccion.md` no estaban cargadas cuando se decidía.
- **La sesión se compactó 16 veces en 37 horas.** Además mezcló MARKED con las campañas de CS y NG, Tendora, la portada y commits. Cada resumen perdía reglas, y por eso el dueño preguntó «¿cuándo se quitaron esas reglas?».
- **Dos copias de los agentes que no coinciden (lo encontré al revisar, 30-dic).**
  - Las copias del proyecto (`.claude/agents/`) y las globales (`C:\Users\Kondory\.claude\agents\`) son distintas en director, fotógrafo, campaña y estudio.
  - La global del director es del 29-dic 14:01 (hora local del archivo) y no tiene «Cierre de la colección 03», aunque el 29-dic se informó «actualizado en sus dos copias».
  - No pude confirmar cuál de las dos carga Claude Code cuando la sesión corre desde `web/`. Si es la global, las lecciones de MARKED no llegan a los agentes.

---

## 5. Lecciones convertidas en reglas, por agente

### Paso a paso de la colección (`docs/licencias/toclex/paso-a-paso-coleccion.md`)
- Arranca cada colección leyendo el paso a paso y diciendo en qué paso va, porque así no se salta el orden aunque la sesión se compacte.
- Fija el orden: negocio → concepto → dirección de arte → piloto → arte final → DTF y control → láminas → pareja → set → lista de poses → poses → estampado → panel → productos → mockups → portada → campaña → reels → commit. Así cada paso usa lo aprobado en el anterior.
- Cierra cada paso con «entregables + aprobación del dueño + créditos gastados» escritos en el estado de la colección, porque sin cierre escrito el paso siguiente empieza sobre algo no aprobado.
- Haz el presupuesto total de créditos de la colección antes del primer crédito, por paso y con margen de una repetición, porque el gasto se fue sumando sin techo.
- Pon un tope de repeticiones: si una imagen se rehace 2 veces, para y replantea el método, porque las 3.ª y 4.ª vueltas fueron las más caras.
- Haz cada colección en una sesión dedicada, sin mezclar otros proyectos, porque las 16 compactaciones borraron reglas.

### director-coleccion-toclex
- Recibe el encargo desde el minuto 1, también las «pruebas rápidas». La sesión principal no genera tableros por su cuenta, porque así se perdieron el concepto y las fichas.
- Escribe primero el brief de prenda (básica u oversize: estilo, técnica, cobertura y tamaños) y luego genera, porque el vectorial plano se rechazó por no ser para oversize.
- De una referencia externa (álbum, artista) toma la actitud, el color y la estética. Nunca el nombre, las letras, la portada ni los motivos, porque por exceso de cuidado se botó lo que el dueño quería.
- Cada pieza lleva ficha con significado y metáfora antes de su prompt, sin ilustrar ropa ni clichés (huella, bombillo, escalera, tenis), porque el dueño rechazó los conceptos literales 5 veces.
- Ninguna final se genera sin paleta oscura y clara, tipografía, retícula y piloto aprobados, porque saltarlo costó la v1 entera.
- Genera las finales una por una y siempre con el piloto aprobado como referencia de estilo, porque 4 finales en lote sin referencia se botaron (2.748).
- Haz las finales de arte en 2K salvo que el dueño pida 4K, porque se gastaron 9 finales en 4K sin necesidad.
- Pide la tipografía integrada en la imagen (rótulo o lettering), no pegada encima, porque se rechazaron 6 letras planas.
- Revisa cada imagen con zoom antes de mostrarla: marcas (Nike, Converse), símbolos prohibidos, letras inventadas, erratas y géneros, porque el dueño encontró el swoosh antes que tú.
- Si una pieza se rechaza 2 veces, propón cambiarla entera dentro de la fórmula de la colección, porque LO HICE YO pasó por 4 versiones.
- Antes de entregar el DTF, arma una hoja con los 7 (o 12) diseños, original contra separación, en los dos tonos, y revísala con zoom, porque cada fallo apareció en varias piezas a la vez.
- Si una versión aprobada se ve bien, no la vuelvas a separar: corrige solo el defecto puntual, porque las rondas sobre la clara de SIN RUIDO terminaron en «dejémoslo como estaba».
- Usa el catálogo de herramientas antes de escribir una nueva, porque se escribió un semitono que ya existía.
- Entrega la lista de colores de cada diseño con los 7 colores (4 a la venta y 3 de muestra, con su encaje medido), porque se olvidó dos veces.

### fotografo-toclex
- Paso 0: antes del primer crédito, lista todas las imágenes de la sesión y sus usos (ficha, redes, portada 16:9 y 4:5, mockups, página) con el costo total, y que el dueño lo apruebe una vez, porque se generaron piezas sueltas y repetidas.
- Pide al inicio la referencia real de la prenda del proveedor (frente, espalda y caída por persona), porque llegó a mitad de camino y las hojas salieron mal.
- Haz el casting y las hojas con la prenda que diga el dueño (básica, por defecto), porque salieron con oversize.
- Elige el set antes de cualquier pose: pruebas baratas de set vacío, luego una previsualización local con la pareja encima, y recién ahí el set final, porque se botaron Frente A v1 y la calle.
- Describe la luz física (dirección, dureza, sombras de contacto, escala) y nunca «add the people», porque las fotos se veían pegadas.
- Usa luz neutra y suficiente sobre la zona del estampado, porque la luz ámbar tiñe las tintas y esconde el diseño.
- Dibuja el plano de planta de cada pose (distancias a la persiana y alturas) y revisa manos, objetos y fondo antes de mostrar, porque Frente B se botó dos veces.
- Aprueba con el dueño la lista completa de poses (3 frentes y 3 espaldas, creativas y con sentido) antes de generar la primera, porque se iban decidiendo sueltas.
- Genera una pose a la vez y espera el visto bueno, pero no lances otra mientras el dueño está revisando, porque su «Espera» llegó tarde y costó 764.
- Si el saldo no alcanza para lo que queda de la lista, avisa antes de empezar, porque la cuenta se acabó a mitad de la sesión.
- En el estampado, confirma a qué imagen se refiere cada corrección y nunca muevas un ajuste manual del dueño, porque se aplicó a otra pose y se deshizo su ajuste.
- En los mockups, usa el set de la colección armado como set de estudio y la referencia del proveedor, y revisa los bordes con zoom sobre fondo claro antes de mostrarlos, porque las 3 pasadas de bordes eran evitables.
- Calibra la escala del arte con las fotos con modelo y no con cm literales sobre la camiseta de IA, porque el diseño salió pequeño.

### campana-toclex
- Pide al inicio de la colección la fecha tentativa y el precio, no al final, porque la fecha y los productos dependen de eso.
- La portada sigue el paso 3: uno de espaldas con el diseño principal y otro de frente con su escudo, con prueba barata y aprobación antes de la final, porque se rompió y se pagó dos veces.
- No cambies la composición que el dueño aprobó en la prueba, porque se repitió la final.
- Lista en tu plan qué piezas necesitan IA y su costo, y pásalo al presupuesto de la colección, porque el plan llegó cuando ya no quedaba saldo.

### estudio-video-toclex
- Antes de lanzar, comprueba que tienes permiso de usar la herramienta de video. Si el modo automático la bloquea, devuelve el encargo de inmediato con el prompt y la foto listos, porque se supo del bloqueo al final.
- Reusa primero los clips ya pagados y propone como máximo 2 clips nuevos de 3 s de frente, porque Kling deforma el estampado desde los 2 s.
- Da avances al llegar al 50 % y al terminar el montaje, porque el dueño preguntó tres veces si estaban los reels.

### Sesión principal (código, seeders y app)
- Antes de tocar una colección, lanza o actualiza al agente que corresponde y pásale el paso actual. No hagas su trabajo tú, porque 80 de las 84 generaciones las hizo la sesión principal, sin sus reglas.
- Guarda cada lección en el archivo del agente y en el paso a paso, no solo en la memoria, porque el dueño lo pidió («al agente se le guarda esa parte»).
- Mantén una sola copia de cada agente (o sincroniza las dos y compruébalo con `diff`), porque hoy la del proyecto y la global no coinciden.
- Toda generación lleva una sola pregunta con dos cifras (prueba barata y final en 2K, con `estimate_only`, referencias incluidas, y si aplica el descuento), porque se rompió 3 veces.
- No amplíes el alcance a otras colecciones (re-teñir CS y NG) sin preguntar, porque el dueño solo lo dijo como lección.
- Crea los productos con el precio real, los 4 colores de venta y los 7 de muestra en cuanto el arte esté aprobado, porque se hizo al final y con un precio provisional.
- Revisa los permisos de ElevenLabs para subagentes antes de delegar un gasto, porque el bloqueo hizo perder una vuelta.

---

## 6. Preguntas al dueño en cada etapa

**Al inicio de la colección (una sola vez, todo junto):**
- Prenda (básica, oversize u otra) y referencia real del proveedor: fotos de frente, espalda y caída en hombre y mujer.
- Número de diseños, cerrado. En MARKED pasó de 3 a 6 y a 7.
- Fuente de inspiración, si la hay.
- Precio de venta.
- Colores que se venden (por defecto Negro, Azul Marino, Vinotinto y Blanco).
- Fecha tentativa de lanzamiento o la restricción de calendario.
- Presupuesto de créditos para toda la colección y qué cuenta de ElevenLabs se usa (saldo y si tiene descuento).
- Pareja: la guardada de otra colección o una nueva.

**Antes de cada gasto:** «¿Hacemos la prueba barata (X créditos) o vamos directo a la final en 2K (Y créditos)? ¿Aplica el descuento?». Las dos cifras salen de `estimate_only` con las referencias reales.

**Para aprobar (se muestra el resultado con la razón, no se pide que elija):**
- Concepto y fichas de los diseños.
- Piloto.
- Cada diseño final en los 4 colores.
- Pareja (casting).
- Set, visto con la pareja encima.
- Lista de poses.
- Cada pose.
- Cuadrículas del estampado.
- Mockups.
- Prueba de la portada.
- Plan de campaña y fecha.
- Lista de reels y de clips con su costo.

**Lo que NO se le pregunta (lo decide el agente y lo explica):**
- Paletas oscura y clara, tintas y su par.
- Tipografía.
- Semitono por elemento.
- Retícula y tamaños de impresión.
- Composición.
- Separación DTF.
- Encuadres.
- Luz.
- Qué colores de muestra se agregan (los 3 extra).
- Nombre de la colección.
- Textos y piezas de campaña.
- Ritmo de los reels.
- La herramienta que se usa.

El dueño lo dijo el 29-dic: «toda la decisión creativa queda en ti… solo si no puedes decidir».

**Lo que no encontré en el historial:**
- El costo en créditos del arte de CS y NG: lo generó el dueño en la web de ElevenLabs.
- Si hubo gasto de MARKED en otra cuenta fuera del MCP.
- Cuál de las dos copias de los agentes carga Claude Code desde `web/`.
