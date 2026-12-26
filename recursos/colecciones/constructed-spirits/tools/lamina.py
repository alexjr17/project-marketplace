"""Generador de laminas CONSTRUCTED SPIRITS en vector (SVG) y PNG DTF.

Todo se dibuja en milimetros con shapely. Cada tinta se resuelve como una sola
geometria sin solapes (lo de arriba recorta lo de abajo), asi el SVG sale con
una capa por tinta y el PNG a 300 ppp sale con alfa binario (0 o 255), sin
antialias, listo para DTF.

Dependencias: pillow, numpy, shapely, fonttools, uharfbuzz.
Fuentes: tools/fonts (Oswald Medium y Inter SemiBold, licencia SIL OFL).
"""
from __future__ import annotations

import math
import os
from dataclasses import dataclass, field

import numpy as np
from PIL import Image, ImageDraw
from shapely import affinity
from shapely.geometry import MultiPolygon, Polygon, box, Point, LineString
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

# Paleta de la coleccion (solo para estos disenos; la web y los logos no cambian)
CHARCOAL = "#1D1D1D"
OFFWHITE = "#F4F3EE"
GRAPHITE = "#737373"
LIME = "#ACCF4D"
TELA = None  # recorta: deja ver la tela

DPI = 300
MM_PER_IN = 25.4


# ---------------------------------------------------------------- texto
class _FlattenPen:
    """Pen de fontTools que convierte contornos en poligonos."""

    def __init__(self, glyphset, steps=12):
        from fontTools.pens.basePen import BasePen

        outer = self

        class P(BasePen):
            def _moveTo(self, pt):
                outer.cur = [pt]

            def _lineTo(self, pt):
                outer.cur.append(pt)

            def _curveToOne(self, p1, p2, p3):
                p0 = outer.cur[-1]
                for i in range(1, steps + 1):
                    t = i / steps
                    mt = 1 - t
                    x = mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0]
                    y = mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1]
                    outer.cur.append((x, y))

            def _qCurveToOne(self, p1, p2):
                p0 = outer.cur[-1]
                for i in range(1, steps + 1):
                    t = i / steps
                    mt = 1 - t
                    x = mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0]
                    y = mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]
                    outer.cur.append((x, y))

            def _closePath(self):
                if len(outer.cur) >= 3:
                    outer.contours.append(outer.cur)
                outer.cur = []

            _endPath = _closePath

        self.pen = P(glyphset)
        self.contours = []
        self.cur = []


def _glyph_geom(glyphset, name):
    fp = _FlattenPen(glyphset)
    glyphset[name].draw(fp.pen)
    pos, neg = [], []
    for c in fp.contours:
        poly = Polygon(c)
        if not poly.is_valid:
            poly = poly.buffer(0)
        if poly.is_empty:
            continue
        # TrueType: contorno exterior en sentido horario (y hacia arriba) => area firmada negativa
        a = 0.0
        for (x1, y1), (x2, y2) in zip(c, c[1:] + c[:1]):
            a += x1 * y2 - x2 * y1
        (neg if a > 0 else pos).append(poly)
    g = unary_union(pos) if pos else Polygon()
    if neg:
        g = g.difference(unary_union(neg))
    return g


class Font:
    _cache: dict = {}

    def __init__(self, filename):
        import uharfbuzz as hb
        from fontTools.ttLib import TTFont

        path = os.path.join(FONTS, filename)
        self.tt = TTFont(path)
        self.upem = self.tt["head"].unitsPerEm
        self.cap = self.tt["OS/2"].sCapHeight / self.upem  # en em
        self.glyphset = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        with open(path, "rb") as fh:
            blob = hb.Blob(fh.read())
        self.hbfont = hb.Font(hb.Face(blob))
        self._g = {}

    def glyph(self, gid):
        name = self.order[gid]
        if name not in self._g:
            self._g[name] = _glyph_geom(self.glyphset, name)
        return self._g[name]

    def shape(self, text, tracking_em=0.0):
        """Devuelve [(gid, x_en_unidades)] y el ancho total en unidades."""
        import uharfbuzz as hb

        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, {"kern": True, "liga": False})
        x = 0.0
        out = []
        n = len(buf.glyph_infos)
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            out.append((info.codepoint, x + pos.x_offset))
            x += pos.x_advance
            if i < n - 1:
                x += tracking_em * self.upem
        return out, x


_FONTS = {}


def font(kind):
    if kind not in _FONTS:
        _FONTS[kind] = Font({"title": "Oswald-Medium.ttf", "text": "Inter-SemiBold.ttf"}[kind])
    return _FONTS[kind]


def text_geom(text, kind, cap_mm, x, baseline_y, tracking_em=0.0, align="left", width=None):
    """Texto como geometria en mm. cap_mm = altura de mayuscula.

    align: left | right | center | fit (escala para ocupar `width`).
    """
    f = font(kind)
    size_mm = cap_mm / f.cap  # em en mm
    glyphs, adv = f.shape(text, tracking_em)
    parts = []
    for gid, gx in glyphs:
        g = f.glyph(gid)
        if g.is_empty:
            continue
        parts.append(affinity.translate(g, gx, 0))
    geom = unary_union(parts)
    # unidades -> mm, y hacia abajo
    s = size_mm / f.upem
    geom = affinity.scale(geom, xfact=s, yfact=-s, origin=(0, 0))
    minx, _, maxx, _ = geom.bounds
    ink_w = maxx - minx
    if align == "fit" and width:
        k = width / ink_w
        geom = affinity.scale(geom, xfact=k, yfact=k, origin=(minx, 0))
        minx, _, maxx, _ = geom.bounds
        ink_w = maxx - minx
    if align in ("left", "fit"):
        dx = x - minx
    elif align == "right":
        dx = x - maxx
    else:
        dx = x - (minx + maxx) / 2
    return affinity.translate(geom, dx, baseline_y)


# ---------------------------------------------------------------- escena
@dataclass
class Scene:
    w: float  # mm
    h: float  # mm
    items: list = field(default_factory=list)  # (tinta, geom)

    def add(self, ink, geom):
        if geom is not None and not geom.is_empty:
            self.items.append((ink, geom))
        return geom

    def resolve(self):
        """Una geometria por tinta, sin solapes; TELA recorta."""
        layers = {}
        above = Polygon()
        for ink, g in reversed(self.items):
            vis = g.difference(above) if not above.is_empty else g
            above = unary_union([above, g])
            if ink is TELA or vis.is_empty:
                continue
            layers[ink] = unary_union([layers.get(ink, Polygon()), vis])
        return layers

    def recolor(self, mapping):
        s = Scene(self.w, self.h)
        s.items = [(mapping.get(i, i) if i is not TELA else TELA, g) for i, g in self.items]
        return s


def _polys(g):
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, MultiPolygon):
        return list(g.geoms)
    if hasattr(g, "geoms"):
        out = []
        for x in g.geoms:
            out += _polys(x)
        return out
    return []


def write_svg(scene, path, background=None):
    layers = scene.resolve()
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{scene.w}mm" height="{scene.h}mm" '
        f'viewBox="0 0 {scene.w} {scene.h}">'
    ]
    if background:
        lines.append(f'<rect width="{scene.w}" height="{scene.h}" fill="{background}"/>')
    for ink, g in layers.items():
        d = []
        for p in _polys(g):
            for ring in [p.exterior] + list(p.interiors):
                pts = list(ring.coords)
                d.append("M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in pts) + " Z")
        lines.append(f'<path id="tinta-{ink.lstrip("#")}" fill="{ink}" fill-rule="evenodd" d="{" ".join(d)}"/>')
    lines.append("</svg>")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def rasterize(scene, dpi=DPI, background=None):
    px = dpi / MM_PER_IN
    W, H = round(scene.w * px), round(scene.h * px)
    if background:
        img = Image.new("RGBA", (W, H), background)
    else:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for ink, g in scene.resolve().items():
        mask = Image.new("1", (W, H), 0)
        dr = ImageDraw.Draw(mask)
        for p in _polys(g):
            dr.polygon([(x * px, y * px) for x, y in p.exterior.coords], fill=1)
            for r in p.interiors:
                dr.polygon([(x * px, y * px) for x, y in r.coords], fill=0)
        solid = Image.new("RGBA", (W, H), ink)
        img.paste(solid, (0, 0), mask)
    return img


def qa(img, dpi=DPI, min_line_mm=1.0):
    """Control DTF: alfa binario, tintas usadas y area que se pierde si se
    exige un trazo minimo (apertura morfologica con un cuadrado de min_line_mm)."""
    a = np.asarray(img)
    alpha = a[:, :, 3]
    semi = int(((alpha > 0) & (alpha < 255)).sum())
    opaque = alpha == 255
    cols = {}
    rgb = a[:, :, :3][opaque]
    if len(rgb):
        u, c = np.unique(rgb.reshape(-1, 3), axis=0, return_counts=True)
        tot = c.sum()
        for uu, cc in zip(u, c):
            cols["#%02X%02X%02X" % tuple(uu)] = round(100 * cc / tot, 2)
    k = max(1, round(min_line_mm * dpi / MM_PER_IN))
    import cv2

    m = opaque.astype(np.uint8)
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k | 1, k | 1))
    opened = cv2.morphologyEx(m, cv2.MORPH_OPEN, ker)
    lost = int(((m > 0) & (opened == 0)).sum())
    return {
        "px": f"{img.width}x{img.height}",
        "semitransparentes": semi,
        "tintas_%": cols,
        f"perdida_con_trazo_{min_line_mm}mm_%": round(100 * lost / max(1, opaque.sum()), 3),
    }


# ---------------------------------------------------------------- primitivas
def rect(x, y, w, h):
    return box(x, y, x + w, y + h)


def hline(x0, x1, y, t):
    return box(x0, y - t / 2, x1, y + t / 2)


def frame(x, y, w, h, t):
    outer = box(x, y, x + w, y + h)
    inner = box(x + t, y + t, x + w - t, y + h - t)
    return outer.difference(inner)


def circle(cx, cy, r):
    return Point(cx, cy).buffer(r, resolution=128)


def poly(pts):
    return Polygon(pts)


def stroke(pts, t, cap="flat"):
    return LineString(pts).buffer(t / 2, cap_style={"flat": 2, "round": 1, "square": 3}[cap], join_style=2, mitre_limit=4)


# ---------------------------------------------------------------- sistema de lamina
@dataclass
class Layout:
    """Reticula comun. Medidas en mm. W = ancho de la espalda (300 adulto M).

    El arte escala con k = W/300; los textos pequenos NO escalan (minimo 5 mm de
    mayuscula en Inter SemiBold para que el asta llegue a ~1 mm).
    """

    W: float = 300.0
    kids: bool = False
    rule: float = 1.5
    cap_small: float = 5.5
    field_h_adult: float = 290.0
    title_cap_adult: float = 30.0

    @property
    def k(self):
        return self.W / 300.0

    @property
    def header_base(self):
        return self.cap_small + 1.0  # 1 mm para los remates de O, C, S

    @property
    def header_rule_y(self):
        return self.header_base + 5.0

    @property
    def field(self):
        y0 = self.header_rule_y + self.rule / 2 + 8.0 * self.k
        return (0.0, y0, self.W, self.field_h_adult * self.k)

    @property
    def title_rule_y(self):
        fx, fy, fw, fh = self.field
        return fy + fh + 8.0 * self.k


def lamina_base(scene, L, number, title=None, caption=None, title_ink=OFFWHITE, meta_ink=GRAPHITE,
                title_rule=True, title_rule_geom=None):
    """Cabecera, filetes, titulo (Oswald) y caption (Inter) comunes a las 12 laminas.
    Ajusta scene.h al alto real y lo devuelve."""
    W = L.W
    if not L.kids:
        scene.add(meta_ink, text_geom("CONSTRUCTED SPIRITS", "text", L.cap_small, 0, L.header_base, 0.12))
    scene.add(meta_ink, text_geom(f"{number} / 12", "text", L.cap_small, W, L.header_base, 0.08, align="right"))
    scene.add(meta_ink, hline(0, W, L.header_rule_y, L.rule))
    if title_rule_geom is not None:
        scene.add(meta_ink, title_rule_geom)
    elif title_rule:
        scene.add(meta_ink, hline(0, W, L.title_rule_y, L.rule))
    y = L.title_rule_y + L.rule / 2
    if title:
        top = y + 8.0 * L.k
        g = text_geom(title, "title", 10, 0, 0, 0.0, align="fit", width=W)
        minx, miny, maxx, maxy = g.bounds
        cap = maxy - miny
        max_cap = L.title_cap_adult * L.k
        if cap > max_cap:
            g = affinity.scale(g, max_cap / cap, max_cap / cap, origin=(0, 0))
        minx, miny, maxx, maxy = g.bounds
        g = affinity.translate(g, -minx, top - miny)
        scene.add(title_ink, g)
        y = g.bounds[3]
    if caption and not L.kids:
        base = y + 8.0 * L.k + L.cap_small
        scene.add(meta_ink, text_geom(caption, "text", L.cap_small, 0, base, 0.22))
        y = base
    scene.h = round(y + 1.2, 2)
    return scene.h


def export(scene, folder, stem, inks_dark, report, light_map=None):
    """Guarda SVG + PNG transparente (+ version clara y previews)."""
    os.makedirs(folder, exist_ok=True)
    svg = os.path.join(folder, stem + ".svg")
    png = os.path.join(folder, stem + ".png")
    write_svg(scene, svg)
    img = rasterize(scene)
    img.save(png, dpi=(DPI, DPI))
    report[stem] = qa(img)
    prev = rasterize(scene, dpi=60, background=CHARCOAL)
    prev.convert("RGB").save(os.path.join(folder, stem + "-preview-oscura.jpg"), quality=92)
    if light_map:
        ls = scene.recolor(light_map)
        write_svg(ls, os.path.join(folder, stem + "-clara.svg"))
        limg = rasterize(ls)
        limg.save(os.path.join(folder, stem + "-clara.png"), dpi=(DPI, DPI))
        report[stem + "-clara"] = qa(limg)
        rasterize(ls, dpi=60, background="#FFFFFF").convert("RGB").save(
            os.path.join(folder, stem + "-clara-preview-blanco.jpg"), quality=92)
    return img
