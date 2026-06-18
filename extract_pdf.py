
import pdfplumber
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "materi SE2026")
pdf_path = os.path.join(DATA_DIR, "11 KBLI SE2026 1.0.pdf")

all_data = []
with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""
        tables = page.extract_tables() or []
        all_data.append({
            "page": i + 1,
            "text": text,
            "tables": tables
        })
        print(f"Extracted page {i+1}")

out_path = os.path.join(os.path.dirname(__file__), "kbli_extracted.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)
print(f"Saved to {out_path}")
