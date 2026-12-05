#!/bin/bash
# instw3.sh <sim> <tag> <nombre> canguro|cierre : buzo con capucha como piezas (cajas UV de v2) + paso caminando.
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PATH=/c/Users/Kondory/AppData/Local/Programs/Python/Python313:$PATH PYTHONIOENCODING=utf-8
S=$1; T=$2; NAME=$3; MODE=$4; O=D:/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web/public/models
export HOOD_PIECE=1 TRIMS=1 FIX_TORSO=1 THICK=0.0026 FIX_K=1.365 FIX_TOP=1.221 DOBLE=1 NECK_CM=3 HEM_CM=7 WB_CM=6 DOBLE_K=1.0 LIFT=0.04 NECK_K=2.5 NECK_LIFT=0.25 SEAM_LIFT=0 SM_PASSES=2
export RIB_SEG=$O/$S/${S}_sim_segmentation.txt POCKET=36,22,20,6
if [ "$MODE" = cierre ]; then
  unset POCKET_PATCH; export ZIP_CM=1.6
  export UV_BOXES='{"front":[0,0,0.335,0.43],"back":[0.335,0,0.67,0.43],"hood":[0.67,0,1,0.3],"rightSleeve":[0,0.43,0.335,0.8],"leftSleeve":[0.335,0.43,0.67,0.8]}'
else
  unset ZIP_CM; export POCKET_PATCH=1
  export UV_BOXES='{"front":[0,0,0.335,0.43],"back":[0.335,0,0.67,0.43],"hood":[0.67,0,1,0.3],"rightSleeve":[0,0.43,0.335,0.8],"leftSleeve":[0.335,0.43,0.67,0.8],"pocket":[0.67,0.3,1,0.45]}'
fi
[ -f $O/reposo-$S-sm.npy ] || cp $O/reposo-$S.npy $O/reposo-$S-sm.npy
/d/herramientas/gc-env/Scripts/python.exe -c "import igl,numpy as np; _,F=igl.read_triangle_mesh('$O/$S/${S}_boxmesh.obj'); np.save('$T-faces.npy',F)"
FACES=$T-faces.npy POS=$O/reposo-$S-sm.npy python gc2store.py $O/$S/$S $T 2 | tail -1
"/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python unwrap.py -- $T ANGLE_BASED 0 2>&1 | grep -E "^costuras|Error"
python finalize.py $T $T-B.glb | grep -E "AVISO|afuera|bolsillo|pieza|cierre"
python accesorios.py $T | tail -1
HEM_STITCH=99 SEAM_K=1.1 SEAM_SA=1.0 SEAM_RAISE=0 SEAM_EDGE=0 SEAM_LINE=185 HEM_RAISE=10 NECK_RAISE=8 NECK_CM=3 \
  python seams_buzo.py $T $T-costuras.png 4096 | tail -3
python uvcheck.py $T $RIB_SEG
python "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/57b6891b-f377-4d39-89bd-760acab31f28/scratchpad/uvreal.py" $T
python ../ov/distort.py $T-B.glb | cut -c1-110
(cd ../glb-tool && node node_modules/@gltf-transform/cli/bin/cli.js meshopt ../bl/$T-B.glb ../bl/$T-web.glb 2>&1 | tail -1)
cp $T-web.glb $W/$NAME.glb; cp $T-costuras.png $W/$NAME-costuras.png
# paso caminando
RIB_SEG=$RIB_SEG WALK_BODY=D:/herramientas/gc-bodies-v25/walk-b16.npz /d/herramientas/gc-env/Scripts/python.exe frames26c.py $T $O/faces-$S.npy $O/reposo-$S-sm.npy $O/walk-$S.npy $T-frames.bin 2 | tail -2
(cd ../glb-tool && node morphs.mjs ../bl/$T-B.glb ../bl/$T-frames.bin ../bl/$T-walk.glb && node node_modules/@gltf-transform/cli/bin/cli.js meshopt ../bl/$T-walk.glb ../bl/$T-walk-web.glb 2>&1 | tail -1)
cp $T-walk-web.glb $W/$NAME-caminar.glb
SAMPLES=48 KEY=110 WORLD=0.06 timeout 300 "/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python rpost.py -- "$PWD/$T-B.glb" "$PWD/$T-costuras.png" "$PWD/cap/post-$T" 0,180 1.3 0.68 0 720 >/dev/null 2>&1
python comp.py cap/post-${T}_0.png '#ffffff'; cp cap/post-${T}_0-v.png $W/$NAME.png
/d/herramientas/gc-env/Scripts/python.exe walkcheck.py $T $T-frames.bin D:/herramientas/gc-bodies-v25/walk-b16.npz 0,8,16,24 | tail -4
for f in 0 8 16 24; do "/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python rv.py -- "$PWD/cap/wk-$T-$f.obj" "$PWD/cap/wkb-$T-$f.obj" "$PWD/cap/wk$T$f" 0,90,180 1.1 1.05 >/dev/null 2>&1; done
python -c "
from PIL import Image
rows=[]
for a in (0,90,180):
  ims=[Image.open('cap/wk$T%d_%d.png'%(f,a)) for f in (0,8,16,24)]
  r=Image.new('RGB',(sum(i.width for i in ims),ims[0].height)); x=0
  for i in ims: r.paste(i,(x,0)); x+=i.width
  rows.append(r)
o=Image.new('RGB',(rows[0].width,rows[0].height*3))
for i,r in enumerate(rows): o.paste(r,(0,i*r.height))
o.resize((o.width//2,o.height//2)).save('cap/wk-$T.png')"
echo LISTO $T cap/wk-$T.png
