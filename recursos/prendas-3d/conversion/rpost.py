# blender -b --python rpost.py -- prenda.glb costuras.png salida_prefijo ang1,ang2 [escala] [cz] [cx] [res]
# Vista realista de la prenda sola (Cycles): algodón blanco, costuras en relieve y grano de jersey.
import bpy, sys, math
a=sys.argv[sys.argv.index('--')+1:]
g,seams,pre=a[0],a[1],a[2]; angs=[float(x) for x in a[3].split(',')]
osc=float(a[4]) if len(a)>4 else 1.05; cz=float(a[5]) if len(a)>5 else 0.73; cx=float(a[6]) if len(a)>6 else 0.0; res=int(a[7]) if len(a)>7 else 720
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(__import__('os').environ.get('SAMPLES','48')); sc.cycles.use_denoising=True
sc.render.resolution_x=res; sc.render.resolution_y=res; sc.render.film_transparent=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=float(__import__('os').environ.get('WORLD','0.25'))
bpy.ops.import_scene.gltf(filepath=g)
obj=[o for o in sc.objects if o.type=='MESH'][0]
for p in obj.data.polygons: p.use_smooth=True
m=bpy.data.materials.new('algodon'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
bs=N['Principled BSDF']; bs.inputs['Roughness'].default_value=0.88
bs.inputs['Sheen Weight'].default_value=0.6; bs.inputs['Sheen Roughness'].default_value=0.6
uv=N.new('ShaderNodeUVMap'); uv.uv_map=obj.data.uv_layers[0].name
tx=N.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(seams); tx.image.colorspace_settings.name='Non-Color'; L.new(uv.outputs[0],tx.inputs[0])
# tono: tela lisa = 235/255; surco más oscuro
mul=N.new('ShaderNodeMath'); mul.operation='DIVIDE'; L.new(tx.outputs[0],mul.inputs[0]); mul.inputs[1].default_value=0.92
mn=N.new('ShaderNodeMath'); mn.operation='MINIMUM'; L.new(mul.outputs[0],mn.inputs[0]); mn.inputs[1].default_value=1.0
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=0.6
mx.inputs['A'].default_value=(0.92,0.92,0.92,1); L.new(mn.outputs[0],mx.inputs['B'])
L.new(mx.outputs['Result'],bs.inputs['Base Color'])
# relieve: costuras + grano de algodón (ruido fino a lo largo de las columnas)
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; bp.inputs['Distance'].default_value=0.004; L.new(tx.outputs[0],bp.inputs['Height'])
mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9.0*250,12.0*250,1); L.new(uv.outputs[0],mp.inputs[0])
nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=0.25; nz.inputs['Detail'].default_value=4; L.new(mp.outputs[0],nz.inputs['Vector'])
bp2=N.new('ShaderNodeBump'); bp2.inputs['Strength'].default_value=0.12; bp2.inputs['Distance'].default_value=0.0005; L.new(nz.outputs['Fac'],bp2.inputs['Height']); L.new(bp.outputs[0],bp2.inputs['Normal'])
L.new(bp2.outputs[0],bs.inputs['Normal'])
obj.data.materials.clear(); obj.data.materials.append(m)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=osc
# luz de estudio: grande y suave desde arriba-adelante, relleno a un lado
def light(name,loc,energy,size):
    l=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA')); l.data.energy=energy; l.data.size=size; l.location=loc
    sc.collection.objects.link(l); d=l.constraints.new('TRACK_TO'); d.target=obj; d.track_axis='TRACK_NEGATIVE_Z'; d.up_axis='UP_Y'
for ang in angs:
    r=math.radians(ang)
    for o in [o for o in sc.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    def P(dx,dy,h): return (cx+dx*math.cos(r)-dy*math.sin(r), dx*math.sin(r)+dy*math.cos(r), h)
    # glTF: y arriba -> en Blender z arriba, -y adelante
    light('key',P(-2.2,-1.8,2.6),float(__import__('os').environ.get('KEY','90')),2.5); light('fill',P(1.8,-1.6,0.8),float(__import__('os').environ.get('KEY','90'))*0.35,3.0); light('back',P(0.4,2.5,1.8),float(__import__('os').environ.get('KEY','90'))*0.3,2.5)
    cam.location=(cx+4*math.sin(r),-4*math.cos(r),cz); cam.rotation_euler=(math.radians(90),0,r)
    sc.render.filepath='%s_%d.png'%(pre,ang); bpy.ops.render.render(write_still=True)
