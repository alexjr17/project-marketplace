import sys, os
from PIL import Image
RAW='C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/cap/raw/'
CAP='D:/laragon/www/project-marketplace/recursos/marca/contenido-prelanzamiento/fuente/capturas/'
BOX=(200,0,2284,2456)
import numpy as np
def prep(path, w):
    a=np.asarray(Image.open(path).convert('RGB').crop(BOX))
    # margen parejo a los lados y aire bajo el ruedo: se extiende el fondo liso del estudio (borde replicado)
    a=np.pad(a,((0,60),(70,35),(0,0)),mode='edge')
    im=Image.fromarray(a)
    return im.resize((w, round(w*im.height/im.width)), Image.LANCZOS)
def k():
    for f in ['k-blanco','k-gris','k-negro','k-blanco-hazlo','k-gris-hazlo','k-negro-hazlo','k-negro-2027','k-negro-hazlo-guias']:
        im=prep(RAW+f+'.png',1600)
        im.save(CAP+f+'.png'); print(f, im.size)
    m=Image.open(RAW+'m-editor-listo.png').convert('RGB'); m.save(CAP+'m-editor-listo.png'); print('m',m.size)
def g():
    os.makedirs(CAP+'giro',exist_ok=True)
    for i in range(120):
        n='g%03d.png'%i
        prep(RAW+'giro/'+n,1332).save(CAP+'giro/'+n)
    print('giro ok')
if 'k' in sys.argv: k()
if 'g' in sys.argv: g()
