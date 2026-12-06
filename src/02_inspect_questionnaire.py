"""Extract relevant instrument pages and render them for human/AI inspection.

Run with the bundled Python runtime containing pypdf and pypdfium2.
Rendered previews are AI inspection evidence, not completed human verification.
"""
from pathlib import Path
from PIL import Image, ImageDraw
from pypdf import PdfReader
import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/intake"
PAGES = [0, 2, 3, 5, 8, 9, 47, 48, 49]


def main():
    target = OUT / "questionnaire_previews"
    target.mkdir(exist_ok=True, parents=True)
    source = ROOT / "data/raw/survey.pdf"
    reader = PdfReader(source)
    (OUT / "relevant_questionnaire_pages.txt").write_text(
        "\n\n".join(f"PAGE {i+1}\n{reader.pages[i].extract_text()}" for i in PAGES))
    document = pdfium.PdfDocument(source)
    for i in PAGES:
        document[i].render(scale=1.2).to_pil().save(target / f"page_{i+1:02}.png")
    for j, items in enumerate([[3, 4, 6, 9], [10, 48, 49, 50]]):
        sheet = Image.new("RGB", (1400, 1900), "#dddddd")
        for k, number in enumerate(items):
            image = Image.open(target / f"page_{number:02}.png")
            image.thumbnail((690, 910))
            x, y = k % 2 * 700, k // 2 * 950
            sheet.paste(image, (x, y + 25))
            ImageDraw.Draw(sheet).text((x + 10, y + 5), f"PDF page {number}", fill="black")
        sheet.save(target / f"contact_{j}.png")
    print(f"Read {len(reader.pages)} PDF pages; extracted/rendered {len(PAGES)} relevant pages.")


if __name__ == "__main__":
    main()
