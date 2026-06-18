"""
Ekstraksi lengkap konten PDF KBLI SE2026 ke file JSON
"""
import pdfplumber
import os
import json

DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "materi SE2026")

pdfs_to_extract = [
    "11 KBLI SE2026 1.0.pdf",
    "09 Kasus Batas SE2026.pdf",
    "02 Metodologi 2.0.pdf",
    "07 Tata Cara Pengisian Kuesioner L 5.0.pdf",
    "Penjelasan Kondef Usaha Pertanian pada SE2026.pdf",
    "06 Pemutakhiran Kuesioner P 3.0.pdf",
]

all_data = {}

for fname in pdfs_to_extract:
    fpath = os.path.join(DATA_DIR, fname)
    if not os.path.exists(fpath):
        continue
    pages = []
    with pdfplumber.open(fpath) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            tables = page.extract_tables() or []
            pages.append({
                "page": i + 1,
                "text": text,
                "tables": tables,
            })
    all_data[fname] = pages
    print(f"Extracted {len(pages)} pages from {fname}")

out_path = os.path.join(os.path.dirname(__file__), "_kbli_pdf_data.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"\nSaved to {out_path}")
print(f"Total PDF files: {len(all_data)}")
