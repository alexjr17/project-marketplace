import bpy, numpy as np
for f in ["gorra-v2.glb","gorra-trucker-v2.glb"]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f)
    ms=[o for o in bpy.data.objects if o.type=='MESH']
    o=ms[0]; uv=np.zeros(len(o.data.loops)*2); o.data.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); uv[:,1]=1-uv[:,1]
    fr=uv[(uv[:,0]<0.5)&(uv[:,1]<0.5)]
    vs=np.array([v.co for v in o.data.vertices])
    print(f,len(ms),'mallas',[m.name for m in o.data.materials],'front loops',len(fr),'u',fr[:,0].min().round(3),fr[:,0].max().round(3),'v',fr[:,1].min().round(3),fr[:,1].max().round(3),'otros',sorted(set(map(tuple,uv[uv[:,0]>0.9].round(3)))),'bbox cm',vs.min(0).round(1),vs.max(0).round(1))
