#!/bin/bash
# hoja27.sh <sim> <cuerpo.obj>: frente, lado 90, espalda, 3/4 atrás + primer plano de axila/manga (lado y frente)
B="C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"; cd "$B"; export PYTHONIOENCODING=utf-8
S=$1; BD=$2; O=D:/herramientas/gc-out; BL="/d/Blender/blender-4.5.17-windows-x64/blender.exe"
python wobj.py $O/reposo-$S.npy $O/faces-$S.npy cap/$S.obj
"$BL" -b --factory-startup --python rv.py -- "$B/cap/$S.obj" $BD "$B/cap/h-$S" 0,90,180,135 1.05 1.1 >/dev/null 2>&1
CX=0.22 "$BL" -b --factory-startup --python rv.py -- "$B/cap/$S.obj" $BD "$B/cap/hz-$S" 0 0.45 1.25 >/dev/null 2>&1
"$BL" -b --factory-startup --python rv.py -- "$B/cap/$S.obj" $BD "$B/cap/hy-$S" 90 0.45 1.25 >/dev/null 2>&1
python -c "
from PIL import Image
ims=[Image.open('cap/h-$S'+'_%d.png'%a) for a in (0,90,180,135)]+[Image.open('cap/hz-$S'+'_0.png'),Image.open('cap/hy-$S'+'_90.png')]
o=Image.new('RGB',(sum(i.width for i in ims),ims[0].height)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save('cap/h-$S-fila.png')"
echo cap/h-$S-fila.png
