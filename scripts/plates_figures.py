"""Project figures: each one draws what the project actually does."""

from __future__ import annotations

import math
import random

from svgkit import Doc, line, rect

FW, FH = 440, 330


def _sheet(d: Doc, label: str) -> None:
    c = d.c
    d.add(rect(0, 0, FW, FH, c["sheet"]))
    d.add(rect(0, 0, FW, 2, c["ink"]))
    d.text(24, 36, label, "body-m", 15, "muted")


def _station(d: Doc, x: float, y: float, colour: str) -> None:
    d.add(f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{d.c["sheet"]}" stroke="{colour}" stroke-width="2.5"/>')


def hope(theme: str) -> Doc:
    d = Doc(FW, FH, theme, "HOPE Reporting agent flow: a question in plain language, a clarifying question back when the request is ambiguous, then SQL written and run on ClickHouse, then the report.")
    c = d.c
    _sheet(d, "How a data request moves through the agent")
    steps = [
        ("Question", "plain language, from staff"),
        ("Clarify", "when the request is unclear"),
        ("Write SQL", "against the warehouse schema"),
        ("Run", "on ClickHouse"),
        ("Report", "back to whoever asked"),
    ]
    x, y0, gap = 104, 84, 52
    d.add(line(x, y0, x, y0 + gap * (len(steps) - 1), c["ink"], 2.5))
    # The loop that makes it an agent rather than a query box.
    d.add(
        f'<path d="M{x - 6} {y0 + gap} C{x - 70} {y0 + gap} {x - 70} {y0} {x - 6} {y0}" '
        f'stroke="{c["accent"]}" stroke-width="2" fill="none" stroke-dasharray="4 4"/>'
    )
    d.add(f'<path d="M{x - 12} {y0 - 5} L{x - 5} {y0} L{x - 12} {y0 + 5}" stroke="{c["accent"]}" stroke-width="2" fill="none"/>')
    for i, (name, note) in enumerate(steps):
        y = y0 + i * gap
        _station(d, x, y, c["accent"] if i == 1 else c["ink"])
        d.text(x + 24, y + 5, name, "display-m", 17, "accent" if i == 1 else "ink")
        d.text(x + 24 + 96, y + 5, note, "body", 15, "muted")
    return d


TOKENS = [("gue", "I"), ("lagi", "now"), ("gabut,", "bored"), ("mabar", "co-op play"), ("yuk", "let's")]
WEIGHTS = [0.55, 0.15, 0.85, 1.0]


def toba(theme: str) -> Doc:
    d = Doc(FW, FH, theme, "TOBA figure: the informal Indonesian sentence 'gue lagi gabut, mabar yuk' split into tokens, with arcs showing attention from the last token, drawn for illustration.")
    c = d.c
    _sheet(d, "Example input, informal Indonesian")
    cell_w, gap, y = 72, 9, 196
    x0 = (FW - (cell_w * 5 + gap * 4)) / 2
    centers = [x0 + i * (cell_w + gap) + cell_w / 2 for i in range(5)]
    last = centers[-1]
    for cx, wgt in zip(centers[:-1], WEIGHTS):
        span = last - cx
        top = y - 30 - span * 0.42
        d.add(
            f'<path d="M{last} {y - 26} C{last} {top} {cx} {top} {cx} {y - 26}" stroke="{c["accent"]}" '
            f'stroke-width="{0.8 + wgt * 3.2:.1f}" stroke-opacity="{0.35 + wgt * 0.65:.2f}" fill="none"/>'
        )
    for i, ((tok, gloss), cx) in enumerate(zip(TOKENS, centers)):
        is_last = i == len(TOKENS) - 1
        d.add(rect(cx - cell_w / 2, y - 22, cell_w, 40, c["sheet"], f'stroke="{c["accent"] if is_last else c["rule-2"]}" stroke-width="{2 if is_last else 1}"'))
        d.text(cx, y + 4, tok, "mono-m", 16, "accent" if is_last else "ink", anchor="middle")
        d.text(cx, y + 44, gloss, "body-i", 15, "muted", anchor="middle")
    d.text(24, FH - 24, "Arcs: attention from the last token, drawn for illustration.", "body", 14, "muted")
    return d


def _centric(rng: random.Random, cx: float, cy: float, r: float, ink: str) -> list[str]:
    out = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.93:.1f}" fill="none" stroke="{ink}" stroke-width=".7"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.3:.1f}" fill="none" stroke="{ink}" stroke-width=".7"/>',
    ]
    n = 56
    for k in range(n):
        a = 2 * math.pi * k / n + rng.uniform(-0.01, 0.01)
        inner = r * (0.36 if k % 2 else 0.48)
        out.append(line(cx + math.cos(a) * inner, cy + math.sin(a) * inner, cx + math.cos(a) * r * 0.88, cy + math.sin(a) * r * 0.88, ink, 0.7))
    for _ in range(16):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0, r * 0.24)
        out.append(f'<circle cx="{cx + math.cos(a) * rr:.1f}" cy="{cy + math.sin(a) * rr:.1f}" r="1.1" fill="{ink}"/>')
    return out


def _pennate(cx: float, cy: float, half: float, width: float, angle: float, ink: str) -> list[str]:
    out = [f'<g transform="translate({cx} {cy}) rotate({angle})">']
    out.append(f'<ellipse cx="0" cy="0" rx="{half}" ry="{width}" fill="none" stroke="{ink}" stroke-width="1.6"/>')
    out.append(line(-half * 0.9, 0, -half * 0.06, 0, ink, 1.1))
    out.append(line(half * 0.06, 0, half * 0.9, 0, ink, 1.1))
    for k in range(-15, 16):
        x = k * half / 17
        y = width * math.sqrt(max(0.0, 1 - (x / half) ** 2)) * 0.86
        if abs(k) > 0:
            out.append(line(x, -y, x, -width * 0.16, ink, 0.7))
            out.append(line(x, width * 0.16, x, y, ink, 0.7))
    out.append("</g>")
    return out


def _mask_circle(d: Doc, cx: float, cy: float, r: float) -> None:
    c = d.c
    d.add(f'<circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="{c["accent-soft"]}" stroke="{c["accent"]}" stroke-width="1.5" stroke-dasharray="5 4"/>')


def plankton(theme: str) -> Doc:
    d = Doc(FW, FH, theme, "PlanktoScan figure: drawn phytoplankton, one centric and one pennate diatom, each segmented with a mask and then classified.")
    c = d.c
    _sheet(d, "Segment first, then classify")
    rng = random.Random(7)
    ink = c["ink-2"]

    # Stage one: the mask hugs each cell.
    _mask_circle(d, 112, 170, 64)
    for el in _centric(rng, 112, 170, 64, ink):
        d.add(el)
    d.add(f'<g transform="translate(300 160) rotate(-28)"><ellipse cx="0" cy="0" rx="104" ry="31" fill="{c["accent-soft"]}" stroke="{c["accent"]}" stroke-width="1.5" stroke-dasharray="5 4"/></g>')
    for el in _pennate(300, 160, 98, 26, -28, ink):
        d.add(el)
    for el in _centric(rng, 360, 262, 24, ink):
        d.add(el)

    # Stage two: a class per mask, at the morphological group level.
    d.add(line(112, 240, 112, 262, c["accent"], 1.2))
    d.text(112, 280, "centric", "mono-m", 14, "accent", anchor="middle")
    d.add(line(246, 196, 220, 232, c["accent"], 1.2))
    d.text(220, 250, "pennate", "mono-m", 14, "accent", anchor="middle")
    d.text(24, FH - 18, "Dashed: segmentation mask. Cells drawn, not imaged.", "body", 14, "muted")
    return d


HAND = {
    0: (176, 292), 1: (140, 268), 2: (112, 240), 3: (94, 212), 4: (80, 188),
    5: (138, 186), 6: (128, 146), 7: (122, 120), 8: (118, 96),
    9: (172, 178), 10: (170, 134), 11: (169, 106), 12: (168, 80),
    13: (204, 184), 14: (210, 144), 15: (214, 118), 16: (217, 96),
    17: (232, 200), 18: (244, 172), 19: (251, 152), 20: (256, 134),
}
BONES = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8), (5, 9), (9, 10), (10, 11), (11, 12),
         (9, 13), (13, 14), (14, 15), (15, 16), (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)]
TIPS = {4, 8, 12, 16, 20}


def signify(theme: str) -> Doc:
    d = Doc(FW, FH, theme, "Signify figure: the 21 hand landmarks MediaPipe finds in each camera frame, and the path from landmarks to a CNN classifier, autocorrect and text.")
    c = d.c
    _sheet(d, "21 hand landmarks per camera frame")
    for a, b in BONES:
        (x1, y1), (x2, y2) = HAND[a], HAND[b]
        d.add(line(x1, y1 - 10, x2, y2 - 10, c["ink-2"], 2))
    for i, (x, y) in HAND.items():
        colour = c["accent"] if i in TIPS else c["ink"]
        d.add(f'<rect x="{x - 4.5}" y="{y - 14.5}" width="9" height="9" fill="{c["sheet"]}" stroke="{colour}" stroke-width="2"/>')
        if i in TIPS or i == 0:
            d.text(x, y - 24 if i in TIPS else y + 12, str(i), "mono", 12, "accent" if i in TIPS else "muted", anchor="middle")

    steps = ["Camera frame", "Landmarks", "CNN classifier", "Autocorrect", "Text"]
    x, y0, gap = 314, 92, 46
    d.add(line(x, y0, x, y0 + gap * (len(steps) - 1), c["ink"], 2))
    for i, name in enumerate(steps):
        y = y0 + i * gap
        _station(d, x, y, c["accent"] if i == 1 else c["ink"])
        d.text(x + 18, y + 5, name, "display-m", 15, "accent" if i == 1 else "ink")
    return d
