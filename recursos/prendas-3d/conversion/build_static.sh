#!/bin/bash
# Solo el modelo quieto (sin paso): build_static.sh <tag> <carpeta-simulación> <reposo.npy> <nombre-publico>
set -e
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PYTHONIOENCODING=utf-8
T=$1; G=$2; REST=$3; NAME=$4; OUT=D:/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web/public/models
/d/herramientas/gc-env/Scripts/python.exe -c "import igl,numpy as np; _,F=igl.read_triangle_mesh('$OUT/$G/${G}_boxmesh.obj'); np.save('$T-faces.npy',F)"
FACES=$T-faces.npy POS=$REST python gc2store.py $OUT/$G/$G $T ${SM_PASSES:-6} | tail -1
"/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python unwrap.py -- $T ANGLE_BASED 0 2>&1 | grep -E "^costuras|Error" || true
python finalize.py $T $T-B.glb | grep -E "AVISO|afuera"
[ -n "$TRIMS" ] && python accesorios.py $T | tail -1
python ../ov/distort.py $T-B.glb | cut -c1-120
python seams.py $T $T-costuras.png 4096
cd ../glb-tool && node node_modules/@gltf-transform/cli/bin/cli.js meshopt ../bl/$T-B.glb ../bl/$T-web.glb 2>&1 | tail -1
cp ../bl/$T-web.glb $W/$NAME.glb; cp ../bl/$T-costuras.png $W/$NAME-costuras.png
