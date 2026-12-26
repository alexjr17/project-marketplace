import numpy as np, json
from PIL import Image, ImageDraw
D='D:/laragon/www/project-marketplace/api/database/seeders/data/toclex/colecciones/constructed-spirits/'
S='C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/v/'
res={}
sheet=Image.new('RGB',(12*300,375))
for i in range(1,13):
    im=Image.open(D+'%02d-prenda.jpg'%i).convert('RGB')
    a=np.asarray(im).astype(int)
    x0,x1,y0,y1=100,1385,100,2190
    sub=a[y0:y1,x0:x1]
    r,g,b=sub[...,0],sub[...,1],sub[...,2]
    mx=sub.max(-1); mn=sub.min(-1)
    blue=(b>r+50)&(b>g+30)
    cream=(mn>185)&((mx-mn)<25)
    lime=(g>r+20)&(g>b+40)
    # local dark surroundings: require fabric: compute dark mask dilation
    dark=mx<60
    from PIL import ImageFilter
    darkfrac=np.asarray(Image.fromarray((dark*255).astype('uint8')).filter(ImageFilter.BoxBlur(30))).astype(float)/255
    m=(blue|cream|lime)&(darkfrac>0.35)
    ys,xs=np.nonzero(m)
    # robust percentiles
    bx0,bx1=np.percentile(xs,[1,99]); by0,by1=np.percentile(ys,[0.5,99.5])
    bb=[int(bx0+x0),int(by0+y0),int(bx1+x0),int(by1+y0)]
    res[i]=bb
    d=ImageDraw.Draw(im); d.rectangle(bb,outline=(255,0,0),width=8)
    sheet.paste(im.resize((300,375)),((i-1)*300,0))
sheet.save(S+'bbox.jpg')
json.dump(res,open('D:/laragon/www/project-marketplace/recursos/colecciones/constructed-spirits/campana/piezas-fuente/print-bbox.json','w'))
print(res)
