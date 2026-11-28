# Desdoblado de Blender: costuras = bordes entre piezas + costura de abajo de cada manga.
import bpy, bmesh, sys, numpy as np
argv=sys.argv[sys.argv.index('--')+1:]
tag=argv[0]; method=argv[1] if len(argv)>1 else 'ANGLE_BASED'; ms=int(argv[2]) if len(argv)>2 else 0
P=np.load(f'{tag}-oP.npy'); F=np.load(f'{tag}-oF.npy'); piece=np.load(f'{tag}-piece.npy'); extra=set(map(tuple,np.load(f'{tag}-seam.npy').tolist()))
bpy.ops.wm.read_factory_settings(use_empty=True)
me=bpy.data.meshes.new('g'); me.from_pydata(P.tolist(),[],F.tolist()); me.update()
ob=bpy.data.objects.new('g',me); bpy.context.scene.collection.objects.link(ob)
bpy.context.view_layer.objects.active=ob; ob.select_set(True)
bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
ns=0
for e in bm.edges:
    lf=e.link_faces
    v=tuple(sorted((e.verts[0].index,e.verts[1].index)))
    if (len(lf)==2 and piece[lf[0].index]!=piece[lf[1].index]) or v in extra:
        e.seam=True; ns+=1
bm.to_mesh(me); bm.free()
me.uv_layers.new(name='UV')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.unwrap(method=method, margin=0.01, fill_holes=True, correct_aspect=True)
if ms:
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.minimize_stretch(iterations=ms)
bpy.ops.object.mode_set(mode='OBJECT')
uv=np.zeros((len(me.loops),2)); me.uv_layers[0].data.foreach_get('uv',uv.reshape(-1))
lv=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',lv)
np.save(f'{tag}-luv.npy',uv); np.save(f'{tag}-lv.npy',lv)
print('costuras',ns,'loops',len(lv))
