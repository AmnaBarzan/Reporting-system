import os

NARRATIVE_PROMPT = """You are writing a section of an evaluation report for a digital agricultural tool assessed using the MDII (Multi-Dimensional Inclusiveness Index) framework.

Tool name: {tool_name}
Overall MDII score: {mdii_score}%
Best dimension: {best_dimension} ({best_score}%)
Worst dimension: {worst_dimension} ({worst_score}%)
Worst subdimension: {worst_subdimension}
Best indicator: {best_indicator}
Worst indicator: {worst_indicator}

Write a 3-4 sentence executive summary paragraph for this tool's inclusiveness performance.
Be specific, mention the named dimensions/indicators, and use a professional but accessible tone.
Return ONLY the paragraph text, no preamble."""


def generate_executive_summary(data: dict) -> str:
    """
    Generates the executive summary narrative from MDII score data.
    Uses the Anthropic API if ANTHROPIC_API_KEY is set, otherwise
    returns a deterministic mock so the pipeline can be tested offline.
    """
    prompt = NARRATIVE_PROMPT.format(
        tool_name=data.get("tool_name"),
        mdii_score=data.get("mdii_score"),
        best_dimension=data.get("best_dimension"),
        best_score=data.get("best_score"),
        worst_dimension=data.get("worst_dimension"),
        worst_score=data.get("worst_score"),
        worst_subdimension=data.get("worst_subdimension"),
        best_indicator=data.get("best_indicator"),
        worst_indicator=data.get("worst_indicator"),
    )

    if os.getenv("ANTHROPIC_API_KEY"):
        import anthropic
        client = anthropic.Anthropic()
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=300,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.content[0].text.strip()

    # ---- Mock fallback (offline demo mode) ----
    return (
        f"{data.get('tool_name')} achieved an overall MDII score of "
        f"{data.get('mdii_score')}%, placing it in the "
        f"{_performance_level(data.get('mdii_score', 0))} category of digital inclusiveness. "
        f"{data.get('best_dimension')} emerged as the strongest dimension at "
        f"{data.get('best_score')}%, reflecting effective design choices that support "
        f"a wide range of users. In contrast, {data.get('worst_dimension')} scored "
        f"{data.get('worst_score')}%, with {data.get('worst_subdimension')} identified "
        f"as the area most in need of improvement. Strengthening "
        f"{data.get('worst_indicator')} while maintaining the gains seen in "
        f"{data.get('best_indicator')} would meaningfully improve the tool's "
        f"overall inclusiveness profile."
    )


def _performance_level(score):
    score = float(score)
    if score < 25:
        return "Significantly Below Expectations"
    elif score < 50:
        return "Below Expectations"
    elif score < 70:
        return "Approaching Expectations"
    elif score < 90:
        return "Meeting Expectations"
    else:
        return "Exceeding Expectations"
