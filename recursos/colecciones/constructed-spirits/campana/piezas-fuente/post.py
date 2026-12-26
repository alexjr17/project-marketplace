import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
DEST = 'D:/laragon/www/project-marketplace/api/database/seeders/data/toclex/colecciones/constructed-spirits/campana'
man = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
n = 0
for p in man['pieces']:
    for a in p['assets']:
        src = os.path.join(HERE, 'png', a['file'][:-4] + '.png')
        out = os.path.join(DEST, a['file'])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        Image.open(src).convert('RGB').save(out, quality=85, optimize=True, progressive=True)
        n += 1
json.dump(man, open(os.path.join(DEST, 'recursos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n, 'imágenes')
