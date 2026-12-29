from pathlib import Path
import pymupdf

# Resolve paths relative to this script's folder
BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR.parent / "Files" / "notes-funs.pdf"
OUT_DIR = BASE_DIR.parent / "Rendered" / "notes-fun"

# Create output folder if it doesn't exist
OUT_DIR.mkdir(parents=True, exist_ok=True)

doc = pymupdf.open(str(PDF_PATH))

for page in doc:
    pix = page.get_pixmap()
    pix.save(str(OUT_DIR / f"page-{page.number}.png"))

doc.close()
print(f"Rendered {len(doc)} pages to {OUT_DIR}")