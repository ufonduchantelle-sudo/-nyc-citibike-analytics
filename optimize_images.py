
from pathlib import Path
from PIL import Image, ImageOps

IMAGE_DIR = Path("assets/images")

MAX_SIZE = (1600, 1600)
QUALITY = 85

original_total = 0
optimized_total = 0

print("\n" + "=" * 60)
print("CITI BIKE IMAGE OPTIMIZATION")
print("=" * 60)

for path in sorted(IMAGE_DIR.glob("*.jpg")):

    original_size = path.stat().st_size

    with Image.open(path) as image:

        image = ImageOps.exif_transpose(image)
        image = image.convert("RGB")

        image.thumbnail(
            MAX_SIZE,
            Image.Resampling.LANCZOS
        )

        output = path.with_suffix(".webp")

        image.save(
            output,
            format="WEBP",
            quality=QUALITY,
            method=6
        )

        dimensions = image.size

    optimized_size = output.stat().st_size

    original_total += original_size
    optimized_total += optimized_size

    reduction = (
        1 - optimized_size / original_size
    ) * 100

    print(f"\n{path.name}")
    print(f"Dimensions: {dimensions[0]} x {dimensions[1]}")
    print(f"Original: {original_size / 1024:.1f} KB")
    print(f"Optimized: {optimized_size / 1024:.1f} KB")
    print(f"Reduction: {reduction:.1f}%")

print("\n" + "=" * 60)

if original_total:
    print(f"Original total: {original_total / 1024**2:.2f} MB")
    print(f"Optimized total: {optimized_total / 1024**2:.2f} MB")
    print(
        f"Total reduction: "
        f"{(1 - optimized_total / original_total) * 100:.2f}%"
    )
else:
    print("No JPEG images found.")

print("=" * 60)
