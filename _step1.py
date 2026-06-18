import os, sys
sys.stdout.reconfigure(encoding="utf-8")

# ============================================================
# kbli_se2026_database.py
# Database lengkap KBLI 2025 untuk SE2026
# Sumber: PDF BPS RI - 11 KBLI SE2026 1.0.pdf + Kasus Batas SE2026
# ============================================================
lines = []
lines.append('"""')
lines.append('KBLI SE2026 Database - Klasifikasi Baku Lapangan Usaha Indonesia 2025')
lines.append('dalam Pelaksanaan Sensus Ekonomi 2026')
lines.append('')
lines.append('Sumber resmi:')
lines.append('  - BPS RI: KBLI 2025 dalam Pelaksanaan SE2026 (Mei 2026)')
lines.append('  - PDF: 11 KBLI SE2026 1.0.pdf (79 halaman)')
lines.append('  - PDF: 09 Kasus Batas SE2026.pdf (48 halaman)')
lines.append('  - PDF: 02 Metodologi 2.0.pdf (68 halaman)')
lines.append('"""')
lines.append('')

out = "\n".join(lines)
with open("kbli_se2026_database.py", "w", encoding="utf-8") as f:
    f.write(out)
print("Header written:", len(out), "chars")
