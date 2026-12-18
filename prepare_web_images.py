
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "assets" / "images"
OUTPUT = SOURCE / "web"

OUTPUT.mkdir(exist_ok=True)

# Homepage hero
with Image.open(SOURCE / "diogomiranda.webp") as image:

    hero = ImageOps.fit(
        image.convert("RGB"),
        (1200, 1000),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.95)
    )

    hero.save(
        OUTPUT / "hero.webp",
        quality=88,
        method=6
    )

# Research photography
for path in SOURCE.glob("*.webp"):

    with Image.open(path) as image:

        thumbnail = ImageOps.fit(
            image.convert("RGB"),
            (900, 600),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.7)
        )

        thumbnail.save(
            OUTPUT / path.name,
            quality=85,
            method=6
        )

        print(f"Prepared: {path.name}")

print("\nWebsite photography ready.")
