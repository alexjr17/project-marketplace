"""Propuesta v5a del slide de TINTO (aparte del lote): la base aprobada v4a y, encima, los planetas y estrellas
del propio arte que se escapan de la camiseta y suben flotando (cada vez más grandes, como si se acercaran).
Uso: python mock5.py  →  JOBS=mock/jobs5.json node <browser.mjs> about:blank --script render.mjs"""
import json, sys
sys.argv = ['x']
import build as B
from ng import doc

# (elemento, x, y, alto, giro): salen del vapor del pocillo (arriba de la espalda) y se van hacia los bordes
TRAZA = [('10-esc-8', 420, 360, 34, 0), ('10-esc-1', 330, 300, 46, 0), ('10-esc-15', 250, 330, 40, 12),
         ('10-esc-0', 96, 300, 112, -8), ('10-esc-6', 1000, 300, 60, 0), ('10-esc-13', 975, 160, 96, 10),
         ('10-esc-8', 70, 150, 44, 0), ('10-esc-7', 40, 640, 84, 0), ('10-esc-2', 640, 330, 42, 0)]
extra = ''.join(B.escapa(k, x, y, h, r) for k, x, y, h, r in TRAZA)
html = B.slide_diseno(10, 1).replace("<div class='logo'", extra + "<div class='logo'", 1)
hp = f'{B.HERE}/mock/tinto-v5a.html'
open(hp, 'w', encoding='utf-8').write(doc(1080, 1350, B.FONTS, html))
json.dump([{'html': hp, 'out': f'{B.HERE}/mock/tinto-v5a.png', 'w': 1080, 'h': 1350}], open(B.HERE + '/mock/jobs5.json', 'w'))
print('ok')
