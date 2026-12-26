"""Propuestas v4 del slide de TINTO (a: corrección, b: luna que orbita la espalda, c: el vapor se vuelve órbita)."""
import os, json, sys
sys.argv = ['x']
import build as B
from ng import doc
jobs = []
for k, f in (('a', B.slide_diseno), ('b', B.slide_v4b), ('c', B.slide_v4c)):
    hp = f'{B.HERE}/mock/tinto-v4{k}.html'
    open(hp, 'w', encoding='utf-8').write(doc(1080, 1350, B.FONTS, f(10, 1)))
    jobs.append({'html': hp, 'out': f'{B.HERE}/mock/tinto-v4{k}.png', 'w': 1080, 'h': 1350})
json.dump(jobs, open(B.HERE + '/mock/jobs4.json', 'w'))
