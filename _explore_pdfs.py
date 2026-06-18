"""
Script eksplorasi PDF SE2026 - ekstrak teks untuk analisis struktur data KBLI
"""
import pdfplumber
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "materi SE2026")

TARGET_FILES = [
    "11 KBLI SE2026 1.0.pdf",
    "07 Tata Cara Pengisian Kuesioner L 5.0.pdf",
    "01 Penjelasan Umum 2.0.pdf",
    "02 Metodologi 2.0.pdf",
    "09 Kasus Batas SE2026.pdf",
    "Penjelasan Kondef Usaha Pertanian pada SE2026.pdf",
]

for fname in TARGET_FILES:
    fpath = os.path.join(DATA_DIR, fname)
    if not os.path.exists(fpath):
        print(f"[SKIP] {fname}")
        continue

    print(f"\n{'='*70}")
    print(f"FILE: {fname}")
    print('='*70)

    with pdfplumber.open(fpath) as pdf:
        total_pages = len(pdf.pages)
        print(f"Total halaman: {total_pages}")

        # Ekstrak 5 halaman pertama untuk analisis struktur
        for i, page in enumerate(pdf.pages[:5]):
            text = page.extract_text()
            tables = page.extract_tables()
            print(f"\n--- Halaman {i+1} ---")
            if text:
                print(text[:800])
            if tables:
                print(f"  [Tabel ditemukan: {len(tables)} tabel]")
                for t in tables[:1]:
                    print(f"  Row contoh: {t[:3]}")
