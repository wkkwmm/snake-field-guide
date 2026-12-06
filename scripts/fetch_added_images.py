from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SPECIES = [
    ("brevicaudus", "短尾蝮", "Gloydius brevicaudus", 101504),
    ("intermedius", "中介蝮", "Gloydius intermedius", 101505),
    ("acutus", "尖吻蝮", "Deinagkistrodon acutus", 30685),
    ("kaouthia", "孟加拉眼镜蛇", "Naja kaouthia", 106447),
    ("macclellandi", "中华珊瑚蛇", "Sinomicrurus macclellandi", 30419),
    ("tigrinus", "虎斑颈槽蛇", "Rhabdophis tigrinus", 28829),
    ("subminiatus", "红脖颈槽蛇", "Rhabdophis subminiatus", 28827),
    ("mandarinus", "玉斑锦蛇", "Euprepiophis mandarinus", 30254),
    ("radiatus", "三索锦蛇", "Coelognathus radiatus", 30235),
    ("korros", "灰鼠蛇", "Ptyas korros", 28870),
    ("mucosa", "滑鼠蛇", "Ptyas mucosa", 28868),
    ("stolatum", "草腹链蛇", "Amphiesma stolatum", 29832),
    ("chinensis", "中国水蛇", "Myrrophis chinensis", 318724),
    ("dione", "白条锦蛇", "Elaphe dione", 30282),
    ("schrenckii", "棕黑锦蛇", "Elaphe schrenckii", 30231),
    ("sibynophis", "黑头剑蛇", "Sibynophis chinensis", 28672),
    ("flavozonatus", "黄链蛇", "Lycodon flavozonatus", 539929),
    ("ruhstrati", "黑背白环蛇", "Lycodon ruhstrati", 67713),
]

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "img" / "added-candidates"
SHEET = ROOT / "assets" / "img" / "added-contact-sheet.jpg"
META = ROOT / "scripts" / "added_image_candidates.json"
UA = "SnakeFieldGuideCourseProject/1.0 educational"


def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=50) as response:
        return response.read()


def fetch_json(url: str):
    return json.loads(fetch_bytes(url))


def large_url(photo: dict) -> str:
    return re.sub(r"/(square|small|medium)\.", "/large.", photo.get("url", ""))


def font(size: int, bold: bool = False):
    for name in ["msyhbd.ttc" if bold else "msyh.ttc", "simhei.ttf", "arial.ttf"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    all_meta = []
    for key, cn, sci, taxon_id in SPECIES:
        params = {
            "taxon_id": taxon_id,
            "quality_grade": "research",
            "photos": "true",
            "photo_license": "cc0,cc-by,cc-by-sa",
            "per_page": 20,
            "order_by": "votes",
            "order": "desc",
        }
        data = fetch_json("https://api.inaturalist.org/v1/observations?" + urllib.parse.urlencode(params))
        items = []
        for obs in data.get("results", []):
            photo = next(
                (p for p in obs.get("photos", []) if (p.get("license_code") or "").lower() in {"cc0", "cc-by", "cc-by-sa"}),
                None,
            )
            if not photo:
                continue
            index = len(items) + 1
            path = OUT / f"{key}-{index}.jpg"
            try:
                path.write_bytes(fetch_bytes(large_url(photo)))
            except Exception as exc:
                print(f"skip {key}-{index}: {exc}")
                continue
            items.append(
                {
                    "local": str(path.relative_to(ROOT)).replace("\\", "/"),
                    "license": (photo.get("license_code") or "").upper().replace("CC-", "CC "),
                    "attribution": re.sub(r"<[^>]+>", "", photo.get("attribution") or ""),
                    "photo_id": photo.get("id"),
                    "observation_url": f"https://www.inaturalist.org/observations/{obs.get('id')}",
                    "place": obs.get("place_guess"),
                    "date": obs.get("observed_on"),
                }
            )
            if len(items) >= 3:
                break
        print(f"{cn}: {len(items)}")
        all_meta.append({"key": key, "name_cn": cn, "scientific_name": sci, "taxon_id": taxon_id, "items": items})
        time.sleep(0.6)

    META.write_text(json.dumps(all_meta, ensure_ascii=False, indent=2), encoding="utf-8")

    cell_w, cell_h, label_h = 260, 230, 48
    cols, rows = 6, 9
    sheet = Image.new("RGB", (cell_w * cols, cell_h * rows), "#f2efe6")
    draw = ImageDraw.Draw(sheet)
    title_font = font(14, True)
    small_font = font(10)
    for species_index, species in enumerate(all_meta):
        for candidate_index, item in enumerate(species["items"]):
            flat = species_index * 3 + candidate_index
            col, row = flat % cols, flat // cols
            x, y = col * cell_w, row * cell_h
            try:
                image = Image.open(ROOT / item["local"]).convert("RGB")
                image.thumbnail((cell_w, cell_h - label_h))
                sheet.paste(image, (x + (cell_w - image.width) // 2, y + (cell_h - label_h - image.height) // 2))
            except Exception:
                draw.rectangle((x + 8, y + 8, x + cell_w - 8, y + cell_h - label_h - 8), fill="#ddd8cb")
            draw.rectangle((x, y + cell_h - label_h, x + cell_w, y + cell_h), fill="#fbf9f3")
            draw.text((x + 8, y + cell_h - label_h + 4), f"{species_index + 1:02d}-{candidate_index + 1} {species['name_cn']}", fill="#1f2920", font=title_font)
            draw.text((x + 8, y + cell_h - 25), f"{species['scientific_name']}  {item['license']}", fill="#637064", font=small_font)
    sheet.save(SHEET, quality=90)
    print(f"Saved {SHEET}")


if __name__ == "__main__":
    main()
