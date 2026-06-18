#!/usr/bin/env python3
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from kbli_2025_data import search_kbli_by_keyword
from kbli_rules import predict_category as classify_business_text
from se2026_categories import classify_skala_usaha, classify_metode_pendataan

# Reset cache
import kbli_rules
kbli_rules._compiled_patterns = None

# Simulate handle_kbli_search
text = "jual ayam"
query_lower = text.lower()

seen_codes = set()
combined = []

print("=== Simulasi Pencarian KBLI untuk 'jual ayam' ===")
print("\nHasil dari search_kbli_by_keyword:")
for kode, info, score in search_kbli_by_keyword(text):
    print(f"- KBLI {kode}: {info}, score {score}")
    if kode not in seen_codes:
        seen_codes.add(kode)
        judul = info.get('judul', info.get('nama_usaha', ''))
        combined.append((kode, judul, score, info.get('seksi', ''), info.get('deskripsi', '')))

print("\nCombined list:")
for item in combined:
    print(item)

print("\n=== Membangun Respons ===")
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
    print("".join(response_parts))
else:
    kategori = classify_business_text(text)
    print(f"Tidak ditemukan kecocokan spesifik.\nKategori umum usaha ini: {kategori}")
