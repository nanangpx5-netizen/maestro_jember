import sys, os
sys.stdout.reconfigure(encoding="utf-8")

OUTPUT = "kbli_se2026_database.py"

code = []
def L(s=""): code.append(s)

L("""
KBLI SE2026 Database - Klasifikasi Baku Lapangan Usaha Indonesia 2025
Dibangun dari: PDF BPS RI - 11 KBLI SE2026 1.0.pdf, 09 Kasus Batas SE2026.pdf
               02 Metodologi 2.0.pdf
Sumber: BPS RI, Pelatihan Inda SE2026, Mei 2026
""")
# ... rest will be appended
