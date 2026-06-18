import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

DB_CONTENT = r'''
"""
KBLI SE2026 Database
Dibangun dari: data/materi SE2026/11 KBLI SE2026 1.0.pdf
                data/materi SE2026/09 Kasus Batas SE2026.pdf
                data/materi SE2026/02 Metodologi 2.0.pdf
Sumber resmi: BPS RI, KBLI 2025 dalam Pelaksanaan SE2026
"""
WRITTEN = True
'''

with open("kbli_se2026_database.py", "w", encoding="utf-8") as f:
    f.write(DB_CONTENT)
print("done")
