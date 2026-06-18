"""
Baca dan print konten KBLI dari JSON ke file teks untuk dianalisis
"""
import json
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open("_analysis_structured.json", encoding="utf-8") as f:
    data = json.load(f)

kbli_pages = data["kbli_pdf_pages"]

# Print SEMUA halaman KBLI PDF
print("=== PDF 11: KBLI SE2026 1.0 - FULL CONTENT ===\n")
for pg in kbli_pages:
    print(f"\n{'='*60}")
    print(f"HALAMAN {pg['page']}")
    print('='*60)
    if pg["text"]:
        print(pg["text"])
    if pg["tables"]:
        print(f"\n--- TABLES ({len(pg['tables'])}) ---")
        for i, t in enumerate(pg["tables"]):
            print(f"Table {i+1}:")
            for row in t:
                print(f"  {row}")
