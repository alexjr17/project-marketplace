#!/bin/bash
# instw27.sh <sim> <tag> <nombre>: quieto (inst26) + paso caminando (frames26 + morphs) + foto + hoja de cuadros
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PYTHONIOENCODING=utf-8; O=/d/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web/public/models; S=$1; T=$2; NAME=$3
cp $O/reposo-$S.npy $O/reposo-$S-sm.npy
NECK_CM=${NECK_CM:-2.2} SM_PASSES=2 ./inst26.sh $S $T $NAME 2>&1 | grep -E "rror|LISTO"
python frames26.py $T $O/faces-$S.npy $O/reposo-$S-sm.npy $O/walk-$S.npy $T-frames.bin 2 | tail -2
(cd ../glb-tool && node morphs.mjs ../bl/$T-B.glb ../bl/$T-frames.bin ../bl/$T-walk.glb && npx gltf-transform meshopt ../bl/$T-walk.glb ../bl/$T-walk-web.glb 2>&1 | tail -1)
cp $T-walk-web.glb $W/$NAME-caminar.glb
SAMPLES=48 KEY=110 WORLD=0.06 timeout 160 "/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python rpost.py -- "$PWD/$T-B.glb" "$PWD/$T-costuras.png" "$PWD/cap/post-$T" 0 1.3 0.68 0 720 >/dev/null 2>&1
python comp.py cap/post-${T}_0.png '#ffffff'; cp cap/post-${T}_0-v.png $W/$NAME.png
/d/herramientas/gc-env/Scripts/python.exe walkcheck.py $T $T-frames.bin D:/herramientas/gc-bodies-v25/walk-b16.npz 0,8,16,24 >/dev/null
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
echo LISTO-PASO $T cap/wk-$T.png
