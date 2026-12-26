"""Exporta los PNG a JPG (calidad 88, sin pasar de ~600 KB) en la carpeta del seeder y escribe recursos.json.
Conserva en recursos.json las piezas de video (reel-*) que ya estén, sin tocarlas: las agrega el estudio de video."""
import json, os, shutil
from io import BytesIO
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = 'D:/laragon/www/project-marketplace/api/database/seeders/data/toclex/colecciones/no-gravity/campana'
LIM = 600 * 1024
man = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))


def save(im, out):
    for q in (88, 85, 82, 79, 76):
        b = BytesIO()
        im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
        if b.tell() <= LIM:
            break
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'wb').write(b.getvalue())
    return q, b.tell()


n, low = 0, []
for p in man['pieces']:
    for a in p['assets']:
        out = os.path.join(DEST, a['file'])
        cp = next((c for c in man['copies'] if c['file'] == a['file']), None)
        src = cp['src'] if cp else os.path.join(HERE, 'png', a['file'][:-4] + '.png')
        if cp and os.path.getsize(src) <= LIM:  # la imagen principal va tal cual, sin recomprimir
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copyfile(src, out); n += 1
            continue
        q, size = save(Image.open(src).convert('RGB'), out)
        if q < 88:
            low.append((a['file'], q, size // 1024))
        n += 1

# piezas de video que ya existan en recursos.json (las pone otra persona): se conservan tal cual
rj = os.path.join(DEST, 'recursos.json')
mine = {p['title'] for p in man['pieces']}
keep = []
if os.path.exists(rj):
    keep = [p for p in json.load(open(rj, encoding='utf-8')).get('pieces', []) if p.get('title') not in mine]
json.dump({'pieces': man['pieces'] + keep}, open(rj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n, 'imágenes; bajaron de calidad por peso:', low, '; piezas ajenas conservadas:', [p['title'] for p in keep])
