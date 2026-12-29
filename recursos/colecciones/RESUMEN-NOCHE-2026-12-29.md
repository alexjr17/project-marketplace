# Lo que quedó hecho en la noche (29-dic-2026)

Todo está en local, sin commit ni push. No se gastaron créditos de ElevenLabs: todo se hizo con las fotos, las láminas y el arte que ya existían.

## Qué cambió

| | CONSTRUCTED SPIRITS (01) | NO GRAVITY (02) |
|---|---|---|
| Láminas «Prenda / Sin persona» | 12 nuevas, con el motivo del mármol | 12 nuevas, con la órbita |
| Plan de campaña | ajustado al mármol (16 piezas) | ajustado (16 piezas) |
| Recursos de la campaña | 226 archivos, casi todos rehechos | 226 archivos, corregidos |
| Catálogo de WhatsApp | igual que la lámina, con el texto: nombre, frase, colores y tallas | ya estaba bien |
| Reels | los 4 rehechos (el Reel 2 queda en una sola versión) | teaser, lanzamiento y modelos corregidos |

Las láminas no llevan título ni frase. Solo tienen los textos pequeños, como en la colección 2.

## Dónde está

- Hojas de contacto:
  - `constructed-spirits/laminas-prenda-v2/_hoja-contacto.jpg`
  - `no-gravity/laminas-prenda-v2/_hoja-contacto.jpg`
  - `constructed-spirits/campana/pruebas/ficha-v2/`, el catálogo de WhatsApp
- Todo está cargado en la base local. Se revisa en Administración → Colecciones y en Social → Campañas.
- En el seeder del API hay unos 360 archivos cambiados, con imágenes, reels y los dos planes (`api/database/seeders/data/toclex/colecciones`).

## Lo que necesito de ti

1. Que apruebes cómo se ve todo y me autorices el commit y el push a `main` del API. Después corres en producción:
   `php artisan db:seed --class=ToclexSeeder --force`
2. Las decisiones de negocio que siguen pendientes:
   - publicar el precio de $45.000;
   - si CONSTRUCTED SPIRITS va con inventario o bajo pedido (antes del lunes 11 de enero);
   - la ciudad y el envío del Marketplace;
   - programar los lanzamientos: CONSTRUCTED SPIRITS el 15 de enero y NO GRAVITY el 26 de febrero, a las 12:00.

## Lo que cuestionan los agentes (para decidir)

- **Duración:** los teasers duran 12 s y el Reel 4 dura 13 s. Son cortos a propósito; si los quieres de 15 s, se alargan.
- **Letras cortadas en algunos detalles:** en 07 BOUNDARY asoma un pedazo de «mine». En algunos cortes se ven letras partidas durante unos 0,3 s.
- **Fotos de las espaldas de cerca:** se ve una segunda persona cortada en el borde. Para quitarla habría que rehacer la foto.
- **Fotos del frente:** cortan la cara a la altura de la boca. Se ve editorial; dime si prefieres la cara completa.
- **NO GRAVITY:**
  - los Reels 3 y 4 todavía tienen el logo arriba;
  - el plan dice que el carrusel «Los 12» usa las láminas, pero usa composiciones propias;
  - los PNG de impresión 03, 04, 05, 06, 08, 09, 11 y 12 tienen unos pocos píxeles semitransparentes; hay que limpiarlos antes del DTF.
- **CONSTRUCTED SPIRITS:**
  - la foto `espalda-a` tiene un filo claro en los hombros;
  - el teaser cierra con «Activa las notificaciones», que es una frase genérica;
  - las portadas del Reel 4 son del 25 de diciembre y no se revisaron.

## Actualización (29-dic, tarde)

Ya están corregidos:
- **CONSTRUCTED SPIRITS, Reel 4:**
  - los 12 recortes están hechos a mano y no se ve ninguna letra partida;
  - la espalda de cerca es de una sola persona;
  - el frente ya no choca con el texto;
  - las camisetas de color ya no tapan «EN NEGRO»;
  - las 12 portadas están rehechas con el mármol.
- **CONSTRUCTED SPIRITS, teaser:** cierra con «12 virtudes / para llevar puestas.».
- **NO GRAVITY, Reels 3 y 4:** el logo va abajo, igual que en los demás.
- **NO GRAVITY, plan:** el texto del Carrusel Los 12 ya describe lo que de verdad lleva.
- **NO GRAVITY, archivos de impresión (DTF):** los 19 PNG ya no tienen píxeles semitransparentes. El respaldo está en `coleccion-02/salida/dtf-limpio-respaldo-20261229/`. En producción hay que volver a subirlos en Administración, porque esa carpeta no va en el repo.

Todo está cargado en local: 452 recursos y todos abren.

Sigue pendiente:
- **NO GRAVITY:** en las espaldas de cerca se ve una segunda persona cortada, y para quitarla hace falta una foto nueva. Además, el robot de RIDE THE RING tapa sus propias letras durante 0,5 s.
- **CONSTRUCTED SPIRITS:** el Reel 2 ya está corregido (el frente no choca con el texto).
