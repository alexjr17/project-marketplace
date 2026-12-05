#!/bin/bash
# prueba_buzo.sh <sim> <tag> <reposo.npy> [bolsillo]: modelo quieto en el scratchpad (sin instalar) + render como v6.png
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PATH=/c/Users/Kondory/AppData/Local/Programs/Python/Python313:$PATH PYTHONIOENCODING=utf-8; O=D:/herramientas/gc-out
G=$1; T=$2; REST=$3
/d/herramientas/gc-env/Scripts/python.exe -c "import igl,numpy as np; _,F=igl.read_triangle_mesh('$O/$G/${G}_boxmesh.obj'); np.save('$T-faces.npy',F)"
export FIX_TORSO=1 THICK=0.0026 FIX_K=1.365 FIX_TOP=1.221 DOBLE=1 NECK_CM=2.5 HEM_CM=7 WB_CM=6 DOBLE_K=1.0 LIFT=0.04 NECK_K=0.5 NECK_LIFT=0.1 SEAM_LIFT=0 RIB_SEG=$O/$G/${G}_sim_segmentation.txt POCKET=${4:-36,22,20,6}
FACES=$T-faces.npy POS=$REST python gc2store.py $O/$G/$G $T ${SM:-2} | tail -1
"/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python unwrap.py -- $T ANGLE_BASED 0 2>&1 | grep -E "Error"
python finalize.py $T $T-B.glb | grep -E "AVISO|Error|bolsillo"
HEM_STITCH=99 SEAM_K=1.1 SEAM_SA=1.0 SEAM_RAISE=0 SEAM_EDGE=0 SEAM_LINE=185 HEM_RAISE=10 NECK_RAISE=8 python seams_buzo.py $T $T-costuras.png 4096 >/dev/null
SAMPLES=48 KEY=110 WORLD=0.06 timeout 400 "/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python rpost.py -- "$PWD/$T-B.glb" "$PWD/$T-costuras.png" "$PWD/cap/buzo/post-$T" 0,30,90,180 1.45 0.78 0 600 >/dev/null 2>&1
python -c "
from PIL import Image
ims=[Image.open('cap/buzo/post-${T}_%d.png'%a).convert('RGBA') for a in (0,30,90,180)]
o=Image.new('RGBA',(sum(i.width for i in ims),ims[0].height),(200,200,200,255)); x=0
for i in ims: o.alpha_composite(i,(x,0)); x+=i.width
o.convert('RGB').save('cap/buzo/post-$T.png')"
echo cap/buzo/post-$T.png
