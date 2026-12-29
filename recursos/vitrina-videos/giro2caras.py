"""
Giro 360° de un modelo 3D de la tienda, con fondo transparente, para usarlo en los videos.

  blender -b -P tools/giro3d.py -- --glb <url o archivo .glb> --salida public/giros/<nombre> \
      [--color "#1F1D1E"] [--cuadros 90] [--ancho 900] [--alto 1100] [--vueltas 1]

Deja <salida>/0000.png … y <salida>/info.json (cuadros). Si el .glb trae un material "camiseta"
o "imprimible" (las prendas y objetos de la tienda) se pinta con --color; el resto conserva sus materiales.
"""
import bpy, sys, os, json, math, tempfile, urllib.request
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default

glb = opt('--glb'); out = os.path.abspath(opt('--salida', 'public/giros/modelo'))
color = opt('--color'); frames = int(opt('--cuadros', '90'))
# Diseño estampado al frente: --diseno logo.png --zona "x,z,ancho" (fracciones de la caja del modelo:
# centro horizontal, altura del centro desde abajo y ancho del diseño). Solo en las caras de adelante.
diseno = opt('--diseno'); zona = [float(v) for v in opt('--zona', '0.5,0.7,0.36').split(',')]
# --atras "x,z,ancho": el mismo diseño también en la espalda (o la cara de atrás del objeto).
zona_atras = [float(v) for v in opt('--atras').split(',')] if opt('--atras') else None
W = int(opt('--ancho', '900')); H = int(opt('--alto', '1100')); turns = float(opt('--vueltas', '1'))
if not glb: raise SystemExit('Falta --glb')
os.makedirs(out, exist_ok=True)

if glb.startswith('http'):
    tmp = os.path.join(tempfile.gettempdir(), 'giro3d_' + os.path.basename(glb.split('?')[0]))
    urllib.request.urlretrieve(glb, tmp)
    glb = tmp

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
bpy.context.view_layer.update()  # sin esto matrix_world queda viejo y el encuadre sale corrido
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
if not meshes: raise SystemExit('El .glb no trae mallas')

# Color de la prenda (material "camiseta").
def hex_rgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]
if color:
    for m in bpy.data.materials:
        if m.use_nodes and 'maniqui' not in m.name.lower() and (any(k in m.name.lower() for k in ('camiseta', 'imprimible', 'prenda', 'tela')) or len(bpy.data.materials) == 1):
            bsdf = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if bsdf:
                for l in list(bsdf.inputs['Base Color'].links): m.node_tree.links.remove(l)
                bsdf.inputs['Base Color'].default_value = hex_rgb(color)

AVANCES = {}
def estampar(o, m, img_path, zx, zz, zw, atras=False):
    """Proyecta la imagen desde el frente (-Y del mundo) sobre el material, en coordenadas del objeto,
    así el estampado gira pegado a la prenda. Solo pinta las caras que miran al frente."""
    nt = m.node_tree; N = nt.nodes; L = nt.links
    bsdf = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None)
    if not bsdf: return
    inv = o.matrix_world.to_3x3().inverted()
    # Atrás: se proyecta desde la espalda (+Y) y con la derecha invertida, para que se lea bien desde atrás.
    der, arr, fre = (inv @ Vector(v) for v in (((-1, 0, 0), (0, 0, 1), (0, 1, 0)) if atras else ((1, 0, 0), (0, 0, 1), (0, -1, 0))))
    der.normalize(); arr.normalize(); fre.normalize()
    # Escala del objeto: medir en el mundo para que el ancho sea la fracción real de la caja.
    vs = [v.co for v in o.data.vertices]
    us = [v.dot(der) for v in vs]; ws = [v.dot(arr) for v in vs]
    u0, u1, w0, w1 = min(us), max(us), min(ws), max(ws)
    img = bpy.data.images.load(os.path.abspath(img_path))
    asp = img.size[1] / img.size[0]
    # El alto del diseño, en unidades locales, respeta la proporción con el ancho en el mundo.
    ancho = (u1 - u0) * zw
    esc_u = (o.matrix_world.to_3x3() @ der).length; esc_w = (o.matrix_world.to_3x3() @ arr).length
    alto = ancho * asp * esc_u / esc_w
    cu = u0 + (u1 - u0) * zx; cw = w0 + (w1 - w0) * zz
    tc = N.new('ShaderNodeTexCoord')
    def dot(vec):
        d = N.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'
        L.new(tc.outputs['Object'], d.inputs[0]); d.inputs[1].default_value = vec; return d.outputs['Value']
    def rango(val, a, b):
        r = N.new('ShaderNodeMapRange'); r.clamp = False
        L.new(val, r.inputs['Value']); r.inputs['From Min'].default_value = a; r.inputs['From Max'].default_value = b
        r.inputs['To Min'].default_value = 0; r.inputs['To Max'].default_value = 1; return r.outputs['Result']
    u = rango(dot(der), cu - ancho / 2, cu + ancho / 2)
    v = rango(dot(arr), cw - alto / 2, cw + alto / 2)
    cxyz = N.new('ShaderNodeCombineXYZ'); L.new(u, cxyz.inputs['X']); L.new(v, cxyz.inputs['Y'])
    tex = N.new('ShaderNodeTexImage'); tex.image = img; tex.extension = 'CLIP'; tex.interpolation = 'Cubic'
    L.new(cxyz.outputs['Vector'], tex.inputs['Vector'])
    # Máscara de frente: normal (del objeto) · frente > 0.2
    nd = N.new('ShaderNodeVectorMath'); nd.operation = 'DOT_PRODUCT'
    L.new(tc.outputs['Normal'], nd.inputs[0]); nd.inputs[1].default_value = fre
    mk = N.new('ShaderNodeMapRange'); L.new(nd.outputs['Value'], mk.inputs['Value'])
    mk.inputs['From Min'].default_value = 0.15; mk.inputs['From Max'].default_value = 0.35
    fac = N.new('ShaderNodeMath'); fac.operation = 'MULTIPLY'
    L.new(tex.outputs['Alpha'], fac.inputs[0]); L.new(mk.outputs['Result'], fac.inputs[1])
    # Rasqueta: `avance` (0 → 1) descubre el diseño de arriba hacia abajo con un borde suave.
    avance = N.new('ShaderNodeValue'); avance.outputs[0].default_value = 1.0
    umbral = N.new('ShaderNodeMath'); umbral.operation = 'SUBTRACT'; umbral.inputs[0].default_value = 1.0
    L.new(avance.outputs[0], umbral.inputs[1])
    corte = N.new('ShaderNodeMapRange')
    L.new(v, corte.inputs['Value']); L.new(umbral.outputs[0], corte.inputs['From Min'])
    suma = N.new('ShaderNodeMath'); suma.operation = 'ADD'; suma.inputs[1].default_value = 0.04
    L.new(umbral.outputs[0], suma.inputs[0]); L.new(suma.outputs[0], corte.inputs['From Max'])
    fac2 = N.new('ShaderNodeMath'); fac2.operation = 'MULTIPLY'
    L.new(fac.outputs['Value'], fac2.inputs[0]); L.new(corte.outputs['Result'], fac2.inputs[1])
    fac = fac2
    AVANCES.setdefault('atras' if atras else 'frente', []).append(avance)
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MIX'
    L.new(fac.outputs['Value'], mix.inputs['Factor'])
    base = bsdf.inputs['Base Color']
    if base.links: L.new(base.links[0].from_socket, mix.inputs[6])
    else: mix.inputs[6].default_value = base.default_value
    L.new(tex.outputs['Color'], mix.inputs[7])
    L.new(mix.outputs[2], base)

if diseno:
    for o in meshes:
        for m in o.data.materials:
            if m and m.use_nodes and 'maniqui' not in m.name.lower() and (any(k in m.name.lower() for k in ('camiseta', 'imprimible', 'prenda', 'tela')) or len(bpy.data.materials) == 1):
                estampar(o, m, diseno, *zona)
                if zona_atras: estampar(o, m, diseno, *zona_atras, atras=True)

# Todo bajo un pivote en el centro, para girarlo sobre su eje.
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
center = (lo + hi) / 2; size = hi - lo
# Radio horizontal real: lo más lejos del eje que llega el modelo al girar (la visera, las mangas).
reach = max(math.hypot(p.x - center.x, p.y - center.y) for p in pts)
pivot = bpy.data.objects.new('pivote', None); bpy.context.scene.collection.objects.link(pivot)
pivot.location = (center.x, center.y, center.z)
bpy.context.view_layer.update()  # el pivote necesita su matrix_world antes de colgarle los objetos
for o in bpy.context.scene.objects:
    if o.parent is None and o is not pivot:
        mw = o.matrix_world.copy(); o.parent = pivot; o.matrix_world = mw

# Cámara de frente (eje -Y), encuadrando el modelo completo con margen.
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.scene.collection.objects.link(cam)
cam.data.lens = 70
fit = max(size.z * W / H, 2 * reach) * 1.18
dist = fit / 2 / math.tan(cam.data.angle_x / 2) + reach
cam.location = (center.x, center.y - dist, center.z + size.z * 0.06)
cam.rotation_euler = (math.radians(90) - math.atan2(size.z * 0.06, dist), 0, 0)
bpy.context.scene.camera = cam

# Luz de estudio: principal, relleno y contraluz.
def light(name, kind, energy, loc, rot):
    l = bpy.data.objects.new(name, bpy.data.lights.new(name, kind)); l.data.energy = energy
    if kind == 'AREA': l.data.size = max(size) * 1.5
    l.location = loc; l.rotation_euler = [math.radians(r) for r in rot]
    bpy.context.scene.collection.objects.link(l)
r = max(size) * 2.2
light('principal', 'AREA', 260 * r * r / 4, (center.x - r, center.y - r, center.z + r * 0.8), (55, 0, -45))
light('relleno', 'AREA', 110 * r * r / 4, (center.x + r, center.y - r * 0.6, center.z + r * 0.2), (75, 0, 50))
light('contra', 'AREA', 220 * r * r / 4, (center.x, center.y + r, center.z + r), (-50, 0, 180))
world = bpy.data.worlds.new('w'); world.use_nodes = True
world.node_tree.nodes['Background'].inputs[1].default_value = 0.12
bpy.context.scene.world = world

s = bpy.context.scene
s.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
s.render.resolution_x = W; s.render.resolution_y = H; s.render.film_transparent = True
s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
s.view_settings.view_transform = 'AgX' if 'AgX' in [v.identifier for v in s.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'

def avance(i, a, b):
    t = min(1.0, max(0.0, (i - a) / (b - a)))
    return t * t * (3 - 2 * t)
# --rasqueta: dos vueltas. En la primera se imprime el frente (cuadros 3-24 de 90) y la espalda cuando va quedando
# de frente (36-57); la segunda ya va impresa y es la que el video repite en bucle.
total = 2 * frames if opt('--rasqueta') else frames
for i in range(total):
    if opt('--rasqueta'):
        for n in AVANCES.get('frente', []): n.outputs[0].default_value = 1.0 if i >= frames else avance(i, 0.03 * frames, 0.27 * frames)
        for n in AVANCES.get('atras', []): n.outputs[0].default_value = 1.0 if i >= frames else avance(i, 0.40 * frames, 0.64 * frames)
    pivot.rotation_euler = (0, 0, 2 * math.pi * turns * i / frames)
    s.render.filepath = os.path.join(out, f'{i:04d}.png')
    bpy.ops.render.render(write_still=True)
frames = total

json.dump({'cuadros': frames, 'ancho': W, 'alto': H}, open(os.path.join(out, 'info.json'), 'w'))
print(f'GIRO_OK {frames} cuadros en {out}')
