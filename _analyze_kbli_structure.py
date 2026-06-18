"""
Analisis mendalam konten KBLI dari PDF - output ke file JSON
"""
import json
import re
import os
import sys

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

with open("_kbli_pdf_data.json", encoding="utf-8") as f:
    data = json.load(f)

results = {}

# ── Analisis PDF 11: KBLI SE2026 ──
kbli_pdf = data["11 KBLI SE2026 1.0.pdf"]
kbli_pages = []
for page_data in kbli_pdf:
    pg = page_data["page"]
    txt = page_data["text"]
    tables = page_data["tables"]
    kbli_pages.append({
        "page": pg,
        "text": txt,
        "tables": tables,
    })
results["kbli_pdf_pages"] = kbli_pages

# Kasus batas
kb_pdf = data["09 Kasus Batas SE2026.pdf"]
kb_pages = []
for page_data in kb_pdf:
    kb_pages.append({
        "page": page_data["page"],
        "text": page_data["text"],
        "tables": page_data["tables"],
    })
results["kasus_batas_pages"] = kb_pages

# Metodologi
met_pdf = data["02 Metodologi 2.0.pdf"]
met_pages = []
for page_data in met_pdf:
    met_pages.append({
        "page": page_data["page"],
        "text": page_data["text"],
        "tables": page_data["tables"],
    })
results["metodologi_pages"] = met_pages

# Kuesioner L - for KBLI codes in questions
ql_pdf = data["07 Tata Cara Pengisian Kuesioner L 5.0.pdf"]
ql_pages = []
for page_data in ql_pdf:
    ql_pages.append({
        "page": page_data["page"],
        "text": page_data["text"],
        "tables": page_data["tables"],
    })
results["kuesioner_l_pages"] = ql_pages

# Pertanian
tani_pdf = data["Penjelasan Kondef Usaha Pertanian pada SE2026.pdf"]
tani_pages = []
for page_data in tani_pdf:
    tani_pages.append({
        "page": page_data["page"],
        "text": page_data["text"],
        "tables": page_data["tables"],
    })
results["pertanian_pages"] = tani_pages

with open("_analysis_structured.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"Done. Pages extracted:")
print(f"  KBLI PDF: {len(kbli_pages)}")
print(f"  Kasus Batas: {len(kb_pages)}")
print(f"  Metodologi: {len(met_pages)}")
print(f"  Kuesioner L: {len(ql_pages)}")
print(f"  Pertanian: {len(tani_pages)}")
