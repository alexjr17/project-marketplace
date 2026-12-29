#!/bin/bash
# Giros con el logo de TOCLEX estampado para la vitrina (uno de cada tipo) y la oversize grande.
B="/d/Blender/blender-4.5.17-windows-x64/blender.exe"; L=public/datos/logo.png; D=public/datos/logo-oscuro.png
g(){ "$B" -b -P tools/giro3d.py -- --glb public/modelos/$1.glb --salida public/giros/$2 --color "$3" --diseno $4 --zona "$5" --cuadros 90 $6 2>&1 | grep -E "GIRO_OK|Error|Traceback"; }
g oversize oversize-blanco-logo "#F2F2EE" $L "0.5,0.7,0.36"
P="--ancho 450 --alto 550"
g oversize v-oversize "#F2F2EE" $L "0.5,0.7,0.36" "$P"
g basica v-basica "#1F1D1E" $D "0.5,0.7,0.38" "$P"
g buzo-capucha v-buzo "#8E8E8C" $L "0.5,0.64,0.36" "$P"
g gorra v-gorra "#1F1D1E" $D "0.5,0.6,0.5" "$P"
g taza v-taza "#FFFFFF" $L "0.45,0.5,0.55" "$P"
g plancha v-plancha "#F2F2EE" $L "0.5,0.5,0.75" "$P"
echo GIROS_LISTOS
