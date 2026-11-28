import bpy, sys, numpy as np
argv=sys.argv[sys.argv.index('--')+1:]; src,out,target=argv[0],argv[1],int(argv[2])
bpy.ops.wm.read_factory_settings(use_empty=True)
if src.lower().endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=src)
else: bpy.ops.import_scene.gltf(filepath=src)
obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
print('mallas',len(obs),[len(o.data.polygons) for o in obs])
for o in bpy.context.scene.objects: o.select_set(o.type=='MESH')
bpy.context.view_layer.objects.active=obs[0]
if len(obs)>1: bpy.ops.object.join()
ob=bpy.context.view_layer.objects.active
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
n=len(ob.data.polygons)
if target and n>target:
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=target/n; bpy.ops.object.modifier_apply(modifier='d')
P=np.zeros(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co',P); P=P.reshape(-1,3)
P=np.c_[P[:,0],P[:,2],-P[:,1]]   # Blender (Z arriba) -> ejes glTF (Y arriba)
ob.data.calc_loop_triangles(); T=np.zeros(len(ob.data.loop_triangles)*3,int); ob.data.loop_triangles.foreach_get('vertices',T)
np.savez(out,V=P,F=T.reshape(-1,3))
print('caras',n,'triángulos',len(T)//3,'min',P.min(0).round(3),'max',P.max(0).round(3))
