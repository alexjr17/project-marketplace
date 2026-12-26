"""Tres maquetas de prueba del sistema NO GRAVITY (teaser, slide de carrusel, historia) para compararlas con CS."""
import os, json
from ng import *

HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
ROOT = 'D:/laragon/www/project-marketplace/'
U = lambda p: 'file:///' + p
IMG, FONTS, BRAND = U(HERE + '/img/'), U(HERE + '/fonts/'), U(ROOT + 'web/public/brand/')
REC = ROOT + 'recursos/colecciones/no-gravity/'
os.makedirs(HERE + '/mock', exist_ok=True)
jobs = []


def page(name, w, h, b):
    hp = f'{HERE}/mock/{name}.html'
    open(hp, 'w', encoding='utf-8').write(doc(w, h, FONTS, b))
    jobs.append({'html': hp, 'out': f'{HERE}/mock/{name}.png', 'w': w, 'h': h})


W, H = 1080, 1350
page('teaser', W, H,
     bg(IMG + 'set-4x5-pared.jpg')
     + orbit_full(W, H, 540, 760, 640, 150, rot=-10, op=0.35)
     + head(['LO DE TODOS', 'LOS DÍAS,'], 'de otro planeta.', 92, 80, 112)
     + planet(IMG + '10-planeta.jpg', 540, 780, 480, W, H, floor=1150, orot=-14, dot=40)
     + micro('NO GRAVITY · FALTAN 7 DÍAS', 1196) + logo(BRAND, bottom=50))

page('carrusel', W, H,
     bg(IMG + 'set-4x5-pared.jpg')
     + f"<div class='abs' style='left:516px;top:64px'>{sello(10, 48)}</div>"
     + head('TINTO', 'Primero el tinto, después todo.', 128, 76, 70, acc_rot=-3)
     + foto(IMG + '10-lam-espalda.jpg', 170, 350, 480, 700, rot=-3.5, pos='center 32%', floor=1165)
     + planet(IMG + '10-planeta.jpg', 790, 450, 330, W, H, orot=-20, dot=210)
     + foto(IMG + '10-lam-escudo.jpg', 700, 760, 230, 300, rot=4, pos='center 50%')
     + logo(BRAND, bottom=50))

W, H = 1080, 1920
page('historia', W, H,
     bg(IMG + 'set-9x16-pared.jpg')
     + orbit_full(W, H, 540, 1060, 620, 170, rot=-14, op=0.35)
     + head(['PRIMERO', 'EL TINTO,'], 'después todo.', 280, 96, 112, width=840)
     + foto(U(REC + 'fotos-pareja/10-tinto/02-espalda-9x16.jpg'), 190, 680, 600, 780, rot=2.5, pos='center 48%', floor=1555)
     + planet(IMG + '10-planeta.jpg', 820, 700, 290, W, H, orot=-22, dot=200)
     + logo(BRAND, bottom=360))

json.dump(jobs, open(HERE + '/mock/jobs.json', 'w'), indent=0)
print(len(jobs))
