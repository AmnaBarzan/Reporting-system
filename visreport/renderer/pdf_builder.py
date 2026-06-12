from reportlab.pdfgen import canvas
from io import BytesIO

from .schema import ReportLayout, LayoutComponent
from .components import COMPONENT_RENDERERS


def resolve_binding(data: dict, source: str):
    """Resolve dotted-path bindings like 'dimension_dict.Accessibility'"""
    parts = source.split(".")
    value = data
    for p in parts:
        if isinstance(value, dict):
            value = value.get(p)
        else:
            value = getattr(value, p, None)
        if value is None:
            return None
    return value


def render_component(c: canvas.Canvas, comp: LayoutComponent, data: dict):
    value = None
    if comp.binding:
        value = resolve_binding(data, comp.binding.source)
    elif comp.static_content is not None:
        value = comp.static_content

    renderer = COMPONENT_RENDERERS.get(comp.type)
    if renderer:
        renderer(c, comp, value)
    else:
        print(f"WARNING: no renderer for component type '{comp.type}'")


def build_pdf(layout: ReportLayout, data: dict) -> BytesIO:
    buffer = BytesIO()
    page_size = layout.pages[0].page_size
    c = canvas.Canvas(buffer, pagesize=page_size)

    for page in layout.pages:
        for comp in page.components:
            render_component(c, comp, data)
        c.showPage()

    c.save()
    buffer.seek(0)
    return buffer
