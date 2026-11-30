import sys, numpy as np
from PIL import Image
key=sys.argv[1]
names=['front','back','rightSleeve','leftSleeve']
T=np.array([(59,130,246),(239,68,68),(34,197,94),(234,179,8)],float); T-=T.mean(1,keepdims=True); T/=np.linalg.norm(T,axis=1,keepdims=True)
out={}
for i,n in enumerate(names):
    a=np.array(Image.open(f'shots6/{key}-{i}.webp').convert('RGB')).astype(float)
    c=a-a.mean(2,keepdims=True); mag=np.linalg.norm(c,axis=2); cos=(c@T.T)/np.maximum(mag,1e-6)[...,None]
    lab=cos.argmax(2); m=(lab==i)&(mag>3.5)&(a.sum(2)>200)&(cos.max(2)>0.8)
    from scipy import ndimage
    m=ndimage.binary_opening(m,iterations=2)
    L,nl=ndimage.label(m); sz=ndimage.sum(m,L,range(1,nl+1)); m=L==(1+sz.argmax())   # pieza = mancha más grande
    ys,xs=np.nonzero(m); S=a.shape[1]/100
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    out[n]=[round(x0/S,1),round(y0/S,1),round((x1-x0)/S,1),round((y1-y0)/S,1)]
    vis=a.copy(); vis[m]=[255,0,0]; Image.fromarray(vis.astype(np.uint8)).resize((300,300)).save(f'shots6/{key}-m{i}.png')
print('pieces: { '+', '.join('%s: [%s]'%(k,', '.join('%.1f'%x for x in v)) for k,v in out.items())+' },')
o=Image.new('RGB',(1200,300))
for i in range(4): o.paste(Image.open(f'shots6/{key}-m{i}.png'),(i*300,0))
o.save(f'shots6/{key}-mall.png')
# silueta (todo lo que no es fondo) en las 4 vistas -> acercamiento [cx, cy, lado]
ys0,ys1,xs0,xs1=[],[],[],[]
for i in range(4):
    a=np.array(Image.open(f'shots6/{key}-{i}.webp').convert('RGB')).astype(float)
    m=a.sum(2)>40; ys,xs=np.nonzero(m); S=a.shape[1]/100
    xs0.append(np.percentile(xs,0.05)/S); xs1.append(np.percentile(xs,99.95)/S); ys0.append(np.percentile(ys,0.05)/S); ys1.append(np.percentile(ys,99.95)/S)
x0,x1,y0,y1=min(xs0),max(xs1),min(ys0),max(ys1)
side=max(x1-x0,y1-y0)+8
print('silueta x %.0f-%.0f y %.0f-%.0f -> stageCrop [50, %.1f, %.0f]'%(x0,x1,y0,y1,(y0+y1)/2,side))
