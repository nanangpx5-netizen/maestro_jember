#!/usr/bin/env python3
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from kbli_rules import predict_category as classify_business_text

# Reset compiled patterns untuk memastikan perubahan kbbi_rules.py terpengaruh
import kbli_rules
kbli_rules._compiled_patterns = None

# Test case 1: Judul KBLI peternakan
text1 = "Peternakan Ayam Ras Pedaging"
kat1 = classify_business_text(text1)
print(f"Test 1: {text1}")
print(f"Kategori: {kat1}")
print()

# Test case 2: Pengguna mencari "jual ayam"
text2 = "jual ayam"
kat2 = classify_business_text(text2)
print(f"Test 2: {text2}")
print(f"Kategori: {kat2}")
print()

# Test case 3: Judul KBLI perdagangan daging
text3 = "Perdagangan Eceran Daging dan Ikan"
kat3 = classify_business_text(text3)
print(f"Test 3: {text3}")
print(f"Kategori: {kat3}")
print()

# Test case 4: "Pedagang ayam di pasar"
text4 = "Pedagang ayam di pasar"
kat4 = classify_business_text(text4)
print(f"Test 4: {text4}")
print(f"Kategori: {kat4}")
