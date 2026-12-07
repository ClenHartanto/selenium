"""Create one Information Form PDF per Lorraine member."""
from io import BytesIO
from pathlib import Path
import json
import re
from xml.sax.saxutils import escape

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config" / "lorraine_pdf_config.json"


def load_config():
    with CONFIG_PATH.open(encoding="utf-8-sig") as source:
        return json.load(source)


def safe_filename(value, config):
    return re.sub(
        config["invalid_characters_pattern"],
        config["replacement"],
        str(value),
    ).strip(config["strip_characters"]) or config["fallback_name"]


def main():
    config = load_config()
    data_path = PROJECT_ROOT / config["data_json"]
    template_path = PROJECT_ROOT / config["template_pdf"]
    output_dir = PROJECT_ROOT / config["output_dir"]

    with data_path.open(encoding=config["input_encoding"]) as source:
        records = json.load(source)
    if len(records) < config["minimum_records"]:
        raise SystemExit(f"No member records found in {data_path}")

    output_dir.mkdir(parents=True, exist_ok=True)
    template_page = PdfReader(str(template_path)).pages[0]
    page_size = (
        float(template_page.mediabox.width),
        float(template_page.mediabox.height),
    )
    form = config["form"]
    style = ParagraphStyle(
        form["style_name"],
        fontName=form["font_name"],
        fontSize=form["font_size"],
        leading=form["line_leading"],
        textColor=HexColor(form["text_color"]),
    )

    for index, person in enumerate(records, start=config["filename"]["index_start"]):
        buffer = BytesIO()
        page_canvas = canvas.Canvas(buffer, pagesize=page_size)
        for field in form["fields"]:
            value = Paragraph(
                escape(str(person.get(field["key"], "") or config["missing_value"])),
                style,
            )
            available_width = page_size[0] - field["x"] - form["right_margin"]
            _, height = value.wrap(available_width, field["max_height"])
            value.drawOn(page_canvas, field["x"], field["top"] - height)
        page_canvas.save()
        buffer.seek(0)

        page = PdfReader(str(template_path)).pages[0]
        page.merge_page(PdfReader(buffer).pages[0])
        writer = PdfWriter()
        writer.add_page(page)

        filename_config = config["filename"]
        name = safe_filename(person.get("column_1", ""), filename_config)
        index_text = str(index).zfill(filename_config["index_width"])
        filename = filename_config["pattern"].format(index=index_text, name=name)
        output_path = output_dir / filename
        with output_path.open("wb") as destination:
            writer.write(destination)
        print(f"Created {filename}")

    print(f"Created {len(records)} member PDFs in {output_dir}")


if __name__ == "__main__":
    main()
