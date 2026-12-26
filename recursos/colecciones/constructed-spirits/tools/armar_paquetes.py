"""Arma paquetes-generacion/NN-nombre/{espalda,frente}/ para generar las ilustraciones con otra IA.

ChatGPT no ve imagenes dentro de un .zip: cada carpeta es UNA imagen a generar y lleva sus
referencias sueltas y numeradas (01 = referencia de estilo THE SIGNATURE), el prompt y un LEEME.
Uso (desde constructed-spirits/): python tools/armar_paquetes.py
"""
import os
import shutil

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "paquetes-generacion")
STYLE = os.path.join(ROOT, "01-the-signature", "salida", "1-arte-espalda-poster-v2.jpg")
FRONT01 = os.path.join(ROOT, "01-the-signature", "salida", "2-arte-frente.jpg")
FONT = os.path.join(HERE, "fonts", "Inter-SemiBold.ttf")

INK = {"OW": ("#F4F3EE", "OFF WHITE"), "GR": ("#737373", "GRAPHITE GRAY"), "LI": ("#ACCF4D", "ELEGANT LIME")}

STYLE_BLOCK = """IMAGE 1 is the STYLE REFERENCE ("THE SIGNATURE", the approved piece of this collection). Copy its illustration style exactly: flat-ink modernist editorial poster art; bold, simplified, recognizable objects with real volume; clear foreground, midground and background with overlapping planes; light and shadow built ONLY from flat planes of color with hard clean edges (a lit face, a mid face and a deep shadow); an elegant interplay of sweeping curves against straight architectural lines; generous negative space; calm, premium, gallery-poster mood.
Do NOT copy image 1's subject, its pen, its ribbon, its frame, its text or its green colors."""

PALETTE_BLOCK = """IMAGE 2 is the EXACT PALETTE. Use only these flat colors:
- Background #1D1D1D everywhere nothing is painted (it is the black t-shirt; deep shadows ARE this background).
{inks}"""

DTF_BLOCK = """PRINT RULES (this will be printed by DTF on a t-shirt at 30 cm wide, so it must survive printing and washing):
- Flat opaque solid colors only, hard crisp vector-like edges. NO gradients, NO airbrush, NO glow, NO soft shadows, NO halftone dots, NO grain, NO noise, NO paper texture, NO brush texture.
- Texture is only allowed as bold parallel hatching lines (each line and each gap at least as thick as 1/250 of the image width) or as clean gaps between stones/boards.
- Every line and every detail must be bold: nothing thinner than 1/220 of the image width; no hairlines; tapered tips end in a blunt cut, never a needle point; no tiny isolated dots.
- Break big solid areas with gaps, joints or shadow so no single flat shape is huge.
- NO text, letters, numbers or signatures anywhere. NO logo, NO icon mark, NO frame or border (the layout and text are added afterwards).
- No mockup, no t-shirt, no fabric, no photo realism, no 3D render look."""


def swatch(path, keys):
    W, H = 1200, 300 + 0
    img = Image.new("RGB", (W, H), "#1D1D1D")
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 24)
    cols = [("#1D1D1D", "BACKGROUND")] + [INK[k] for k in keys]
    w = W // len(cols)
    for i, (hx, name) in enumerate(cols):
        x = i * w
        d.rectangle([x + 20, 20, x + w - 20, 200], fill=hx, outline="#737373" if hx == "#1D1D1D" else None, width=3)
        d.text((x + 20, 220), name, fill="#F4F3EE", font=f)
        d.text((x + 20, 258), hx, fill="#F4F3EE", font=f)
    img.save(path)


PIECES = [
    dict(num="01", folder="01-the-signature", name="THE SIGNATURE", inks=["OW", "GR", "LI"], formato="A",
         titulo="THE SIGNATURE", frase="IDENTITY BUILT WITH INTENTION",
         roles="- #F4F3EE Off White: the lit top faces of the plinths, the lit facet of the nib, the rim of the seal.\n- #737373 Graphite: the vertical faces of the plinths, the pen body and nib shadow facet, the seal body, the two compass arcs.\n- #ACCF4D Elegant Lime: ONLY the calligraphic ribbon stroke (the single accent, about 10-15 % of the painted area).",
         scene="""Recreate IMAGE 1's own composition faithfully, re-composed for a SQUARE: a precision fountain-pen nib descends diagonally from the upper right; from its tip ONE unbroken calligraphic ribbon stroke draws a large open letter C on the left and a looped letter L in the middle (abstract, never a readable word), sweeping over three stepped monolithic stone plinths and a short wax-seal cylinder on the lower right tier; two concentric drafting compass arcs behind the nib. Keep the same depth, overlaps and elegance as image 1, only recolored to the palette.""",
         front_scene="""Redraw IMAGE 3 (the front mark of this piece) cleanly and exactly: one continuous thick looped ribbon mark like a figure eight, perfectly smooth curves and uniform stroke width, in #F4F3EE, with only its diagonal crossing segment in #ACCF4D. Centered, with empty background around it. Same proportions as image 3.""",
         front_roles="- #F4F3EE Off White: the looped ribbon.\n- #ACCF4D Elegant Lime: only the diagonal crossing segment.",
         avoid="hands, paper sheets, readable signatures or names, metallic gradients on the pen."),
    dict(num="02", folder="02-ascend", name="ASCEND", inks=["OW", "GR"], formato="A",
         titulo="ASCEND", frase="ELEVATION THROUGH DISCIPLINE",
         roles="- #F4F3EE Off White: ONLY the lit horizontal tops: stair treads, landing tops, tops of the loose blocks, the lit edge of the doorway.\n- #737373 Graphite: vertical risers, walls, the doorway jambs, block sides.\n(No third color: this piece uses only two inks.)",
         scene="""A monumental terraced stair of massive concrete platforms climbing a hillside, seen in a three-quarter view from below-left. It rises in three flights with two landings toward a tall open stone doorway at the upper right that has NO lintel and opens onto empty sky. The final steps just below the doorway are still being built: a few loose rectangular stone blocks are stacked beside the last flight and one block sits freshly placed on top. Hard light from the upper left: every lit tread is a bright horizontal band, so the eye climbs with them. A long curved retaining wall sweeps across the lower left as the counter-curve. Deep cast shadows are the black background.""",
         front_scene="""A compact emblem: three wide stone steps in three-quarter view climbing into a tall open doorway with no lintel. Lit treads in #F4F3EE, risers and jambs in #737373. Very few, bold shapes, readable at 5 cm.""",
         front_roles="- #F4F3EE Off White: the lit treads.\n- #737373 Graphite: risers and jambs.",
         avoid="people, handrails made of thin lines, windows grids, construction cranes, cityscapes, a roof over the doorway."),
    dict(num="04", folder="04-the-guardian", name="THE GUARDIAN", inks=["OW", "GR", "LI"], formato="A",
         titulo="THE GUARDIAN", frase="QUIET STRENGTH & EQUILIBRIUM",
         roles="- #F4F3EE Off White: the lit front faces of the stones and the small still flame.\n- #737373 Graphite: the chamfered side faces of the stones, the buttresses, the lamp, the plinth, the rain/wind strokes.\n- #ACCF4D Elegant Lime: ONLY the keystone (about 5-8 % of the painted area).",
         scene="""A massive round stone arch with real volume, seen in a slight three-quarter view, standing on a ground line. Seven thick chamfered voussoirs with clean joints between them; the central keystone slightly taller. Stepped stone buttresses at both feet. OUTSIDE the arch: wind and rain as bold parallel diagonal strokes coming from the upper left that stop exactly at the arch's outline. INSIDE, sheltered in the calm dark chamber: a small simple oil lamp on a low stone plinth, its flame a still, upright teardrop. Pressure outside, stillness inside. Serene and monumental.""",
         front_scene="""A compact emblem: a short round stone arch in slight three-quarter view, the keystone in #ACCF4D, the stones in #F4F3EE with #737373 side faces, and a small still teardrop flame in #F4F3EE inside the arch. Very few bold shapes, readable at 5 cm.""",
         front_roles="- #F4F3EE Off White: stone faces and the flame.\n- #737373 Graphite: stone side faces.\n- #ACCF4D Elegant Lime: the keystone only.",
         avoid="crosses, churches, tombstones, shields, swords, lions, armor, aggressive shapes, people."),
    dict(num="09", folder="09-kindred", name="KINDRED", inks=["OW", "GR", "LI"], formato="B",
         titulo="KINDRED", frase="NO ONE IS BUILT ALONE",
         roles="- #F4F3EE Off White: the left half of the disc and the lit tops of both plinths.\n- #737373 Graphite: the right half of the disc, the plinth faces, and the merged circular shadow drawn as bold diagonal hatching.\n- #ACCF4D Elegant Lime: ONLY the stepped cut faces of the two halves (the bond).",
         scene="""Gallery still life with generous empty space. One thick carved stone disc (a token) has been split by a straight STEPPED cut with three right-angle steps (never an S-curve, no dots: it must not look like a yin-yang or a broken heart). The two halves stand upright on two low rectangular plinths of different heights, slightly apart, their stepped cut edges facing each other and showing their thickness. Hard light from the front-left: on the back wall behind them, the two cast shadows overlap and merge into ONE complete circle, rendered as bold parallel diagonal hatching. Neither half is whole; together their shadow is.""",
         front_scene="""A compact emblem: ONE half of the thick stone disc standing in three-quarter view, showing its stepped cut face in #ACCF4D. Make TWO separate images if asked twice: version A with the half in #F4F3EE, version B with the half in #737373. Readable at 5 cm.""",
         front_roles="- #F4F3EE Off White (version A) or #737373 Graphite (version B): the half disc.\n- #ACCF4D Elegant Lime: its stepped cut face.",
         avoid="yin-yang, hearts, puzzle pieces, hands, faces, chains, rings."),
    dict(num="10", folder="10-signal", name="SIGNAL", inks=["OW", "GR", "LI"], formato="A",
         titulo="SIGNAL", frase="ONE CLEAR CHOICE",
         roles="- #F4F3EE Off White: the lit top and side edges of the cabinet and of the drawers, the stool top.\n- #737373 Graphite: all identical drawer fronts and the cabinet body.\n- #ACCF4D Elegant Lime: ONLY the one pulled-out drawer's front (about 3-6 % of the painted area).",
         scene="""Still life of a tall archive cabinet made of many identical small drawers in a 6 by 7 grid, seen in three-quarter perspective with strong side light from the left. All drawers are closed and identical except ONE, placed off-center, which is pulled out toward the viewer; it casts a long clean shadow across the drawers below. A simple round stool stands at the foot of the cabinet as the curved counterpoint. Calm, precise, Swiss-grid order broken by a single choice.""",
         front_scene="""A compact emblem: a small block of 3 by 3 identical drawers in three-quarter view, the centre drawer pulled out in #ACCF4D, the others in #737373 with #F4F3EE lit edges. Very few bold shapes, readable at 5 cm.""",
         front_roles="- #F4F3EE Off White: lit edges.\n- #737373 Graphite: drawer fronts.\n- #ACCF4D Elegant Lime: the pulled-out drawer.",
         avoid="labels with writing, handles drawn as thin lines, papers flying, people, office clutter, barcodes."),
    dict(num="11", folder="11-leap", name="LEAP", inks=["OW", "GR"], formato="C",
         titulo="LEAP", frase="BEFORE YOU FEEL READY",
         roles="- #F4F3EE Off White: the leaping figure and the lit tops of the two platforms.\n- #737373 Graphite: the vertical faces of the platforms and a few long horizontal lines of the distant city far below.\n(No third color: this piece uses only two inks.)",
         scene="""Two massive brutalist concrete platforms (rooftop edges) separated by a wide empty gap high above a city that is only suggested far below by a few long horizontal lines. A single human figure, drawn as a simple flat silhouette with NO face and no details, is caught in mid-leap over the gap, body stretched, arms reaching forward, already past the middle. The landing platform is lower and to the right, making one long diagonal of motion from lower-left to upper-right. Lots of empty dark air around the figure. The scene runs to the edges of the square.""",
         front_scene="""A compact emblem: the same flat silhouette figure in mid-leap in #F4F3EE above a short horizontal ground line in #737373 that is broken by a gap under the figure. Very few bold shapes, readable at 5 cm.""",
         front_roles="- #F4F3EE Off White: the figure.\n- #737373 Graphite: the broken ground line.",
         avoid="facial features, superhero poses, capes, motion blur, speed lines, parachutes, cliffs with sea, sunsets."),
]


def write_pkg(P, part):
    d = os.path.join(OUT, f"{P['num']}-{P['folder'].split('-', 1)[1]}", part)
    os.makedirs(d, exist_ok=True)
    shutil.copy(STYLE, os.path.join(d, "01-referencia-estilo-THE-SIGNATURE.jpg"))
    swatch(os.path.join(d, "02-paleta.png"), P["inks"])
    imgs = ["01-referencia-estilo-THE-SIGNATURE.jpg", "02-paleta.png"]
    extra = ""
    if P["num"] == "01" and part == "frente":
        shutil.copy(FRONT01, os.path.join(d, "03-frente-actual.jpg"))
        imgs.append("03-frente-actual.jpg")
        extra = "\nIMAGE 3 is the current front mark of this piece, to be redrawn cleanly."
    inks = "\n".join(f"- {INK[k][0]} {INK[k][1].title()}" for k in P["inks"])
    scene = P["scene"] if part == "espalda" else P["front_scene"]
    roles = P["roles"] if part == "espalda" else P["front_roles"]
    what = ("the BACK illustration (the main artwork of the t-shirt)" if part == "espalda"
            else "the FRONT emblem (small chest/cap mark of the same piece; centered on the background with empty space around)")
    gpt = f"""{STYLE_BLOCK}

{PALETTE_BLOCK.format(inks=inks)}{extra}

TASK: create {what} for piece {P['num']} / 12 "{P['name']}" of the collection CONSTRUCTED SPIRITS.
Format: ONE square image, 1:1, 1024 x 1024 (or larger), no border.

SCENE:
{scene}

COLOR ROLES:
{roles}

{DTF_BLOCK}

AVOID: {P['avoid']}

Before answering, check: only the listed colors on a #1D1D1D background; no text at all; bold lines; flat hard-edged shapes; it looks like the same artist as image 1."""
    recraft = f"""RECRAFT · estilo "Vector art" (o "Digital illustration > flat"), 1:1, exporta SVG.
Sube como referencia de estilo la imagen 01-referencia-estilo-THE-SIGNATURE.jpg (Style > Image reference).
Fija la paleta en Recraft con exactamente: #1D1D1D (fondo){''.join(', ' + INK[k][0] for k in P['inks'])}.

Prompt (en inglés):
Flat-ink modernist editorial poster illustration in the exact style of the reference image, {what}.
{scene}
Color roles: {roles.replace(chr(10), ' ')}
Solid #1D1D1D background. Flat opaque colors, hard vector edges, bold lines only, no gradients, no halftone, no texture, no text, no letters, no logo, no border.
Avoid: {P['avoid']}
"""
    sin_lima = " --sin-lima" if "LI" not in P["inks"] else ""
    if part == "espalda":
        cmd = (f'python tools/preparar_dtf.py espalda --num {P["num"]} --img {P["folder"]}/salida/generado/espalda.png '
               f'--titulo "{P["titulo"]}" --frase "{P["frase"]}" --formato {P["formato"]}{sin_lima}')
    else:
        cmd = f'python tools/preparar_dtf.py frente --num {P["num"]} --img {P["folder"]}/salida/generado/frente.png{sin_lima}'
    leeme = f"""PAQUETE DE GENERACIÓN · {P['num']} / 12 · {P['name']} · {part.upper()}
Una carpeta = una imagen a generar. ChatGPT no ve imágenes dentro de un .zip: sube las imágenes SUELTAS, en este orden:
{chr(10).join(f'  {i + 1}. {n}' for i, n in enumerate(imgs))}

OPCIÓN A · ChatGPT (GPT-image):
  1. Chat nuevo. Adjunta las imágenes en el orden de arriba.
  2. Pega el texto completo de PROMPT-ChatGPT.txt.
  3. Si sale texto, marco o degradado, pide: "Same image, remove all text/border/gradients, keep only the listed flat colors".
  4. Descarga el PNG más grande que ofrezca.

OPCIÓN B · Recraft (mejor si quieres SVG): sigue PROMPT-Recraft.txt.

DESPUÉS:
  5. Guarda la imagen como  {P['folder']}/salida/generado/{part}.png  (o .svg exportado a PNG de 2048 px).
  6. Prepárala para DTF (desde constructed-spirits/):
     {cmd}
  7. Revisa en {P['folder']}/salida/dtf/ las vistas previas oscura y clara, y el qa-{part}.json (semitransparentes = 0; lima ≤ 15 %).
  8. El texto (CONSTRUCTED SPIRITS, {P['num']} / 12, {P['titulo']}, {P['frase']}) lo pone la herramienta. La IA no lo escribe.
Reglas DTF: ../../../GUIA-DTF.md · Dirección artística: ../../../ETAPA-3-DIRECCION-ARTISTICA.md
"""
    for name, txt in (("PROMPT-ChatGPT.txt", gpt), ("PROMPT-Recraft.txt", recraft), ("LEEME.txt", leeme)):
        open(os.path.join(d, name), "w", encoding="utf-8").write(txt)
    return d


if __name__ == "__main__":
    for P in PIECES:
        for part in ("espalda", "frente"):
            print(write_pkg(P, part))
