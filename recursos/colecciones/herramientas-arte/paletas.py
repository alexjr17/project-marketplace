from PIL import Image, ImageDraw, ImageFont
import os, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuentes', 'Anton-Regular.ttf')
# Uso: python paletas.py [salida.png] [config.json]
#   Sin config usa las listas de abajo. El JSON puede traer "oscura", "clara" ([nombre, hex, rol]),
#   "telas_o", "telas_c" ([nombre, hex]) y "muestra" (el texto de prueba).
import json
SALIDA = sys.argv[1] if len(sys.argv) > 1 else '20-paletas-oscura-y-clara.png'
CFG = json.load(open(sys.argv[2], encoding='utf-8')) if len(sys.argv) > 2 else {}
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
oscura = [('Violeta eléctrico', '#9D5CFF', 'foto'), ('Hueso', '#EEE8DC', 'luces y título'), ('Lima', '#B7E33A', 'marcador')]
clara = [('Violeta noche', '#3B1A78', 'sombras y título'), ('Violeta medio', '#7C4DDB', 'medios tonos'), ('Lima noche', '#4A8C00', 'marcador')]
telas_o = [('Negro', '#1A1A1A'), ('Azul Marino', '#1E3A5F'), ('Vinotinto', '#6B1F2E'), ('Gris Oxford', '#4B5563')]
telas_c = [('Blanco', '#FFFFFF'), ('Lila', '#C4B5FD'), ('Rosa Palo', '#E8C4C4')]
oscura = [tuple(x) for x in CFG.get('oscura', oscura)]
clara = [tuple(x) for x in CFG.get('clara', clara)]
telas_o = [tuple(x) for x in CFG.get('telas_o', telas_o)]
telas_c = [tuple(x) for x in CFG.get('telas_c', telas_c)]
MUESTRA = CFG.get('muestra', 'LOS DE')
H_EXTRA = max(len(telas_o), len(telas_c)) * 200 + 200
W, H = 1800, max(1000, H_EXTRA)
im = Image.new('RGB', (W, H), (235, 235, 235)); d = ImageDraw.Draw(im)
t = ImageFont.truetype(F, 54); s = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 22); b = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 24)
def bloque(x0, y0, titulo, tintas, telas):
    d.text((x0, y0), titulo, font=b, fill=(30, 30, 30))
    y = y0 + 40
    for n, tela in telas:
        d.rectangle((x0, y, x0 + 820, y + 190), fill=tela)
        d.text((x0 + 14, y + 10), n, font=s, fill='#FFFFFF' if lum(tela) < 0.3 else '#222222')
        for i, (tn, th, rol) in enumerate(tintas):
            x = x0 + 30 + i * 265
            d.text((x, y + 48), MUESTRA, font=t, fill=th)
            if cr(th, tela) < 3: d.text((x + 150, y + 108), 'NO', font=b, fill='#FF3B30' if lum(tela) > 0.3 else '#FFD60A')
            d.text((x, y + 108), f'{cr(th, tela):.1f}:1', font=s, fill='#FFFFFF' if lum(tela) < 0.3 else '#222222')
        y += 200
    y += 6
    for i, (tn, th, rol) in enumerate(tintas):
        x = x0 + 30 + i * 265
        d.rectangle((x, y, x + 36, y + 36), fill=th, outline=(0, 0, 0))
        d.text((x + 46, y), f'{tn}', font=s, fill=(30, 30, 30)); d.text((x + 46, y + 24), f'{th} · {rol}', font=s, fill=(90, 90, 90))
bloque(40, 30, 'PRENDA OSCURA: tintas claras sobre tela oscura', oscura, telas_o)
bloque(920, 30, 'PRENDA CLARA: tintas oscuras sobre tela clara', clara, telas_c)
im.save(SALIDA)
for n, tela in telas_o:
    print(n, [f'{tn} {cr(th, tela):.1f}' for tn, th, _ in oscura])
for n, tela in telas_c:
    print(n, [f'{tn} {cr(th, tela):.1f}' for tn, th, _ in clara])
