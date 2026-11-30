#!/bin/bash
# Prenda simulada (reposo + paso) -> modelo de la tienda, paso caminando y mapa de costuras.
# Uso: build_store.sh <tag> <nombre-publico> (p. ej. gcm camiseta-basica-v14)
set -e
SP="C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/scratchpad-x"
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PYTHONIOENCODING=utf-8
T=$1; NAME=$2; OUT=D:/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web/public/models
G=${GARMENT:-basica}; REST=${REST:-$OUT/reposo.npy}; WALKF=${WALKF:-$OUT/walk_frames.npy}
B="/d/Blender/blender-4.5.17-windows-x64/blender.exe"
FACES=$OUT/faces_internas.npy POS=$REST python gc2store.py $OUT/$G/$G $T 6 | tail -1
"$B" -b --factory-startup --python unwrap.py -- $T ANGLE_BASED 0 2>&1 | grep -E "^costuras|Error"
python finalize.py $T $T-B.glb | grep -E "AVISO|afuera"
python ../ov/distort.py $T-B.glb | cut -c1-150
python uvimg.py $T-B.glb uv-$T.png
python seams.py $T $T-costuras.png 4096
FACES=$OUT/faces_internas.npy python frames.py $T $OUT/$G/${G}_sim.obj $WALKF $T-frames.bin 2
cd ../glb-tool
node morphs.mjs ../bl/$T-B.glb ../bl/$T-frames.bin ../bl/$T-walk.glb
npx gltf-transform meshopt ../bl/$T-walk.glb ../bl/$T-walk-web.glb 2>&1 | tail -1
npx gltf-transform meshopt ../bl/$T-B.glb ../bl/$T-web.glb 2>&1 | tail -1
cp ../bl/$T-web.glb $W/$NAME.glb; cp ../bl/$T-walk-web.glb $W/$NAME-caminar.glb; cp ../bl/$T-costuras.png $W/$NAME-costuras.png
ls -la $W | grep "$NAME"
