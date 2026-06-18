#!/usr/bin/env python3
import sys
import os
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import pandas as pd
from rapidfuzz import process, fuzz
from kbli_2025_data import search_kbli_by_keyword, get_kbli_by_code
from kbli_rules import predict_category as classify_business_text
from se2026_categories import classify_skala_usaha, classify_metode_pendataan

# Reset cache
import kbli_rules
kbli_rules._compiled_patterns = None

def load_kbli_reference():
    try:
        from utils import get_kbli_reference
        return get_kbli_reference()
    except Exception:
        pass
    csv_path = 'kbli_reference.csv'
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df['search_text'] = df['nama_usaha'].astype(str).str.lower()
        return df
    return None

df_ref = load_kbli_reference()

text = "jual buku"
query_lower = text.lower()
seen_codes = set()
combined = []

print("=== Simulasi Pencarian dengan kbli_reference.csv ===")
print(f"Input: {text}\n")

for kode, info, score in search_kbli_by_keyword(text):
    if kode not in seen_codes:
        seen_codes.add(kode)
        combined.append((kode, info.get('judul', info.get('nama_usaha', '')), score, info.get('seksi', ''), info.get('deskripsi', '')))

if df_ref is not None:
    choices = df_ref['search_text']
    fuzzy = process.extract(query_lower, choices, scorer=fuzz.WRatio, limit=5)
    print(f"\nHasil fuzzy search di kbli_reference.csv:")
    for ftext, score, idx in fuzzy:
        print(f"- {ftext} (score: {score})")
        if score > 60:
            row = df_ref.iloc[idx]
            kode = row['kode_kbli']
            if kode not in seen_codes:
                seen_codes.add(kode)
                info = get_kbli_by_code(kode)
                judul = info.get('judul', row['nama_usaha']) if info else row['nama_usaha']
                deskripsi = info.get('deskripsi', '') if info else ''
                seksi = info.get('seksi', '') if info else ''
                combined.append((kode, judul, score, seksi, deskripsi))
                print(f"  → Ditambahkan ke hasil: KBLI {kode} - {judul}")

combined.sort(key=lambda x: -x[2])

if combined:
    response_parts = [f"🔍 Hasil Temuan MAESTRO JEMBER:\n"]
    for kode, judul, score, seksi, deskripsi in combined[:5]:
        skala = classify_skala_usaha(kode, seksi if seksi else None)
        metode = classify_metode_pendataan(skala)
        kategori = classify_business_text(judul)
        response_parts.append(
            f"\n<b>KBLI {kode}</b> — {judul} (<b>Skor: {score}%</b>)"
        )
        if seksi:
            response_parts.append(f"\nSeksi: {seksi}")
        response_parts.append(f"\nKategori: {kategori}")
        if deskripsi:
            response_parts.append(f"\nDeskripsi: {deskripsi}")
        response_parts.append(f"\nSkala: {skala} | Metode SE2026: {metode}")
    print("\n=== Respons Bot ===")
    print("".join(response_parts))
