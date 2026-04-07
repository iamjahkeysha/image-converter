import os
from PIL import Image

RAW_FOLDER = "raw"
OUTPUT_FOLDER = "converted"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

files = [f for f in os.listdir(RAW_FOLDER) if f.lower().endswith(".jpg") or f.lower().endswith(".jpeg")]

if not files:
    print("No JPG files found in the raw folder.")
else:
    for filename in files:
        input_path = os.path.join(RAW_FOLDER, filename)
        output_name = os.path.splitext(filename)[0] + ".png"
        output_path = os.path.join(OUTPUT_FOLDER, output_name)

        image = Image.open(input_path).convert("RGB")
        image.save(output_path, format="PNG")
        print(f"Converted: {filename} → {output_name}")

    print(f"\nDone! {len(files)} file(s) converted.")
