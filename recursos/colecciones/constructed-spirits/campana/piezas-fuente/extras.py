"""Macros de arte sobre tela para teasers, historias y Del boceto a la prenda."""
from assets import *

a08 = art_img(8)
save(on_fabric(a08, 920, 780, 2300, 0.50, 0.565), 'teaser1-grieta.jpg')
a03 = art_img(3)
save(on_fabric(a03, 920, 780, 1900, 0.535, 0.445), 'teaser2-luz.jpg')
save(on_fabric(a03, 1080, 1920, 2300, 0.64, 0.37, 560, 1180), 'teaser2-luz-916.jpg')
a01 = art_img(1)
save(on_fabric(a01, 1080, 1920, 2500, 0.50, 0.44, 500, 1560), 'cuenta-pluma-916.jpg')
a06 = art_img(6)
save(on_fabric(a06, 1080, 1920, 1900, 0.52, 0.70, 540, 1500), 'cuenta-cincel-916.jpg')
save(on_fabric(Image.open(ART % (6, 'frente')).convert('RGBA'), 420, 420, 300, 0.5, 0.5), '06-escudo-tela.jpg')
full06 = Image.open(ART % (6, 'espalda')).convert('RGBA'); full06 = full06.crop(full06.getbbox())
sc = min(820 / full06.width, 1000 / full06.height)
save(on_fabric(full06, 1080, 1350, full06.width * sc, 0.5, 0.5, 540, 150 + 500), '06-arte-completo.jpg')
save(scene().crop((340, 0, 2380, 1148)).resize((2560, 1440), Image.LANCZOS), 'set-16x9b.jpg')
