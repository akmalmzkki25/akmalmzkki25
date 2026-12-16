"""Full-width plates: the hero, the work register and the MahvaBridge route."""

from __future__ import annotations

from svgkit import Doc, line, measure, rect, wrap

W = 880
EASE = "cubic-bezier(.16,1,.3,1)"


def hero(theme: str) -> Doc:
    d = Doc(W, 300, theme, "Akmal Muzakki Bakir, AI engineer. Now at Qlip; Data Science, Telkom University, GPA 3.91 of 4.00, summa cum laude.")
    c = d.c
    d.add(rect(0, 0, W, 300, c["paper"]))
    d.add(rect(0, 0, W, 2, c["rule-2"]))

    size = 60
    d.text(40, 104, "Akmal Muzakki", "display", size, tracking=-0.035)
    d.text(40, 162, "Bakir", "display", size, tracking=-0.035)
    for i, row in enumerate(wrap("AI engineer. I build agents and language models and ship them to the people who use them.", "body", 20, 412)):
        d.text(40, 212 + i * 28, row, "body", 20, "ink-2")

    # The sheet: a pale printed page laid on the slate, holding the register.
    sx, sy, sw, sh = 470, 40, 370, 220
    d.add(rect(sx, sy, sw, sh, c["sheet"]))
    d.add(rect(sx, sy, sw, 2, c["ink"]))
    d.text(sx + 20, sy + 34, "As of December 2026", "display", 17)
    d.text(sx + sw - 20, sy + 34, "2026", "mono-m", 15, "accent", anchor="end")
    d.add(line(sx + 20, sy + 50, sx + sw - 20, sy + 50, c["rule-2"], 2))
    rows = [
        ("Now", "Qlip, full-stack AI engineer"),
        ("Before", "AICO, BitHealth, BFI, Astra, BRIN"),
        ("Studied", "Data Science, Telkom University"),
        ("GPA", "3.91 of 4.00, summa cum laude"),
    ]
    for i, (label, value) in enumerate(rows):
        y = sy + 82 + i * 38
        d.text(sx + 20, y, label, "body-m", 15, "muted")
        if label == "GPA":
            fig = "3.91 / 4.00"
            d.text(sx + 104, y, fig, "mono", 15, "ink")
            d.text(sx + 104 + measure(fig, "mono", 15) + 8, y, "summa cum laude", "body", 16, "ink")
        else:
            d.text(sx + 104, y, value, "body", 16, "accent" if i == 0 else "ink")
        if i < len(rows) - 1:
            d.add(line(sx + 20, y + 14, sx + sw - 20, y + 14, c["rule"], 1))
    return d


ROLES = [
    ("Telkom University", "S1 Data Science", (2021, 8), (2025, 2), "study"),
    ("Kalbe Nutritionals", "data engineer intern", (2023, 8), (2023, 10), ""),
    ("BRIN", "research assistant", (2024, 6), (2025, 7), ""),
    ("Bangkit Academy", "cloud computing", (2024, 9), (2024, 12), ""),
    ("Astra International", "data intelligence", (2025, 2), (2025, 6), ""),
    ("BFI Technologies", "ML engineer", (2025, 4), (2025, 7), ""),
    ("BitHealth", "AI engineer", (2025, 6), (2026, 1), ""),
    ("AICO", "full-stack AI engineer", (2025, 7), (2026, 8), ""),
    ("Qlip", "full-stack AI native engineer", (2026, 4), (2026, 12), "now"),
]


def work(theme: str) -> Doc:
    row_h, top = 34, 112
    height = top + row_h * len(ROLES) + 36
    d = Doc(W, height, theme, "Work and study from 2021 to 2026 as a timeline: Telkom University, Kalbe Nutritionals, BRIN, Bangkit Academy, Astra International, BFI Technologies, BitHealth, AICO, and Qlip now.")
    c = d.c
    d.add(rect(0, 0, W, height, c["sheet"]))
    d.add(rect(0, 0, W, 2, c["ink"]))
    d.text(32, 50, "Study and work, by month", "display", 26, tracking=-0.02)
    d.text(W - 32, 50, "2021 to 2026", "mono", 14, "muted", anchor="end")

    x0, x1 = 400, W - 32
    start, end = 2021 + 7 / 12, 2027.0

    def x_at(ym: tuple[int, int], end_of_month: bool = False) -> float:
        value = ym[0] + (ym[1] - 1 + (1 if end_of_month else 0)) / 12
        return x0 + (value - start) / (end - start) * (x1 - x0)

    d.add(line(32, 70, W - 32, 70, c["rule-2"], 2))
    for year in range(2022, 2027):
        x = x_at((year, 1))
        d.add(line(x, 78, x, height - 30, c["rule"], 1))
        d.text(x + 6, 96, str(year), "mono", 13, "muted")
    d.text(32, 96, "Organisation and role", "body-m", 14, "muted")

    for i, (org, role, a, b, kind) in enumerate(ROLES):
        y = top + i * row_h
        colour = "accent" if kind == "now" else ("muted" if kind == "study" else "ink")
        d.text(32, y + 18, org, "display-m", 15, colour)
        d.text(32 + measure(org, "display-m", 15) + 8, y + 18, role, "body", 15, "muted")
        bx = x_at(a)
        bw = max(x_at(b, end_of_month=True) - bx, 6)
        fill = {"now": c["accent"], "study": c["muted"]}.get(kind, c["bar"])
        d.add(rect(bx, y + 8, bw, 12, fill, ('fill-opacity=".45" ' if kind == "study" else "")))
        d.add(line(32, y + row_h - 4, W - 32, y + row_h - 4, c["rule"], 1, 'stroke-opacity=".6"'))
    now_x = x_at((2026, 12), end_of_month=True)
    d.text(now_x, height - 12, "now", "mono", 12, "accent", anchor="end")
    return d


STATIONS = ["WhatsApp chat", "Booking", "Consultation", "Prescription", "Invoice", "Payment", "Shipping"]
NOTES = {0: "Mahva Agent", 2: "doctor", 5: "Winpay, QRIS", 6: "Biteship"}


def route(theme: str) -> Doc:
    h = 300
    d = Doc(W, h, theme, "MahvaBridge route: WhatsApp chat, booking, consultation, prescription, invoice, payment, shipping. Mahva Agent answers on WhatsApp and hands clinical questions and medication requests to a doctor.")
    c = d.c
    d.add(rect(0, 0, W, h, c["sheet"]))
    d.add(rect(0, 0, W, 2, c["ink"]))
    d.text(32, 50, "One chat, all the way to the courier", "display", 26, tracking=-0.02)
    d.text(W - 32, 50, "MahvaBridge, 2026", "mono", 14, "muted", anchor="end")
    d.add(line(32, 70, W - 32, 70, c["rule-2"], 2))

    xs = [70 + i * (W - 140) / (len(STATIONS) - 1) for i in range(len(STATIONS))]
    y = 140
    d.css.append(
        f"@keyframes draw{{from{{stroke-dashoffset:var(--len)}}to{{stroke-dashoffset:0}}}}"
        f".draw{{animation:draw 1.6s {EASE} both}}"
        f"@keyframes show{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:none}}}}"
        f".stop{{animation:show .5s {EASE} both}}"
    )
    length = xs[-1] - xs[0]
    d.add(
        f'<path d="M{xs[0]} {y} H{xs[-1]}" stroke="{c["ink"]}" stroke-width="3" fill="none" class="draw" '
        f'style="--len:{length:.0f};stroke-dasharray:{length:.0f}"/>'
    )
    agent_len = xs[1] - xs[0]
    d.add(
        f'<path d="M{xs[0]} {y} H{xs[1]}" stroke="{c["accent"]}" stroke-width="5" fill="none" class="draw" '
        f'style="--len:{agent_len:.0f};stroke-dasharray:{agent_len:.0f}"/>'
    )

    # The hand-off: questions the agent must not answer branch to a doctor.
    bx, by = xs[0], y
    branch = f"M{bx} {by + 40} V{by + 54} Q{bx} {by + 76} {bx + 22} {by + 76} H{xs[2] - 22} Q{xs[2]} {by + 76} {xs[2]} {by + 54} V{by + 40}"
    d.add(
        f'<path d="{branch}" stroke="{c["accent"]}" stroke-width="2" stroke-dasharray="5 5" fill="none" '
        f'class="stop" style="animation-delay:1.4s"/>'
    )
    d.text(xs[2] + 22, by + 81, "clinical questions and medication requests go to a doctor, never the agent", "body-i", 16, "accent", cls="stop", style="animation-delay:1.5s")

    for i, (x, name) in enumerate(zip(xs, STATIONS)):
        delay = f"animation-delay:{0.2 + i * 0.2:.2f}s"
        stroke = c["accent"] if i == 0 else c["ink"]
        d.add(f'<rect x="{x - 7}" y="{y - 7}" width="14" height="14" fill="{c["sheet"]}" stroke="{stroke}" stroke-width="3" class="stop" style="{delay}"/>')
        d.text(x, y - 22, name, "body-m", 15, "ink", anchor="middle", cls="stop", style=delay)
        if i in NOTES:
            d.text(x, y + 30, NOTES[i], "mono", 13, "accent" if i == 0 else "muted", anchor="middle", cls="stop", style=delay)
    d.text(32, h - 24, "Sales, doctors and admins work in it every day, on live patient data.", "body", 15, "muted")
    return d
