#!/usr/bin/env python3
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from kbli_rules import predict_category

test_cases = [
    "Jual ayam potong di pasar",
    "Pedagang daging sapi",
    "Toko sembako keliling",
    "Warung makan nasi goreng",
    "Jasa ojek online",
    "Bengkel reparasi motor",
    "Salon kecantikan dan potong rambut",
    "Praktik dokter umum",
    "Sekolah dasar negeri",
    "Petani padi dan jagung",
    "Industri tempe tahu",
    "Ekspedisi pengiriman barang",
    "Jual ikan segar di pasar",
    "Klinik gigi",
    "Toko buku dan alat tulis"
]

print("=== Pengujian Sistem Klasifikasi MAESTRO JEMBER ===\n")
for text in test_cases:
    category = predict_category(text)
    print(f"Usaha: {text}")
    print(f"Kategori: {category}")
    print("-" * 60)

print("\nPengujian selesai!")
