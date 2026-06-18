import glob
import logging
import os
import shutil

import pandas as pd

from kbli_rules import PREDEFINED_CATEGORIES, predict_category
from se2026_categories import (
    classify_metode_pendataan,
    classify_skala_usaha,
    validate_bentuk_badan_hukum,
    validate_kategori_wilayah,
    validate_status_usaha,
)
from utils import extract_kbli_5_digit, part_number

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SPLIT_DIR = os.path.join(BASE_DIR, "MAESTRO_OUTPUT")
OUTPUT_DIR = os.path.join(BASE_DIR, "MAESTRO_FINAL_RESULTS")


def _lookup_seksi(kbli_5_digit: str) -> str:
    if not kbli_5_digit:
        return ""
    try:
        from kbli_2025_data import get_kbli_by_code
        info = get_kbli_by_code(kbli_5_digit)
        return info["seksi"] if info else ""
    except Exception:
        return ""


def resolve_input_files(input_pattern: str) -> list:
    if os.path.isabs(input_pattern):
        patterns = [input_pattern]
    else:
        patterns = [
            os.path.join(DEFAULT_SPLIT_DIR, input_pattern),
            os.path.join(BASE_DIR, input_pattern),
        ]

    file_list = []
    for pattern in patterns:
        file_list.extend(glob.glob(pattern))

    unique_files = sorted(set(file_list), key=part_number)
    return unique_files


def maestro_ultimate_process(input_pattern: str = 'maestro_direktori_usaha_*.csv') -> None:
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    file_list = resolve_input_files(input_pattern)
    if not file_list:
        logger.error(f"Tidak ditemukan file dengan pola {input_pattern}")
        logger.error(f"Pencarian dilakukan di: {DEFAULT_SPLIT_DIR} dan {BASE_DIR}")
        return

    logger.info(f"--- MAESTRO JEMBER: MEMULAI PROSES TERPADU ({len(file_list)} FILE) ---")

    total_raw = 0
    total_clean = 0
    total_sbr_validated = 0
    total_ai_predicted = 0

    terminal_width = shutil.get_terminal_size().columns

    for file_path in file_list:
        file_name = os.path.basename(file_path)
        msg = f"Processing: {file_name}..."
        print(f"{msg:<{terminal_width}}", end="\r")

        df = pd.read_csv(file_path, low_memory=False)
        total_raw += len(df)

        if 'status_perusahaan' in df.columns:
            df = df[df['status_perusahaan'] != 'Duplikat']

        if 'kegiatan_usaha' in df.columns:
            df['kbli_5_digit'] = df['kegiatan_usaha'].apply(extract_kbli_5_digit)

            mask_empty = df['kbli_5_digit'] == ""
            df['status_klasifikasi'] = "Extracted from Text"
            df.loc[mask_empty, 'status_klasifikasi'] = df.loc[mask_empty, 'kegiatan_usaha'].apply(predict_category)
        else:
            df['kbli_5_digit'] = ""
            df['status_klasifikasi'] = "Manual Verification Required"

        # --- SE2026 Additional Categories ---
        df['seksi_kbli'] = df['kbli_5_digit'].apply(_lookup_seksi)
        def _row_skala(row):
            jml = None
            if 'jumlah_pekerja' in df.columns:
                try:
                    jml = float(row['jumlah_pekerja'])
                except (ValueError, TypeError):
                    jml = None
            omzet_val = None
            if 'omzet' in df.columns:
                try:
                    omzet_val = float(row['omzet'])
                except (ValueError, TypeError):
                    omzet_val = None
            aset_val = None
            if 'aset' in df.columns:
                try:
                    aset_val = float(row['aset'])
                except (ValueError, TypeError):
                    aset_val = None
            return classify_skala_usaha(
                row['kbli_5_digit'], row.get('seksi_kbli', ''),
                jumlah_pekerja=jml, omzet=omzet_val, aset=aset_val
            )

        df['skala_usaha'] = df.apply(_row_skala, axis=1)
        df['metode_pendataan'] = df['skala_usaha'].apply(classify_metode_pendataan)

        if 'bentuk_badan_hukum' in df.columns:
            df['bentuk_badan_hukum_valid'] = df['bentuk_badan_hukum'].apply(
                lambda x: x if validate_bentuk_badan_hukum(str(x).strip()) else ""
            )
        else:
            df['bentuk_badan_hukum'] = ""

        if 'status_perusahaan' in df.columns:
            df['status_usaha'] = df['status_perusahaan'].apply(
                lambda x: x if validate_status_usaha(str(x).strip()) else ""
            )
        else:
            df['status_usaha'] = ""

        # Filter SE2026 Coverage
        def _coverage_filter(row):
            if row.get('seksi_kbli') in ['P', 'U']:
                return "Di Luar Cakupan SE2026"
            return row['status_usaha']
            
        df['status_usaha'] = df.apply(_coverage_filter, axis=1)

        if 'kategori_wilayah' in df.columns:
            df['kategori_wilayah_valid'] = df['kategori_wilayah'].apply(
                lambda x: x if validate_kategori_wilayah(str(x).strip()) else ""
            )
        else:
            df['kategori_wilayah'] = ""

        total_clean += len(df)
        total_sbr_validated += (df['status_klasifikasi'] == "Extracted from Text").sum()
        total_ai_predicted += df['status_klasifikasi'].isin(PREDEFINED_CATEGORIES).sum()

        df.to_csv(os.path.join(OUTPUT_DIR, f"final_maestro_{file_name}"), index=False)

    print()
    logger.info("--- MAESTRO JEMBER SELESAI ---")
    logger.info(f"Total Data Masuk            : {total_raw}")
    logger.info(f"Total Data Bersih           : {total_clean}")
    logger.info(f"Diekstrak dari Teks         : {total_sbr_validated}")
    logger.info(f"Terklasifikasi oleh AI      : {total_ai_predicted}")
    logger.info(f"Folder Output               : {OUTPUT_DIR}")


if __name__ == "__main__":
    maestro_ultimate_process()
