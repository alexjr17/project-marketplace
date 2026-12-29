# Foto fija de cada video (su primer cuadro del bucle), sacada del PNG del render para que no tenga la compresión.
W=C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/giros
F=D:/Remotion/toclex/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe
M=d:/laragon/www/project-marketplace/web/public/models
for d in $W/g-*-bg; do tag=$(basename $d); tag=${tag#g-}; tag=${tag%-bg}
  case $tag in *_toclex) n=0090; out=$M/${tag%_toclex}-giro_toclex.jpg;; *) n=0000; out=$M/$tag-giro.jpg;; esac
  [ -f $d/$n.png ] && "$F" -y -loglevel error -i $d/$n.png -q:v 3 $out && echo "$(stat -c%s $out) $(basename $out)"
done
