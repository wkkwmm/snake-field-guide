from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
SOURCE = json.loads((ROOT / "scripts" / "added_image_candidates.json").read_text(encoding="utf-8"))
CREDITS_PATH = ROOT / "data" / "image-credits.json"
OUT = ROOT / "assets" / "img" / "species"

CHOICES = {
    "brevicaudus": 1,
    "intermedius": 3,
    "acutus": 2,
    "kaouthia": 2,
    "macclellandi": 1,
    "tigrinus": 3,
    "subminiatus": 1,
    "mandarinus": 1,
    "radiatus": 1,
    "korros": 2,
    "mucosa": 1,
    "stolatum": 2,
    "chinensis": 3,
    "dione": 2,
    "schrenckii": 3,
    "sibynophis": 2,
    "flavozonatus": 3,
    "ruhstrati": 2,
}


def main():
    credits = json.loads(CREDITS_PATH.read_text(encoding="utf-8"))
    by_key = {item["key"]: item for item in SOURCE}
    for key, candidate_index in CHOICES.items():
        item = by_key[key]
        candidate = item["items"][candidate_index - 1]
        source_path = ROOT / candidate["local"]
        target = OUT / f"{key}.jpg"
        with Image.open(source_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
            image.save(target, "JPEG", quality=82, optimize=True, progressive=True)
        credits[key] = {
            "path": str(target.relative_to(ROOT)).replace("\\", "/"),
            "license": candidate["license"],
            "attribution": candidate["attribution"],
            "source": candidate["observation_url"],
        }
        print(f"{key}: {target.stat().st_size // 1024} KB")
    CREDITS_PATH.write_text(json.dumps(credits, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
