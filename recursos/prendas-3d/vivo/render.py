# Capturas rápidas (workbench) de un .glb desde varios ángulos. blender -b --python render.py -- in.glb out_prefix [ángulos]
import bpy, sys, math
argv=sys.argv[sys.argv.index('--')+1:]; src,pre=argv[0],argv[1]; angs=[float(a) for a in (argv[2].split(',') if len(argv)>2 else '0,90,180,270'.split(','))]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=src)
for o in sc.objects:
    if o.type=='MESH':
        for m in o.data.materials:
            if m and 'left_arm' in m.name: m.diffuse_color=(0.9,0.2,0.2,1)
            elif m and 'right_arm' in m.name: m.diffuse_color=(0.2,0.4,0.95,1)
            elif m and '_leg' in m.name: m.diffuse_color=(0.3,0.75,0.3,1)
            elif m and 'maniqui' in m.name.lower(): m.diffuse_color=(0.35,0.35,0.38,1)
            elif m: m.diffuse_color=(0.92,0.92,0.95,1)
sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'
sc.display.shading.show_cavity=True; sc.render.resolution_x=600; sc.render.resolution_y=700
sc.world=bpy.data.worlds.new('w'); sc.world.color=(0.93,0.94,0.96)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
import mathutils
pts=[o.matrix_world@mathutils.Vector(c) for o in sc.objects if o.type=='MESH' and any(m and 'maniqui' not in m.name.lower() for m in o.data.materials) for c in o.bound_box]
if not pts: pts=[o.matrix_world@mathutils.Vector(c) for o in sc.objects if o.type=='MESH' for c in o.bound_box]
mn=mathutils.Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts))); mx=mathutils.Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
ctr=(mn+mx)/2; size=max(mx-mn)
cam.data.type='ORTHO'; cam.data.ortho_scale=size*1.25; cam.data.clip_end=size*100
for a in angs:
    r=math.radians(a); cam.location=(3*math.sin(r),1.12-0.0,3*math.cos(r))  # glTF: y arriba -> en Blender z arriba
    cam.location=(ctr.x+size*3*math.sin(r),ctr.y-size*3*math.cos(r),ctr.z); cam.rotation_euler=(math.radians(90),0,r)
    sc.render.filepath=f'{pre}_{int(a)}.png'; bpy.ops.render.render(write_still=True)
