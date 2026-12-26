"""Utilidades comunes del kit de empaque TOCLEX (marca).

Todo es local: ReportLab dibuja los PDF en vector (logos leídos de los SVG oficiales, sin redibujar),
PyMuPDF arma las capas (OCG) y rasteriza, Chrome headless hace los renders de las vistas previas.
Unidades: milímetros. El origen de cada pieza es la esquina inferior izquierda del corte.
"""
import re, pathlib, subprocess
from reportlab.pdfgen import canvas as rlcanvas
from reportlab.pdfgen.canvas import FILL_EVEN_ODD, FILL_NON_ZERO
from reportlab.lib.colors import CMYKColor, CMYKColorSep, HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = pathlib.Path(r"D:/laragon/www/project-marketplace")
BRAND = ROOT / "web/public/brand"
OUT = ROOT / "recursos/marca/empaque"
PL = OUT / "plantillas"
OUT1 = OUT / "v1-economica"          # versión 1 · económica (EN USO)
OUT2 = OUT / "v2-caja-premium"       # versión 2 · caja troquelada a medida (no se usa todavía)
TMP = pathlib.Path(r"C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/empaque/tmp")
SCRATCH = TMP.parent
CHROME = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
TMP.mkdir(parents=True, exist_ok=True)

MM = 72 / 25.4          # puntos por mm
PT = 25.4 / 72          # mm por punto

# ---------- Tipografía (Inter, instancias estáticas sacadas de la variable con fontTools) ----------
# Inter (opsz 14) para texto e Inter Display (opsz 32) para titulares grandes.
for _fam in ("Inter", "InterDisplay"):
    for _st in ("Regular", "Medium", "SemiBold", "Bold", "ExtraBold"):
        pdfmetrics.registerFont(TTFont(f"{_fam}-{_st}", str(PL / "fonts" / f"{_fam}-{_st}.ttf")))
R, M, SB, B, XB = "Inter-Regular", "Inter-Medium", "Inter-SemiBold", "Inter-Bold", "Inter-ExtraBold"
DR, DM, DSB, DB = "InterDisplay-Regular", "InterDisplay-Medium", "InterDisplay-SemiBold", "InterDisplay-Bold"


# ---------- Paletas: impresión (CMYK / tintas directas) y pantalla (RGB exacto del brand board) ----------
class Pal:
    def __init__(self, mode="print"):
        self.mode = mode
        if mode == "rgb":
            h = HexColor
            self.CH = h("#1F1D1E")        # texto y trazos Charcoal
            self.CHF = h("#1F1D1E")       # fondos Charcoal
            self.REV = h("#F3F3EE")       # calado claro sobre oscuro (en papel: blanco del soporte)
            self.PAPER = h("#F3F3EE")     # color del papel (solo para la vista previa)
            self.GR = h("#747474")
            self.SOFT = h("#B4B4AE")      # texto secundario sobre oscuro
            self.LI = h("#ABD04C")
            self.S_CH = h("#1F1D1E")      # tintas directas de la caja
            self.S_LI = h("#ABD04C")
            self.S_CH_SOFT = h("#3A3839")
            self.LINE = h("#C9C9C2")      # líneas finas del sistema sobre claro (las del kit de redes)
            self.LINE_D = h("#4A4849")    # líneas finas sobre oscuro
            self.S_LINE = h("#C9C9C2")
            self.S_LINE_D = h("#55534F")
            self.S_GR = h("#747474")
        else:
            self.CH = CMYKColor(0, 0, 0, 1)
            self.CHF = CMYKColor(.40, .30, .30, 1)           # negro enriquecido para fondos grandes
            self.REV = CMYKColor(0, 0, 0, 0)                  # calado: se ve el soporte
            self.PAPER = None
            self.GR = CMYKColor(0, 0, 0, .65)
            self.SOFT = CMYKColor(0, 0, 0, .32)
            self.LI = CMYKColor(.35, 0, .85, 0)
            self.S_CH = CMYKColorSep(.40, .30, .30, 1, spotName="TOCLEX Charcoal")
            self.S_LI = CMYKColorSep(.35, 0, .85, 0, spotName="TOCLEX Lime")
            self.S_CH_SOFT = CMYKColorSep(.40, .30, .30, 1, spotName="TOCLEX Charcoal", density=.8)
            self.LINE = CMYKColor(0, 0, .03, .25)
            self.LINE_D = CMYKColor(0, 0, 0, .72)
            self.S_LINE = CMYKColorSep(.40, .30, .30, 1, spotName="TOCLEX Charcoal", density=.22)
            self.S_LINE_D = CMYKColorSep(.40, .30, .30, 1, spotName="TOCLEX Charcoal", density=.62)
            self.S_GR = CMYKColorSep(.40, .30, .30, 1, spotName="TOCLEX Charcoal", density=.55)


WHITE_CMYK = CMYKColor(0, 0, 0, 0)
REG = CMYKColor(1, 1, 1, 1)
CUT = CMYKColorSep(0, 1, 0, 0, spotName="CutContour")
DIE_CUT = CMYKColorSep(0, 1, 1, 0, spotName="Troquel-Corte")
DIE_FOLD = CMYKColorSep(1, 0, 0, 0, spotName="Troquel-Doblez")
NOTE = CMYKColorSep(0, .5, 1, 0, spotName="Notas-No-Imprimir")


def logo_map(P, light=False, one=None):
    if one is not None:
        return {"#1F1D1E": one, "#F3F3EE": one, "#ABD04C": one}
    if light:
        return {"#F3F3EE": P.REV, "#ABD04C": P.LI, "#1F1D1E": P.REV}
    return {"#1F1D1E": P.CH, "#ABD04C": P.LI, "#F3F3EE": P.CH}


def fill_or_paper(c, col):
    """Devuelve False si el color es 'papel' (no se imprime)."""
    if col is None:
        return False
    c.setFillColor(col)
    return True


# ---------- SVG oficiales -> trazados de ReportLab (solo M L H V Q Z absolutos, que es lo que traen) ----------
def parse_d(d):
    toks = re.findall(r"[MLHVQZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    ops, i, cmd = [], 0, None
    cx = cy = sx = sy = 0.0

    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v
    while i < len(toks):
        t = toks[i]
        if t in "MLHVQZ":
            cmd = t; i += 1
            if cmd == "Z":
                ops.append(("Z",)); cx, cy = sx, sy
                continue
        if cmd == "M":
            x, y = num(), num(); ops.append(("M", x, y)); cx, cy = sx, sy = x, y; cmd = "L"
        elif cmd == "L":
            x, y = num(), num(); ops.append(("L", x, y)); cx, cy = x, y
        elif cmd == "H":
            x = num(); ops.append(("L", x, cy)); cx = x
        elif cmd == "V":
            y = num(); ops.append(("L", cx, y)); cy = y
        elif cmd == "Q":
            qx, qy, x, y = num(), num(), num(), num()
            ops.append(("C", cx + 2 / 3 * (qx - cx), cy + 2 / 3 * (qy - cy),
                        x + 2 / 3 * (qx - x), y + 2 / 3 * (qy - y), x, y))
            cx, cy = x, y
        else:
            raise ValueError(t)
    return ops


_SVG = {}


def load_svg(name):
    if name not in _SVG:
        s = (BRAND / name).read_text(encoding="utf-8")
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
        paths = []
        for m in re.finditer(r"<path([^>]*)/>", s):
            a = m.group(1)
            fill = re.search(r'fill="([^"]+)"', a).group(1).upper()
            paths.append((fill, "evenodd" in a, parse_d(re.search(r' d="([^"]+)"', a).group(1))))
        _SVG[name] = (vb, paths)
    return _SVG[name]


def svg_size(name, w=None, h=None):
    vb, _ = load_svg(name)
    if w is not None:
        return w, w * vb[3] / vb[2]
    return h * vb[2] / vb[3], h


def draw_svg(c, name, x, y, w=None, h=None, cmap=None, one=None):
    """Dibuja el SVG con la esquina inferior izquierda en (x, y). cmap: {'#1F1D1E': color}. one: un solo color."""
    vb, paths = load_svg(name)
    w, h = svg_size(name, w, h)
    s = w / vb[2]
    c.saveState()
    c.translate(x, y + h)
    c.scale(s, -s)
    for fill, eo, ops in paths:
        col = one if one is not None else (cmap or {}).get(fill, HexColor(fill))
        if col is None:
            continue
        p = c.beginPath()
        for o in ops:
            if o[0] == "M": p.moveTo(o[1], o[2])
            elif o[0] == "L": p.lineTo(o[1], o[2])
            elif o[0] == "C": p.curveTo(*o[1:])
            else: p.close()
        c.setFillColor(col)
        c.drawPath(p, stroke=0, fill=1, fillMode=FILL_EVEN_ODD if eo else FILL_NON_ZERO)
    c.restoreState()
    return w, h


def svg_polys(name, w, x=0, y=0, steps=12):
    """Polígonos (shapely) del SVG en mm, para calcular contornos de troquel."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    vb, paths = load_svg(name)
    s = w / vb[2]
    h = vb[3] * s
    rings = []
    for _, _, ops in paths:
        cur, cx, cy = [], 0, 0
        for o in ops:
            if o[0] == "M":
                if len(cur) > 2: rings.append(cur)
                cur = [(o[1], o[2])]; cx, cy = o[1], o[2]
            elif o[0] == "L":
                cur.append((o[1], o[2])); cx, cy = o[1], o[2]
            elif o[0] == "C":
                x1, y1, x2, y2, x3, y3 = o[1:]
                for k in range(1, steps + 1):
                    t = k / steps
                    px = (1-t)**3*cx + 3*(1-t)**2*t*x1 + 3*(1-t)*t*t*x2 + t**3*x3
                    py = (1-t)**3*cy + 3*(1-t)**2*t*y1 + 3*(1-t)*t*t*y2 + t**3*y3
                    cur.append((px, py))
                cx, cy = x3, y3
            else:
                if len(cur) > 2: rings.append(cur)
                cur = []
        if len(cur) > 2: rings.append(cur)
    polys = [Polygon([(x + px * s, y + h - py * s) for px, py in r]).buffer(0) for r in rings]
    return unary_union(polys)


# ---------- Sistema gráfico (el mismo del kit de redes) ----------
def hairlines(c, xs, ys, box, col, w=.3):
    """Líneas finas que cruzan la pieza de lado a lado: la retícula del kit de redes."""
    x0, y0, x1, y1 = box
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(w * PT)
    for x in xs: c.line(x, y0, x, y1)
    for y in ys: c.line(x0, y, x1, y)
    c.restoreState()


def stripe(c, x, y, w, h, cols, vertical=True):
    """Franja de color del brand board (Charcoal, Graphite, Lime) en bandas iguales."""
    n = len(cols)
    for i, col in enumerate(cols):
        if col is None: continue
        c.setFillColor(col)
        if vertical:
            c.rect(x, y + h - (i + 1) * h / n, w, h / n + (.01 if i < n - 1 else 0), stroke=0, fill=1)
        else:
            c.rect(x + i * w / n, y, w / n + (.01 if i < n - 1 else 0), h, stroke=0, fill=1)


# ---------- Texto ----------
def tw(s, font, pt, track=0.0):
    size = pt * PT
    return pdfmetrics.stringWidth(s, font, size) + track * size * max(len(s) - 1, 0)


def text(c, s, x, y, font, pt, color, track=0.0, align="left"):
    """track en em (0.2 = 20 % del cuerpo). Devuelve el ancho."""
    if color is None:
        return 0
    size = pt * PT
    w = tw(s, font, pt, track)
    if align == "center": x -= w / 2
    elif align == "right": x -= w
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setCharSpace(track * size)
    t.setFillColor(color)
    t.textOut(s)
    c.drawText(t)
    return w


def wrap(s, font, pt, width):
    from reportlab.lib.utils import simpleSplit
    return simpleSplit(s, font, pt * PT, width)


# ---------- Documentos con sangrado ----------
class Doc:
    """PDF con página = corte + sangrado + margen de marcas. Origen = esquina inferior izquierda del corte."""

    def __init__(self, path, w, h, bleed=3.0, slug=10.0, title="", marks=True, info=""):
        self.path, self.w, self.h, self.bleed, self.slug = pathlib.Path(path), w, h, bleed, slug
        self.off = bleed + slug
        self.marks, self.info, self.pages = marks, info, 0
        self.PW, self.PH = w + 2 * self.off, h + 2 * self.off
        self.c = rlcanvas.Canvas(str(self.path), pagesize=(self.PW * MM, self.PH * MM), initialFontName="Inter-Regular")
        self.c.setTitle(title or self.path.stem)
        self.c.setAuthor("TOCLEX")
        self.c.setSubject("Kit de empaque TOCLEX - archivo para imprenta")
        self.c.setCreator("recursos/marca/empaque/plantillas (ReportLab)")
        self._begin()

    def _begin(self):
        self.c.setFont(R, 8)
        self.c.scale(MM, MM)
        self.c.translate(self.off, self.off)

    def clip_bleed(self):
        b = self.bleed
        p = self.c.beginPath(); p.rect(-b, -b, self.w + 2 * b, self.h + 2 * b)
        self.c.clipPath(p, stroke=0, fill=0)

    def flood(self, col):
        b = self.bleed
        if col is None: return
        self.c.setFillColor(col)
        self.c.rect(-b, -b, self.w + 2 * b, self.h + 2 * b, stroke=0, fill=1)

    def finish_page(self, label=""):
        c = self.c
        if self.marks:
            c.saveState()
            c.setStrokeColor(REG); c.setLineWidth(.25 * PT)
            b, s, w, h = self.bleed, self.slug, self.w, self.h
            for x in (0, w):
                c.line(x, -b - 1, x, -b - s + 1); c.line(x, h + b + 1, x, h + b + s - 1)
            for y in (0, h):
                c.line(-b - 1, y, -b - s + 1, y); c.line(w + b + 1, y, w + b + s - 1, y)
            txt = f"{self.path.name}  ·  {label}  ·  corte {fmt(self.w)} × {fmt(self.h)} mm  ·  sangrado {fmt(self.bleed)} mm  {self.info}"
            text(c, txt, 0, -self.bleed - self.slug + 2.2, R, 5.5, REG)
            c.restoreState()
        self.c.showPage()
        self.pages += 1
        self._begin()

    def save(self):
        self.c.save()
        set_boxes(self.path, self.off, self.slug, self.pages)
        return self.path


def fmt(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def set_boxes(path, trim_off_mm, bleed_off_mm, npages=None):
    """Pone TrimBox y BleedBox en todas las páginas (lo que leen los RIP de la imprenta)."""
    import pymupdf
    doc = pymupdf.open(str(path))
    while npages and len(doc) > npages:      # ReportLab deja una página vacía al final
        doc.delete_page(len(doc) - 1)
    for pg in doc:
        r = pg.mediabox
        t, b = trim_off_mm * MM, bleed_off_mm * MM
        pg.set_bleedbox(pymupdf.Rect(r.x0 + b, r.y0 + b, r.x1 - b, r.y1 - b))
        pg.set_trimbox(pymupdf.Rect(r.x0 + t, r.y0 + t, r.x1 - t, r.y1 - t))
    tmp = path.with_suffix(".tmp.pdf")
    doc.save(str(tmp), garbage=3, deflate=True)
    doc.close()
    tmp.replace(path)


def compose_layers(out, layers, title="", boxes=None):
    """layers: [(nombre de capa, pdf de una capa, visible)] con el mismo tamaño y número de páginas.
    Junta todo en un PDF con capas (OCG) reales: el troquel queda separado del arte."""
    import pymupdf
    srcs = [(n, pymupdf.open(str(p)), v) for n, p, v in layers]
    doc = pymupdf.open()
    ocg = {n: doc.add_ocg(n, on=v) for n, _, v in srcs}
    npages = max(len(s) for _, s, _ in srcs)
    for i in range(npages):
        r = srcs[0][1][i].rect
        pg = doc.new_page(width=r.width, height=r.height)
        for n, s, _ in srcs:
            if i < len(s):
                pg.show_pdf_page(pg.rect, s, i, oc=ocg[n])
        if boxes:
            t, b = boxes
            pg.set_bleedbox(pymupdf.Rect(b * MM, b * MM, r.width - b * MM, r.height - b * MM))
            pg.set_trimbox(pymupdf.Rect(t * MM, t * MM, r.width - t * MM, r.height - t * MM))
    doc.set_metadata({"title": title or pathlib.Path(out).stem, "author": "TOCLEX",
                      "subject": "Kit de empaque TOCLEX - archivo para imprenta"})
    doc.save(str(out), garbage=3, deflate=True)
    for _, s, _ in srcs: s.close()
    return pathlib.Path(out)


def raster(pdf, png, dpi=150, page=0, clip_mm=None):
    """Rasteriza una página. clip_mm = (x0, y0, x1, y1) en mm desde arriba-izquierda de la página."""
    import pymupdf
    doc = pymupdf.open(str(pdf))
    pg = doc[page]
    kw = {}
    if clip_mm:
        kw["clip"] = pymupdf.Rect(*[v * MM for v in clip_mm])
    pix = pg.get_pixmap(dpi=dpi, alpha=False, **kw)
    pix.save(str(png))
    doc.close()
    return png


def chrome_shot(html, png, w, h, scale=1):
    hp = TMP / (pathlib.Path(png).stem + ".html")
    hp.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=%s" % scale,
                    f"--window-size={w},{h}", "--default-background-color=00000000",
                    "--virtual-time-budget=4000", "--allow-file-access-from-files",
                    f"--screenshot={png}", hp.as_uri()], check=True, capture_output=True)
    return png


def web_png(path, maxw=1600):
    """Deja la vista previa lista para la web: ancho máximo 1600 px y PNG optimizado (paleta si no pierde calidad)."""
    from PIL import Image
    im = Image.open(path)
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    if str(path).lower().endswith(".png"):
        im.convert("RGB").save(path, optimize=True)
    else:
        im.convert("RGB").save(path, quality=86, optimize=True, progressive=True)
    return path
