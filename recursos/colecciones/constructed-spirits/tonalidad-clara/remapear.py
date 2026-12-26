"""Remapeo local de tonalidad clara (réplica de remap() de artProcess.ts, vecino más cercano en OKLab)."""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
SRC='D:/laragon/www/project-marketplace/api/public/uploads/designs/constructed-spirits-collection-01-%s-%s-1798155117.png'
OUT='D:/laragon/www/project-marketplace/recursos/colecciones/constructed-spirits/tonalidad-clara'
DARK=['#F4F3EE','#3A62F0','#ACCF4D','#000000']
OPTS={
 'A-nero':   ['#1D1D1D','#3A62F0','#5A7A10','#FFFFFF'],
 'B-carrara':['#55585C','#3A62F0','#5A7A10','#FFFFFF'],
 'C-travertino':['#625949','#3A62F0','#5A7A10','#FFFFFF'],
}
NAMES={'A-nero':'A · NERO (tinta profunda)','B-carrara':'B · CARRARA (gris veteado)','C-travertino':'C · TRAVERTINO (piedra hueso)'}
h2r=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def oklab(rgb):
    c=rgb/255; c=np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
    M1=np.array([[0.4122214708,0.5363325363,0.0514459929],[0.2119034982,0.6806995451,0.1073969566],[0.0883024619,0.2817188376,0.6299787005]])
    M2=np.array([[0.2104542553,0.7936177850,-0.0040720468],[1.9779984951,-2.4285922050,0.4505937099],[0.0259040371,0.7827717662,-0.8086757660]])
    return np.cbrt(c@M1.T)@M2.T
def remap(im, light):
    a=np.array(im.convert('RGBA')).astype(float)
    rgb=a[...,:3]; al=a[...,3]
    src=np.array([h2r(h) for h in DARK]); dst=np.array([h2r(h) for h in light])
    n_in=3  # la tela (negro) solo cuenta para bordes semitransparentes, como en la app
    lab=oklab(rgb.reshape(-1,3)); slab=oklab(src)
    d=((lab[:,None,:]-slab[None])**2).sum(-1)
    semi=((al>0)&(al<255)).reshape(-1)
    d[~semi,n_in:]=np.inf
    k=d.argmin(1)
    flat=rgb.reshape(-1,3)
    out=dst[k]+(flat-src[k])     # conserva la distancia relativa (textura) a su tinta
    out=np.clip(out,0,255).reshape(rgb.shape)
    out[al==0]=0
    return Image.fromarray(np.dstack([out,al]).astype(np.uint8),'RGBA')
def on(im,bg,size):
    im=im.copy(); im.thumbnail((size,size),Image.LANCZOS)
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB')
if __name__=='__main__':
    designs=sys.argv[1:] or ['01','03','04','11']
    os.makedirs(OUT,exist_ok=True)
    for n in designs:
        for side in ('espalda','frente'):
            im=Image.open(SRC%(n,side))
            for o,light in OPTS.items():
                r=remap(im,light)
                r.save(f'{OUT}/{n}-{side}-{o}.png',dpi=(300,300))
    json.dump({o:dict(zip(DARK,v)) for o,v in OPTS.items()},open(f'{OUT}/opciones.json','w'),indent=1)
