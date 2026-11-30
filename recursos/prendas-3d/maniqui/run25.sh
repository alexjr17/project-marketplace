#!/bin/bash
# run25.sh <nombre> <diseño.yaml> [walk_from]: simula sobre mean_male33s y se detiene al guardar el reposo
N=$1; D=$2; WF=${3:-360}; O=D:/herramientas/gc-out
cd /d/herramientas/GarmentCode
VEXA_FACES_OUT=$O/faces-$N.npy VEXA_VIVO=${VIVO:-1} VEXA_LIVE_EVERY=${EVERY:-5} PYTHONIOENCODING=utf-8 VEXA_PROPS=./assets/Sim_props/${PROPS:-vexa_v25.yaml} VEXA_BODIES=D:/herramientas/gc-bodies-v25 VEXA_LIVE=1 \
VEXA_WALK=D:/herramientas/gc-bodies-v25/quieto.npz VEXA_WALK_FROM=$WF VEXA_WALK_CYCLES=1 VEXA_REST_OUT=$O/reposo-$N.npy \
PYTHONPATH=. ../gc-env/Scripts/python.exe run_vexa.py $N $D mean_male33s > $O/$N.log 2>&1 &
PID=$!
until [ -f $O/reposo-$N.npy ] || ! kill -0 $PID 2>/dev/null; do sleep 5; done
sleep 3
powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 'run_vexa.py $N ' } | ForEach-Object { Stop-Process -Id \$_.ProcessId -Force }"
ls -la $O/reposo-$N.npy; echo FIN $N
