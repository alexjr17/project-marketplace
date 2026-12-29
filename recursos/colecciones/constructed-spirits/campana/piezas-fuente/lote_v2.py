"""Lote v2 de la campaña de CONSTRUCTED SPIRITS (sin créditos).

  python -I lote_v2.py [pieza ...]    (sin nada: todas, y al final recursos.json)
  piezas: teasers cuenta portada los12 hoy catalogo marketplace lookbook diseno primeros boceto reel4 recursos

Sale en ../salida-v2/ con la misma estructura de carpetas que
api/database/seeders/data/toclex/colecciones/constructed-spirits/campana/ (sin los reels, que hace el estudio de video).
"""
import json
import shutil
import sys

import base_v2 as B
import piezas_resto as R
import piezas_v2 as P

REGDIR = B.HERE / '_registro_v2'

PIEZAS = {
    'teasers': R.teasers, 'cuenta': R.cuenta, 'portada': R.portada, 'los12': R.los12, 'hoy': R.hoy,
    'catalogo': R.catalogo, 'marketplace': R.marketplace, 'lookbook': R.lookbook,
    'diseno': P.carrusel_diseno, 'primeros': R.primeros, 'boceto': R.boceto,
}

# orden y títulos exactos (plan-app-propuesto.json)
ORDEN = ['t1', 'r1', 't2', 'cr', 'web', 'r2', 'l12', 'hoy', 'cat', 'mk', 'lb', 'r3', 'cd', 'r4', 'pr', 'bo']

# entradas de los reels con los nombres que pone el estudio de video
REELS = {
    'r1': [('reel-1-teaser/01-teaser.mp4', 'Reel 9:16 · 12 s · el bloque se parte y aparece la colección · sin voz'),
           ('reel-1-teaser/01-teaser-portada.jpg', 'Portada 4:5 · ¿QUÉ TE construye a ti? · FALTAN 2 DÍAS')],
    'r2': [('reel-2-lanzamiento/01-lanzamiento.mp4', 'Reel 9:16 · 25 s · las 12 espaldas de cerca y los colores · sin voz'),
           ('reel-2-lanzamiento/01-lanzamiento-portada.jpg', 'Portada 4:5 · LO QUE TE CONSTRUYE, llévalo puesto.')],
    'r3': [('reel-3-cual-te-toca/01-cual-te-toca.mp4', 'Reel 9:16 · 20 s · el muro de los 12 se detiene en uno · sin voz'),
           ('reel-3-cual-te-toca/01-cual-te-toca-portada.jpg', 'Portada 4:5 · ¿CUÁL te toca?')],
}


def reel4():
    src = B.SEED / 'campana/reel-4-una-virtud-plantilla-x12'
    dst = B.OUT / 'reel-4-una-virtud-plantilla-x12'
    dst.mkdir(parents=True, exist_ok=True)
    for n in range(1, 13):
        s = B.SLUG[n]
        shutil.copy2(src / f'{n:02d}-{s}-portada.jpg', dst / f'{n:02d}-{s}-portada.jpg')
        B.REG.append({'title': P.T['r4'], 'file': f'reel-4-una-virtud-plantilla-x12/{n:02d}-{s}.mp4',
                      'label': f'{n:02d} {B.NOMBRE[n]} · reel 9:16 · 12 s'})
        B.REG.append({'title': P.T['r4'], 'file': f'reel-4-una-virtud-plantilla-x12/{n:02d}-{s}-portada.jpg',
                      'label': f'{n:02d} {B.NOMBRE[n]} · portada 4:5'})


PIEZAS['reel4'] = reel4


def recursos():
    por_titulo = {}
    for f in sorted(REGDIR.glob('*.json')):
        for a in json.loads(f.read_text(encoding='utf-8')):
            por_titulo.setdefault(a['title'], []).append({'file': a['file'], 'label': a['label']})
    for k, lista in REELS.items():
        por_titulo[P.T[k]] = [{'file': f, 'label': l} for f, l in lista]
    plan = json.loads((B.CAMP / 'plan-app-propuesto.json').read_text(encoding='utf-8'))
    titulos = [p['title'] for p in plan['pieces']]
    faltan = [t for t in titulos if t not in por_titulo]
    sobran = [t for t in por_titulo if t not in titulos]
    assert not sobran, f'títulos que no están en el plan: {sobran}'
    out = {'pieces': [{'title': t, 'assets': por_titulo[t]} for t in titulos if t in por_titulo]}
    (B.OUT / 'recursos.json').write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
    print('recursos.json:', sum(len(p['assets']) for p in out['pieces']), 'archivos;', 'faltan piezas:', faltan)


if __name__ == '__main__':
    args = sys.argv[1:] or list(PIEZAS) + ['recursos']
    REGDIR.mkdir(parents=True, exist_ok=True)
    for a in args:
        if a == 'recursos':
            recursos()
            continue
        B.REG.clear()
        PIEZAS[a]()
        (REGDIR / f'{a}.json').write_text(json.dumps(B.REG, ensure_ascii=False, indent=1), encoding='utf-8')
