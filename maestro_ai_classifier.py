import glob
import logging
import os

import pandas as pd

from kbli_rules import PREDEFINED_CATEGORIES, predict_category

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)

OUTPUT_DIR = "MAESTRO_AI_CLASSIFIED"


def maestro_ai_classifier(data_dir: str = ".") -> None:
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    logger.info("--- MAESTRO AI: MEMULAI ANALISIS TEKS KEGIATAN USAHA ---")

    clean_files = glob.glob(os.path.join(data_dir, 'final_maestro_*.csv'))
    if not clean_files:
        logger.warning(
            f"Tidak ada file pattern 'final_maestro_*.csv' di {data_dir}. "
            "Jalankan maestro_ultimate.py terlebih dahulu."
        )
        return

    total_predicted = 0
    total_unresolved = 0

    for file_path in clean_files:
        file_name = os.path.basename(file_path)
        logger.info(f"AI sedang membaca: {file_name}...")

        df = pd.read_csv(file_path, low_memory=False)

        if 'kegiatan_usaha' in df.columns:
            df['ai_prediksi_kategori'] = df['kegiatan_usaha'].apply(predict_category)

            predicted = df['ai_prediksi_kategori'].isin(PREDEFINED_CATEGORIES)
            total_predicted += predicted.sum()
            total_unresolved += (~predicted).sum()

        output_path = os.path.join(OUTPUT_DIR, f"ai_classified_{file_name}")
        df.to_csv(output_path, index=False)

    logger.info("--- MAESTRO AI SELESAI ---")
    logger.info(f"Berhasil Ditebak oleh AI: {total_predicted} usaha")
    logger.info(f"Masih Memerlukan Verifikasi Manual: {total_unresolved} usaha")
    logger.info(f"Data cerdas tersimpan di folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    maestro_ai_classifier()
