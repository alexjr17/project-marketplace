"""Arma las piezas estáticas de la campaña CONSTRUCTED SPIRITS en HTML y escribe jobs.json
(para render.mjs) y manifest.json (orden de publicación, títulos exactos del plan)."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
IMG = 'file:///' + HERE + '/img/'
BRAND = 'file:///D:/laragon/www/project-marketplace/web/public/brand/'
HTML_DIR = HERE + '/html'
PNG_DIR = HERE + '/png'

DESIGNS = [
    # n, nombre, gancho (condensada), acento (serif itálica), historia en una línea, gancho de catálogo
    (1, 'THE SIGNATURE', 'NADIE FIRMA', 'por ti.', 'Una mano escribe el título y la tinta todavía corre. Lo que haces lleva tu firma.', 'Nadie firma por ti.'),
    (2, 'ASCEND', 'SUBIR ES', 'disciplina.', 'Tres bloques, uno encima del otro, hasta llegar arriba. Nadie sube de un salto.', 'Subir es disciplina.'),
    (3, 'THE WATCHER', 'VES LO QUE', 'otros no ven.', 'Un farol alumbra solo una parte del título. Para quien se fija en lo que otros no ven.', 'Ves lo que otros no ven.'),
    (4, 'THE GUARDIAN', 'LA FUERZA QUE', 'no grita.', 'Cubre la llama con el manto para que el viento no la apague. Cuidar a los tuyos sin hacer ruido.', 'La fuerza que no grita.'),
    (5, 'ROOTED', 'SOY DE', 'aquí.', 'Las piernas se vuelven raíces de ceiba y abrazan las letras. Para quien no olvida de dónde viene.', 'Soy de aquí.'),
    (6, 'UNFINISHED', 'EN PROCESO,', 'y está bien.', 'La figura sale del bloque con las últimas letras sin terminar. Todavía no has terminado, y está bien.', 'En proceso, y está bien.'),
    (7, 'BOUNDARY', 'MIS LÍMITES', 'los pongo yo.', 'El título es un muro y una mano lo sostiene: el caos se queda del otro lado.', 'Mis límites los pongo yo.'),
    (8, 'MENDED', 'MÁS FUERTE POR', 'la cicatriz.', 'Rota y reparada con costuras lima. Lo que pasaste también se lleva con orgullo.', 'Más fuerte por la cicatriz.'),
    (9, 'KINDRED', 'NADIE SE CONSTRUYE', 'solo.', 'Dos figuras espalda con espalda, unidas por una cinta. Para llevarla con tu gente.', 'Nadie se construye solo.'),
    (10, 'SIGNAL', 'CUANDO DECIDO,', 'se nota.', 'Parte la palabra en dos y levanta una bengala. Cuando decides, se nota.', 'Cuando decido, se nota.'),
    (11, 'LEAP', 'SALTA SIN', 'esperar permiso.', 'Salta mientras la base se agrieta bajo sus pies. Para quien no espera permiso.', 'Salta sin esperar permiso.'),
    (12, 'HORIZON', 'VOY', 'por más.', 'De espaldas frente al sol, con los Montes de María al fondo. Para quien va por más.', 'Voy por más.'),
]
D = {d[0]: d for d in DESIGNS}


def slug(s):
    import unicodedata, re
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


CSS = """
@font-face{font-family:'Bahn';src:url('file:///C:/Windows/Fonts/bahnschrift.ttf');font-weight:300 700;font-stretch:75%% 100%%}
@font-face{font-family:'SitkaI';src:url('file:///C:/Windows/Fonts/SitkaVF-Italic.ttf');font-style:italic;font-weight:400 700}
:root{--crema:#F4F3EE;--grafito:#1E1E1E;--cobalto:#3A62F0;--lima:#ACCF4D}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{position:relative;font-family:'Bahn';color:var(--grafito);-webkit-font-smoothing:antialiased;background:#2a2a2a}
.bg{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.abs{position:absolute}
.h{font-family:'Bahn';font-weight:700;font-stretch:75%%;text-transform:uppercase;line-height:.9;letter-spacing:-.003em;white-space:nowrap;display:block}
.acc{font-family:'SitkaI';font-style:italic;font-weight:600;font-variation-settings:'opsz' 27.5;color:var(--cobalto);line-height:1;white-space:nowrap;display:block;letter-spacing:-.01em}
.micro{font-family:'Bahn';font-weight:600;font-stretch:100%%;text-transform:uppercase;letter-spacing:.3em;font-size:18px;line-height:1.3}
.body{font-family:'Bahn';font-weight:350;font-stretch:100%%;line-height:1.3}
.crema{color:var(--crema)}
.win{position:absolute;overflow:hidden;background:#111}
.win img{width:100%%;height:100%%;object-fit:cover;display:block}
.logo{position:absolute;display:flex;flex-direction:column;align-items:flex-end;gap:9px}
.logo img{height:34px;display:block}
.logo span{font-family:'Bahn';font-weight:600;font-size:13px;letter-spacing:.34em;margin-right:-.34em;line-height:1}
.sello{display:inline-flex;align-items:center;justify-content:center;border-radius:50%%;background:var(--lima);color:var(--grafito);font-family:'Bahn';font-weight:700;font-stretch:100%%}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%%;background:var(--lima);vertical-align:middle;margin-right:14px;position:relative;top:-2px}
.row{display:flex;align-items:center;gap:16px}
"""

FIT_JS = """
<script>
document.fonts.ready.then(()=>{document.querySelectorAll('[data-fit]').forEach(el=>{
  const max=parseFloat(el.dataset.fit);let s=parseFloat(getComputedStyle(el).fontSize);
  while(el.scrollWidth>max && s>20){s-=2;el.style.fontSize=s+'px'}
});document.body.dataset.ready=1});
</script>"""

jobs, manifest = [], []
_cur = None


def piece(title):
    global _cur
    _cur = {'title': title, 'assets': []}
    manifest.append(_cur)
    return slug(title.replace('·', ' '))


def page(slugdir, name, label, w, h, body):
    os.makedirs(f'{HTML_DIR}/{slugdir}', exist_ok=True)
    os.makedirs(f'{PNG_DIR}/{slugdir}', exist_ok=True)
    hp = f'{HTML_DIR}/{slugdir}/{name}.html'
    doc = f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS % {'w': w, 'h': h}}</style></head><body>{body}{FIT_JS}</body></html>"
    open(hp, 'w', encoding='utf-8').write(doc)
    jobs.append({'html': hp, 'out': f'{PNG_DIR}/{slugdir}/{name}.png', 'w': w, 'h': h})
    _cur['assets'].append({'file': f'{slugdir}/{name}.jpg', 'label': label})


def logo(light=False, right=80, bottom=70, left=None):
    f = 'toclex-logo-light.png' if light else 'toclex-logo.png'
    col = 'var(--crema)' if light else 'var(--grafito)'
    pos = f'left:{left}px;align-items:flex-start' if left is not None else f'right:{right}px'
    return f"<div class='logo' style='{pos};bottom:{bottom}px'><img src='{BRAND}{f}' alt=''><span style='color:{col}'>HAZLO TUYO</span></div>"


def head(line, acc, x, y, size, accsize, width, light=False, align='left'):
    cls = 'h crema' if light else 'h'
    al = f"text-align:{align};" if align != 'left' else ''
    pos = f"left:{x}px;" if align == 'left' else f"left:{x}px;width:{width}px;"
    out = f"<div class='abs' style='{pos}top:{y}px;{al}'>"
    if line:
        out += f"<div class='{cls}' data-fit='{width}' data-chk style='font-size:{size}px;{al}'>{html.escape(line)}</div>"
    if acc:
        out += f"<div class='acc' data-fit='{width}' data-chk style='font-size:{accsize}px;margin-top:{int(accsize*0.02)}px;{al}'>{html.escape(acc)}</div>"
    return out + '</div>'


def micro(text, x, y, light=False, dot=False, extra=''):
    col = 'var(--crema)' if light else 'var(--grafito)'
    d = "<span class='dot'></span>" if dot else ''
    return f"<div class='abs micro' data-chk style='left:{x}px;top:{y}px;color:{col};{extra}'>{d}{text}</div>"


def win(src, x, y, w, h, pos='center top'):
    return f"<div class='win' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'><img src='{src}' style='object-position:{pos}' alt=''></div>"


def bg(src):
    return f"<img class='bg' src='{src}' alt=''>"


def sello(n, size=56, fs=None):
    fs = fs or int(size * 0.42)
    return f"<span class='sello' style='width:{size}px;height:{size}px;font-size:{fs}px'>{n:02d}</span>"


CIERRE = 'CONSTRUCTED SPIRITS · TOCLEX · HAZLO TUYO'

# =============================================================== EXPECTATIVA
s = piece('Teaser 1 · La grieta')
page(s, '01-teaser', 'Post 4:5 · ¿QUÉ TE construye a ti?', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + win(IMG + 'teaser1-grieta.jpg', 80, 80, 920, 780)
     + head('¿QUÉ TE', 'construye a ti?', 74, 900, 168, 132, 930)
     + micro('CONSTRUCTED SPIRITS · FALTAN 7 DÍAS', 80, 1252, dot=True) + logo())

s = piece('Teaser 2 · La luz')
page(s, '01-teaser', 'Post 4:5 · UNA VIRTUD en cada detalle.', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + win(IMG + 'teaser2-luz.jpg', 80, 80, 920, 780)
     + head('UNA VIRTUD', 'en cada detalle.', 74, 900, 168, 132, 930)
     + micro('FALTAN 3 DÍAS', 80, 1252, dot=True) + logo())
page(s, '02-estado-whatsapp', 'Estado de WhatsApp 9:16', 1080, 1920,
     bg(IMG + 'paper-9x16.jpg') + head('UNA VIRTUD', 'en cada detalle.', 80, 280, 150, 118, 900)
     + win(IMG + 'teaser2-luz.jpg', 80, 600, 920, 780)
     + micro('FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS', 80, 1420, dot=True) + logo(right=120, bottom=360))

s = piece('Historias de cuenta regresiva')
page(s, '01-manana', 'Historia 1 · MAÑANA. (espacio para el sticker de cuenta regresiva)', 1080, 1920,
     bg(IMG + 'set-9x16.jpg') + micro('CONSTRUCTED SPIRITS', 0, 300, extra='width:1080px;text-align:center')
     + head('MAÑANA.', None, 0, 350, 250, 0, 1080, align='center') + logo(right=120, bottom=360))
page(s, '02-pedestal', 'Historia 2 · Mañana salen las 12 virtudes.', 1080, 1920,
     bg(IMG + 'cuenta-pluma-916.jpg') + head('MAÑANA SALEN', 'las 12 virtudes.', 80, 290, 120, 104, 880, light=True)
     + logo(light=True, left=80, bottom=360))
page(s, '03-preguntas', 'Historia 3 · ¿Qué te construye a ti? (espacio para la caja de preguntas)', 1080, 1920,
     bg(IMG + 'paper-9x16.jpg') + head('¿QUÉ TE', 'construye a ti?', 80, 290, 150, 124, 880)
     + win(IMG + '06-escudo-tela.jpg', 330, 980, 420, 420)
     + micro('LO QUE TE CONSTRUYE, LLÉVALO PUESTO.', 0, 1430, extra='width:1080px;text-align:center')
     + logo(right=120, bottom=360))
page(s, '04-estado-whatsapp', 'Estado de WhatsApp · Mañana sale en toclex.com', 1080, 1920,
     bg(IMG + 'set-9x16.jpg') + head('MAÑANA', 'sale.', 80, 290, 200, 150, 880)
     + f"<div class='abs body' data-chk style='left:80px;top:640px;width:860px;font-size:44px;font-weight:400'>CONSTRUCTED SPIRITS sale mañana en <b style='font-weight:700'>toclex.com</b>: 12 camisetas, cada una con una virtud en la espalda. Escríbenos y te mandamos los 12 diseños antes que a nadie.</div>"
     + logo(right=120, bottom=360))

# =============================================================== LANZAMIENTO
s = piece('Portada web de la colección')
btn = lambda fs, px, py: f"<span style='display:inline-block;background:var(--grafito);color:var(--crema);font-family:Bahn;font-weight:600;letter-spacing:.2em;font-size:{fs}px;padding:{py}px {px}px;text-transform:uppercase'>Ver los 12 diseños</span>"
page(s, '01-portada-16x9', 'Banner web 16:9 · 2560×1440', 2560, 1440,
     bg(IMG + 'set-16x9b.jpg') + win(IMG + '02-frente-4x5.jpg', 1440, 120, 1056, 1320)
     + micro('CONSTRUCTED SPIRITS · LA PRIMERA COLECCIÓN DE TOCLEX', 180, 300, extra='font-size:26px')
     + head('LO QUE TE CONSTRUYE,', 'llévalo puesto.', 170, 360, 180, 170, 1180)
     + f"<div class='abs body' data-chk style='left:180px;top:760px;width:1200px;font-size:42px'>12 camisetas negras, cada una con una virtud<br>en la espalda y su escudo en el pecho.<br>Hechas en Sucre.</div>"
     + f"<div class='abs' style='left:180px;top:960px'>{btn(30, 48, 26)}</div>"
     + f"<div class='abs body' data-chk style='left:180px;top:1072px;font-size:30px'>¿Prefieres el chat? Escríbenos por WhatsApp.</div>"
     + logo(right=2560 - 1440 + 70, bottom=120).replace("<img ", "<img style='height:46px' ").replace("font-size:13px", "font-size:17px"))
page(s, '02-portada-movil-4x5', 'Recorte móvil 4:5 · 1080×1350', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + micro('CONSTRUCTED SPIRITS · LA PRIMERA COLECCIÓN DE TOCLEX', 80, 70, extra='font-size:15px')
     + head('LO QUE TE CONSTRUYE,', 'llévalo puesto.', 76, 110, 150, 112, 920)
     + f"<div class='abs body' data-chk style='left:80px;top:384px;width:920px;font-size:30px'>12 camisetas negras, cada una con una virtud en la espalda y su escudo en el pecho. Hechas en Sucre.</div>"
     + win(IMG + '02-frente-4x5.jpg', 80, 478, 920, 668, 'center 22%')
     + f"<div class='abs' style='left:80px;top:1176px'>{btn(20, 30, 18)}</div>"
     + f"<div class='abs body' data-chk style='left:80px;top:1250px;font-size:20px'>¿Prefieres el chat? Escríbenos por WhatsApp.</div>"
     + logo(bottom=60))

s = piece('Carrusel Los 12')
page(s, '01-portada', 'Slide 1 · Portada: 12 VIRTUDES para llevar puestas.', 1080, 1350,
     bg(IMG + 'set-4x5.jpg') + micro('CONSTRUCTED SPIRITS', 80, 80)
     + head('12 VIRTUDES', 'para llevar puestas.', 76, 124, 156, 112, 920)
     + micro('DESLIZA Y ESCOGE LA TUYA', 80, 1252, dot=True) + logo())
for n, name, *_ in DESIGNS:
    page(s, f'{n + 1:02d}-{slug(name)}', f'Slide {n + 1} · {name}', 1080, 1350,
         bg(IMG + f'{n:02d}-lamina-4x5.jpg')
         + f"<div class='abs' style='left:74px;top:74px'>{sello(n, 62)}</div>")

s = piece('Historias del lanzamiento')
page(s, '01-hoy', 'Historia 1 · HOY.', 1080, 1920,
     bg(IMG + 'set-9x16.jpg') + micro('CONSTRUCTED SPIRITS · YA SALIÓ', 0, 300, extra='width:1080px;text-align:center')
     + head('HOY.', None, 0, 350, 300, 0, 1080, align='center') + logo(right=120, bottom=360))
for k, (n, hd, ac, note) in enumerate([(8, 'MÁS FUERTE POR', 'la cicatriz.', ' (espacio para la encuesta ¿La llevarías?)'),
                                       (5, 'SOY DE', 'aquí.', ''), (11, 'SALTA SIN', 'esperar permiso.', '')]):
    name = D[n][1]
    page(s, f'{k + 2:02d}-{slug(name)}', f'Historia {k + 3} · {name} de espalda{note}', 1080, 1920,
         bg(IMG + 'paper-9x16.jpg') + head(hd, ac, 140, 270, 120, 100, 800)
         + win(IMG + f'{n:02d}-espalda-win916.jpg', 140, 500, 800, 1000)
         + f"<div class='abs row' style='left:140px;top:1518px'>{sello(n, 44)}<span class='micro'>{name}</span></div>"
         + logo(right=140, bottom=362))
steps = [('1', 'Escoge el número.'), ('2', 'Cómprala en <b>toclex.com</b>.'), ('3', '¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.')]
lis = ''.join(f"<div class='row' style='align-items:flex-start;margin-bottom:34px'><span class='sello' style='width:58px;height:58px;font-size:28px;flex:none'>{a}</span><span class='body' style='font-size:42px;font-weight:400;padding-top:4px'>{b}</span></div>" for a, b in steps)
page(s, '05-como-comprar', 'Historia 6 · CÓMO COMPRAR (espacio para el sticker de enlace; fijar en destacadas COMPRAR)', 1080, 1920,
     bg(IMG + 'paper-9x16.jpg') + head('CÓMO', 'comprar.', 80, 330, 190, 150, 880)
     + f"<div class='abs' data-chk style='left:80px;top:730px;width:860px'>{lis}</div>"
     + micro(CIERRE, 80, 1536, extra='font-size:15px') + logo(right=120, bottom=360))

s = piece('Catálogo de WhatsApp')
for n, name, hd, ac, story, gancho in DESIGNS:
    page(s, f'{n:02d}-{slug(name)}', f'{name} · catálogo 1:1', 1080, 1080,
         bg(IMG + 'paper-1x1.jpg') + win(IMG + f'{n:02d}-lam-espalda.jpg', 60, 60, 589, 960)
         + win(IMG + f'{n:02d}-lam-frente.jpg', 690, 60, 330, 388)
         + f"<div class='abs' style='left:690px;top:486px'>{sello(n, 58)}</div>"
         + f"<div class='abs' style='left:690px;top:566px;width:330px'><div class='h' data-fit='330' style='font-size:74px;white-space:normal;line-height:.92'>{name}</div>"
         + f"<div class='body' style='font-size:25px;margin-top:16px'>{gancho}</div>"
         + f"<div class='micro' style='font-size:13px;margin-top:18px;letter-spacing:.22em'>Espalda 30 × 38 cm<br>Pecho 9 × 9 cm · DTF</div></div>"
         + logo(right=60, bottom=60))

s = piece('Marketplace y grupos de Facebook')
for n, name, *_ in DESIGNS:
    for side, lab in (('espalda', 'espalda'), ('frente', 'frente')):
        page(s, f'{n:02d}-{slug(name)}-{side}', f'{name} · {lab} 1:1', 1080, 1080,
             bg(IMG + f'{n:02d}-{side}-1x1.jpg') + logo(right=56, bottom=50))

s = piece('Lookbook de la sesión')
order = [(1, 'espalda'), (2, 'frente'), (11, 'espalda'), (5, 'frente'), (8, 'espalda'), (6, 'frente'),
         (9, 'espalda'), (4, 'frente'), (7, 'espalda'), (12, 'espalda'), (3, 'espalda'), (10, 'espalda')]
page(s, '00-portada', 'Portada en redes · 12 VIRTUDES, puestas. (reemplaza la foto 1 en Instagram y Facebook)', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + head('12 VIRTUDES,', 'puestas.', 76, 80, 150, 112, 920)
     + win(IMG + '01-espalda-win.jpg', 80, 352, 920, 880)
     + micro('LOOKBOOK · CONSTRUCTED SPIRITS', 80, 1262) + logo(bottom=60))
for k, (n, side) in enumerate(order, 1):
    extra = ' · solo en la página' if k > 10 else ''
    page(s, f'{k:02d}-{slug(D[n][1])}-{side}', f'Foto {k} · {D[n][1]} {side}{extra}', 1080, 1350,
         bg(IMG + f'{n:02d}-{side}-4x5.jpg'))

# =============================================================== SOSTENIMIENTO
s = piece('Carrusel por diseño (plantilla x12)')
order_pub = [1, 8, 11, 5, 2, 6, 9, 12, 3, 4, 7, 10]
for n in order_pub:
    _, name, hd, ac, story, gancho = D[n]
    sd = f'{s}/{n:02d}-{slug(name)}'
    foot = lambda light=False: f"<div class='abs row' style='left:80px;top:1246px'>{sello(n, 44)}<span class='micro' style='color:{'var(--crema)' if light else 'var(--grafito)'}'>{name}</span></div>"
    page(sd, '01-espalda', f'{name} · 1 espalda', 1080, 1350,
         bg(IMG + 'paper-4x5.jpg') + head(hd, ac, 76, 72, 130, 104, 920)
         + win(IMG + f'{n:02d}-espalda-win.jpg', 80, 330, 920, 880) + foot() + logo(bottom=60))
    page(sd, '02-frente', f'{name} · 2 frente', 1080, 1350,
         bg(IMG + 'paper-4x5.jpg') + head('ESCUDO EN', 'el pecho.', 76, 72, 130, 104, 920)
         + win(IMG + f'{n:02d}-frente-win.jpg', 80, 330, 920, 880) + foot() + logo(bottom=60))
    page(sd, '03-detalle', f'{name} · 3 detalle de la espalda', 1080, 1350,
         bg(IMG + f'{n:02d}-detalle.jpg')
         + f"<div class='abs body crema' data-chk style='left:80px;top:1086px;width:920px;font-size:33px'>{story}</div>"
         + foot(True) + logo(light=True, bottom=60))
    page(sd, '04-lamina', f'{name} · 4 lámina de la prenda', 1080, 1350, bg(IMG + f'{n:02d}-lamina-4x5.jpg'))
    page(sd, '05-cierre', f'{name} · 5 cierre', 1080, 1350,
         bg(IMG + 'set-4x5.jpg') + head('CÓMPRALA EN', 'toclex.com', 76, 80, 150, 124, 920)
         + f"<div class='abs body' data-chk style='left:80px;top:352px;font-size:38px'>o escríbenos por WhatsApp.</div>"
         + foot() + micro(CIERRE, 80, 1300, extra='font-size:13px;letter-spacing:.26em') + logo(bottom=60))

s = piece('Del boceto a la prenda')
page(s, '01-asi-nace', 'Slide 1 · ASÍ NACE un diseño.', 1080, 1350,
     bg(IMG + 'set-4x5.jpg') + micro('UNFINISHED · DE LA IDEA A LA PRENDA', 80, 80)
     + head('ASÍ NACE', 'un diseño.', 76, 150, 190, 140, 920) + logo())
page(s, '02-la-idea', 'Slide 2 · La idea', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + micro('LA IDEA', 80, 80, dot=True)
     + f"<div class='abs' data-chk style='left:80px;top:150px;width:900px'><div class='body' style='font-size:58px;font-weight:400;line-height:1.16'>La figura sale de un bloque con las últimas letras del título sin terminar.</div>"
     + f"<div class='acc' style='font-size:80px;margin-top:34px'>En proceso, y está bien.</div></div>"
     + win(IMG + '06-escudo-tela.jpg', 80, 850, 360, 360)
     + f"<div class='abs micro' style='left:470px;top:1166px;font-size:14px'>El escudo del pecho</div>" + logo())
page(s, '03-el-arte', 'Slide 3 · El arte de la espalda', 1080, 1350,
     bg(IMG + '06-arte-completo.jpg') + micro('EL ARTE', 80, 70, light=True)
     + micro('ESPALDA · 30 × 38 CM · TINTA CREMA, HALO COBALTO Y CHISPA LIMA', 80, 1270, light=True, extra='font-size:13px;letter-spacing:.2em'))
page(s, '04-la-prenda', 'Slide 4 · La lámina de la prenda', 1080, 1350, bg(IMG + '06-lamina-4x5.jpg'))
page(s, '05-hazlo-tuyo', 'Slide 5 · ¿Tienes una idea propia? HAZLO TUYO.', 1080, 1350,
     bg(IMG + 'paper-4x5.jpg') + head('¿TIENES UNA', 'idea propia?', 76, 72, 130, 104, 920)
     + win(IMG + '06-frente-win.jpg', 80, 330, 920, 820)
     + f"<div class='abs body' data-chk style='left:80px;top:1176px;width:640px;font-size:30px'><b style='font-weight:700'>HAZLO TUYO.</b> La diseñamos contigo: escríbenos por WhatsApp.</div>"
     + logo(bottom=60))

json.dump(jobs, open(HERE + '/jobs.json', 'w'), indent=0)
json.dump({'pieces': manifest}, open(HERE + '/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(jobs), 'páginas;', [(p['title'], len(p['assets'])) for p in manifest])
