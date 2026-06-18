"""
Ekstraksi lengkap dari PDF KBLI SE2026 untuk membangun database KBLI 2025
"""
import pdfplumber
import os
import re
import json

DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "materi SE2026")

def extract_all_text_from_pdf(filename):
    fpath = os.path.join(DATA_DIR, filename)
    pages_data = []
    with pdfplumber.open(fpath) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            tables = page.extract_tables() or []
            pages_data.append({
                "page": i + 1,
                "text": text,
                "tables": tables
            })
    return pages_data

# Ekstrak semua PDF yang relevan
pdfs_to_extract = [
    "11 KBLI SE2026 1.0.pdf",
    "09 Kasus Batas SE2026.pdf",
    "02 Metodologi 2.0.pdf",
    "07 Tata Cara Pengisian Kuesioner L 5.0.pdf",
    "Penjelasan Kondef Usaha Pertanian pada SE2026.pdf",
]

for fname in pdfs_to_extract:
    fpath = os.path.join(DATA_DIR, fname)
    if not os.path.exists(fpath):
        continue
    print(f"\n{'='*80}")
    print(f"PDF: {fname}")
    print('='*80)
    
    with pdfplumber.open(fpath) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            tables = page.extract_tables() or []
            if text.strip():
                print(f"\n[HAL {i+1}]")
                print(text[:2000])
                if tables:
                    for t in tables:
                        print(f"  TABLE: {t[:5]}")
