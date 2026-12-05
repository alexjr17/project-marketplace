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
- En `frames.py`: el movimiento se suaviza en la tela (25 pasadas) y en el tiempo (paso en bucle).
- **No amortiguar todo el movimiento** (así se veía en cámara lenta). Con `CONTACT_BODY=<cuerpo.obj>` se
  separa el movimiento en *de conjunto* (la tela acompaña al cuerpo: giro, vaivén, brazos; se conserva
  entero) y *propio* (pliegues, bultitos). Lo propio se apaga donde la tela está apoyada (< 1,2 cm del
  cuerpo: `CONTACT_MIN=0.12`, así el pecho no "brinca") y se refuerza donde cuelga (> 4 cm:
  `FREE_GAIN=1.6`), y lo libre se balancea un poco más respecto al torso (`FREE_SWING=0.8`) con algo de
  inercia (`FREE_DELAY=1.5` cuadros). Medido en la oversize: bultitos del pecho de 0,43 a 0,12 mm con la
  misma amplitud de paso.
- Usar el cuerpo con el pecho alisado (`mean_male33s`, sin pezones): con el original la tela marcaba dos puntos.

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

## Moldes de oversize v25 (5 modelos de la tienda)

`patrones/oversize-{relaxed,boxy,cropped,extra,largo}/` (spec, SVG, PDF, diseño y tela). Cuerpo `mean_male33s`
(pecho 103, brazos 33°), jersey 260 g/m² (`tela-260g.yaml`: `garment_edge_ke 11.5`, `kd 34`, densidad 1.45).

| Molde (clave) | Pecho | Largo | Hombro | Sisa | Manga | Axila / boca |
|---|---|---|---|---|---|---|
| relaxed (`oversize`) | 125 | 74 | 53,5 | 27 | 25 | 48 / 42 |
| boxy (`oversize-boxy`) | 132 | 73 | 58,5 | 28 | 24 | 53 / 45 |
| cropped (`oversize-cropped`) | 136 | 66 | 58,5 | 28 | 24 | 53 / 45 |
| extra (`oversize-extra`) | 140 | 78 | 64,5 | 31 | 30 | 57 / 48 |
| largo (`oversize-largo`) | 125 | 82 | 53,5 | 27 | 25 | 48 / 42 |

Lo que se resolvió:
- **Manga de hombro caído:** `sleeve_angle` 30–35 (no 50) da copa baja y manga ancha; con 50 la copa era alta
  y la manga angosta (38 cm) y larga (35 cm), y la tela se amontonaba en el puño. Largo de manga ~24 cm desde
  la costura. `drop_shoulder` (cm, cambio propio en `sleeves.py`) corre la sisa hacia el brazo.
- Las sisas de cuerpo y manga ya miden lo mismo (medir el largo de la curva, no la cuerda).
- **Escala real entre moldes:** `FIX_K=1.365 FIX_TOP=1.221` en `gc2store.py` (si no, un cropped se estira al
  alto de los demás).
- **Grosor:** cuello acanalado con grosor y relieve propios (`NECK_K=0.8`, `NECK_LIFT=0.12` cm en
  `finalize.py`), dobladillos de 3,3 cm (`HEM_CM`, `DOBLE_K=0.6`), costuras `SEAM_K=1.1`.
- **Tejido por gramaje:** `knit.weight` en `models.ts` (260): hilo más grueso y grano más marcado.
- Simular 5 moldes a la vez en CPU: ~0,5 GB cada uno; reposo en el cuadro 520.

**v26 (los 5 moldes, misma configuración en `conversion`/`inst26.sh` y en el visor):**
- La prenda instalada se ve igual que la simulación: solo Taubin mínimo (`SM_PASSES=2`), bordes por defecto,
  sin alisar la sisa ni promediar mangas (promediar con el espejo las dejaba como globos).
- Tela delgada (`THICK=0.0018` ≈ 1,3 mm). Doble capa SOLO en las bocas: cuello (tira de 3 cm con canalé
  0,3 cm), puños y ruedo (`DOBLE_K=1.2`, `NECK_K=0.85`). Hombro, costado y sisa: solo la línea fina del mapa.
- Malla de simulación `resolution_scale` 1.0: con 0.8 la tela se comporta más blanda y la manga se arruga
  como papel. (Mayor que 1 = malla más gruesa.)
- Visor: `knit.map` = `jersey-algodon-relieve.png` (mallas en V, 4 × 4 cm, mipmaps) sutil; mechas a lo largo
  del hilo de lejos; menos brillo especular en algodón pesado.

## Método v27 (básicas `basica`, `basica-slim`, `basica-relaxed`; base para las oversize)

Patrones en `patrones/basica-{regular,slim,relaxed}/` (el anterior quedó en `patrones/basica-v14/`).

| Molde | Pecho | Largo | Hombro | Sisa | Manga | Axila / boca |
|---|---|---|---|---|---|---|
| regular | 109 | 72 | 41,5 | 22,7 | 23,6 | 34 / 36 |
| slim | 103 | 71 | 38,5 | 21,6 | 22,7 | 33 / 34 |
| relaxed | 116 | 74 | 46,5 | 24,2 | 24,3 | 39 / 39 |

Tela: jersey 180 g/m² más flexible (`tela-180g.yaml`: `edge_ke 3.5`, `kd 18`, contacto 0,5 cm, fricción 0,5).

1. **Cuerpo con brazos a 16°** (`cuerpo/mm_b16.obj`): `maniqui/bajar_brazos.py mean_male33s.obj seg.json mm_b16.obj 16`
   gira cada brazo desde la articulación del hombro con pesos suaves que se reparten al deltoides y la axila.
   Se probaron 8–25° y un maniquí sin brazos (`munon.py`): a 8–12° la manga se arruga contra el tronco
   (1–4 mm de espacio), a 20–25° queda abierto; sin brazos la manga se aplasta y no sirve para caminar.
2. **Ciclo de paso** con esos brazos: `maniqui/walk16.py 66 2` (`WALK_BODY=body-b16.npz WALK_FIT=fit-b16.json
   WALK_TWIST=1.5 WALK_BOB=0.006`). Solo el brazo bracea (sin la franja del pecho, que dejaba un quiebre).
3. **Simular** (`maniqui/run27w.sh`): cose con los brazos en A, `VEXA_BODY_END` baja a 16° entre los cuadros 220 y
   400, asienta, guarda el reposo en el 639 y camina 2 ciclos grabando el último (`walk-<nombre>.npy`).
4. **Instalar** (`conversion/instw27.sh <sim> <tag> <nombre>`): quieto (`inst26.sh`) + paso (`frames26.py`: cada
   vértice de la tienda se mueve como su punto de la simulación; solo se quita ruido y se cierra el bucle) +
   `morphs.mjs` + foto (`rpost.py`) + hoja de cuadros.
5. **Bordes de doblez** (puños, ruedo, cuello) en `finalize.py`: medio tubo de tela con `RIM_SEG=6` tramos y normales
   del círculo (antes una arista: parecía plástico); dos capas ≈ 2,9 mm; pespunte único a 2 cm (`HEM_STITCH`).
   El canto y la cara de adentro no llevan el tejido dibujado (se veía como una red).
6. `models.ts`: `garmentMold(...)` con `knit: { weight: 180, map }` y `walk: { model, fps: 30 }`; piezas medidas con
   la guía de piezas (`shotsgrabN.mjs` + `pzmeas.py`) y aplicadas a las plantillas 4, 39 y 40.

## Oversize v28 (los 5 moldes)

Método v27 (brazos a 16°, paso) con jersey 260 g/m² con cuerpo (`garmentcode/vexa_v28.yaml`: `edge_ke 14`, `kd 38`,
tope de simulación 4 h). Diseños `maniqui/w28{r,b,c,e,l}.yaml`; instalar con `conversion/inst28.sh <sim> <tag> <nombre>
<carpeta-patrón>` (quieto + paso + patrón copiado) y controlar la UV con `conversion/uvcheck.py <tag> <segmentación>`.
Máximo 2-3 simulaciones a la vez (≈0,7 GB cada una; ~45 min sola, ~90 min con otras dos).

## Buzo con capucha v1 (`buzo-capucha*`, 3 variantes × regular/oversize)

| Molde | Pecho | Largo + pretina | Hombro | Manga + puño | Bíceps / boca / puño | Pretina |
|---|---|---|---|---|---|---|
| regular (`buzo/hr3.yaml`) | 115 | 68 + 6 | 46 | 55 + 7 | 40 / 31 / 23 | 98 |
| oversize (`buzo/ho3.yaml`) | 130 | 70 + 6 | 56 (caído 9) | 50 + 7 | 50 / 31 / 23 | 107 |

- Medir el patrón sin simular: `buzo/var.sh <base.yaml> <salida.yaml> clave=valor ...` (usa `buzo/medir.py`); ver la
  colocación inicial: `buzo/caja.py`.
- Tela: felpa perchada (frisa) 330 g/m², `garmentcode/vexa_h330p.yaml` (`edge_ke 34`, `kd 64`, densidad 1,84, grosor
  0,18). Sin `lower_interface` en las sujeciones: llevaría la pretina a la cintura.
- **Capucha**: `hood_tilt` (cambio propio en `collars.py`, `garmentcode/cambios-capucha.diff`) la gira en su plano
  alrededor de la nuca. Se cose sobre el cuerpo con la cabeza encogida (`buzo/sincabeza.py` → `mean_male33s_nh`) y
  la capucha a 120° cae por gravedad sobre la espalda; la cabeza vuelve con la bajada de brazos (`mm_b16`). Con la
  cabeza puesta y 35-50° queda erguida detrás de la nuca (no es lo que se pidió); sin cabeza y 40° queda parada
  como un cono; con felpa blanda (`edge_ke 24`) se aplasta.
- Simular: `PROPS=vexa_h330p.yaml BODY=mean_male33s_nh buzo/runh.sh hr3 .../hr3.yaml` (VIVO_PATH elige el archivo en vivo).
- Instalar: `conversion/insth.sh <sim> <tag> <nombre> <carpeta> <bolsillo|->` y `ZIP_CM=1.6` para la de cierre.
  Canguro: `36,22,20,6` (regular) y `40,26,21,6` (oversize) = ancho abajo, ancho arriba, alto, alto del costado (cm).
  - UV: capucha sin estampar en la esquina u,v > 0,975; puños en el cuadrante de su manga; pretina en el de su torso.
  - `finalize.py`: puños 7 cm y pretina 6 cm de canalé doble (`HEM_CM`, `WB_CM`), orilla de la capucha 2,5 cm,
    bolsillo con 3,5 mm de realce (`POCKET_LIFT`) y franja del cierre (`ZIP_CM`, `ZIP_LIFT`).
  - `seams_buzo.py`: canalé vertical con su costura de unión, bolsillo canguro (`bolsillo.py`: contorno, pespunte a
    0,6 cm, bocas con doble pespunte) y cierre (cinta, dientes alternados, pespunte doble).
  - La de cierre sale de la misma simulación: con el cierre cerrado, el frente son dos piezas unidas al centro.

**Base instalada (`buzo-capucha-v1`, simulación `hr6`, sin paso caminando):**
- **Capucha como la v6** (rodea el cuello y se cruza en V): coser **con la cabeza puesta** (`BODY=mean_male33s`, no `_nh`) y
  `hood_tilt: 60` (`buzo/hr6.yaml`). La felpa la deja apoyada contra la nuca, con los costados subiendo por el cuello. A 80°
  ya cae sobre los hombros y de frente casi no rodea; a 95-120° sin cabeza queda como un saco tirado atrás (hr3-hr5).
- `system.json` de GarmentCode debe apuntar a `gc-bodies-v25` y estar **sin BOM** (con BOM falla `json.load` al empezar).
- Instalar solo el quieto: `conversion/insthq.sh hr6 thr6 buzo-capucha-v1 buzo-capucha 36,22,20,6`. Revisión con cuadrícula
  de 2 cm en blanco y negro (frente, espalda, lado, 3/4, axilas): `conversion/rgrid.py` (en Blender la v del glTF va
  invertida: la esquina sin estampar es u > 0,975 y v_blender < 0,025).
- `npx gltf-transform` dejó de resolver: `build_static.sh` llama a `node node_modules/@gltf-transform/cli/bin/cli.js`.

## Pendiente

- Paso con avance real (hoy camina en el lugar, el ruedo casi no se balancea).
