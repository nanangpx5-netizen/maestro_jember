import logging
import os
from typing import List

import pandas as pd

from utils import detect_delimiter, hash_value_sha256, resolve_input_path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "MAESTRO_OUTPUT")


def maestro_processor(
    file_path: str,
    sensitive_columns: List[str],
    row_limit: int = 50000,
) -> None:
    file_path = resolve_input_path(file_path, BASE_DIR, DATA_DIR)
    file_name = os.path.splitext(os.path.basename(file_path))[0]
    output_dir = OUTPUT_DIR

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    logger.info("--- MAESTRO JEMBER START ---")
    logger.info(f"Memproses file: {file_path}")
    delimiter = detect_delimiter(file_path)
    logger.info(f"Delimiter terdeteksi: '{delimiter}'")

    reader = pd.read_csv(
        file_path,
        sep=delimiter,
        chunksize=row_limit,
        low_memory=False,
    )

    chunk_count = 0
    for i, chunk in enumerate(reader):
        chunk_count = i + 1
        columns_map = {col.lower(): col for col in chunk.columns}

        for col in sensitive_columns:
            chunk_col = columns_map.get(col.lower())
            if chunk_col:
                chunk[chunk_col] = chunk[chunk_col].apply(hash_value_sha256)

        output_file = os.path.join(
            output_dir, f"maestro_{file_name}_part_{chunk_count}.csv"
        )
        chunk.to_csv(output_file, index=False)
        logger.info(
            f"[Part {chunk_count}] Berhasil dianonimkan dan disimpan ke: {output_file}"
        )

    logger.info(f"--- PROSES SELESAI: {chunk_count} File siap di MAESTRO_OUTPUT ---")

    # Build KBLI reference index
    try:
        from build_index import main as build_index_main
        build_index_main()
    except Exception as exc:
        logger.warning(f"Gagal membangun indeks KBLI: {exc}")


kolom_rahasia = ['NAMA_PEMILIK', 'NOMOR_TELEPON', 'ALAMAT_DETAIL', 'NIK']
file_input = 'direktori_usaha_full_all_columns_2026.csv'

if __name__ == "__main__":
    maestro_processor(file_input, kolom_rahasia)
