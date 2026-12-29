#!/bin/bash
G=C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/giros/giro.sh
T="#F4F4F1"
for m in camiseta-basica-v27 camiseta-oversize-v29 camiseta-basica-slim-v27 camiseta-basica-relaxed-v27 camiseta-oversize-boxy-v29 camiseta-oversize-cropped-v29 camiseta-oversize-extra-v28 camiseta-oversize-largo-v29 buzo-capucha-v3 buzo-capucha-cierre-v3; do
  bash $G $m $m.glb $T ""
done
bash $G buzo-v2 buzo-v6.glb $T ""
bash $G taza taza-v3.glb "" ""
for m in plancha-metal plancha-metal-15x20 plancha-metal-30x40 bolsa-lona gorra-trucker gorra; do bash $G $m $m.glb "" ""; done
echo DEFAULTS_LISTOS
