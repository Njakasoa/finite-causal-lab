#!/usr/bin/env python3
"""Create layout contact sheets from the already exported local PDF pages.

Sheets support a review of every page's layout. They do not replace reading
the source or inspecting selected full-resolution pages for typography.
"""
import argparse
import hashlib
import json
from pathlib import Path


SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    from PIL import Image, ImageDraw, ImageFont

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("visual_folder")
    args = parser.parse_args()
    folder = SESSION / args.visual_folder
    assert folder.parent == SESSION and folder.is_dir()
    preflight = folder / "visual_preflight.json"
    data = json.loads(preflight.read_text())
    output = folder / "contacts"
    output.mkdir(exist_ok=False)
    result = {"status": "ALL_EXPORTED_PAGES_MAPPED_TO_LAYOUT_CONTACT_SHEETS",
              "visual_preflight": str(preflight.relative_to(REPO)),
              "visual_preflight_sha256": sha(preflight),
              "review_scope": "Every page layout; fine text needs source reading and full-page inspection",
              "documents": {}, "external_publication": False}
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    for kind, record in data["documents"].items():
        pages = record["selected_pages"]
        sheets = []
        for first in range(0, len(pages), 12):
            group = pages[first:first + 12]
            canvas = Image.new("RGB", (2040, 2340), "#d7dbe0")
            draw = ImageDraw.Draw(canvas)
            draw.text((20, 8), f"{kind} — pages {group[0]}–{group[-1]} — layout inspection", fill="black", font=font)
            for position, page in enumerate(group):
                source = folder / kind / f"page_{page:03d}.png"
                relative_source = str(source.relative_to(REPO))
                assert sha(source) == record["images_sha256"][relative_source]
                with Image.open(source) as original:
                    tile = original.convert("RGB")
                    tile.thumbnail((482, 716))
                x = 14 + (position % 4) * 508
                y = 42 + (position // 4) * 762
                draw.text((x, y), str(page), fill="black", font=font)
                canvas.paste(tile, (x, y + 28))
            path = output / f"{kind}_{first // 12 + 1:03d}.png"
            canvas.save(path)
            sheets.append({"path": str(path.relative_to(REPO)), "sha256": sha(path), "pages": group})
        assert [p for sheet in sheets for p in sheet["pages"]] == pages
        result["documents"][kind] = {"pdf_sha256": record["pdf_sha256"], "sheets": sheets,
                                     "all_layout_pages": pages}
    manifest = output / "manifest.json"
    manifest.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"manifest": str(manifest.relative_to(REPO)), "sha256": sha(manifest),
                      "sheets": {k: len(v["sheets"]) for k, v in result["documents"].items()}}))


if __name__ == "__main__":
    main()
