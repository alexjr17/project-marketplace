import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INK = {
    "M": "tangerine (#F07A2B)",
    "V": "electric violet (#7A5CFF)",
    "A": "sun yellow (#F6C445)",
    "T": "space teal (#2EC4B6)",
}
INK_ES = {"M": "mandarina", "V": "violeta eléctrico", "A": "amarillo sol", "T": "teal espacial"}
FAM = {
    "A": "a big bold rounded retro 1970s display font with a solid offset drop shadow in the second accent color",
    "B": "bold wide extended geometric capitals (technical, like old transit signage or a space-age control panel)",
    "C": "a heavy, soft, rounded 1970s serif typeface (warm and chunky like a vintage book cover)",
    "D": "bold stencil capitals (like cargo markings painted on a machine)",
}
FAM_ES = {"A": "A, redondeada retro", "B": "B, extendida técnica", "C": "C, serif suave de los 70", "D": "D, stencil"}

SIL = (
    "SILHOUETTE RULES FOR THE BACK DESIGN (very important: it is printed by direct-to-film on t-shirts, sweaters and hoodies, so nothing can look cut): "
    "the back design is ONE complete, closed, freestanding silhouette floating on the black background, like a die-cut sticker. "
    "Every element is fully drawn to its own natural end: clouds, smoke and steam close in round curls; any ground ends as a small rounded island with its own drawn bottom edge; "
    "water ends in curled wave tips; houses, roofs and objects are complete, with their side walls and ends drawn. "
    "No element is cut by a straight line, no element touches or is clipped by an invisible box, no flat horizontal cut at the bottom and no straight vertical cut at the sides. "
    "The outer contour of the back design is organic and rounded, with generous black space all around it."
)

def build(p):
    a1, a2 = p["inks"]
    inks = f"cream (#F4EEDF), {INK[a1]} and {INK[a2]}"
    head = (
        f"{p['nn']} {p['name']} · NO GRAVITY · {p['ver']} DIRECTO · ESPALDA + PECHO EN UNA SOLA IMAGEN · ElevenLabs Image & Video · GPT Image 2.6 Sunburst (el mismo de la 01) · 16:9 · 2K · High · 1 imagen\n"
        "REFERENCIA DE TÉCNICA: adjuntar UN piloto ya generado por el dueño, el más limpio y sin cortes (recomendado: 10 TINTO). Sirve solo para la técnica (línea, sombreado tallado, acabado); la frase final del prompt impide copiar su escena. Nunca adjuntar 03 FROM HERE v2 (la nube de la espalda sale cortada) ni nada de la Collection 01.\n"
        f"Protagonista: {p['prot_es']} · Encuadre: {p['frame_es']} · Tipografía: {FAM_ES[p['fam']]} · Tintas: crema + {INK_ES[a1]} + {INK_ES[a2]}.\n"
        f"Relación texto-imagen: {p['rel_es']}\n"
        f"Pecho: {p['chest_es']}\n"
        "Tras generar: recortar por la franja negra central. Revisar que en la espalda nada termine en un corte recto (nubes, suelo, techos, agua).\n"
        "---\n"
    )
    body = f"""Wide 16:9 canvas, pure flat black background (#000000), containing TWO separate print designs side by side for the same black oversize t-shirt, sweater and hoodie, designed for direct-to-film printing. Style: a 1970s science-fiction paperback cover illustration: flat shapes, bold confident cream outlines and volume shaded with solid parallel carved lines like a woodcut, never with dots. {p['tone']} Only three flat ink colors on black: {inks}.

LEFT SIDE, the BACK design (left 60 percent of the canvas, almost full height, {p['comp']}):
THE STORY (it must make physical sense): {p['story']}
TYPOGRAPHY of the back (spell exactly, only these two texts):
1. {p['title_pos']} the title "{p['title']}" in {FAM[p['fam']]}, {p['title_color']}{p['title_extra']}
2. {p['sub_pos']} one line of small bold monospaced capitals, cream: "{p['sub']}".
{p['who_label']}: {p['who']}
THE SCENE: {p['scene']}
THE ACCENT: {p['accent']}

{SIL}

RIGHT SIDE, the CHEST design: a small simple emblem about one third of the width of the back design, centered vertically in the right part of the canvas:
1. {p['chest1']}
2. {p['chest2']}
Nothing else. Flat solid shapes only, bold enough to print at 9 cm wide: no thin lines, no tiny details.

RENDERING (both designs): flat poster illustration, crisp solid edges everywhere, open composition with no frame, no box and no rectangle behind the scene, so the black shirt shows all around it and the print breathes.

SEPARATION: a wide empty pure black gap of at least 10 percent of the canvas width between the two designs; nothing crosses from one to the other, no divider line, no frame. Each design keeps at least 6 percent black margin from the canvas edges.

TEXT RULES: spell every word exactly as written, crisp and legible; no other words, letters or numbers anywhere{p['text_extra']}.
DTF PRINT RULES: exactly three flat ink colors on black; no halftone dots, no gradients, no airbrush, no glow, no blur, no gray, no fine speckle, star dust or haze; every line bold (never hairline), every star and small detail at least as big as a fingernail at print size; no solid area larger than a palm without a cut or line.
DO NOT INCLUDE: in the back design, cropped elements, straight cut edges, a scene clipped by an invisible box or rectangular vignette, a flat horizontal bottom cut, elements touching the edge of the design area; {p['no']}the words "COLLECTION" or any series numbers; logos, brand names, flags, NASA or any real space agency insignia; marble statues; manga or anime; graffiti or paint drips; skulls; mockups, t-shirts, people wearing clothes; frames, rectangles or panels; photographic or 3D render look.
{p.get('ref_line', REF)}"""
    return head + body

REF = "\nIf a reference image is attached: match only its illustration technique, line work and finish; use exactly these three colors and create this new design; do not copy its subject, characters or composition.\n"

P = []

P.append(dict(nn="01", slug="let-it-float", ver="v1", name="LET IT FLOAT", inks="MV", fam="A",
  prot_es="una mano abierta", frame_es="vertical ascendente", rel_es="el título sube en diagonal junto con los objetos que flotan.",
  chest_es="la mano abierta con un yunque-planeta flotando encima · LET IT FLOAT.",
  tone="Light, liberating and a little funny.", comp="vertical composition rising from bottom to top",
  story="an open hand rises from a small round cloud at the bottom of the design (the cloud closes the wrist completely, no arm is shown). The fingers have just opened, and the heavy things the hand was holding float upward and away: an old iron anvil, a short chain and a brick. As they rise they slowly turn into small planets: the lowest one is still a clear anvil, the middle one is a chain ring becoming a ringed planet, the highest one is a brick becoming a round cratered moon. A few four-pointed stars around them. What weighs you down down there floats up here.",
  title_pos="Along the rising diagonal of the floating objects,", title="LET IT FLOAT", title_color="cream", title_extra=", on one line slanted upward, the drop shadow in electric violet.",
  sub_pos="At the bottom, centered under the cloud,", sub="WHAT WEIGHS DOWN THERE FLOATS UP HERE",
  who_label="THE HAND", who="a single gender-neutral open hand in cream with violet carved shading, relaxed and open, no ring, no nail polish, no tattoos.",
  scene="the cloud in cream with carved shading, closed in round curls on every side; the anvil, chain and brick in cream and tangerine, turning into tangerine and violet planets.",
  accent="the anvil-planet in tangerine, the most visible of the floating objects.",
  chest1="The open hand rising from a small round cloud, with one tangerine anvil-planet floating just above the palm.",
  chest2='Under it, "LET IT FLOAT" in the same rounded retro font, cream.',
  text_extra="", no="arms, bodies or faces; astronauts; "))

P.append(dict(nn="02", slug="space-siesta", ver="v1", name="SPACE SIESTA", inks="VA", fam="C",
  prot_es="la Luna en persona", frame_es="panorámica horizontal", rel_es="el título cuelga bajo la curva de la hamaca.",
  chest_es="la luna dormida en su hamaca · DO NOT DISTURB.",
  tone="Sleepy, cozy and funny.", comp="composition centered on a wide hammock, with empty black above and below",
  story="a large crescent moon with a calm sleeping face (closed eyes, small content smile) lies curled inside a woven hammock. The hammock hangs between two big four-pointed stars, its two ropes tied around the star points, sagging under the weight of the moon. Three tiny cream stars float out of the moon's mouth like a soft snore. One tip of the crescent hangs lazily over the edge of the hammock.",
  title_pos="Under the hammock, following its curve,", title="SPACE SIESTA", title_color="cream", title_extra=", on one line.",
  sub_pos="Under the title, centered,", sub="DO NOT DISTURB",
  who_label="THE MOON", who="an original crescent moon character in sun yellow with violet carved shading, a simple peaceful face, no gender, no human body.",
  scene="the hammock in cream with bold woven stripes in violet, complete with both ends and ropes; the two stars in cream with carved facets.",
  accent="the sleeping yellow moon.",
  chest1="The yellow crescent moon asleep in a small cream hammock hanging between two cream stars.",
  chest2='Under it, "DO NOT DISTURB" in the same heavy soft 1970s serif, cream.',
  text_extra=" (no letter Z)", no="astronauts; people; beds or pillows; "))

P.append(dict(nn="03", slug="from-here", ver="v3", name="FROM HERE", inks="VA", fam="D",
  prot_es="un cohete retro y un pueblo caribeño", frame_es="vertical alto, de abajo arriba", rel_es="el título va pintado en vertical en el costado del cohete; la frase va bajo la isla del pueblo.",
  chest_es="igual que la v2 (el dueño lo aprueba): el cohete pequeño despegando de un techo de zinc · FROM HERE.",
  tone="Proud, hopeful and epic.", comp="tall vertical composition",
  story="at night, a tall retro rocket (pointed nose, round portholes, three fins) lifts off straight up from the backyard of a small Caribbean town. The whole town sits on ONE small rounded island of ground with its own curved drawn bottom edge: three complete one-story houses (each with both side walls, a door, lit windows and a full corrugated zinc roof whose ends are drawn), two coconut palms and a clothesline. The rocket rises from behind the middle house. The exhaust is a billowing cloud made of large rounded carved puffs that spreads a little over the roofs and CLOSES on both sides in round curls, staying fully inside the design; a solid yellow flame comes out of the engine between the rocket and the cloud. The rocket climbs toward a few large four-pointed stars at the top. Leaving home with home behind you.",
  title_pos="Painted VERTICALLY along the side of the rocket body, reading from bottom to top,", title="FROM HERE", title_color="cream", title_extra=".",
  sub_pos="At the bottom, centered under the island,", sub="TO EVERYWHERE",
  who_label="THE MACHINE", who="the rocket body in electric violet with cream carved shading, cream fins and nose, yellow porthole windows.",
  scene="the houses in cream line work with violet carved shading on the walls and lit yellow windows; the zinc roofs drawn with bold parallel ridges and finished ends; the palms in cream; the exhaust cloud in cream with carved shading, every puff rounded and closed; the island of ground in violet with a cream carved edge, rounded at the bottom.",
  accent="the yellow engine flame and the lit windows of the houses.",
  chest1="A small violet retro rocket lifting off from a single cream zinc roof, with a short yellow flame and two rounded cream exhaust puffs.",
  chest2='Under it, "FROM HERE" in bold cream stencil capitals on one line.',
  text_extra=" (no numbers on the rocket)", no="astronauts; people; churches or real landmarks; "))

P.append(dict(nn="04", slug="floating-town", ver="v1", name="FLOATING TOWN", inks="VT", fam="B",
  prot_es="una ciudad sobre una roca flotante", frame_es="plano general centrado", rel_es="el título va en una cinta curva bajo la isla, como una pancarta.",
  chest_es="la isla flotante pequeña con sus casitas · FLOATING TOWN.",
  tone="Wondrous, hopeful and detailed.", comp="centered composition",
  story="a whole little town is built on top of a floating island of rock drifting in space. The island is a complete upside-down cone of rock with a rounded bottom tip and carved layers. On top: small houses of different heights, a water tank on stilts, a palm tree, a footbridge and a tiny park, all complete. Two waterfalls pour from the edges of the island and fall down, ending in round curled splashes in mid-air (they do not touch anything). A few small rocks with one house each orbit around the main island, connected to it by rope bridges. We build the world we want to live in.",
  title_pos="On a curved ribbon banner that wraps under the island, with both ribbon ends folded and drawn complete,", title="FLOATING TOWN", title_color="cream on the teal ribbon", title_extra=".",
  sub_pos="Under the ribbon, centered,", sub="BUILD YOUR OWN WORLD",
  who_label="THE TOWN", who="houses in cream with violet carved shading and teal doors and windows; no people visible.",
  scene="the rock island in violet with cream carved layers; the waterfalls in teal with cream carved highlights, ending in round curls; the orbiting mini rocks complete and rounded.",
  accent="the teal waterfalls and the teal ribbon.",
  chest1="A small complete floating rock island with three cream houses and one palm on top, and one teal waterfall ending in a round curl.",
  chest2='Under it, "FLOATING TOWN" in the same wide extended capitals, cream.',
  text_extra="", no="astronauts; people; spaceships; "))

P.append(dict(nn="05", slug="the-visitor", ver="v3", name="THE VISITOR", inks="TA", fam="B",
  prot_es="un alien pequeño", frame_es="escena de calle, sobre una islita de andén", rel_es="el título es el letrero de la parada de bus.",
  chest_es="igual que la v2: el letrero de la parada con el platillo pequeño encima · THE VISITOR.",
  tone="Funny and tender.", comp="vertical composition",
  story="late at night, a small friendly alien waits at a bus stop. The whole scene stands on ONE small rounded island of sidewalk with a curb, drawn complete with its own curved bottom edge (the street does not continue beyond it). The alien stands on the curb holding a little old suitcase with both hands, looking down the street hopefully. Behind the alien, its round flying saucer is parked badly on the sidewalk island, tilted with one side on the curb, like a car parked wrong. A single street lamp next to the bus stop pours a solid cone of yellow light down onto the alien; the cone ends exactly on the sidewalk island. A few large four-pointed stars above. The bus stop is a simple metal pole with a sign at the top.",
  title_pos="On the bus stop sign,", title="THE VISITOR", title_color="cream on a solid teal sign plate", title_extra=', on two lines ("THE" small above "VISITOR" large).',
  sub_pos="At the bottom, centered under the sidewalk island,", sub="NOT FROM AROUND HERE",
  who_label="THE CHARACTER", who="an original small alien, round soft body in teal with cream carved shading, three short antennae with round tips, one big friendly eye, short legs, wearing an oversized cream raincoat that is too long for it; cute and a little lost, not scary, no human face, no gender.",
  scene="the sidewalk island and curb in cream lines with carved shading and a rounded bottom edge; the saucer in teal with cream rim and small yellow portholes; the lamp post in cream; the light cone in solid yellow with the alien's shadow cut out of it in black.",
  accent="the cone of yellow lamp light and the saucer portholes.",
  chest1='The bus stop sign on its short pole, teal plate with "THE VISITOR" in cream wide extended capitals.',
  chest2="A tiny teal flying saucer hovering just above the sign, with yellow portholes.",
  text_extra=" (no bus numbers, no street names)", no="astronauts, space suits or helmets; humans; existing movie or cartoon aliens; "))

P.append(dict(nn="06", slug="long-distance", ver="v2", name="LONG DISTANCE", inks="VT", fam="C",
  prot_es="dos planetas diminutos, cada uno con una sola casita", frame_es="diagonal amplia de planeta a planeta", rel_es="el título cuelga bajo la curva de la guirnalda, en el vacío entre los dos planetas.",
  chest_es="los dos planetitas con su casa unidos por un tramo corto de guirnalda con 3 bombillos · LONG DISTANCE.",
  tone="Tender, warm and hopeful.", comp="wide diagonal composition from the upper left to the lower right",
  story="two tiny round planets float far apart in space: one at the upper left, one at the lower right. On top of each planet stands one small complete house (both side walls, a door, a pitched roof with both ends drawn and one lit window), the two houses facing each other across the void. From the roof of one house to the roof of the other hangs one long string of festive light bulbs, like the bulb garlands hung between houses at a town party: the cable sags in one long smooth curve across the empty space between the planets, and every round bulb on it is lit. Both lit windows and all the bulbs glow in the same color, so the light reaches both ends: two homes, two worlds, one connection. A few four-pointed stars around.",
  title_pos="Hanging under the lowest part of the garland curve, in the space between the two planets,", title="LONG DISTANCE", title_color="cream", title_extra=", on one line gently curved like the garland.",
  sub_pos="At the bottom, centered under the lower planet,", sub="STILL CONNECTED",
  who_label="THE HOMES", who="two small houses in cream with violet carved shading, simple and complete, each with one teal lit window; no people visible.",
  scene="the two planets in electric violet with bold cream carved craters and rings of shading, each one a complete closed circle; the garland cable as one continuous bold cream line clearly thicker than a hairline, fixed to both roofs; the stars in cream.",
  accent="the round light bulbs on the garland and the two lit windows, all in solid space teal, each bulb at least as big as a fingernail at print size.",
  chest1="Two tiny violet planets side by side, each with one small cream house with a teal lit window, joined by a short sagging cream garland with three solid teal bulbs.",
  chest2='Under it, "LONG DISTANCE" in the same heavy soft 1970s serif, cream.',
  text_extra="", no="astronauts; people or silhouettes; tin cans or telephones; hearts; the Earth or the Moon; city skylines; "))

P.append(dict(nn="07", slug="golazo", ver="v1", name="GOLAZO", inks="MT", fam="A",
  prot_es="un guayo retro y un planeta", frame_es="primer plano del guayo como personaje (sin pierna)", rel_es="el planeta-balón atraviesa y rompe la última O del título.",
  chest_es="el planeta-balón en vuelo con estelas · GOLAZO.",
  tone="Energetic, loud and funny.", comp="dynamic diagonal composition",
  story="a big retro football boot, drawn on its own like a living object (no leg, no person inside), has just struck a volley: it is tilted up at the end of the kick, laces flying. The 'ball' is a small round planet with a ring; it has just left the boot and flies up and to the right on a clear diagonal, with three bold solid motion trails behind it, and smashes THROUGH the last letter 'O' of the title, breaking it open, with a few closed cream fragments flying away in the direction of the shot. A small rounded cloud of moon dust, closed in round curls, puffs out under the boot. A goal from another planet.",
  title_pos="In the upper part of the design,", title="GOLAZO", title_color="cream", title_extra=", on one line, the drop shadow in space teal; the final 'O' is broken open by the flying planet-ball.",
  sub_pos="At the bottom, centered under the boot,", sub="FROM ANOTHER PLANET",
  who_label="THE OBJECT", who="a classic 1970s leather football boot with studs, cream with teal carved shading and plain tangerine side panels; an original design with no brand stripes or logos.",
  scene="the moon dust cloud in cream with carved shading, rounded and closed; a few cream four-pointed stars.",
  accent="the planet-ball, solid tangerine with a cream ring and teal carved shading, the brightest shape in the design; it must not look like any real football or club badge.",
  chest1="The tangerine ringed planet-ball flying diagonally up to the right with three bold cream motion trails.",
  chest2='Under it, "GOLAZO" in the same rounded retro font, cream, with teal drop shadow.',
  text_extra="", no="legs, people or astronauts; goal posts or nets; club crests; sportswear brand stripes or logos; "))

P.append(dict(nn="08", slug="star-fisher", ver="v1", name="STAR FISHER", inks="TA", fam="C",
  prot_es="un pescador en cayuco, en silueta unisex con sombrero", frame_es="mar bajo y cielo enorme", rel_es="el título se refleja en el agua bajo el cayuco.",
  chest_es="el cayuco con la atarraya llena de estrellas · STAR FISHER.",
  tone="Calm, poetic and hopeful.", comp="vertical composition with a low sea and a huge sky",
  story="at night on a calm sea, a fisher stands in a small wooden canoe (a Caribbean 'cayuco') and throws a round cast net (an 'atarraya') UP into the sky instead of into the water. The net opens like a big circle in the sky and is catching several yellow stars, which hang in its mesh. The sea is a single rounded pool of water around the canoe, drawn complete, ending on every side in curled wave tips, so the water does not continue to any edge. Dreams are caught with patience.",
  title_pos="Reflected in the water under the canoe,", title="STAR FISHER", title_color="cream", title_extra=", on one line, as a clean flat reflection that reads normally (not upside down).",
  sub_pos="At the bottom, centered under the pool of water,", sub="CATCH YOUR OWN STAR",
  who_label="THE FIGURE", who="a gender-neutral fisher seen in silhouette from the side, wide straw hat, loose shirt and rolled-up pants, arms raised after the throw; no face details, no body shape that defines a gender.",
  scene="the canoe in cream with teal carved shading, complete; the net in bold cream lines (thick, never hairline) with a wide mesh; the water in teal with cream carved wave lines, ending in curls.",
  accent="the yellow stars caught in the net.",
  chest1="The small cream canoe on a round curl of teal water, with the cast net above it holding three yellow stars.",
  chest2='Under it, "STAR FISHER" in the same heavy soft 1970s serif, cream.',
  text_extra="", no="astronauts; fish; boats with motors; a horizon line that runs to the edges; "))

P.append(dict(nn="09", slug="ride-the-ring", ver="v1", name="RIDE THE RING", inks="MA", fam="A",
  prot_es="un robot de lata", frame_es="circular", rel_es="el título sigue la curva del anillo del planeta.",
  chest_es="el robot en su tabla con la curita · RIDE THE RING.",
  tone="Playful, stubborn and fun.", comp="circular composition around a ringed planet",
  story="a small vintage tin toy robot rides a skateboard along the ring of a big ringed planet, crouched low in the curve with arms out for balance. One of its tin knees has a cream band-aid on it, and there is a small dent on its head: it has fallen before and got back up. Behind it, along the ring, two short closed skid marks show where it slid. The planet and its ring are drawn complete and closed, floating in black.",
  title_pos="Following the outer curve of the ring, along its top,", title="RIDE THE RING", title_color="cream", title_extra=", the drop shadow in sun yellow.",
  sub_pos="At the bottom, centered under the planet,", sub="FALL. GET UP. RIDE.",
  who_label="THE CHARACTER", who="an original vintage wind-up tin robot (boxy head, round eyes as simple circles, antenna, wind-up key on its back) in cream with tangerine carved shading; cute and determined, no gender.",
  scene="the planet in tangerine with cream carved bands, complete; the ring in sun yellow with cream edges; the skateboard in yellow with cream wheels.",
  accent="the yellow ring and the skateboard.",
  chest1="The little tin robot on its skateboard, with the cream band-aid on its knee, on a short curved piece of yellow ring.",
  chest2='Under it, "RIDE THE RING" in the same rounded retro font, cream, with yellow drop shadow.',
  text_extra="", no="astronauts; people; existing toy or movie robots; "))

P.append(dict(nn="10", slug="tinto", ver="v3", name="TINTO", inks="MV", fam="C",
  prot_es="un pocillo de café", frame_es="bodegón centrado", rel_es="el título sigue la elipse del plato; el vapor es la galaxia.",
  chest_es="igual que la v2: el pocillo con una espiral pequeña de vapor · TINTO.",
  tone="Warm, cozy and dreamy.", comp="vertical composition",
  story="a still life. A classic small enamel coffee cup (a Colombian 'pocillo') sits on its saucer in the lower part of the design, filled with hot black coffee; the cup and saucer are complete and float on black, with no table. From the coffee, the steam rises in three thick ribbons that twist together and open, in the upper half of the design, into a large spiral galaxy whose outer arms close in round curls: inside the spiral float a few small round planets, one ringed planet and several four-pointed stars. The steam ribbons connect the cup to the spiral without any break. A tiny crescent moon rests on the rim of the saucer like a sugar cube.",
  title_pos="Under the saucer,", title="TINTO", title_color="cream", title_extra=", gently curved following the ellipse of the saucer.",
  sub_pos="Under the title, centered,", sub="FUEL FOR DREAMS",
  who_label="THE OBJECT", who="the cup and saucer in cream with violet carved shading and a tangerine band around the rim of the cup; the coffee surface as a black ellipse with one cream highlight.",
  scene="the steam ribbons in cream with carved line shading; the galaxy spiral arms in solid electric violet with cream carved edges, every arm ending in a closed curl; the planets in tangerine and violet; the stars cream.",
  accent="the tangerine band of the cup and the largest tangerine planet at the center of the galaxy.",
  chest1="The same pocillo on its saucer, seen from the side, with a single small cream steam ribbon that curls into a tiny violet spiral with one tangerine dot-planet.",
  chest2='Under it, "TINTO" in the same heavy soft 1970s serif, cream.',
  text_extra="", no="astronauts; people or hands; table, kitchen or background scenery; coffee brand logos or mascots; "))

P.append(dict(nn="11", slug="made-it-work", ver="v1", name="MADE IT WORK", inks="MT", fam="B",
  prot_es="un satélite remendado", frame_es="lámina técnica despiezada, sin cotas", rel_es="el título va como encabezado de lámina técnica y la frase como pie.",
  chest_es="el satélite con la cinta en X · MADE IT WORK.",
  tone="Clever, proud and funny.", comp="centered composition like a technical plate",
  story="an old satellite floats in space, clearly repaired by hand: one solar panel is held on with big X-shaped strips of duct tape, an antenna is fixed with twisted wire, and a plastic flip-flop sandal is tied to one side as a counterweight. Despite everything it works: three bold curved signal arcs come from its dish. The parts float slightly separated from the body like an exploded technical view, each one complete and closed, connected by short bold dashed guide lines (never hairline). Ingenuity is the best engineering.",
  title_pos="At the top, like the heading of a technical plate,", title="MADE IT WORK", title_color="cream", title_extra=", on one line.",
  sub_pos="At the bottom, centered,", sub="DUCT TAPE ENGINEERING",
  who_label="THE MACHINE", who="a 1970s-style satellite with a round body, a dish and two solar panels, in cream with teal carved shading.",
  scene="the solar panels in teal with bold cream grid lines; the duct tape strips in tangerine; the flip-flop in tangerine with cream straps; the signal arcs in cream.",
  accent="the tangerine duct tape X and the tangerine flip-flop.",
  chest1="The satellite alone, compact, with one tangerine duct tape X on its panel and two cream signal arcs.",
  chest2='Under it, "MADE IT WORK" in the same wide extended capitals, cream.',
  text_extra=" (no measurement labels, no part numbers)", no="astronauts; people; real satellite or agency names; "))

P.append(dict(nn="12", slug="windows-down", ver="v1", name="WINDOWS DOWN", inks="MA", fam="D",
  prot_es="un perro en un carro retro volador", frame_es="diagonal de velocidad, vista lateral", rel_es="el título va pintado en stencil en la puerta del carro.",
  chest_es="la cabeza del perro con casco de burbuja y las orejas al viento · WINDOWS DOWN.",
  tone="Happy, carefree and fast.", comp="dynamic diagonal composition",
  story="a rounded retro 1960s car with little fins flies between planets, tilted upward on a diagonal, its wheels folded into small yellow thruster flames. A happy dog wearing a round glass bubble helmet sticks its head out of the open window, tongue out, ears flapping back inside the helmet. Bold speed lines trail behind the car and end in closed round tips. One small ringed planet and a crescent moon pass by. Enjoy the ride while it lasts.",
  title_pos="Painted on the car door, in one line,", title="WINDOWS DOWN", title_color="cream", title_extra=".",
  sub_pos="At the bottom, centered under the car,", sub="ENJOY THE RIDE",
  who_label="THE CHARACTER", who="a friendly medium-size mixed-breed dog in cream with tangerine carved shading, big floppy ears, inside a clear round bubble helmet drawn as a bold cream outline with one highlight.",
  scene="the car in tangerine with cream carved shading and cream chrome details, complete with both ends; the thruster flames in sun yellow; the planet and moon in yellow and cream.",
  accent="the yellow thruster flames.",
  chest1="The dog's head in its round bubble helmet, ears flying back, tongue out, looking out of a short rounded tangerine window frame.",
  chest2='Under it, "WINDOWS DOWN" in bold cream stencil capitals.',
  text_extra=" (no license plate)", no="astronauts; people or drivers; real car brands or logos; "))

for p in P:
    fn = os.path.join(OUT, f"{p['nn']}-{p['slug']}-{p['ver']}-directo.txt")
    with open(fn, "w", encoding="utf-8", newline="\n") as f:
        f.write(build(p))
    print(fn)
