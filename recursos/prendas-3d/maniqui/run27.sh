#!/bin/bash
# run27.sh <nombre> <diseño.yaml> : cose con los brazos en A (mean_male33s), baja los brazos a ANG° durante la
# simulación (VEXA_BODY_END) y guarda el reposo ya asentado con los brazos abajo.
N=$1; D=$2; WF=${WF:-640}; O=D:/herramientas/gc-out
cd /d/herramientas/GarmentCode
VEXA_BODY_END=D:/herramientas/gc-bodies-v25/mm_b${ANG}.obj VEXA_MORPH_FROM=${MF:-220} VEXA_MORPH_STEPS=${MS:-180} VEXA_SNAPSHOT=$O/antes-$N.npy \
VEXA_FACES_OUT=$O/faces-$N.npy VEXA_VIVO=${VIVO:-1} VEXA_LIVE_EVERY=${EVERY:-5} PYTHONIOENCODING=utf-8 VEXA_PROPS=./assets/Sim_props/${PROPS:-vexa_b26.yaml} VEXA_BODIES=D:/herramientas/gc-bodies-v25 VEXA_LIVE=1 \
VEXA_WALK=D:/herramientas/gc-bodies-v25/quieto-b${ANG}.npz VEXA_WALK_FROM=$WF VEXA_WALK_CYCLES=1 VEXA_REST_OUT=$O/reposo-$N.npy \
PYTHONPATH=. ../gc-env/Scripts/python.exe run_vexa.py $N $D mean_male33s > $O/$N.log 2>&1 &
PID=$!
until [ -f $O/reposo-$N.npy ] || ! kill -0 $PID 2>/dev/null; do sleep 5; done
sleep 3
powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 'run_vexa.py $N ' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force }"
ls -la $O/reposo-$N.npy; echo FIN $N
