"""Sistema visual propio de NO GRAVITY (no es el de CONSTRUCTED SPIRITS).

Idea: lo de todos los días se eleva y flota.
- PLANETAS: el arte aprobado nunca va en un rectángulo; va dentro de un círculo color noche (#17132B),
  como un planeta o una ventanilla, con su órbita violeta fina que pasa por detrás y por delante.
- FOTOS SUSPENDIDAS: las fotos no se apoyan en nada. Van un poco giradas, desfasadas entre sí, y su
  sombra cae lejos, en el piso del set (así se nota que están en el aire).
- TITULARES QUE SE LEVANTAN: cada palabra sube o baja unos píxeles y se gira apenas; el acento en
  Instrument Serif itálica sube en diagonal. Siempre legible.
- ÓRBITAS: elipses violetas de trazo fino cruzan la pieza; el anillo violeta es la firma (con su satélite).
- MUCHO AIRE: el set casi vacío; las cosas flotan en él.
"""
import html

CSS = """
@font-face{font-family:'Unb';src:url('%(F)sUnbounded.ttf');font-weight:200 900}
@font-face{font-family:'ISerif';src:url('%(F)sInstrumentSerif-Italic.ttf');font-style:italic;font-weight:400}
:root{--papel:#D8C3A5;--tinta:#231C18;--acento:#A63A12;--anillo:#6B4EF0;--noche:#17132B;--crema:#F4EEDF}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{position:relative;font-family:'Unb';color:var(--tinta);-webkit-font-smoothing:antialiased;background:var(--papel);font-kerning:normal}
.bg{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.abs{position:absolute}
.blk{position:absolute;text-align:center}
.h{font-family:'Unb';font-weight:700;text-transform:uppercase;line-height:1.08;letter-spacing:-.025em;white-space:nowrap;display:block;margin:0 auto}
.h .w{display:inline-block;margin:0 .13em}
.acc{font-family:'ISerif';font-style:italic;font-weight:400;color:var(--acento);line-height:.98;white-space:nowrap;display:block;letter-spacing:-.005em;margin:0 auto}
.micro{font-family:'Unb';font-weight:500;text-transform:uppercase;letter-spacing:.24em;font-size:15px;line-height:1.4;white-space:nowrap}
.body{font-family:'Unb';font-weight:300;line-height:1.42;letter-spacing:-.005em}
.planet{position:absolute;border-radius:50%%;overflow:hidden;background:var(--noche);box-shadow:0 30px 60px -20px rgba(23,19,43,.45)}
.planet img{width:100%%;height:100%%;object-fit:cover;display:block}
.foto{position:absolute;overflow:hidden;border-radius:4px;background:var(--noche);box-shadow:0 34px 60px -24px rgba(35,28,24,.45),0 2px 6px rgba(35,28,24,.12)}
.foto img{width:100%%;height:100%%;object-fit:cover;display:block}
.sombra{position:absolute;border-radius:50%%;background:radial-gradient(closest-side,rgba(35,28,24,.30),rgba(35,28,24,.12) 55%%,rgba(35,28,24,0));filter:blur(2px)}
.orb{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
.logo{position:absolute;display:flex;flex-direction:column;align-items:center;gap:8px}
.logo img{height:30px;display:block}
.logo span{font-family:'Unb';font-weight:500;font-size:10.5px;letter-spacing:.42em;margin-right:-.42em;line-height:1}
.sello{position:relative;display:inline-flex;align-items:center;justify-content:center;border-radius:50%%;border:2.5px solid var(--anillo);font-family:'Unb';font-weight:600;letter-spacing:-.02em;flex:none}
.sello i{position:absolute;width:9px;height:9px;border-radius:50%%;background:var(--anillo);right:-2px;top:3px}
.ring{display:inline-block;width:15px;height:15px;border-radius:50%%;border:2.5px solid var(--anillo);vertical-align:middle;margin-right:14px;position:relative;top:-2px}
.row{display:flex;align-items:center;justify-content:center;gap:14px}
"""

FIT_JS = """
<script>
Promise.all([document.fonts.load("700 40px Unb"),document.fonts.load("300 40px Unb"),document.fonts.load("italic 40px ISerif")]).then(()=>document.fonts.ready).then(()=>{
document.querySelectorAll('[data-fit]').forEach(el=>{
  const max=parseFloat(el.dataset.fit);let s=parseFloat(getComputedStyle(el).fontSize);
  while(el.scrollWidth>max && s>14){s-=1;el.style.fontSize=s+'px'}
});document.body.dataset.ready=1});
</script>"""

# desfase de cada palabra (sube/baja en px a 100px de letra, giro en grados): se repite en ciclo
LIFT = [(-0.10, -2.2), (0.04, 1.6), (-0.06, -1.2), (0.08, 2.0), (-0.03, -1.8)]


def doc(w, h, fonts, body):
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS % {'w': w, 'h': h, 'F': fonts}}</style></head>"
            f"<body>{body}{FIT_JS}</body></html>")


def _levita(word):
    """La última letra de la palabra se despega del renglón (sube y se gira), como sin peso."""
    idx = max((i for i, ch in enumerate(word) if ch.isalpha()), default=-1)
    if idx < 0:
        return html.escape(word)
    return (html.escape(word[:idx]) + f"<span style='display:inline-block;transform:translateY(-.2em) rotate(-11deg)'>"
            f"{html.escape(word[idx])}</span>" + html.escape(word[idx + 1:]))


def head(lines, acc, top, size, accsize, W=1080, width=None, light=False, seed=0, acc_rot=-4, acc_dx=0, levita=True):
    """Titular que se levanta del renglón: palabras desfasadas y apenas giradas; acento itálico en diagonal."""
    width = width or W - 2 * 80
    left = (W - width) // 2
    col = 'color:var(--crema);' if light else ''
    out = f"<div class='blk' style='left:{left}px;top:{top}px;width:{width}px'>"
    k = seed
    L = [lines] if isinstance(lines, str) else (lines or [])
    for li, ln in enumerate(L):
        words = ''
        ws = ln.split(' ')
        for wi, wd in enumerate(ws):
            dy, rot = LIFT[k % len(LIFT)]
            k += 1
            txt = _levita(wd) if (levita and li == len(L) - 1 and wi == len(ws) - 1) else html.escape(wd)
            words += f"<span class='w' style='transform:translateY({dy:.2f}em) rotate({rot}deg)'>{txt}</span>"
        out += f"<div class='h' data-fit='{width}' data-chk style='font-size:{size}px;{col}'>{words}</div>"
    if acc:
        c2 = 'color:var(--crema);' if light else ''
        out += (f"<div class='acc' data-fit='{width}' data-chk style='font-size:{accsize}px;margin-top:{int(accsize * 0.12)}px;{c2}"
                f"transform:translateX({acc_dx}px) rotate({acc_rot}deg)'>{html.escape(acc)}</div>")
    return out + '</div>'


def micro(text, top, W=1080, light=False, ring=True, fs=15, width=None, left=None, align='center'):
    width = width or W - 160
    col = 'var(--crema)' if light else 'var(--tinta)'
    r = "<span class='ring'></span>" if ring else ''
    lx = left if left is not None else (W - width) // 2
    return (f"<div class='blk' style='left:{lx}px;top:{top}px;width:{width}px;text-align:{align}'>"
            f"<span class='micro' data-chk data-fit='{width}' style='color:{col};font-size:{fs}px;display:inline-block'>{r}{text}</span></div>")


def body(text, top, width, fs, W=1080, light=False, weight=300, align='center', left=None):
    col = 'color:var(--crema);' if light else ''
    lx = left if left is not None else (W - width) // 2
    return (f"<div class='abs body' data-chk style='left:{lx}px;top:{top}px;width:{width}px;font-size:{fs}px;"
            f"font-weight:{weight};text-align:{align};{col}'>{text}</div>")


def bg(src, pos='center center'):
    return f"<img class='bg' src='{src}' style='object-position:{pos}' alt=''>"


def sombra(cx, y, w, h=None):
    """Sombra en el piso: lejos del objeto, para que se note que flota."""
    h = h or max(18, int(w * 0.11))
    return f"<div class='sombra' style='left:{cx - w / 2:.0f}px;top:{y - h / 2:.0f}px;width:{w}px;height:{h}px'></div>"


def _arc(cx, cy, rx, ry, rot, front, color, sw, op, dot=None):
    sweep = 0 if front else 1
    p = f"M {cx - rx:.1f} {cy:.1f} A {rx:.1f} {ry:.1f} 0 0 {sweep} {cx + rx:.1f} {cy:.1f}"
    d = ''
    if dot is not None:
        import math
        a = math.radians(dot)
        d = f"<circle cx='{cx + rx * math.cos(a):.1f}' cy='{cy + ry * math.sin(a):.1f}' r='{sw * 3.2:.1f}' fill='{color}'/>"
    return (f"<g transform='rotate({rot} {cx} {cy})' opacity='{op}'><path d='{p}' fill='none' stroke='{color}' stroke-width='{sw}' "
            f"stroke-linecap='round'/>{d}</g>")


def orbit_back(W, H, cx, cy, rx, ry, rot=-16, color='#6B4EF0', sw=2, op=0.75):
    return f"<svg class='orb' width='{W}' height='{H}'>{_arc(cx, cy, rx, ry, rot, False, color, sw, op)}</svg>"


def orbit_front(W, H, cx, cy, rx, ry, rot=-16, color='#6B4EF0', sw=2, op=0.95, dot=60):
    return f"<svg class='orb' width='{W}' height='{H}'>{_arc(cx, cy, rx, ry, rot, True, color, sw, op, dot)}</svg>"


def orbit_full(W, H, cx, cy, rx, ry, rot=-12, color='#6B4EF0', sw=1.6, op=0.45, dot=None):
    return (f"<svg class='orb' width='{W}' height='{H}'>{_arc(cx, cy, rx, ry, rot, False, color, sw, op)}"
            f"{_arc(cx, cy, rx, ry, rot, True, color, sw, op, dot)}</svg>")


def planet(src, cx, cy, d, W, H, orbit=True, orx=1.38, ory=0.30, orot=-16, floor=None, dot=60, rot=0):
    """Círculo noche con el arte; órbita detrás y delante; sombra en el piso si se da `floor`."""
    out = ''
    if floor:
        out += sombra(cx, floor, int(d * 0.62))
    if orbit:
        out += orbit_back(W, H, cx, cy, d / 2 * orx, d / 2 * orx * ory, orot)
    out += (f"<div class='planet' data-box style='left:{cx - d / 2:.0f}px;top:{cy - d / 2:.0f}px;width:{d}px;height:{d}px;"
            f"transform:rotate({rot}deg)'><img src='{src}' alt=''></div>")
    if orbit:
        out += orbit_front(W, H, cx, cy, d / 2 * orx, d / 2 * orx * ory, orot, dot=dot)
    return out


def foto(src, x, y, w, h, rot=0, pos='center center', floor=None, z=None):
    """Foto suspendida: girada apenas, con sombra lejana en el piso."""
    out = sombra(x + w / 2, floor, int(w * 0.7)) if floor else ''
    zz = f'z-index:{z};' if z else ''
    return out + (f"<div class='foto' data-box style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);{zz}'>"
                  f"<img src='{src}' style='object-position:{pos}' alt=''></div>")


def sello(n, size=44, light=False):
    col = 'var(--crema)' if light else 'var(--tinta)'
    return f"<span class='sello' style='width:{size}px;height:{size}px;font-size:{int(size * 0.34)}px;color:{col}'>{n:02d}<i></i></span>"


def logo(brand, light=False, cx=None, W=1080, bottom=56, right=None):
    """Logo centrado abajo (el eje de NO GRAVITY es el centro); `right` lo manda a la derecha."""
    f = 'toclex-logo-light.svg' if light else 'toclex-logo.svg'
    col = 'var(--crema)' if light else 'var(--tinta)'
    if right is not None:
        pos = f'right:{right}px;align-items:flex-end'
    else:
        pos = f'left:{(cx or W / 2) - 100:.0f}px;width:200px'
    return (f"<div class='logo' data-box style='{pos};bottom:{bottom}px'><img src='{brand}{f}' alt=''>"
            f"<span style='color:{col}'>HAZLO TUYO</span></div>")
