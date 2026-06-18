#!/usr/bin/env python3
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from kbli_rules import predict_category as classify_business_text

# Reset cache
import kbli_rules
kbli_rules._compiled_patterns = None

# Simulasi ketika tidak ada hasil pencarian KBLI
text = "jual ayam"
kategori = classify_business_text(text)

print("=== Simulasi Ketika Tidak Ada Hasil Pencarian ===")
print(f"Input pengguna: {text}")
print(f"Kategori umum: {kategori}")
print()
print("Respons bot:")
print(f"Tidak ditemukan kecocokan spesifik.")
print(f"Kategori umum usaha ini: {kategori}")
print(f"Tip: Coba gunakan kata kunci lebih spesifik, atau ketik /kbli untuk lihat seksi KBLI.")
