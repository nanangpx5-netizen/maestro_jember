import logging
import os
import re
from pathlib import Path

import pandas as pd

from utils import create_kbli_reference_db, detect_delimiter, extract_kbli_5_digit

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIRS = [
    BASE_DIR,
    BASE_DIR / "MAESTRO_OUTPUT",
    BASE_DIR / "MAESTRO_FINAL_RESULTS",
    BASE_DIR / "MAESTRO_AI_CLASSIFIED",
]
FILE_PATTERNS = [
    "maestro_direktori_usaha_*.csv",
    "clean_maestro_part_*.csv",
    "final_maestro_*.csv",
]
USAHA_PATTERN = re.compile(r"Kegiatan Usaha:\s*(.*?)(?:,|$;|\])")


def discover_files() -> list:
    found_files = []
    for folder in OUTPUT_DIRS:
        if not folder.exists():
            continue
        for pattern in FILE_PATTERNS:
            found_files.extend(folder.glob(pattern))
    return sorted({path.resolve() for path in found_files})


def resolve_kegiatan_column(file_path: str, delimiter: str):
    headers = pd.read_csv(file_path, sep=delimiter, nrows=0)
    columns_map = {column.lower(): column for column in headers.columns}
    return columns_map.get("kegiatan_usaha")


def extract_info(text: object):
    text_str = str(text)
    usaha_match = USAHA_PATTERN.search(text_str)
    nama_usaha = usaha_match.group(1).strip() if usaha_match else ""
    kode_kbli = extract_kbli_5_digit(text_str)
    return nama_usaha, kode_kbli


def main():
    logger.info("MAESTRO sedang membangun Database KBLI Jember...")

    files = discover_files()
    if not files:
        logger.error("File data tidak ditemukan.")
        logger.error(
            f"Folder yang dicek: {', '.join(str(p) for p in OUTPUT_DIRS)}"
        )
        raise SystemExit(1)

    logger.info(f"Ditemukan {len(files)} file. Memulai ekstraksi...")

    skipped_files = []
    df_final = None

    for file_path in files:
        try:
            delimiter = detect_delimiter(file_path)
            kegiatan_column = resolve_kegiatan_column(file_path, delimiter)
            if not kegiatan_column:
                skipped_files.append(
                    (file_path.name, "kolom kegiatan_usaha tidak ditemukan")
                )
                continue

            df_chunk = pd.read_csv(
                file_path,
                sep=delimiter,
                usecols=[kegiatan_column],
                low_memory=False,
            )
            df_chunk = df_chunk.rename(
                columns={kegiatan_column: "kegiatan_usaha"}
            )

            if df_final is None:
                df_final = df_chunk
            else:
                df_final = pd.concat(
                    [df_final, df_chunk], ignore_index=True
                )

            logger.info(f"  Membaca: {file_path.name}")
        except Exception as exc:
            skipped_files.append((file_path.name, str(exc)))

    if skipped_files:
        logger.warning("Beberapa file dilewati:")
        for file_name, reason in skipped_files:
            logger.warning(f"  - {file_name}: {reason}")

    if df_final is None or df_final.empty:
        logger.error("Tidak ada data kegiatan_usaha yang bisa diproses.")
        raise SystemExit(1)

    df_final = df_final.dropna().drop_duplicates()

    if df_final.empty:
        logger.error("Semua data kegiatan_usaha kosong setelah dibersihkan.")
        raise SystemExit(1)

    logger.info("Mengekstrak KBLI dari teks...")
    extracted = df_final["kegiatan_usaha"].apply(extract_info)
    df_result = pd.DataFrame(
        extracted.tolist(), columns=["nama_usaha", "kode_kbli"]
    )
    df_result = df_result[df_result["kode_kbli"] != ""].drop_duplicates()

    output_path = BASE_DIR / "kbli_reference.csv"
    df_result.to_csv(output_path, index=False)

    logger.info(
        f"BERHASIL! {len(df_result)} referensi KBLI Jember siap digunakan."
    )
    logger.info(f"CSV output: {output_path}")

    rows = create_kbli_reference_db(str(output_path))
    logger.info(f"SQLite database: {rows} baris tersimpan.")
    logger.info("Silakan restart aplikasi sekarang.")


if __name__ == "__main__":
    main()
