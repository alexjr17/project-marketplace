#!/bin/bash
# insthq.sh <sim> <tag> <nombre> <carpeta-patrón> <bolsillo|->: como insth.sh pero solo el modelo quieto (sin paso caminando).
# quieto + paso + mapa de costuras con canalé y bolsillo canguro + control de UV + patrón guardado.
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PATH=/c/Users/Kondory/AppData/Local/Programs/Python/Python313:$PATH PYTHONIOENCODING=utf-8
S=$1; T=$2; NAME=$3; DIR=$4; POCK=$5; O=D:/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web/public/models
R=/d/laragon/www/project-marketplace/recursos/prendas-3d/patrones/$DIR; SEG=$O/$S/${S}_sim_segmentation.txt
cp $O/reposo-$S.npy $O/reposo-$S-sm.npy
# felpa más gruesa (≈1,9 mm); capucha: orilla de 2,5 cm; puños 7 cm y pretina 6 cm de canalé doble
export TRIMS=1 FIX_TORSO=1 THICK=0.0026 FIX_K=1.365 FIX_TOP=1.221 DOBLE=1 NECK_CM=3 HEM_CM=7 WB_CM=6 DOBLE_K=1.0 LIFT=0.04 NECK_K=2.5 NECK_LIFT=0.25 SEAM_LIFT=0 SM_PASSES=2
export RIB_SEG=$SEG; [ "$POCK" = "-" ] && unset POCKET || export POCKET=$POCK
./build_static.sh $T $S $O/reposo-$S-sm.npy $NAME 2>&1 | grep -E "anis med|rror|AVISO|canto|tela doble|avíos|cierre|bolsillo"
HEM_STITCH=99 SEAM_K=1.1 SEAM_SA=1.0 SEAM_RAISE=0 SEAM_EDGE=0 SEAM_LINE=185 HEM_RAISE=10 NECK_RAISE=8 NECK_CM=3 \
  python seams_buzo.py $T $T-costuras.png 4096 && cp $T-costuras.png $W/$NAME-costuras.png
python uvcheck.py $T $SEG
SAMPLES=48 KEY=110 WORLD=0.06 timeout 200 "/d/Blender/blender-4.5.17-windows-x64/blender.exe" -b --factory-startup --python rpost.py -- "$PWD/$T-B.glb" "$PWD/$T-costuras.png" "$PWD/cap/post-$T" 0,180 1.3 0.68 0 720 >/dev/null 2>&1
python comp.py cap/post-${T}_0.png '#ffffff'; cp cap/post-${T}_0-v.png $W/$NAME.png
python ../ov/distort.py $T-B.glb | cut -c1-60
mkdir -p $R; for f in specification.json pattern.svg pattern.png print_pattern.pdf print_pattern.svg body_measurements.yaml; do cp $O/$S/${S}_$f $R/${DIR}_$f 2>/dev/null; done
cp /d/herramientas/gc-bodies-v25/$S.yaml $R/diseno-$DIR.yaml; cp /d/herramientas/GarmentCode/assets/Sim_props/vexa_h330p.yaml $R/tela-330g.yaml
echo LISTO-BUZO $T
