"""Escribe los textos v2 del primer lote a partir de los PNG generados (medidas y tintas reales)."""
import json
import os
import sys

ROOT = sys.argv[1]
qa = {}
for f in ("qa-lote1.json", "qa-01.json"):
    p = os.path.join(ROOT, "tools", f)
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        if f == "qa-01.json":
            qa["01"] = d
        else:
            qa.update(d)


def cm(px):
    return f"{int(px) / 300 * 2.54:.1f}".replace(".", ",")


def size(num, stem):
    v = qa[num][stem]["px"]
    w, h = v.split("x")
    return f"{cm(w)} × {cm(h)} cm ({w} × {h} px)"


def inks(num, stem):
    return ", ".join(f"{k} {str(v).replace('.', ',')} %" for k, v in qa[num][stem]["tintas_%"].items())


ICON = ("Icon Mark OFICIAL desde `web/public/brand/toclex-icon-light.svg` (prenda oscura) o "
        "`toclex-icon.svg` (prenda clara). Va a 6–7 cm en adulto y a 5 cm en infantil. Nunca se redibuja ni lo genera una IA. "
        "Es un transfer aparte, con los colores de la marca.")

COMMON_DTF = """CONSIDERACIONES DTF (verificadas en los PNG de salida/v2/)
- PNG RGBA a 300 ppp, con alfa binario: 0 píxeles semitransparentes en todos los archivos, así que no hay halo.
- Tintas planas exactas de la paleta de la colección. Sin degradados, halftones ni texturas.
- Texto: Inter SemiBold con mayúscula de 5,5 mm (asta ≈ 1 mm) y título en Oswald Medium. El texto está convertido a vector y no depende de fuentes instaladas.
- El SVG tiene una capa (un <path>) por tinta. Es el archivo maestro para el proveedor; el PNG es la copia rasterizada.
- Infantil: lleva solo `NN / 12` en la cabecera y no lleva caption. El arte se escala, pero el texto sigue a 5,5 mm.
- Antes de producir: hay que hacer una prueba física en una prenda real (lavado y estiramiento)."""

PIECES = {
    "01": dict(folder="01-the-signature", name="THE SIGNATURE", caption="IDENTITY BUILT WITH INTENTION",
               state="Concepto: Aprobado (pilar insignia). Paleta y ajustes: Decidido por el director. Arte v2: espalda PROVISIONAL y frente utilizable · En revisión.",
               lead="La marca que no necesita explicación.",
               concept="Identidad y autenticidad: lo que te hace reconocible sin tener que explicarte.",
               meaning="Una firma no se improvisa: se repite hasta que es tuya. Una sola línea nace en la plumilla y atraviesa todos los volúmenes sin cortarse.",
               insp="El escritorio de un calígrafo y la mesa de un diseñador, contados como un bodegón modernista de planos planos. El trazo dibuja una C y una L enlazadas: es un guiño interno al origen del nombre, que no se explica al cliente.",
               elements=[("Trazo continuo C·L (gesto único)", "La identidad: una línea que no se rompe", "Lima #ACCF4D"),
                         ("Plumilla", "La intención y el oficio", "Off White + Grafito"),
                         ("Tres plintos escalonados", "Base, carácter y dirección", "Grafito, con juntas de tela de 1,5 mm que marcan el volumen"),
                         ("Cilindro-sello", "La permanencia: lo que deja huella", "Grafito"),
                         ("Arcos de compás", "Criterio y precisión", "Grafito")],
               back="Lámina enmarcada (formato A). La plumilla baja desde arriba a la derecha y de su punta nace el trazo lima, que dibuja la C y la L sobre los plintos y el cilindro-sello.",
               front="El lazo continuo actual, conservado (decisión 9 de la Etapa 1). El tramo diagonal va en lima y el resto en Off White: es el trazo de la espalda cerrado sobre sí mismo. El lazo es vertical, así que se mide por el alto: 20 cm de alto (≈ 12,4 cm de ancho) en el frente, 10 cm en el pecho y 5,5 cm en gorra.",
               dark="Off White #F4F3EE · Graphite Gray #737373 · Elegant Lime #ACCF4D (3 tintas)",
               light="Charcoal Black #1D1D1D · Graphite Gray #737373 · Elegant Lime #ACCF4D. El trazo sigue en lima porque es una masa de 8–12 mm; si la prueba física no lo lee, pasa a Charcoal.",
               store="Hay personas que no necesitan subir la voz para dejarse ver. Su manera de pensar, de construir y de sostener sus decisiones se vuelve un trazo imposible de confundir.\n\n**THE SIGNATURE** abre *Constructed Spirits* como una declaración de autoría: no habla de fama ni de ruido, sino de construir algo tan propio que lleve tu huella incluso cuando nadie está mirando.",
               social="01 / 12 · THE SIGNATURE — Algunas huellas no se explican: se reconocen. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M-PROVISIONAL", files=[("2-frente-20cm-alto", "Frente, 20 cm de alto"), ("3-emblema-pecho-10cm-alto", "Pecho izquierdo, 10 cm de alto"), ("4-emblema-gorra-5_5cm-alto", "Gorra, 5,5 cm de alto")],
               kids=["1-espalda-infantil-14-PROVISIONAL", "1-espalda-infantil-12-PROVISIONAL"]),
    "02": dict(folder="02-ascend", name="ASCEND", caption="ELEVATION THROUGH DISCIPLINE",
               state="Concepto: Aprobado (pilar). Composición y 2 tintas: Decidido por el director. Arte v2: vector final · En revisión.",
               lead="Subir no es correr. Es construir cada peldaño.",
               concept="Crecimiento, evolución y superación.",
               meaning="Cada tramo cambia de dirección y se apoya en el anterior; las pausas también son parte del ascenso. Arriba no hay techo.",
               insp="Las escaleras exteriores de la arquitectura moderna de hormigón: losas, terrazas sobre columnas y vanos abiertos. Dibujadas en alzado, sin perspectiva.",
               elements=[("Huellas de los peldaños y bordes de terraza (gesto único)", "El recorrido: cada paso dado", "Off White #F4F3EE"),
                         ("Tres tramos en zigzag (5, 5 y 4 peldaños)", "Las etapas; cada una cambia de dirección", "Grafito #737373"),
                         ("Dos terrazas intermedias", "La pausa para mirar con perspectiva", "Grafito"),
                         ("Columnas bajo las terrazas", "La disciplina que carga el peso", "Grafito"),
                         ("Umbral: dos jambas sin dintel; el marco se abre entre ellas", "Lo que falta por alcanzar, sin techo", "Grafito + hueco en el marco")],
               back="Lámina enmarcada (formato A). La escalera sube en zigzag desde el suelo, a la izquierda, hasta la terraza alta, a la derecha, donde dos jambas llegan al marco. El marco se interrumpe entre ellas.",
               front="Un tramo de 4 peldaños (losa en Grafito) con las huellas en Off White. Sustituye a los tres bloques escalonados, que se leían como una gráfica de barras.",
               dark="Off White #F4F3EE · Graphite Gray #737373 (2 tintas, sin lima: decisión 9 de la Etapa 1)",
               light="Charcoal Black #1D1D1D (huellas) · Graphite Gray #737373 (estructura)",
               store="Crecer se parece menos a una línea recta y más a una escalera bien construida: cada tramo cambia de dirección, cada pausa deja mirar lo recorrido y arriba no hay techo.\n\n**ASCEND** celebra la elevación con calma y disciplina: no muestra una cima conquistada, sino un camino que se sigue construyendo.",
               social="02 / 12 · ASCEND — Subir no es correr: es construir cada peldaño. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M", files=[("2-frente-20cm", "Frente, 20 cm de ancho"), ("3-emblema-pecho-10cm", "Pecho izquierdo, 10 cm"), ("4-emblema-gorra-5_5cm", "Gorra, 5,5 cm")],
               kids=["1-espalda-infantil-14", "1-espalda-infantil-12"]),
    "04": dict(folder="04-the-guardian", name="THE GUARDIAN", caption="QUIET STRENGTH & EQUILIBRIUM",
               state="Concepto: Aprobado (pilar). Sigue enmarcada (decisión 9 de la Etapa 1); la nueva lectura de los contrafuertes la decide el director. Arte v2: vector final · En revisión.",
               lead="La fuerza más confiable es la que no necesita intimidar.",
               concept="Protección, equilibrio, honor y serenidad.",
               meaning="Proteger es sostener el peso en silencio para que lo de dentro quede intacto. Una sola pieza, la clave, mantiene el arco en equilibrio.",
               insp="El arco de piedra con piedra clave, la estructura que reparte el peso sin necesitar fuerza bruta.",
               elements=[("Piedra clave (gesto único)", "El carácter que cierra la bóveda: si falta, todo cede", "Lima #ACCF4D"),
                         ("Seis dovelas y jambas en hiladas", "Un equilibrio compartido", "Off White #F4F3EE, con juntas de tela de 2,6 mm"),
                         ("Dos contrafuertes escalonados", "El apoyo que reparte el peso hasta el suelo (ya no se leen como \"límites\", que pasan a 07)", "Grafito #737373"),
                         ("Cámara interior", "El refugio, el espacio que nada invade", "Tela"),
                         ("Núcleo: esfera sobre un zócalo bajo", "Lo que merece cuidado sin exhibirse", "Off White + Grafito")],
               back="Lámina enmarcada (formato A). El arco va centrado y simétrico sobre una línea de suelo, con el núcleo pequeño y bajo dentro de la cámara.",
               front="La piedra clave lima entre dos hombros del arco en Off White, con el núcleo debajo.",
               dark="Off White #F4F3EE · Graphite Gray #737373 · Elegant Lime #ACCF4D (3 tintas)",
               light="Charcoal Black #1D1D1D (dovelas y núcleo) · Graphite Gray #737373 · Elegant Lime #ACCF4D (clave: masa sólida, funciona)",
               store="Durante mucho tiempo, proteger se asoció con armaduras y agresividad. En la vida real, quien de verdad protege transmite calma y estabilidad.\n\n**THE GUARDIAN** lo cuenta con arquitectura: un arco de piedra que aguanta siglos gracias a una sola pieza central que lo mantiene en equilibrio.",
               social="04 / 12 · THE GUARDIAN — Proteger no es atacar: es sostener el peso en silencio. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M", files=[("2-frente-20cm", "Frente, 20 cm de ancho"), ("3-emblema-pecho-10cm", "Pecho izquierdo, 10 cm"), ("4-emblema-gorra-5_5cm", "Gorra, 5,5 cm")],
               kids=["1-espalda-infantil-14", "1-espalda-infantil-12"]),
    "09": dict(folder="09-kindred", name="KINDRED", caption="NO ONE IS BUILT ALONE",
               state="Pieza nueva (decisión 2 de la Etapa 1). Concepto y frentes A/B: Decidido por el director. Arte: vector final · En revisión.",
               lead="Nadie se construye solo.",
               concept="Vínculo y pertenencia.",
               meaning="Hay personas que completan tu forma. Dos mitades distintas que solo encajan entre sí hacen una ficha completa.",
               insp="La tésera de hospitalidad de la Antigüedad, una ficha partida en dos que cada parte guardaba como prueba del vínculo; el token que da nombre a TOC (guiño interno), y los ensambles de carpintería que encajan por un corte escalonado.",
               elements=[("Junta escalonada de 3 escalones, 4,2 mm (gesto único)", "El vínculo, lo que une", "Lima #ACCF4D"),
                         ("Mitad izquierda", "Una persona", "Off White #F4F3EE"),
                         ("Mitad derecha", "La otra persona, distinta y complementaria", "Graphite Gray #737373"),
                         ("El disco completo (19 cm)", "La forma que ninguno tiene solo", "—")],
               back="Emblema exento (formato B): un disco de 19 cm centrado en el campo, sin marco. El corte es recto y escalonado, nunca en S, y no lleva puntos: así se evita el yin-yang y el corazón partido.",
               front="Dos variantes en el pecho izquierdo (10 cm): A, la mitad Off White con su canto lima, y B, la mitad Grafito con su canto lima. Cada una es la pareja de la otra. La espalda es igual en ambas.",
               dark="Off White #F4F3EE · Graphite Gray #737373 · Elegant Lime #ACCF4D (3 tintas)",
               light="Charcoal Black #1D1D1D · Graphite Gray #737373 · Elegant Lime #ACCF4D (junta de 4,2 mm: está en el límite y se confirma con la prueba física)",
               store="Hay personas que completan tu forma. No te terminan, pero encajan contigo como ninguna otra.\n\n**KINDRED** es una ficha partida en dos mitades distintas que solo encajan entre sí. La espalda lleva la ficha completa; en el frente, cada quien lleva su mitad.",
               dtf_extra="- Tacto: el disco de 19 cm es una masa sólida grande, así que queda más rígido que una lámina de líneas. Por eso no pasa de 20 cm. Hay que confirmarlo en la prueba física.",
               social="09 / 12 · KINDRED — Nadie se construye solo. Una mitad para ti, otra para quien completa tu forma. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M", files=[("2-frente-A-pecho-10cm", "Frente A, pecho izquierdo, 10 cm (mitad Off White)"), ("2-frente-B-pecho-10cm", "Frente B, pecho izquierdo, 10 cm (mitad Grafito)"), ("4-emblema-gorra-5_5cm", "Gorra, 5,5 cm (disco completo, junta de 1,6 mm)")],
               kids=["1-espalda-infantil-14", "1-espalda-infantil-12"]),
    "10": dict(folder="10-signal", name="SIGNAL", caption="ONE CLEAR CHOICE",
               state="Propuesta anterior (antes 11), ajustada. Concepto y composición: Decidido por el director. Arte v2: vector final · En revisión.",
               lead="Entre cien iguales, una sola decisión limpia pesa más.",
               concept="Discernimiento: elegir lo esencial. No es ver lo oculto (eso es 03): es elegir.",
               meaning="Un orden perfecto de piezas iguales y una sola que alguien decidió sacar de la fila.",
               insp="La retícula de la gráfica suiza como método de orden, no como copia de un cartel concreto.",
               elements=[("Retícula de 8 × 8 bloques iguales de 12 × 20 mm", "El ruido: lo constante y repetido", "Graphite Gray #737373"),
                         ("Un bloque desplazado medio módulo a la derecha, con su sitio vacío (gesto único)", "La decisión que sale de la norma", "Lima #ACCF4D"),
                         ("Título y caption", "", "Off White / Grafito")],
               back="Composición libre (formato C): la retícula ocupa todo el campo, sin marco. El bloque lima está en la fila 5, columna 6. Se quitó el punto focal de la versión anterior.",
               front="Retícula de 3 × 3 con el bloque central lima desplazado medio módulo.",
               dark="Graphite Gray #737373 · Elegant Lime #ACCF4D · Off White #F4F3EE (título)",
               light="Graphite Gray #737373 · Elegant Lime #ACCF4D · Charcoal Black #1D1D1D (título). El desplazamiento hace que el gesto se lea aunque el lima pierda contraste.",
               store="Vivimos rodeados de estímulos iguales. Pensar con claridad hoy es saber cuál de todos merece tu atención.\n\n**SIGNAL** es orden puro roto por una sola decisión: entre sesenta y cuatro piezas iguales, una se mueve de su sitio.",
               social="10 / 12 · SIGNAL — Entre tanto ruido, una decisión clara. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M", files=[("2-frente-20cm", "Frente, 20 cm de ancho"), ("3-emblema-pecho-10cm", "Pecho izquierdo, 10 cm"), ("4-emblema-gorra-5_5cm", "Gorra, 5,5 cm")],
               kids=["1-espalda-infantil-14", "1-espalda-infantil-12"]),
    "11": dict(folder="11-leap", name="LEAP", caption="BEFORE YOU FEEL READY",
               state="Pieza nueva (decisión 2 de la Etapa 1). Composición: Decidido por el director. Arte: vector final · En revisión.",
               lead="Algunas cosas solo empiezan cuando saltas.",
               concept="Coraje: el momento de empezar.",
               meaning="La palabra está de pie sobre un suelo que se interrumpe, y la palabra no cae: el salto ya ocurrió.",
               insp="El cartel tipográfico, donde la palabra es la imagen.",
               elements=[("La palabra LEAP a los 30 cm de ancho (gesto único)", "La decisión de saltar", "Off White #F4F3EE"),
                         ("El filete del título, convertido en suelo (3 mm)", "Lo conocido, el terreno seguro", "Graphite Gray #737373"),
                         ("El corte del suelo bajo el espacio E–A", "El vacío que hay que cruzar", "Tela"),
                         ("El campo vacío sobre la palabra", "El aire del salto", "Tela")],
               back="Composición libre (formato C). Arriba van la cabecera y su filete; luego el campo vacío; LEAP apoyada sobre el filete-suelo, cortado entre la E y la A, y el caption debajo. No lleva título aparte: la palabra es el título.",
               front="LEAP con su suelo interrumpido: 10 cm en el pecho izquierdo (suelo de 2 mm) y 6 cm en gorra (suelo de 1,6 mm). No lleva frente de 20 cm.",
               dark="Off White #F4F3EE · Graphite Gray #737373 (2 tintas, sin lima)",
               light="Charcoal Black #1D1D1D · Graphite Gray #737373",
               store="Casi nunca te sientes listo. Las cosas que valen la pena empiezan igual: con un paso sobre el vacío.\n\n**LEAP** es una sola palabra de pie sobre un suelo que se corta. No cae. El salto ya ocurrió.",
               dtf_extra="- Tacto: las letras suman una masa sólida grande (≈ 30 × 13 cm). Hay que confirmar en la prueba física que la espalda no queda rígida; si queda, se reduce la palabra a 26 cm.",
               social="11 / 12 · LEAP — Antes de sentirte listo. Colección 01: Constructed Spirits. TOCLEX — Hazlo tuyo.",
               files_back="1-espalda-adulto-M", files=[("3-emblema-pecho-10cm", "Pecho izquierdo, 10 cm"), ("4-emblema-gorra-6cm", "Gorra, 6 cm")],
               kids=["1-espalda-infantil-14", "1-espalda-infantil-12"]),
}

PROMPT_STYLE = """Strict print rules: flat opaque spot inks only, hard vector edges, no gradients, no halftones, no textures, no grain, no glow, no shadows, no mockup, no fabric. Minimum line 1.4 mm at 30 cm wide. Do NOT draw any logo, icon mark, brand mark or signature. Do NOT write any text: typography is added later in vector by a person."""

PROMPTS = {
    "01": ("""Recraft (Vector illustration), export SVG. One image only. Aspect ratio 1:1 (square field of an editorial poster; the text block is added later by a person).

Subject: modernist atelier still life in flat planes. A precision fountain-pen nib descends diagonally from the upper right corner, its tip in the upper middle. From the nib tip ONE unbroken calligraphic ribbon stroke flows down and across the scene, drawing a large open letter C on the left and a looped letter L in the middle (subtle; never readable as a word or a name). Behind: three stepped monolithic stone plinths (left, middle, lower right) and a short smooth wax-seal cylinder resting on the lower right tier. Two thin concentric drafting compass arcs behind the nib.

Exact colors, flat, on a solid #1D1D1D background (the background is the garment, not an ink):
- ribbon stroke: #ACCF4D only (the single accent; about 10-15 % of the inked area)
- nib lit facet: #F4F3EE; nib shadow facet, slit and breather hole edges: #737373
- plinth tops AND plinth faces: #737373, separated from each other only by clean 1.5 mm gaps of background color (no second gray)
- cylinder: #737373 with a #F4F3EE rim
- compass arcs: #737373, at least 1.5 mm thick
Only these three inks: #F4F3EE, #737373, #ACCF4D. Ribbon ends finish in a clean cut at least 1.4 mm wide, never a hairline taper.
""" + PROMPT_STYLE + """
No hands, no paper, no readable signature, no metallic gradients on the pen.""",
           """Recraft (Vector), SVG, 1:1. Redraw cleanly the attached image 1 (`salida/2-arte-frente.jpg`): a continuous thick looped ribbon mark like a figure eight, solid #F4F3EE, with only its diagonal crossing segment in #ACCF4D. Same proportions, perfectly smooth curves, uniform stroke width, solid #1D1D1D background. """ + PROMPT_STYLE),
}
GENERIC_PROMPT = """El ARCHIVO MAESTRO de esta pieza es el SVG vectorial generado en local (`salida/v2/{stem}.svg`, con `tools/build_lote1.py`). NO hace falta un generador externo.
Este prompt solo sirve para explorar una variante o para rehacer el arte si se pierde el script.

Recraft (Vector illustration), SVG, 1:1, one image only.
{desc}
Exact flat inks on a solid #1D1D1D background: {inks}.
""" + PROMPT_STYLE

DESC_EN = {
    "02": "Front elevation (no perspective) of a brutalist concrete switchback stair: three flights of 5, 5 and 4 steps in a zigzag (left to right, right to left, left to right) as slanted slabs, two landings resting on slim columns, and at the top right a high landing with two door jambs and no lintel reaching the top edge (an open threshold to the sky). Structure in #737373; ONLY the step treads and landing top edges in #F4F3EE.",
    "04": "Symmetric round stone arch of seven voussoirs on a ground line: six voussoirs and coursed jambs in #F4F3EE separated by clean gaps, the central keystone slightly taller in #ACCF4D, two low stepped buttresses outside the jambs in #737373, and inside the empty chamber a small sphere on a low plinth (sphere #F4F3EE, plinth #737373). Calm, not religious, no crosses.",
    "09": "A single solid disc split vertically into two halves by a straight stepped cut with three right-angle steps (never an S curve, no dots: not a yin-yang, not a heart): left half #F4F3EE, right half #737373, the 4 mm joint between them #ACCF4D.",
    "10": "Swiss-style grid of 8 by 8 identical short vertical blocks (12 x 20 mm) in #737373 with wide gaps; one single block in #ACCF4D shifted half a module to the right, leaving its original slot empty.",
    "11": "Pure typography: the word LEAP in a condensed grotesk (Oswald Medium), full width, #F4F3EE, standing on a 3 mm #737373 ground line that is cut exactly under the space between E and A. Large empty space above.",
}
FRONT_EN = {
    "02": "Front emblem: one stair flight of 4 steps as a slanted #737373 slab, only the treads in #F4F3EE.",
    "04": "Front emblem: the #ACCF4D keystone locked between two #F4F3EE arch shoulders, a small #F4F3EE sphere below inside the arch.",
    "09": "Front emblem, two variants: (A) only the left #F4F3EE half of the split disc with its #ACCF4D stepped edge; (B) only the right #737373 half with its #ACCF4D stepped edge.",
    "10": "Front emblem: 3 by 3 grid of identical #737373 vertical blocks; the centre block in #ACCF4D shifted half a module to the right, its slot left empty.",
    "11": "Front emblem: the word LEAP in Oswald Medium, #F4F3EE, standing on a #737373 ground line cut under the E-A junction.",
}
INKS_EN = {"02": "#F4F3EE, #737373", "04": "#F4F3EE, #737373, #ACCF4D", "09": "#F4F3EE, #737373, #ACCF4D",
           "10": "#737373, #ACCF4D, #F4F3EE", "11": "#F4F3EE, #737373"}


def mockup_prompt(num, P):
    return f"""MOCKUP DE PRENDA · {num} / 12 · {P['name']} · para la ETAPA 4 (no se usa todavía)

ChatGPT no ve las imágenes de un .zip: sube cada imagen suelta, numerada, en este orden.
- Imagen 1: `salida/v2/{P['files_back']}-preview-oscura.jpg` (espalda)
- Imagen 2: la vista previa del frente o emblema de `salida/v2/` que corresponda
- Imagen 3: `web/public/brand/toclex-icon-light.png` (Icon Mark oficial; NO se redibuja)

Prompt (en inglés):
Studio product photo, front and back views side by side, of a plain black heavyweight cotton crew-neck t-shirt (about 180 GSM, regular unisex fit) on an invisible mannequin, soft neutral light, light grey seamless background.
Back: place image 1 EXACTLY as provided, unchanged, centered, about 30 cm wide, its top about 9 cm below the collar seam.
Front: place image 2 EXACTLY as provided, unchanged.
Left sleeve: place image 3 EXACTLY as provided, about 6.5 cm wide.
Do not redraw, restyle, recolor or add anything to the artwork, the text or the icon. No extra logos, no tags with text, no props.
"""


def arreglos(num, P):
    base = f"""ARREGLOS v2 — {num} / 12 · {P['name']}

Si se toca el script (`tools/build_lote1.py`{' o `tools/build_01.py`' if num == '01' else ''}):
1. Después de cualquier cambio, vuelve a generar y revisa `tools/qa-*.json`: semitransparentes = 0 y solo las tintas de la ficha.
2. Si aparece una tinta de más, hay una forma sin asignar. Revisa el orden de `sc.add` (lo de arriba recorta lo de abajo).
3. Si la pérdida con trazo de 1 mm sube de ≈ 2 %, hay líneas finas nuevas: engrósalas en el maestro adulto (≥ 1,4 mm).
4. Los textos NO se escriben con IA. Si cambia una frase, se cambia en el script (Oswald e Inter de `tools/fonts/`).
5. El Icon Mark no forma parte de este archivo. Va aparte, desde `web/public/brand/`.
"""
    if num == "01":
        base += """
Si Recraft se desvía con el prompt de `1-arte-espalda-v2.txt`:
- Si salen dos grises: "use only ONE gray #737373; separate planes with 1.5 mm background-color gaps".
- Si el trazo se corta: "one single unbroken ribbon physically connected to the nib tip".
- Si las puntas salen en hilo: "ribbon ends finish in a flat cut at least 1.4 mm wide".
- Si sale texto o una firma legible: quítala en el editor. El texto lo pone el script.
- Si Recraft no da SVG, limpia el PNG con:
  python tools/make_dtf_png.py <entrada> <salida> --bg "#1D1D1D" --inks "#F4F3EE" "#737373" "#ACCF4D"
- Luego lleva el SVG al campo de 300 × 290 mm y compón la lámina con el sistema (`tools/lamina.py`, función `lamina_base`).
"""
    return base


for num, P in PIECES.items():
    d = os.path.join(ROOT, P["folder"])
    v2 = num not in ("09", "11")
    suf = "-v2" if v2 else ""
    back_sz = size(num, P["files_back"])
    kids_lines = "\n".join(f"  - {k.replace('1-espalda-', '').replace('-PROVISIONAL', '').replace('infantil-', 'Infantil ')}: {size(num, k)}" for k in P["kids"])
    files_tbl = "\n".join(f"  - {s}: {lbl} — {size(num, s)} · tintas: {inks(num, s)}" for s, lbl in P["files"])
    elem = "\n".join(f"  - {a}: {b}{' ' if b else ''}[{c}]" for a, b, c in P["elements"])
    ficha = f"""FICHA DE ESTAMPADO{' v2' if v2 else ''} — {num} / 12 · {P['name']}
Colección: COLLECTION 01 — CONSTRUCTED SPIRITS · TOCLEX
Estado: {P['state']}
{'Sustituye a FICHA-ESTAMPADO.txt, que se conserva como histórico. ' if v2 else ''}Fuentes: DECISIONES-ETAPA-1.md, DECISIONES-ETAPA-2.md, ETAPA-2-DESARROLLO-CONCEPTUAL.md

CONCEPTO: {P['concept']}
SIGNIFICADO: {P['meaning']}
INSPIRACIÓN: {P['insp']}
FRASE IMPRESA (inglés): "{P['caption']}"

ELEMENTOS GRÁFICOS Y SU SIGNIFICADO
{elem}

COMPOSICIÓN POSTERIOR: {P['back']}
COMPOSICIÓN FRONTAL: {P['front']}

PALETA DE LA COLECCIÓN (solo para este diseño; la web y los logos conservan los colores de la marca)
- Prenda oscura (negra): {P['dark']}
- Prenda clara (blanco y hueso: supuesto comercial a confirmar): {P['light']}
- Tinta medida en la espalda adulta (oscura): {inks(num, P['files_back'])}

TIPOGRAFÍA
- Título: Oswald Medium, mayúscula de 30 mm, alineado a la izquierda (sello de las 12 láminas).
- Cabecera "CONSTRUCTED SPIRITS", "{num} / 12" y frase: Inter SemiBold, mayúscula de 5,5 mm.
- Fuentes en tools/fonts/ (licencia SIL OFL).

ARCHIVOS (salida/v2/; cada uno con .svg maestro, .png a 300 ppp, -clara.svg/.png y vistas previas .jpg)
  - {P['files_back']}: espalda adulto M — {back_sz}
{kids_lines}
{files_tbl}

APLICACIÓN POR PRENDA Y TALLA
- Suéter básico (~180 GSM, tipo G5000): espalda adulto M de 30 cm de ancho, centrada; la distancia al cuello se fija en la Etapa 4. Frente según los archivos de arriba.
- Buzo: la misma espalda, más baja para que no la tape la capucha (medida en la Etapa 4).
- Infantil 14 y 12: espalda de 25 y 22 cm; frente en la medida de pecho (10 cm).
- Gorra: solo el emblema.
- Manga izquierda: {ICON}
- Etiqueta bordada: HAZLO TUYO.
- Hang tag: el definido por la marca (55 × 90 mm, "Hecho en Colombia").

{COMMON_DTF}
{P.get('dtf_extra','')}
{'- 01: la espalda v2 es PROVISIONAL. Está vectorizada desde una fuente de 864 px, así que sus bordes y detalles no son de imprenta. El final sale del prompt 1-arte-espalda-v2.txt.' if num == '01' else ''}
"""
    open(os.path.join(d, f"FICHA-ESTAMPADO{suf}.txt"), "w", encoding="utf-8").write(ficha)

    desc = f"""# {num} / 12 — {P['name']}

> **{P['lead']}**
> *Collection 01 · Constructed Spirits — TOCLEX*

- **Frase impresa:** `{P['caption']}`
- **Estado:** {P['state']}
{'- Sustituye a `DESCRIPCION-PRENDA.md`, que se conserva como histórico.' if v2 else ''}

---

## Descripción para la tienda (`toclex.com`)

{P['store']}

---

## Cómo leer la obra

### Espalda
{chr(10).join(f'- **{a}:** {b}' for a, b, c in P['elements'] if b)}

### Frente
{P['front']}

---

## Detalles de la prenda *(referencia)*

- **Prenda base:** algodón de ~180 GSM (referencia tipo Gildan G5000), corte regular unisex. También en buzo, y en gorra con el emblema.
- **Técnica:** DTF en tintas planas opacas de la paleta de la colección. Sin degradados.
- **Distribución:** espalda protagonista (30 cm de ancho en adulto M), frente secundario e **Icon Mark oficial de TOCLEX** en la manga izquierda.
- **Serie:** `{num} / 12` es su lugar en la serie de 12 láminas de *Constructed Spirits*. No es un tiraje limitado.
- **Etiqueta bordada:** HAZLO TUYO.
- **Presentación:** hang tag oficial de 55 × 90 mm (*"Hecho en Colombia"*).
- **Pedido y atención:** 50 % de anticipo para iniciar la producción y 50 % contra entrega (WhatsApp Business).

---

## Copy corto para Instagram / WhatsApp Business

```text
{P['social']}
```
"""
    open(os.path.join(d, f"DESCRIPCION-PRENDA{suf}.md"), "w", encoding="utf-8").write(desc)

    if num in PROMPTS:
        pb, pf = PROMPTS[num]
        pb = "ARTE DE ESPALDA v2 — 01 / 12 · THE SIGNATURE · prompt para generador externo (es el ARCHIVO FINAL)\nLa espalda v2 local es PROVISIONAL. Este prompt da el campo de la ilustración (300 × 290 mm); luego la lámina se compone con tools/lamina.py.\nSube como imagen 1 (suelta, no en un .zip) `salida/v2/1-espalda-adulto-M-PROVISIONAL-preview-oscura.jpg` como referencia de composición.\n\n" + pb
        pf = "ARTE DE FRENTE v2 — 01 / 12 · THE SIGNATURE\nEl frente v2 local (salida/v2/2-frente-20cm-alto.svg) ya es utilizable. Este prompt solo hace falta para afinar las curvas.\n\n" + pf
    else:
        stem = P["files_back"]
        pb = f"ARTE DE ESPALDA — {num} / 12 · {P['name']}\n\n" + GENERIC_PROMPT.format(stem=stem, desc=DESC_EN[num], inks=INKS_EN[num])
        fstem = P["files"][0][0]
        pf = f"ARTE DE FRENTE — {num} / 12 · {P['name']}\n\n" + GENERIC_PROMPT.format(stem=fstem, desc=FRONT_EN[num], inks=INKS_EN[num])
    open(os.path.join(d, f"1-arte-espalda{suf}.txt"), "w", encoding="utf-8").write(pb)
    open(os.path.join(d, f"2-arte-frente{suf}.txt"), "w", encoding="utf-8").write(pf)
    open(os.path.join(d, f"3-prenda{suf}.txt"), "w", encoding="utf-8").write(mockup_prompt(num, P))
    open(os.path.join(d, f"ARREGLOS{suf}.txt"), "w", encoding="utf-8").write(arreglos(num, P))
    print("ok", num)
