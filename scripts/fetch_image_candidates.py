from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SPECIES = [
    ("stejnegeri", "福建竹叶青蛇", "Trimeresurus stejnegeri", 30953),
    ("yunnanensis", "云南竹叶青蛇", "Trimeresurus yunnanensis", 30948),
    ("albolabris", "白唇竹叶青", "Trimeresurus albolabris", 146506),
    ("mucrosquamatus", "原矛头蝮", "Protobothrops mucrosquamatus", 30996),
    ("jerdonii", "菜花原矛头蝮", "Protobothrops jerdonii", 30998),
    ("hannah", "眼镜王蛇", "Ophiophagus hannah", 30472),
    ("multicinctus", "银环蛇", "Bungarus multicinctus", 30442),
    ("fasciatus", "金环蛇", "Bungarus fasciatus", 30448),
    ("atra", "舟山眼镜蛇", "Naja atra", 30492),
    ("nigromarginata", "翠青蛇", "Ptyas nigromarginata", 146398),
    ("prasinum", "绿锦蛇", "Gonyosoma prasinum", 539756),
    ("carinata", "王锦蛇", "Elaphe carinata", 30217),
    ("taeniura", "黑眉锦蛇", "Elaphe taeniura", 558884),
    ("dhumnades", "乌梢蛇", "Ptyas dhumnades", 28872),
    ("rufozonatus", "赤链蛇", "Lycodon rufozonatus", 539936),
    ("piscator", "渔游蛇", "Fowlea piscator", 966799),
]

ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = ROOT / "assets" / "img" / "candidates"
SHEET_PATH = ROOT / "assets" / "img" / "image-contact-sheet.jpg"
META_PATH = ROOT / "scripts" / "image_candidates.json"
USER_AGENT = "SnakeFieldGuideCourseProject/1.0 educational"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read()


def large_url(photo: dict) -> str:
    url = photo.get("url", "")
    return re.sub(r"/(square|small|medium)\.", "/large.", url)


def clean_text(value: str | None, fallback: str = "") -> str:
    if not value:
        return fallback
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value)).strip()


def load_font(size: int, bold: bool = False):
    names = ["msyhbd.ttc" if bold else "msyh.ttc", "simhei.ttf", "arial.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> None:
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    all_meta = []

    for key, cn, sci, taxon_id in SPECIES:
        params = {
            "taxon_id": taxon_id,
            "quality_grade": "research",
            "photos": "true",
            "photo_license": "cc0,cc-by,cc-by-sa",
            "per_page": 12,
            "order_by": "votes",
            "order": "desc",
        }
        url = "https://api.inaturalist.org/v1/observations?" + urllib.parse.urlencode(params)
        data = fetch_json(url)
        candidates = []

        for obs in data.get("results", []):
            for photo in obs.get("photos", []):
                license_code = (photo.get("license_code") or "").lower()
                if license_code not in {"cc0", "cc-by", "cc-by-sa"}:
                    continue
                idx = len(candidates) + 1
                path = IMAGE_DIR / f"{key}-{idx}.jpg"
                try:
                    path.write_bytes(fetch_bytes(large_url(photo)))
                except Exception as exc:
                    print(f"download failed {key}-{idx}: {exc}")
                    continue
                candidates.append(
                    {
                        "local": str(path.relative_to(ROOT)).replace("\\", "/"),
                        "photo_id": photo.get("id"),
                        "license": license_code.upper().replace("CC-", "CC "),
                        "attribution": clean_text(photo.get("attribution")),
                        "observation_url": f"https://www.inaturalist.org/observations/{obs.get('id')}",
                        "observed_on": obs.get("observed_on"),
                        "place_guess": obs.get("place_guess"),
                    }
                )
                if len(candidates) >= 3:
                    break
            if len(candidates) >= 3:
                break

        all_meta.append(
            {"key": key, "name_cn": cn, "scientific_name": sci, "taxon_id": taxon_id, "candidates": candidates}
        )
        print(f"{cn}: {len(candidates)} candidates")
        time.sleep(0.6)

    META_PATH.write_text(json.dumps(all_meta, ensure_ascii=False, indent=2), encoding="utf-8")

    cell_w, cell_h = 260, 230
    label_h = 48
    cols, rows = 6, 8
    sheet = Image.new("RGB", (cell_w * cols, cell_h * rows), "#f2efe6")
    draw = ImageDraw.Draw(sheet)
    title_font = load_font(14, bold=True)
    label_font = load_font(12)
    small_font = load_font(10)

    for idx, item in enumerate(all_meta):
        for cand_idx, candidate in enumerate(item["candidates"]):
            flat_idx = idx * 3 + cand_idx
            if flat_idx >= cols * rows:
                break
            col, row = flat_idx % cols, flat_idx // cols
            x, y = col * cell_w, row * cell_h
            try:
                img = Image.open(ROOT / candidate["local"]).convert("RGB")
                img.thumbnail((cell_w, cell_h - label_h))
                px = x + (cell_w - img.width) // 2
                py = y + (cell_h - label_h - img.height) // 2
                sheet.paste(img, (px, py))
            except Exception:
                draw.rectangle((x + 8, y + 8, x + cell_w - 8, y + cell_h - label_h - 8), fill="#ddd8cb")

            draw.rectangle((x, y + cell_h - label_h, x + cell_w, y + cell_h), fill="#fbf9f3")
            draw.text((x + 8, y + cell_h - label_h + 4), f"{idx + 1:02d}-{cand_idx + 1} {item['name_cn']}", fill="#1f2920", font=title_font)
            draw.text((x + 8, y + cell_h - 25), f"{item['scientific_name']}  {candidate['license']}", fill="#637064", font=small_font)

    sheet.save(SHEET_PATH, quality=90)
    print(f"contact sheet: {SHEET_PATH}")


if __name__ == "__main__":
    main()
