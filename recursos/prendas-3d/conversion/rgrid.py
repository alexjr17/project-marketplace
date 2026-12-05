# blender -b --python rgrid.py -- prenda.glb costuras.png salida_prefijo color(blanco|negro)
# Revisión con cuadrícula de estampado (2 cm) sobre la UV: frente, espalda, lado, 3/4 y axila (de cerca, desde abajo).
import bpy, sys, math, os
a=sys.argv[sys.argv.index('--')+1:]
g,seams,pre,col=a[0],a[1],a[2],a[3]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get('SAMPLES','32')); sc.cycles.use_denoising=True
sc.render.resolution_x=720; sc.render.resolution_y=720
sc.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
bg.inputs[0].default_value=(0.62,0.64,0.68,1); bg.inputs[1].default_value=0.35
bpy.ops.import_scene.gltf(filepath=g)
obj=[o for o in sc.objects if o.type=='MESH'][0]
for p in obj.data.polygons: p.use_smooth=True
base=(0.9,0.9,0.9,1) if col=='blanco' else (0.025,0.025,0.028,1)
alt=(0.25,0.45,0.95,1) if col=='blanco' else (0.85,0.25,0.2,1)
m=bpy.data.materials.new('t'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
bs=N['Principled BSDF']; bs.inputs['Roughness'].default_value=0.85
uv=N.new('ShaderNodeUVMap'); uv.uv_map=obj.data.uv_layers[0].name
ck=N.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value=125.0   # 1 UV ~ 251 cm -> casillas de 2 cm
ck.inputs['Color1'].default_value=base; ck.inputs['Color2'].default_value=alt; L.new(uv.outputs[0],ck.inputs['Vector'])
# sin cuadrícula en la esquina sin estampar (u,v > 0.975): canto, cara interna, capucha, avíos
sep=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],sep.inputs[0])
iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.0; L.new(sep.outputs[1],iv.inputs[1])  # glTF v = 1 - v de Blender
mn=N.new('ShaderNodeMath'); mn.operation='MINIMUM'; L.new(sep.outputs[0],mn.inputs[0]); L.new(iv.outputs[0],mn.inputs[1])
gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; L.new(mn.outputs[0],gt.inputs[0]); gt.inputs[1].default_value=0.975
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(gt.outputs[0],mx.inputs['Factor']); L.new(ck.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=base
tx=N.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(seams); tx.image.colorspace_settings.name='Non-Color'; L.new(uv.outputs[0],tx.inputs[0])
mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs['Factor'].default_value=0.6
L.new(mx.outputs[2],mu.inputs[6]); L.new(tx.outputs[0],mu.inputs[7]); L.new(mu.outputs[2],bs.inputs['Base Color'])
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; bp.inputs['Distance'].default_value=0.004; L.new(tx.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bs.inputs['Normal'])
obj.data.materials.clear(); obj.data.materials.append(m)
import mathutils
bb=[obj.matrix_world@mathutils.Vector(c) for c in obj.bound_box]
zmin=min(v.z for v in bb); zmax=max(v.z for v in bb); H=zmax-zmin; cz=(zmin+zmax)/2
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'
def light(name,loc,energy,size):
    l=bpy.data.objects.new(name,bpy.data.lights.new(name,'AREA')); l.data.energy=energy; l.data.size=size; l.location=loc
    sc.collection.objects.link(l); d=l.constraints.new('TRACK_TO'); d.target=obj; d.track_axis='TRACK_NEGATIVE_Z'; d.up_axis='UP_Y'
K=float(os.environ.get('KEY','120'))
# (nombre, ángulo, alto de la cámara relativo, inclinación hacia arriba, escala)
views=[('frente',0,0,0,H*1.25),('espalda',180,0,0,H*1.25),('lado',90,0,0,H*1.25),('34',35,0,0,H*1.25),
       ('axila',62,0,14,H*0.8),('axila2',-62,0,14,H*0.8),('sobaco',-25,0,35,H*0.38),('sobaco2',25,0,35,H*0.38)]
only=os.environ.get('VIEWS')
for name,ang,dz,tilt,osc in views:
    if only and name not in only.split(','): continue
    r=math.radians(ang)
    for o in [o for o in sc.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    def P(dx,dy,h): return (dx*math.cos(r)-dy*math.sin(r), dx*math.sin(r)+dy*math.cos(r), h)
    light('key',P(-2.2,-1.8,2.6),K,2.5); light('fill',P(1.8,-1.6,0.8),K*0.4,3.0); light('back',P(0.4,2.5,1.8),K*0.3,2.5); light('low',P(0,-2,-0.5),K*0.25,3)
    cam.data.ortho_scale=osc
    zc=cz+0.10*H if name.startswith('axila') else (cz+0.17*H if name.startswith('sobaco') else cz)
    t=math.radians(tilt)
    xo=(0.17*H*(1 if ang<0 else -1) if name.startswith('sobaco') else 0)
    cam.location=(xo+4*math.sin(r)*math.cos(t), -4*math.cos(r)*math.cos(t), zc+dz-4*math.sin(t)); cam.rotation_euler=(math.radians(90)+t,0,r)
    sc.render.filepath='%s_%s_%s.png'%(pre,col,name); bpy.ops.render.render(write_still=True)
