from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "img" / "species"
OUT.mkdir(parents=True, exist_ok=True)

CHOICES = {
    "stejnegeri": ("assets/img/candidates/stejnegeri-2.jpg", "CC BY", "(c) Austin 0201", "https://www.inaturalist.org/observations/9506253"),
    "yunnanensis": ("assets/img/candidates/yunnanensis-2.jpg", "CC BY", "(c) Ian Dugdale", "https://www.inaturalist.org/observations/313451482"),
    "albolabris": ("assets/img/candidates/albolabris-2.jpg", "CC BY", "(c) sucker69420", "https://www.inaturalist.org/observations/338290700"),
    "mucrosquamatus": ("assets/img/candidates/mucrosquamatus-3.jpg", "CC BY", "(c) Jay Paroline", "https://www.inaturalist.org/observations/325814121"),
    "jerdonii": ("assets/img/candidates/jerdonii-1.jpg", "CC BY", "(c) joho tayu", "https://www.inaturalist.org/observations/205076835"),
    "hannah": ("assets/img/candidates/hannah-2.jpg", "CC0", "Public domain", "https://www.inaturalist.org/observations/409096686"),
    "multicinctus": ("assets/img/candidates/multicinctus-1.jpg", "CC BY", "(c) Yung-Lun Lin", "https://www.inaturalist.org/observations/390793049"),
    "fasciatus": ("assets/img/candidates-extra/Bungarus-5.jpg", "CC BY", "(c) Kai Squires", "https://www.inaturalist.org/observations/338141331"),
    "atra": ("assets/img/candidates-extra/Naja-3.jpg", "CC BY", "(c) Ioannis Magouras", "https://www.inaturalist.org/observations/193039625"),
    "major": ("assets/img/candidates-extra/PtyasMajor-4.jpg", "CC BY", "(c) portioid", "https://www.inaturalist.org/observations/13547972"),
    "prasinum": ("assets/img/candidates/prasinum-1.jpg", "CC BY", "(c) Brodie Cass Talbott", "https://www.inaturalist.org/observations/183092158"),
    "carinata": ("assets/img/candidates-extra/Elaphe-4.jpg", "CC0", "Public domain", "https://www.inaturalist.org/observations/146017875"),
    "taeniura": ("assets/img/candidates-extra/Orthriophis-4.jpg", "CC BY-SA", "(c) B. P. White", "https://www.inaturalist.org/observations/61370802"),
    "dhumnades": ("assets/img/candidates-extra/Ptyas-2.jpg", "CC BY", "(c) Yung-Lun Lin", "https://www.inaturalist.org/observations/197523953"),
    "rufozonatus": ("assets/img/candidates-extra/Lycodon-1.jpg", "CC BY", "(c) Jay Paroline", "https://www.inaturalist.org/observations/363307404"),
    "piscator": ("assets/img/candidates-extra/Fowlea-4.jpg", "CC BY", "(c) Ian Dugdale", "https://www.inaturalist.org/observations/301530847"),
}


def main() -> None:
    credits = {}
    for key, (source, license_name, attribution, observation_url) in CHOICES.items():
        source_path = ROOT / source
        target = OUT / f"{key}.jpg"
        with Image.open(source_path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
            image.save(target, "JPEG", quality=82, optimize=True, progressive=True)
        credits[key] = {
            "path": str(target.relative_to(ROOT)).replace("\\", "/"),
            "license": license_name,
            "attribution": attribution,
            "source": observation_url,
        }
        print(f"{key}: {target.stat().st_size // 1024} KB")
    (ROOT / "data" / "image-credits.json").write_text(
        json.dumps(credits, ensure_ascii=False, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
