import hashlib
import logging
import os
import re
import sqlite3
from typing import List, Optional

import pandas as pd

logger = logging.getLogger(__name__)


def detect_delimiter(file_path: str, candidates: Optional[List[str]] = None) -> str:
    if candidates is None:
        candidates = [";", ",", "\t", "|"]
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            sample = line.strip()
            if sample:
                break
        else:
            return ","
    scores = {d: sample.count(d) for d in candidates}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else ","


def hash_value_sha256(val: object, length: int = 16) -> str:
    if pd.isna(val):
        return ""
    return hashlib.sha256(str(val).encode()).hexdigest()[:length]


def resolve_input_path(file_path: str, base_dir: str, data_dir: str) -> str:
    if os.path.isabs(file_path) and os.path.exists(file_path):
        return file_path
    candidates = [
        file_path,
        os.path.join(base_dir, file_path),
        os.path.join(data_dir, file_path),
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    raise FileNotFoundError(
        f"File tidak ditemukan: {file_path}. "
        f"Cek di folder proyek ({base_dir}) atau folder data ({data_dir})."
    )


def validate_kbli_code(kode: str) -> bool:
    if not re.match(r'^\d{5}$', kode):
        return False
    try:
        from kbli_2025_data import KBLI_COMMON_CODES
        if kode in KBLI_COMMON_CODES:
            return True
    except ImportError:
        pass
    first_two = int(kode[:2])
    return 1 <= first_two <= 99


def extract_kbli_5_digit(text: object) -> str:
    if pd.isna(text):
        return ""
    match = re.search(r'(?:\b|KBLI\s*:?\s*|\[)(\d{5})(?:\b|\])', str(text), re.IGNORECASE)
    kode = match.group(1) if match else ""
    if kode and not validate_kbli_code(kode):
        return ""
    return kode


def part_number(filepath: str) -> int:
    match = re.search(r"_part_(\d+)\.csv$", os.path.basename(filepath))
    return int(match.group(1)) if match else 10**9


# ── KBLI Reference SQLite Database ──

KBLI_REF_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kbli_reference.db")


def create_kbli_reference_db(csv_path: str = None, db_path: str = KBLI_REF_DB) -> int:
    """Create/update SQLite database from kbli_reference.csv. Returns row count."""
    if csv_path is None:
        csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kbli_reference.csv")
    if not os.path.exists(csv_path):
        logger.warning("kbli_reference.csv tidak ditemukan, buat database kosong.")
        return 0
    df = pd.read_csv(csv_path).drop_duplicates()
    conn = sqlite3.connect(db_path)
    df.to_sql("kbli_ref", conn, if_exists="replace", index=False)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_kode ON kbli_ref(kode_kbli)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_nama ON kbli_ref(nama_usaha)")
    conn.commit()
    conn.close()
    logger.info(f"Database KBLI reference: {len(df)} baris tersimpan di {db_path}")
    return len(df)


def get_kbli_reference(db_path: str = KBLI_REF_DB) -> pd.DataFrame:
    """Load KBLI reference data from SQLite database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='kbli_ref'"
    )
    if not cursor.fetchone():
        conn.close()
        return pd.DataFrame(columns=["nama_usaha", "kode_kbli"])
    df = pd.read_sql_query("SELECT * FROM kbli_ref", conn)
    conn.close()
    if not df.empty and "search_text" not in df.columns and "nama_usaha" in df.columns:
        df["search_text"] = df["nama_usaha"].astype(str).str.lower()
    return df
