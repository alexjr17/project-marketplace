# Blender en vivo: recarga vivo.glb cada vez que cambia y lo muestra con la cuadrícula del patrón.
import bpy, os
PATH=r"C:\Users\Kondory\AppData\Local\Temp\claude\46b1ccf63f754805\59712a09-232b-4cc5-b1e4-f6d8fea91b1f\scratchpad\bl\vivo.glb"
state={'m':0}
def material():
    m=bpy.data.materials.get('cuadricula')
    if m: return m
    m=bpy.data.materials.new('cuadricula'); m.use_nodes=True; nt=m.node_tree
    bs=nt.nodes['Principled BSDF']; ck=nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value=60
    ck.inputs['Color1'].default_value=(0.15,0.35,0.95,1); ck.inputs['Color2'].default_value=(1,1,1,1)
    tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['UV'],ck.inputs['Vector']); nt.links.new(ck.outputs['Color'],bs.inputs['Base Color'])
    return m
def reload():
    try:
        mt=os.path.getmtime(PATH)
    except OSError:
        return 2.0
    if mt!=state['m']:
        state['m']=mt
        for o in list(bpy.data.objects):
            if o.get('vivo'): bpy.data.objects.remove(o,do_unlink=True)
        bpy.ops.import_scene.gltf(filepath=PATH)
        for o in bpy.context.selected_objects:
            o['vivo']=1
            if o.type=='MESH':
                names=[m.name.lower() for m in o.data.materials if m]
                if any('maniqui' in n for n in names):
                    g=bpy.data.materials.get('gris') or bpy.data.materials.new('gris'); g.diffuse_color=(0.45,0.45,0.48,1)
                    if g.use_nodes: g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.45,0.45,0.48,1)
                    o.data.materials.clear(); o.data.materials.append(g)
                else:
                    o.data.materials.clear(); o.data.materials.append(material())
        for area in bpy.context.screen.areas if bpy.context.screen else []:
            if area.type=='VIEW_3D':
                for sp in area.spaces:
                    if sp.type=='VIEW_3D': sp.shading.type='MATERIAL'
                if state.get('framed') is None:
                    with bpy.context.temp_override(area=area, region=[r for r in area.regions if r.type=='WINDOW'][0]):
                        bpy.ops.view3d.view_all()
                    state['framed']=1
    return 2.0

for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
bpy.app.timers.register(reload, first_interval=1.0, persistent=True)
