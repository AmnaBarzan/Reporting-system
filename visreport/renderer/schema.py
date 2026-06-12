from pydantic import BaseModel
from typing import Literal, Optional, List, Tuple


class ComponentBinding(BaseModel):
    """Maps a component to a field in the MDII data using dotted-path notation."""
    source: str  # e.g. "tool_name", "dimension_dict.Accessibility", "narrative.executive_summary"


class LayoutComponent(BaseModel):
    id: str
    type: Literal["text", "score_card", "donut_chart", "bar_chart", "rect"]
    x: float
    y: float
    width: float
    height: float
    style: dict = {}
    binding: Optional[ComponentBinding] = None
    static_content: Optional[str] = None


class PageLayout(BaseModel):
    page_size: Tuple[float, float] = (446.25, 631.5)
    components: List[LayoutComponent]


class ReportLayout(BaseModel):
    name: str
    pages: List[PageLayout]
