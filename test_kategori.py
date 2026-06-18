#!/usr/bin/env python3
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from kbli_rules import predict_category as classify_business_text

test_texts = [
    "jual ayam",
    "jual sayur keliling",
    "warung makan nasi goreng",
    "salon kecantikan",
    "bengkel motor",
    "ojek online",
    "petani padi",
    "industri tempe tahu",
    "ekspedisi pengiriman barang",
    "klinik gigi",
    "toko buku",
    "toko sembako"
]

print("=== Pengujian Tampilan Kategori ===\n")
for text in test_texts:
    kategori = classify_business_text(text)
    print(f"Input: {text}")
    print(f"Kategori: {kategori}")
    print("-" * 50)
