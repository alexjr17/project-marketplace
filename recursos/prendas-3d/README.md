# Prendas 3D por patrón (GarmentCode + Blender)

Cómo se hizo la camiseta básica de la tienda (`web/public/models/camiseta-basica-v13.glb`) y su paso
(`camiseta-basica-v13-caminar.glb`): patrón por medidas, cosido y caído con física de tela sobre un
maniquí, y convertido al formato del visor (4 piezas en el patrón: frente, espalda, manga -x, manga +x).

## Herramientas (fuera del repo, en `D:\herramientas`)

- `GarmentCode` (MIT, ETH Zúrich): patrones y simulación. Con los cambios de `garmentcode/cambios-garmentcode.diff`.
- `NvidiaWarp-GarmentCode`: el simulador, compilado sin CUDA (este equipo tiene AMD). Cambio en `garmentcode/cambios-warp.diff`.
- `gc-env`: Python 3.10 con `pip install -e GarmentCode` y `pip install -e NvidiaWarp-GarmentCode`.
- Visual Studio Build Tools 2022 (C++) para compilar el simulador: `python build_lib.py`.
- Blender 4.5 portable: `D:\Blender\blender-4.5.17-windows-x64`.

## Pasos

1. **Maniquí** (`maniqui/`): malla de Tripo → `prep_body.py` (Blender) → `gc_body.py` (cuerpo para
   GarmentCode: `.obj`, medidas `.yaml` y zonas) → `pose_body.py` (brazos a 45° para coser, 33° la pose final).
   `walk.py` arma el ciclo de caminar (sin esqueleto: giros por zonas).
2. **Simular** (`garmentcode/run_vexa.py`, con `vexa_sim_props.yaml` y el diseño `basica.yaml`):
   ```
   VEXA_LIVE=1 VEXA_BODY_END=.../tripo33.obj VEXA_MORPH_FROM=180 VEXA_MORPH_STEPS=240 \
   VEXA_WALK=.../walk.npz VEXA_WALK_FROM=480 VEXA_WALK_CYCLES=3 \
   python run_vexa.py basica basica.yaml tripo45
   ```
   Cose a 45°, baja los brazos a 33°, guarda el reposo (`reposo.npy`), camina y graba el último paso
   (`walk_frames.npy`). `vexa_live.py` escribe cada pocos cuadros el archivo que muestra Blender en vivo.
   Tarda ~20 min en CPU.
3. **Convertir** (`conversion/`):
   - `gc2store.py` (con `POS=reposo.npy` y `FACES=` las caras internas del simulador): piezas, costuras,
     suavizado y tamaño de la tienda.
   - `unwrap.py` (Blender): desdoblado por piezas. `finalize.py`: escala real, piezas en su cuadro, grosor.
   - `frames.py`: los cuadros del paso con el mismo proceso. `morphs.mjs`: los agrega como formas.
   - `gltf-transform meshopt` para comprimir.
   - `distort.py` mide la deformación del patrón (debe dar ~1.00); `uvimg.py` dibuja el patrón.

## Cosas que costaron

- GarmentCode renumera puntos de costura al cargar la malla: usar sus caras internas (`garment.f_cloth`),
  no las del `boxmesh.obj`, o las costuras salen abiertas.
- En Windows el script de arranque necesita `if __name__ == '__main__'` (si no, la simulación corre dos veces).
- En CPU, `wp.array.numpy()` devuelve una vista: sin `.copy()` la simulación cree que la tela está quieta.
- Las medidas de GarmentCode van en cm; el resto en metros.
- Bajar los brazos durante la simulación arrastra las mangas: despacio (240+ cuadros) y con poco rozamiento.

Los scripts tienen rutas de la carpeta temporal donde se hicieron: ajustarlas antes de reutilizarlos.

## Versión actual (v14)

- Cuerpo: el promedio masculino de GarmentCode (`D:\herramientas\gc-bodies-mean`), brazos a ~33°; la
  prenda se cose directo en esa pose. Tela de 180 g/m²: `garmentcode/vexa_180.yaml`
  (`VEXA_PROPS=...`). Caminado suave (`WALK_TWIST=1.5 WALK_BOB=0.006`).
- `conversion/build_store.sh <tag> <nombre>`: arma el modelo quieto, el paso caminando y el mapa de
  costuras (`seams.py`: surcos, doble pespunte a 2,0/2,6 cm, tira de cuello de 2,2 cm con pespunte a 3 cm).
- El jersey (tejido) lo dibuja el visor sobre el patrón: `knit` en `models.ts`.
- Patrones de cada prenda en `patrones/<prenda>/`.

## Pendiente

- Oversize y buzo con este método (GarmentCode trae capucha `Hood2Panels`, puños y pretina).
- Revisar que el brazo no asome por la manga en el paso; volver a medir las piezas con el cuello nuevo.
