# Prendas 3D por patrón real (GarmentCode + Blender)

Método con el que se hizo la camiseta básica de la tienda (`web/public/models/camiseta-basica-v14*`):
patrón de confección por medidas → cosido y caído con física de tela sobre un cuerpo → convertido al
visor (4 piezas en el patrón) con costuras, tejido de punto y un paso caminando.

**Antes de cambiar algo, leer "Lo que ya se resolvió"**: cada punto costó varias pruebas.

## Carpetas

| Carpeta | Qué hay |
|---|---|
| `cuerpo/` | Cuerpo promedio masculino de GarmentCode (`mean_male`) y su versión con brazos a 33° (`mean_male33`), medidas y zonas. |
| `garmentcode/` | `run_vexa.py` (simular), `vexa_live.py` (vista en vivo), tela `vexa_180.yaml`, cambios a GarmentCode (`cambios-garmentcode.diff`, `collars/collars.py`) y al simulador (`cambios-warp.diff`). |
| `maniqui/` | Medir y posar cuerpos (`bodyfit.py`, `pose_body.py`), ciclo de caminar (`walk.py`), cuerpo desde otra malla (`gc_body.py`, `prep_body.py`). |
| `conversion/` | Del resultado simulado a la tienda: `build_store.sh` hace todo; `seams.py` costuras; `frames.py` paso caminando. |
| `patrones/<prenda>/` | El patrón de cada prenda (JSON, SVG, PDF para imprimir), su diseño (`.yaml`), la tela y las medidas. |
| `vivo/` | Ver en Blender lo que se simula, en vivo (`vivo.py`), y capturas (`render.py`). |

## Herramientas (fuera del repo, `D:\herramientas`)

- `GarmentCode` (MIT) con los cambios de `garmentcode/cambios-garmentcode.diff` y los archivos de
  `garmentcode/` copiados en su raíz y en `assets/Sim_props/`.
- `NvidiaWarp-GarmentCode` compilado **sin CUDA** (equipo AMD): Visual Studio Build Tools 2022 (C++),
  `python build_lib.py` (con `cambios-warp.diff`: encuentra las Build Tools).
- `gc-env`: Python 3.10 con `pip install -e GarmentCode` y `pip install -e NvidiaWarp-GarmentCode`.
- `gc-bodies-mean`: el contenido de `cuerpo/` + `walk.npz` (se genera, ver abajo) + el `.yaml` de diseño.
- Blender 4.5 portable: `D:\Blender\blender-4.5.17-windows-x64`.

## Paso a paso (camiseta básica)

1. **Ciclo de caminar** (genera `walk.npz`, 56 MB, no va al repo):
   ```
   WALK_TWIST=1.5 WALK_BOB=0.006 WALK_BODY=mean-body33.npz WALK_FIT=mean-fit33.json \
   WALK_SEG=.../ggg_body_segmentation.json WALK_OUT=D:/herramientas/gc-bodies-mean/walk.npz python walk.py 66 2
   ```
   (`mean-body33.npz` / `mean-fit33.json` salen de `mean_male33.obj` con `bodyfit.py`.)
2. **Vista en vivo**: abrir Blender con `--python vivo/vivo.py` (recarga `vivo.glb` cada 2 s; `Inicio` encuadra).
3. **Simular** (~25 min en CPU), desde `D:\herramientas\GarmentCode`:
   ```
   VEXA_PROPS=./assets/Sim_props/vexa_180.yaml VEXA_BODIES=D:/herramientas/gc-bodies-mean VEXA_LIVE=1 \
   VEXA_WALK=D:/herramientas/gc-bodies-mean/walk.npz VEXA_WALK_FROM=360 VEXA_WALK_CYCLES=3 \
   PYTHONPATH=. ../gc-env/Scripts/python.exe run_vexa.py basica ../gc-bodies-mean/basica.yaml mean_male33
   ```
   Cose sobre el cuerpo ya en su pose, deja asentar, guarda el reposo (`gc-out/reposo.npy`), camina y
   graba el último paso (`gc-out/walk_frames.npy`); las caras internas van a `gc-out/faces_internas.npy`.
4. **Convertir e instalar**: `conversion/build_store.sh gcm camiseta-basica-vNN` → `.glb` quieto, `-caminar.glb`
   y `-costuras.png` en `web/public/models`. Revisar la deformación que imprime (`anis med` ~1.00).
5. **En `models.ts`**: `model`, `walk: { model, fps: 30 }`, `seams`, `knit: { uvPerCm: 0.00396 }`,
   `frame`, y medir de nuevo `pieces` (admin → Piezas del modelo).
6. **Guardar el patrón** en `patrones/<prenda>/` (spec JSON, SVG, PDF, diseño `.yaml`, tela, medidas).

## Lo que ya se resolvió (no repetir)

**Cuerpo**
- El maniquí de Tripo era atlético (cintura 72, cadera 87, abdominales): la prenda quedaba suelta en la
  cintura y marcaba el pecho. Se usa el cuerpo promedio de GarmentCode (pecho 103, cintura 89, cadera 103).
- Generar un maniquí con Hunyuan3D salió deformado con poca cuota de GPU; las fotos (FLUX) sí sirven.

**Pose y mangas**
- **Coser con los brazos en la pose final (33°)** y decirle ese ángulo al patrón (`arm_pose_angle: 57`
  en las medidas). Bajar los brazos durante la simulación arrastra la manga y la deja parada.
- Manga: `sleeve_angle: 50` (cortada para el brazo que cuelga; con 10 la tela se amontona en el hombro).
- Holgura de manga **pareja y pequeña**: `connecting_width: 0.25`, `end_width: 0.97`. Ensanchar solo el
  borde (`end_width` 1.1–1.3) o bajar la sisa (`connecting_width` 0.35) da manga "murciélago".
- Al cambiar ancho o ángulo, GarmentCode recalcula el largo: compensar `length` para mantener ~25 cm de
  pieza (medir con un script como `slvlen`).

**Cuello**
- El escote de una camiseta es **un solo óvalo**: las curvas de frente y espalda llegan **perpendiculares
  al hombro**. Con los cuellos de GarmentCode quedaban dos arcos con "cuernitos" en el hombro: se agregó
  `CrewNeckHalf` (en `collars.py`) que usa la inclinación del hombro.
- Medidas de básica: `width: -0.16` (17 cm), `fc_depth: 0.0` (baja 8 cm adelante), `bc_depth: -0.24`
  (2,3 cm atrás), ángulos = inclinación del hombro (22,5°).

**Tela y movimiento**
- Jersey de algodón 180 g/m² (`vexa_180.yaml`): `garment_edge_ke: 4`, `garment_edge_kd: 20`,
  `body_friction: 0.8`, `global_damping_factor: 0.35`. Con la tela "muy blanda" por defecto todo flameaba.
- Caminado suave: `WALK_TWIST=1.5` (giro del torso), `WALK_BOB=0.006` (rebote); brazos y piernas igual.
- En `frames.py`: el movimiento se suaviza en la tela (25 pasadas) y en el tiempo (paso en bucle), y **el
  pecho, apoyado en el cuerpo, se amortigua al 25%** (`CHEST_DAMP=0.75`): sin eso "brincaba".

**Costuras** (`seams.py`, se dibujan por distancia al borde, no por el borde dentado)
- Hombro, costado y sisa: surco a 0,2 cm y su borde a 0,6 cm.
- Ruedo y puños: doble pespunte a 2,0 y 2,6 cm y el doblez del dobladillo a 3 cm.
- Cuello: tira acanalada de 2,2 cm, su costura y pespunte a 3 cm.
- En el visor oscurecen 60% y dan relieve (`bumpScale` 2): leve, del color de la tela, visible sobre el estampado.

**Tejido** (en el visor, sobre el patrón: `knit` en `models.ts`)
- Mallas de jersey (11 columnas y 14 pasadas por cm) que se apagan con la distancia (si no, muaré), más
  grano de algodón suave (bump 0,28) y variación muy leve de tono. Más fuerte parecía crepé.

**Trampas técnicas**
- GarmentCode renumera puntos de costura: usar sus caras internas (`faces_internas.npy`), no las del `.obj`.
- Windows: `run_vexa.py` necesita `if __name__ == '__main__'`; en CPU `wp.array.numpy()` necesita `.copy()`.
- Medidas de GarmentCode en cm; el resto en metros.
- Caminar sin bajar brazos necesitaba crear el búfer del cuerpo (arreglado en `garment.py`).
- Blender abierto reproduciendo una animación le quita CPU a la simulación: pausarlo.

## Pendiente

- Oversize y buzo con este método (GarmentCode trae capucha `Hood2Panels`, puños y pretina).
- Paso con avance real (hoy camina en el lugar, el ruedo casi no se balancea).
