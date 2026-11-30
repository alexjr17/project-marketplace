#!/bin/bash
# inst26.sh <sim> <tag> <nombre-publico>: como inst25 + costuras de dos capas con realce, cuello más alto con canalé
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
export PYTHONIOENCODING=utf-8; O=D:/herramientas/gc-out; W=/d/laragon/www/project-marketplace/web; PY=/d/herramientas/gc-env/Scripts/python.exe
S=$1; T=$2; NAME=$3
[ -f $O/reposo-$S-sm.npy ] || SOLO_MANGAS=$O/$S/${S}_sim_segmentation.txt $PY sym.py $O/reposo-$S.npy $O/faces-$S.npy $O/reposo-$S-sm.npy 6 | tail -1
export THICK=0.0018 FIX_K=1.365 FIX_TOP=1.221 DOBLE=1 NECK_CM=${NECK_CM:-3.0} HEM_CM=3.3 DOBLE_K=1.2 LIFT=0.04 NECK_K=0.85 NECK_LIFT=0.15 SEAM_LIFT=${SEAM_LIFT:-0} SEAM_CM=1.1 SEAM_GROOVE=0.04
./build_static.sh $T $S $O/reposo-$S-sm.npy $NAME 2>&1 | grep -E "anis med|rror|AVISO|costuras:"
HEM_STITCH=${HEM_STITCH:-2.0} SEAM_K=1.1 SEAM_SA=1.0 SEAM_RAISE=0 SEAM_EDGE=0 SEAM_LINE=185 HEM_RAISE=10 NECK_RAISE=8 RIB_P=0.3 RIB_W=0.3 RIB_V=165 python seams.py $T $T-costuras.png 4096 >/dev/null && cp $T-costuras.png $W/public/models/$NAME-costuras.png
echo LISTO $T $NAME
