"""Small SVG toolkit for the profile plates.

Every plate is drawn twice, once per GitHub theme, from the same tokens.
Fonts are subset to the glyphs a plate uses and embedded as WOFF2, because
GitHub serves README images through an <img> context that cannot load
external stylesheets.
"""

from __future__ import annotations

import base64
import io
import logging
import math
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont

logging.getLogger("fontTools.subset").setLevel(logging.ERROR)

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"
OUT_DIR = ROOT / "assets"

FONTS = {
    "display": ("Hanken Grotesk", "HankenGrotesk-SemiBold.ttf", 600, "normal"),
    "display-m": ("Hanken Grotesk M", "HankenGrotesk-Medium.ttf", 500, "normal"),
    "body": ("Newsreader", "Newsreader-Regular.ttf", 400, "normal"),
    "body-m": ("Newsreader M", "Newsreader-Medium.ttf", 500, "normal"),
    "body-i": ("Newsreader I", "Newsreader-Italic.ttf", 400, "italic"),
    "mono": ("IBM Plex Mono", "IBMPlexMono-Regular.ttf", 400, "normal"),
    "mono-m": ("IBM Plex Mono M", "IBMPlexMono-Medium.ttf", 500, "normal"),
}


# --- colour -----------------------------------------------------------------

def oklch(l: float, c: float, h: float) -> str:
    """Convert OKLCH (l in 0..1) to an sRGB hex string, clipped to gamut."""
    a = c * math.cos(math.radians(h))
    b = c * math.sin(math.radians(h))
    l_ = l + 0.3963377774 * a + 0.2158037573 * b
    m_ = l - 0.1055613458 * a - 0.0638541728 * b
    s_ = l - 0.0894841775 * a - 1.2914855480 * b
    lin = (
        4.0767416621 * l_**3 - 3.3077115913 * m_**3 + 0.2309699292 * s_**3,
        -1.2684380046 * l_**3 + 2.6097574011 * m_**3 - 0.3413193965 * s_**3,
        -0.0041960863 * l_**3 - 0.7034186147 * m_**3 + 1.7076147010 * s_**3,
    )

    def encode(v: float) -> int:
        v = min(max(v, 0.0), 1.0)
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        return round(v * 255)

    return "#" + "".join(f"{encode(v):02x}" for v in lin)


# Almanac tokens: slate stock, blue-black ink, one chart magenta.
THEMES = {
    "light": {
        "paper": oklch(0.84, 0.012, 245),
        "paper-2": oklch(0.81, 0.012, 245),
        "sheet": oklch(0.935, 0.008, 245),
        "ink": oklch(0.16, 0.020, 245),
        "ink-2": oklch(0.24, 0.018, 245),
        "muted": oklch(0.40, 0.016, 245),
        "rule": oklch(0.73, 0.013, 240),
        "rule-2": oklch(0.32, 0.018, 240),
        "accent": oklch(0.45, 0.180, 350),
        "accent-soft": oklch(0.45, 0.180, 350) + "29",
        "bar": oklch(0.30, 0.018, 245),
    },
    "dark": {
        "paper": oklch(0.215, 0.020, 245),
        "paper-2": oklch(0.25, 0.020, 245),
        "sheet": oklch(0.19, 0.020, 245),
        "ink": oklch(0.935, 0.008, 245),
        "ink-2": oklch(0.86, 0.010, 245),
        "muted": oklch(0.72, 0.014, 245),
        "rule": oklch(0.34, 0.016, 240),
        "rule-2": oklch(0.80, 0.010, 240),
        "accent": oklch(0.72, 0.150, 350),
        "accent-soft": oklch(0.72, 0.150, 350) + "33",
        "bar": oklch(0.78, 0.012, 245),
    },
}


# --- type -------------------------------------------------------------------

@lru_cache(maxsize=None)
def _font(role: str) -> TTFont:
    return TTFont(FONT_DIR / FONTS[role][1])


def measure(text: str, role: str, size: float, tracking: float = 0.0) -> float:
    """Advance width of a string in user units, kerning ignored."""
    font = _font(role)
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    upm = font["head"].unitsPerEm
    width = 0
    for ch in text:
        glyph = cmap.get(ord(ch))
        if glyph is None:
            raise ValueError(f"{role} has no glyph for {ch!r}")
        width += hmtx[glyph][0]
    return width / upm * size + tracking * size * max(len(text) - 1, 0)


def wrap(text: str, role: str, size: float, max_width: float) -> list[str]:
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if current and measure(trial, role, size) > max_width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def _font_face(role: str, chars: str) -> str:
    family, filename, weight, style = FONTS[role]
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "tnum", "lnum"]
    opts.name_IDs = []
    opts.notdef_outline = True
    font = TTFont(FONT_DIR / filename)
    subsetter = subset.Subsetter(options=opts)
    subsetter.populate(text=chars + " ")
    subsetter.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode("ascii")
    return (
        f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};"
        f"src:url(data:font/woff2;base64,{data}) format('woff2');}}"
    )


# --- document ---------------------------------------------------------------

@dataclass
class Doc:
    width: int
    height: int
    theme: str
    title: str
    parts: list[str] = field(default_factory=list)
    glyphs: dict[str, set[str]] = field(default_factory=dict)
    css: list[str] = field(default_factory=list)

    @property
    def c(self) -> dict[str, str]:
        return THEMES[self.theme]

    def add(self, markup: str) -> None:
        self.parts.append(markup)

    def text(
        self,
        x: float,
        y: float,
        content: str,
        role: str = "body",
        size: float = 16,
        fill: str = "ink",
        anchor: str = "start",
        tracking: float = 0.0,
        cls: str = "",
        style: str = "",
    ) -> None:
        self.glyphs.setdefault(role, set()).update(content)
        family = FONTS[role][0]
        colour = self.c.get(fill, fill)
        extra = f' class="{cls}"' if cls else ""
        spacing = f"letter-spacing:{tracking}em;" if tracking else ""
        self.add(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{extra} '
            f'style="font-family:\'{family}\';font-size:{size}px;{spacing}{style}" '
            f'fill="{colour}">{escape(content)}</text>'
        )

    def render(self) -> str:
        faces = "".join(_font_face(role, "".join(sorted(chars))) for role, chars in self.glyphs.items())
        body = "\n".join(self.parts)
        css = "".join(self.css)
        reduce = (
            "@media (prefers-reduced-motion: reduce){*{animation:none!important;"
            "opacity:1!important;transform:none!important;stroke-dashoffset:0!important}}"
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img" aria-label="{escape(self.title)}">\n'
            f"<title>{escape(self.title)}</title>\n"
            f"<style>{faces}text{{font-kerning:normal;font-variant-numeric:tabular-nums lining-nums}}"
            f"{css}{reduce}</style>\n{body}\n</svg>\n"
        )

    def save(self, name: str) -> Path:
        path = OUT_DIR / f"{name}-{self.theme}.svg"
        path.write_text(self.render(), encoding="utf-8")
        return path


def line(x1, y1, x2, y2, stroke, width=1.0, extra="") -> str:
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{stroke}" stroke-width="{width}" {extra}/>'
    )


def rect(x, y, w, h, fill, extra="") -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>'
