#!/bin/bash
# var.sh <base.yaml> <salida.yaml> k=v ... : diseño variante + medidas
cd /d/herramientas/gc-bodies-v25;  B=$1; O=$2; shift 2
BASE=$B /d/herramientas/gc-env/Scripts/python.exe mkb.py $O "$@"
cd /d/herramientas/GarmentCode; PYTHONIOENCODING=utf-8 PYTHONPATH=. ../gc-env/Scripts/python.exe ../gc-bodies-v25/buzo/medir.py ../gc-bodies-v25/$O 2>&1 | grep "|"
