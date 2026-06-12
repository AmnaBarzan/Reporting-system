"""
VisReport demo - runs the full pipeline:
1. Load MDII data (normally comes from your scoring pipeline)
2. Generate narrative text via LLM (mocked offline)
3. Load the layout schema (normally exported from the canvas)
4. Render everything to a PDF using the schema-driven renderer
"""

import json
from renderer.schema import ReportLayout
from renderer.pdf_builder import build_pdf
from narrative.llm_generator import generate_executive_summary


def main():
    # 1. Load MDII data
    with open("data/sample_mdii_data.json") as f:
        data = json.load(f)

    # 2. Generate narrative and inject into data
    print("Generating executive summary narrative...")
    data["narrative"] = {
        "executive_summary": generate_executive_summary(data)
    }
    print("--- Generated narrative ---")
    print(data["narrative"]["executive_summary"])
    print("----------------------------\n")

    # 3. Load layout schema (this would come from the canvas export)
    with open("schemas/cover_page_demo.json") as f:
        layout_dict = json.load(f)
    layout = ReportLayout(**layout_dict)

    # 4. Render PDF
    print("Rendering PDF from schema...")
    pdf_buffer = build_pdf(layout, data)

    output_path = "output_report.pdf"
    with open(output_path, "wb") as f:
        f.write(pdf_buffer.read())

    print(f"Done. PDF written to {output_path}")


if __name__ == "__main__":
    main()
