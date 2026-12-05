#!/bin/bash
# run27w.sh <nombre> <diseño.yaml>: cose en A, baja los brazos a 16°, asienta (reposo en el cuadro WF-1) y camina
# CYC ciclos con walk-b16.npz; graba el último ciclo en walk-<nombre>.npy.
N=$1; D=$2; WF=${WF:-640}; O=D:/herramientas/gc-out
cd /d/herramientas/GarmentCode
VEXA_BODY_END=D:/herramientas/gc-bodies-v25/mm_b16.obj VEXA_MORPH_FROM=${MF:-220} VEXA_MORPH_STEPS=${MS:-180} VEXA_SNAPSHOT=$O/antes-$N.npy \
VEXA_FACES_OUT=$O/faces-$N.npy VEXA_VIVO=${VIVO:-1} VEXA_VIVO_PATH=${VIVO_PATH:-C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl/vivo.glb} VEXA_LIVE_EVERY=${EVERY:-3} PYTHONIOENCODING=utf-8 VEXA_PROPS=./assets/Sim_props/${PROPS:-vexa_v26r.yaml} VEXA_BODIES=D:/herramientas/gc-bodies-v25 VEXA_LIVE=1 \
VEXA_WALK=D:/herramientas/gc-bodies-v25/walk-b16.npz VEXA_WALK_FROM=$WF VEXA_WALK_CYCLES=${CYC:-2} VEXA_REST_OUT=$O/reposo-$N.npy VEXA_WALK_OUT=$O/walk-$N.npy \
PYTHONPATH=. ../gc-env/Scripts/python.exe run_vexa.py $N $D ${BODY:-mean_male33s} > $O/$N.log 2>&1 &
PID=$!
until [ -f $O/walk-$N.npy ] || ! kill -0 $PID 2>/dev/null; do sleep 5; done
sleep 5
powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 'run_vexa.py $N ' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force }"
ls -la $O/reposo-$N.npy $O/walk-$N.npy; echo FIN $N
