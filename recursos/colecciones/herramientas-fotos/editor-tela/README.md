# Estampado sobre la tela: editor de ubicación manual

Herramienta local para poner el arte aprobado de una colección sobre las fotos de los modelos, de modo que se vea como un estampado real y no como una imagen pegada encima. Sirve para todas las colecciones. Hoy están NO GRAVITY (`ng`) y CONSTRUCTED SPIRITS (`cs`).

```
cd recursos/colecciones/herramientas-fotos/editor-tela
python -I servidor.py          # abre http://127.0.0.1:8766
```

El dueño mueve y escala el diseño encima de cada modelo. El sistema hace el resto en vivo: lee la camiseta y deforma el arte según la profundidad, el giro, los brazos y los pliegues. Lo que el dueño ajusta queda guardado y se usa para generar las fotos finales.

## Qué analiza el sistema (estampar_tela.py)

| Qué | Cómo |
|---|---|
| Zona y proporciones | El arte se ubica en cm sobre un patrón de la camiseta básica. Ese patrón está calibrado con las fotos aprobadas de CS: escudo de 9×9 a 11,3 cm del centro y del cuello; espalda de 30×38 a 11 cm del cuello; ~40 cm visibles de axila a axila. |
| Cuerpo y movimiento | El patrón se lleva a la foto con los puntos de la camiseta de cada persona: cuello, hombros, axilas y ruedo. Si un brazo sube, ese lado de la tela sube y el arte sube con él (thin-plate spline). |
| Giro del torso | El torso se trata como un cilindro. El giro se mide solo, con el cuello comparado contra el centro de la silueta. El lado que se aleja se ve más corto. Se puede poner a mano (`giro`) si un brazo levantado engaña la silueta. |
| Profundidad del busto (`--busto`) | Es un mapa de alturas con dos volúmenes. Arriba la tela sube en curva. Entre los dos senos queda tensa, como un puente. Abajo cae recta hasta el cuerpo. El arte se mide sobre la tela, así que donde la tela se inclina se ve más corto. Lo que sobresale se corre con el giro, y la tela que cae queda en sombra. Él tiene una versión leve (pectoral). |
| Pliegues (`--pliegues`, en mm) | Se leen de la luz de la foto en dos escalas: pliegues grandes y arrugas finas. En el valle de un pliegue el arte se comprime y en la cresta se abre. En un arte chico las arrugas finas pesan menos, para no deformar letras. |
| Luz y tela | El arte toma la luz de cada zona de la tela, las arrugas finas, el grano y el ruido, y lleva tinta mate. |

Los valores por zona están en `colecciones_tela.py`: `OPCIONES` (frente: pliegues 1,5 mm; espalda: 3 mm) y `BUSTO` (ella `9,21,8.5,12,9,4.8`; él `9,16,9,10,7,1.2`). Se calibraron el 2026-12-26 con las poses de NO GRAVITY.

## Uso del editor

1. **Colección** (arriba) y **diseño** (izquierda). En **F** y **E** se elige qué pose va en la foto de frente y en la de espalda.
2. **Frente o Espalda** y **1×, 2× o 3×** de zoom.
3. **Ubicar el diseño:** se arrastra el recuadro de cada persona (naranja él, celeste ella). El arte se mueve al instante y se vuelve a ajustar a la tela mientras se mueve. Hay barra de tamaño (50–150 %), flechas de 0,5 cm (con Shift, 2 cm), y las teclas + y −. Se guarda solo.
4. **Puntos de la camiseta:** si la tela no se lee bien, se mueven cuello, hombros, axilas y ruedo de cada persona, y se puede poner el giro a mano.
5. **Usar esta ubicación en todos los diseños con esta pose** copia el ajuste, en cm de tela, a los demás diseños que usan esa foto.
6. **Generar fotos de este diseño** o **Generar los 12**. Las fotos salen en `<colección>/fotos-pareja/NN-slug/` (`01-principal`, `02-espalda` y sus versiones 9x16). No cambian nada de la tienda hasta que se suban con el seeder.

En lote, sin editor: `python -I ../lote_tela.py ng [NN ...]`.

## Agregar una colección nueva

1. Las 6 poses en pareja con la camiseta lisa van en `recursos/colecciones/<carpeta>/poses-pareja/`, con estos nombres: `frente-a-2k.jpg`, `frente-b-2k.jpg`, `frente-c-2k.jpg`, `espalda-a-2k.jpg`, `espalda-b-2k.jpg`, `espalda-c-2k.jpg`. La camiseta básica es la misma en todas las colecciones.
2. En `colecciones_tela.py` se agrega una entrada a `COLECCIONES` con:
   - `titulo`;
   - `bd`: el nombre de la colección en la base, para leer el arte aprobado de `frontImage` y `backImage`;
   - `dir`;
   - `modelos` (`m` = él, `v` = ella);
   - `nombres` (slug de cada diseño);
   - `combo` (poses por diseño).
3. Se abre el editor y se elige la colección. Si una pose no tiene puntos, se marcan en **Puntos de la camiseta**, de cada persona y en cada pose. Quedan en `poses-pareja/puntos.json`.
4. Se ubican los diseños, se generan, se revisan con zoom (brazo levantado, torso girado, busto, letras chicas) y se muestran al dueño. Las fotos aprobadas se copian a `api/database/seeders/data/toclex/colecciones/<carpeta>/` y se registran en `ToclexFotosColeccionSeeder` (`COLLECTIONS`).

## Archivos

- `servidor.py`: servidor local (solo biblioteca estándar y PIL). En la vista previa devuelve el arte de cada persona como una capa aparte, para moverla en vivo.
- `index.html`: la interfaz.
- `../estampar_tela.py`: el estampador. Su docstring y su `--help` explican cada opción.
- `../colecciones_tela.py`: colecciones, puntos, ajustes y valores por zona.
- `../lote_tela.py`: genera en lote.
- `<colección>/poses-pareja/puntos.json` y `ajustes.json`: los puntos y lo que el dueño ajustó. Son datos de la colección: no se borran.

El editor viejo (`../editor/`, puerto 8765) era solo para CS y pegaba el arte plano. Este lo reemplaza.
