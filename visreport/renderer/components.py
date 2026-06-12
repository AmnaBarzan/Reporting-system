import math
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle


def render_text(c, comp, value):
    style = ParagraphStyle(
        'Auto',
        fontName=comp.style.get("font", "Helvetica"),
        fontSize=comp.style.get("fontSize", 9),
        textColor=HexColor(comp.style.get("color", "#111111")),
        leading=comp.style.get("leading", 12),
    )
    text = str(value) if value is not None else ""
    para = Paragraph(text, style)
    w, h = para.wrap(comp.width, comp.height)
    # comp.y is the TOP of the box (canvas-style coords) -> ReportLab needs bottom-left
    para.drawOn(c, comp.x, comp.y - h)


def render_score_card(c, comp, value):
    try:
        score = float(value) if value is not None else 0
    except (ValueError, TypeError):
        score = 0

    bg = comp.style.get("bgColor", "#EDEDED")
    fg = comp.style.get("color", "#111111")
    label = comp.style.get("label", "")

    box_y = comp.y - comp.height  # convert top-left -> bottom-left
    c.setFillColor(HexColor(bg))
    c.roundRect(comp.x, box_y, comp.width, comp.height, 6, fill=1, stroke=0)

    c.setFillColor(HexColor(fg))
    c.setFont("Helvetica-Bold", comp.style.get("fontSize", 16))
    c.drawCentredString(comp.x + comp.width / 2, box_y + comp.height / 2 + 2, f"{int(round(score))}%")

    if label:
        c.setFont("Helvetica", 7)
        c.drawCentredString(comp.x + comp.width / 2, box_y + 6, label)


def render_donut_chart(c, comp, value):
    try:
        score = float(value) if value is not None else 0
    except (ValueError, TypeError):
        score = 0

    radius = min(comp.width, comp.height) / 2
    box_y = comp.y - comp.height
    cx, cy = comp.x + radius, box_y + radius

    c.setFillColor(HexColor("#515151"))
    c.circle(cx, cy, radius, fill=1, stroke=0)
    c.setFillColor(HexColor("#111111"))
    c.circle(cx, cy, radius * 0.6, fill=1, stroke=0)

    if score > 0:
        c.setFillColor(HexColor(comp.style.get("accentColor", "#FFF069")))
        angle = (score / 100) * 360
        path = c.beginPath()
        path.moveTo(cx, cy)
        start = math.radians(90)
        path.lineTo(cx + radius * math.cos(start), cy + radius * math.sin(start))
        steps = max(int(angle), 1)
        for i in range(steps + 1):
            a = math.radians(90 - angle * i / steps)
            path.lineTo(cx + radius * math.cos(a), cy + radius * math.sin(a))
        path.close()
        c.drawPath(path, fill=1, stroke=0)
        c.setFillColor(HexColor("#111111"))
        c.circle(cx, cy, radius * 0.6, fill=1, stroke=0)

    # center label
    c.setFillColor(HexColor("#FFFFFF"))
    c.setFont("Helvetica-Bold", comp.style.get("fontSize", 10))
    c.drawCentredString(cx, cy - 4, f"{int(round(score))}%")


def render_bar_chart(c, comp, value):
    """value is expected to be a dict of {label: score}"""
    if not isinstance(value, dict) or not value:
        return

    box_y = comp.y - comp.height
    n = len(value)
    row_h = comp.height / n
    max_bar_width = comp.width * 0.65
    label_width = comp.width * 0.35

    for i, (label, score) in enumerate(value.items()):
        try:
            score_val = float(score)
        except (ValueError, TypeError):
            score_val = 0

        row_y = comp.y - (i + 1) * row_h

        # label
        c.setFillColor(HexColor(comp.style.get("labelColor", "#111111")))
        c.setFont("Helvetica", comp.style.get("fontSize", 7))
        c.drawString(comp.x, row_y + row_h / 2 - 2, str(label)[:28])

        # bar
        bar_w = (score_val / 100) * max_bar_width
        bar_x = comp.x + label_width
        color = _score_color(score_val)
        c.setFillColor(HexColor(color))
        c.roundRect(bar_x, row_y + row_h * 0.25, bar_w, row_h * 0.5, 2, fill=1, stroke=0)

        # value label
        c.setFillColor(HexColor("#333333"))
        c.setFont("Helvetica-Bold", 6.5)
        c.drawString(bar_x + bar_w + 3, row_y + row_h / 2 - 2, f"{int(round(score_val))}%")


def render_rect(c, comp, value):
    bg = comp.style.get("bgColor", "#EDEDED")
    radius = comp.style.get("radius", 6)
    box_y = comp.y - comp.height
    c.setFillColor(HexColor(bg))
    c.roundRect(comp.x, box_y, comp.width, comp.height, radius, fill=1, stroke=0)


def _score_color(value):
    if value >= 89:
        return '#067A42'
    elif value >= 69:
        return '#09B260'
    elif value >= 49:
        return '#66FFCA'
    elif value >= 24:
        return '#FFF069'
    else:
        return '#FF2A2A'


COMPONENT_RENDERERS = {
    "text": render_text,
    "score_card": render_score_card,
    "donut_chart": render_donut_chart,
    "bar_chart": render_bar_chart,
    "rect": render_rect,
}
