#!/bin/bash
# uso: giro.sh <foto> <glb> <color|""> <sufijo|""> [logo zona atras]
W=C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/giros
WEB=d:/laragon/www/project-marketplace/web/public/models
B=/d/Blender/blender-4.5.17-windows-x64/blender.exe
F="D:/Remotion/toclex/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"
name=$1 glb=$2 color=$3 suf=$4 logo=$5 zona=$6 atras=$7
tag=$name${suf:+_$suf}; out=$WEB/$name-giro${suf:+_$suf}.mp4
[ -f "$out" ] && { echo "SKIP $tag"; exit; }
cd D:/Remotion/toclex
[ -f "$W/$name.glb" ] || node tools/descomprimir.mjs "$WEB/$glb" "$W/$name.glb" >/dev/null 2>&1 || { echo "FAIL-DESC $tag"; exit; }
a=(); [ -n "$color" ] && a+=(--color "$color")
[ -n "$logo" ] && a+=(--diseno "public/datos/$logo" --zona "$zona")
[ -n "$atras" ] && a+=(--atras "$atras")
rm -rf "$W/g-$tag" "$W/g-$tag-bg"
"$B" -b -P "$W/giro2caras.py" -- --glb "$W/$name.glb" --salida "$W/g-$tag" "${a[@]}" --cuadros 90 ${RASQUETA:+--rasqueta 1} --ancho 560 --alto 560 2>&1 | grep -qE "GIRO_OK" || { echo "FAIL-RENDER $tag"; exit; }
mkdir -p "$W/g-$tag-bg"
python -I - "$W/g-$tag" "$W/g-$tag-bg" <<'PY'
import sys, os
from PIL import Image
s,d=sys.argv[1],sys.argv[2]
for f in sorted(os.listdir(s)):
    if f.endswith('.png'):
        im=Image.open(os.path.join(s,f)).convert('RGBA'); bg=Image.new('RGBA',im.size,(243,243,238,255)); bg.alpha_composite(im); bg.convert('RGB').save(os.path.join(d,f))
PY
enc(){ "$F" -y -loglevel error -framerate 30 -start_number $1 -i "$W/g-$tag-bg/%04d.png" -frames:v 90 -c:v libx264 -pix_fmt yuv420p -preset slow -crf 30 -movflags +faststart -an "$2"; }
# Con rasqueta: la primera vuelta (se imprime) va aparte como -intro y la segunda es el bucle.
if [ -n "$RASQUETA" ]; then enc 0 "${out%.mp4}-intro.mp4" && enc 90 "$out"; else enc 0 "$out"; fi && echo "OK $tag $(stat -c%s "$out")"
