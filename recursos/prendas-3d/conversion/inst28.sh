#!/bin/bash
# inst28.sh <sim> <tag> <nombre> <carpeta-patron>: oversize v28 quieta + paso (instw27) + control de la UV (cuadrantes
# sin espejar) + patrón actualizado en recursos/prendas-3d/patrones/<carpeta> (lo importa la API).
cd "C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl"
S=$1; T=$2; NAME=$3; DIR=$4; O=/d/herramientas/gc-out; R=/d/laragon/www/project-marketplace/recursos/prendas-3d/patrones/$DIR
NECK_CM=3.0 ./instw27.sh $S $T $NAME 2>&1 | grep -E "rror|LISTO-PASO"
python ../ov/distort.py $T-B.glb | cut -c1-60
mkdir -p $R; for f in specification.json pattern.svg pattern.png print_pattern.pdf print_pattern.svg body_measurements.yaml; do cp $O/$S/${S}_$f $R/${DIR}_$f; done
cp /d/herramientas/gc-bodies-v25/$S.yaml $R/diseno-$DIR.yaml; cp /d/herramientas/GarmentCode/assets/Sim_props/vexa_v28.yaml $R/tela-260g.yaml
ls $R
