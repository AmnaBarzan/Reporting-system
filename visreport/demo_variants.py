import json
from renderer.schema import ReportLayout
from renderer.pdf_builder import build_pdf
from narrative.llm_generator import generate_executive_summary


def generate(data_path, schema_path, output_path):
    with open(data_path) as f:
        data = json.load(f)

    data["narrative"] = {"executive_summary": generate_executive_summary(data)}

    with open(schema_path) as f:
        layout = ReportLayout(**json.load(f))

    pdf_buffer = build_pdf(layout, data)
    with open(output_path, "wb") as f:
        f.write(pdf_buffer.read())

    print(f"{output_path} <- data:{data_path.split('/')[-1]} | schema:{schema_path.split('/')[-1]}")


if __name__ == "__main__":
    # Test 1: same data, redesigned layout (proves: redesign = edit JSON, not code)
    generate("data/sample_mdii_data.json", "schemas/cover_page_redesign_v2.json", "test1_redesign.pdf")

    # Test 2: long tool name + low scores, original layout (flexible layout stress test)
    generate("data/sample_mdii_data_2.json", "schemas/cover_page_demo.json", "test2_longname_original.pdf")

    # Test 3: long tool name, redesigned layout (stress test on new design)
    generate("data/sample_mdii_data_2.json", "schemas/cover_page_redesign_v2.json", "test3_longname_redesign.pdf")
