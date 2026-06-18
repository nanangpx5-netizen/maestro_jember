import logging
import os
import re

import pandas as pd
from rapidfuzz import process, fuzz
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    filters,
)

from kbli_2025_data import (
    KBLI_COMMON_CODES,
    KBLI_SECTIONS,
    get_kbli_by_code,
    get_section_info,
    search_kbli_by_keyword,
)
from kbli_rules import predict_category as classify_business_text
from se2026_categories import (
    classify_metode_pendataan,
    classify_skala_usaha,
)
from se2026_knowledge import (
    SE2026_INFO,
    SE2026_FAQ,
    get_se2026_info,
    get_faq_answer,
)
from maestro_training import (
    MATERI, QUIZ, SIMULASI, STUDI_KASUS,
    get_user_progress, mark_module_completed, save_quiz_result,
    save_simulasi_result, get_user_summary, get_module,
    get_quiz_by_module, get_simulasi_by_id, get_studi_kasus_by_id,
)

# --- VERSION INFO ---
try:
    from se2026_categories import KBLI_KE_SKALA
    _num_cat_sections = len(KBLI_KE_SKALA)
except Exception:
    _num_cat_sections = 0

BOT_VERSION = {
    "kbli_2025_data": f"{len(KBLI_COMMON_CODES)} kode, {len(KBLI_SECTIONS)} seksi",
    "se2026_categories": f"{_num_cat_sections} seksi terklasifikasi",
    "se2026_knowledge": f"{len(SE2026_FAQ)} FAQ, 6 topik SE2026",
}

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Token bot (dapatkan dari @BotFather di Telegram)
# WAJIB: Set environment variable MAESTRO_TELEBOT_TOKEN
TOKEN = os.environ.get("MAESTRO_TELEBOT_TOKEN")
if not TOKEN:
    raise RuntimeError(
        "MAESTRO_TELEBOT_TOKEN tidak ditemukan.\n"
        "Set environment variable MAESTRO_TELEBOT_TOKEN sebelum menjalankan bot.\n"
        "Contoh: export MAESTRO_TELEBOT_TOKEN='your_token_here'"
    )


def load_kbli_reference():
    try:
        from utils import get_kbli_reference
        return get_kbli_reference()
    except Exception:
        pass
    csv_path = os.path.join(os.path.dirname(__file__), 'kbli_reference.csv')
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df['search_text'] = df['nama_usaha'].astype(str).str.lower()
        logger.info(f"Memuat {len(df)} referensi KBLI dari kbli_reference.csv")
        return df
    logger.warning("kbli_reference.csv tidak ditemukan.")
    return None


df_ref = load_kbli_reference()


def _build_kbli_section_text() -> str:
    lines = ["**KBLI 2025 — 21 Seksi (A-U):**\n"]
    for letter, info in sorted(KBLI_SECTIONS.items()):
        lines.append(
            f"**{letter}** - {info['title']}"
        )
    lines.append(
        "\nKetik kode KBLI 5 digit (misal 56102) untuk detail, "
        "atau jelaskan jenis usaha untuk rekomendasi."
    )
    return "\n".join(lines)


async def _safe_reply(update: Update, text: str, parse_mode: str = "HTML"):
    try:
        await update.message.reply_html(text)
    except Exception as exc:
        logger.error(f"Gagal mengirim pesan: {exc}")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await _safe_reply(
        update,
        f"Halo Pak/Bu <b>{user.first_name}</b>!\n\n"
        f"Selamat datang di <b>MAESTRO TELE-BOT JEMBER</b>.\n"
        f"Asisten cerdas SE2026 Kabupaten Jember.\n\n"
        f"<b>Yang bisa saya bantu:</b>\n"
        f"1. Cari kode KBLI — ketik deskripsi usaha (misal: 'toko sembako', "
        f"'selep padi', 'ojek online')\n"
        f"2. Detail KBLI — ketik kode 5 digit (misal: 56102, 47112)\n"
        f"3. Info SE2026 — ketik: /se2026 tujuan, /se2026 metode, "
        f"/se2026 jadwal, /se2026 cakupan\n"
        f"4. Tanya jawab sensus — tanya seputar SE2026\n"
        f"5. Info seksi KBLI — ketik: /kbli atau /seksi\n\n"
        f"Silakan mulai dengan mengetik pertanyaan!"
    )


async def seksi_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await _safe_reply(update, _build_kbli_section_text())


async def se2026_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    topic = " ".join(args) if args else ""

    result = get_se2026_info(topic.lower() if topic else "")
    if result:
        await _safe_reply(update, result)
    else:
        await _safe_reply(
            update,
            "Topik yang tersedia:\n"
            "- /se2026 tujuan\n"
            "- /se2026 metode\n"
            "- /se2026 jadwal (alur kerja)\n"
            "- /se2026 cakupan (sektor)\n"
            "- /se2026 parameter (variabel data)\n"
            "- /se2026 verifikasi\n"
            "- /se2026 kerahasiaan\n"
            "- /se2026 skala (ukuran usaha)\n"
            "- /se2026 responden"
        )


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lines = ["<b>MAESTRO TELE-BOT JEMBER — Status Sistem</b>\n"]
    for mod, ver in BOT_VERSION.items():
        lines.append(f"  {mod}: {ver}")
    lines.append(
        "\nGunakan /help untuk panduan penggunaan."
    )
    await _safe_reply(update, "\n".join(lines))


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await _safe_reply(update,
        "<b>MAESTRO TELE-BOT JEMBER — Panduan Cepat</b>\n\n"
        "<b>Pencarian KBLI:</b>\n"
        "Ketik deskripsi usaha (e.g. 'jual beras', 'ojek online', "
        "'salon kecantikan')\n"
        "atau kode KBLI 5 digit (e.g. 47112, 56102)\n\n"
        "<b>Info KBLI 2025:</b>\n"
        "/kbli — daftar 21 seksi KBLI\n"
        "/seksi A — detail seksi tertentu\n\n"
        "<b>Info SE2026:</b>\n"
        "/se2026 — ringkasan SE2026\n"
        "/se2026 tujuan — tujuan sensus\n"
        "/se2026 metode — metode pendataan\n"
        "/se2026 jadwal — jadwal pelaksanaan\n"
        "/se2026 cakupan — sektor yang didata\n"
        "/se2026 skala — klasifikasi skala usaha\n"
        "/se2026 parameter — variabel data\n"
        "/se2026 verifikasi — standar verifikasi\n"
        "/se2026 kerahasiaan — perlindungan data\n"
        "/se2026 responden — siapa responden\n\n"
        "<b>Tanya Jawab:</b>\n"
        "Ketik pertanyaan seputar sensus ekonomi, "
        "KBLI, atau pendataan (e.g. 'apa itu KBLI?', "
        "'kapan sensus dilaksanakan?', 'apakah data saya aman?')\n\n"
        "/start — menu utama"
    )


async def handle_kbli_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    match = re.search(r'^(\d{5})$', text)
    if not match:
        return False

    kode = match.group(1)
    info = get_kbli_by_code(kode)
    if not info:
        await _safe_reply(
            update,
            f"Kode KBLI <b>{kode}</b> tidak ditemukan dalam database.\n"
            f"Ketik /kbli untuk daftar seksi atau jelaskan jenis usaha.",
        )
        return True

    section_letter = info["seksi"]
    section_info = get_section_info(section_letter)
    skala = classify_skala_usaha(kode, section_letter)
    metode = classify_metode_pendataan(skala)
    kategori = classify_business_text(info['judul'])
    cakupan = "Di Luar Cakupan SE2026" if section_letter in ['P', 'U'] else "Tercakup dalam SE2026"

    response = (
        f"<b>KBLI {kode}</b> — {info['judul']}\n\n"
        f"Seksi: {section_letter}"
    )
    if section_info:
        response += f" — {section_info['title']}"
    response += (
        f"\n\nKategori: {kategori}"
        f"\nDeskripsi: {info['deskripsi']}\n"
        f"Cakupan SE2026: {cakupan}"
    )
    if cakupan == "Tercakup dalam SE2026":
        response += f"\nSkala Default: {skala} | Metode SE2026: {metode}"
    await _safe_reply(update, response)
    return True


async def handle_kbli_section_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()
    match = re.match(r'^/seksi\s+([a-u])$', text)
    if not match:
        return False

    letter = match.group(1).upper()
    info = get_section_info(letter)
    if not info:
        await _safe_reply(update, f"Seksi {letter} tidak ditemukan.")
        return True

    response = (
        f"<b>Seksi {letter} — {info['title']}</b>\n"
        f"{info['title_en']}\n\n"
        f"{info['description']}\n\n"
        f"Divisi: {', '.join(info['divisions'])}"
    )
    await _safe_reply(update, response)
    return True


async def handle_kbli_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = update.message.text.strip()
        query_lower = text.lower()

        seen_codes = set()
        combined = []

        for kode, info, score in search_kbli_by_keyword(text):
            if kode not in seen_codes:
                seen_codes.add(kode)
                combined.append((kode, info.get('judul', info.get('nama_usaha', '')), score, info.get('seksi', ''), info.get('deskripsi', '')))

        if df_ref is not None:
            choices = df_ref['search_text']
            fuzzy = process.extract(query_lower, choices, scorer=fuzz.WRatio, limit=5)
            for ftext, score, idx in fuzzy:
                if score > 60:
                    row = df_ref.iloc[idx]
                    kode = row['kode_kbli']
                    if kode not in seen_codes:
                        seen_codes.add(kode)
                        info = get_kbli_by_code(kode)
                        judul = info.get('judul', row['nama_usaha']) if info else row['nama_usaha']
                        deskripsi = info.get('deskripsi', '') if info else ''
                        seksi = info.get('seksi', '') if info else ''
                        combined.append((kode, judul, score, seksi, deskripsi))

        combined.sort(key=lambda x: -x[2])

        if combined:
            response_parts = [f"🔍 <b>Hasil Temuan MAESTRO JEMBER:</b>\n"]
            for kode, judul, score, seksi, deskripsi in combined[:5]:
                skala = classify_skala_usaha(kode, seksi if seksi else None)
                metode = classify_metode_pendataan(skala)
                kategori = classify_business_text(judul)
                cakupan = "Di Luar Cakupan SE2026" if seksi in ['P', 'U'] else "Tercakup dalam SE2026"
                response_parts.append(
                    f"\n<b>KBLI {kode}</b> — {judul} (<b>Skor: {score}%</b>)"
                )
                if seksi:
                    response_parts.append(f"\nSeksi: {seksi}")
                response_parts.append(f"\nKategori: {kategori}")
                if deskripsi:
                    response_parts.append(f"\nDeskripsi: {deskripsi}")
                response_parts.append(f"\nCakupan SE2026: {cakupan}")
                if cakupan == "Tercakup dalam SE2026":
                    response_parts.append(f"\nSkala: {skala} | Metode SE2026: {metode}")
            await _safe_reply(update, "".join(response_parts))
        else:
            kategori = classify_business_text(text)
            await _safe_reply(update,
                f"Tidak ditemukan kecocokan spesifik.\n"
                f"Kategori umum usaha ini: <b>{kategori}</b>\n\n"
                f"Tip: Coba gunakan kata kunci lebih spesifik, "
                f"atau ketik /kbli untuk lihat seksi KBLI."
            )
    except Exception as exc:
        logger.error(f"Error di handle_kbli_search: {exc}", exc_info=True)
        await _safe_reply(update,
            "Maaf, terjadi kesalahan saat memproses pencarian.\n"
            "Silakan coba lagi dengan kata kunci yang berbeda."
        )


async def handle_se2026_faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    answer = get_faq_answer(text)
    if answer:
        await _safe_reply(update, answer)
        return True

    se2026_keywords = [
        "sensus", "se2026", "ekonomi", "bps", "pendataan", "kuesioner",
        "petugas", "responden", "survey", "survei", "sensus ekonomi",
        "mitra", "cawi", "capi", "pencacahan", "sampel", "populasi",
    ]
    if any(kw in text.lower() for kw in se2026_keywords):
        topic_map = {
            "tujuan": "tujuan",
            "metode": "metode",
            "cara": "metode",
            "tahap": "metode",
            "jadwal": "alur",
            "kapan": "alur",
            "waktu": "alur",
            "variabel": "parameter",
            "data": "parameter",
            "verifikasi": "verifikasi",
            "kualitas": "verifikasi",
            "rahasia": "kerahasiaan",
            "kerahasiaan": "kerahasiaan",
            "aman": "kerahasiaan",
            "perlindungan": "kerahasiaan",
            "skala": "skala",
            "ukuran": "skala",
            "sektor": "cakupan",
            "cakupan": "cakupan",
            "responden": "responden",
            "siapa": "responden",
        }
        for kw, topic in topic_map.items():
            if kw in text.lower():
                result = get_se2026_info(topic)
                if result:
                    await _safe_reply(update, result)
                    return True

        await _safe_reply(update,
            "Untuk info SE2026, coba:\n"
            "- /se2026 — ringkasan\n"
            "- /se2026 tujuan — tujuan sensus\n"
            "- /se2026 metode — cara pendataan\n"
            "- /se2026 jadwal — jadwal\n"
            "- /se2026 cakupan — sektor didata\n"
            "- /se2026 skala — skala usaha\n"
            "- /se2026 parameter — variabel\n"
            "- /se2026 verifikasi — standar\n"
            "- /se2026 kerahasiaan — perlindungan data\n\n"
            "Atau tanyakan langsung!"
        )
        return True

    return False


async def training_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    args = context.args
    topic = " ".join(args).lower() if args else ""

    if topic.startswith("materi"):
        parts = topic.split()
        mod_id = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
        if mod_id and (mod := get_module(mod_id)):
            await _safe_reply(
                update,
                f"<b>Modul {mod_id}: {mod['judul']}</b>\n\n{mod['konten']}"
            )
        else:
            daftar = "\n".join(
                f"  /training materi {m['id']} — {m['judul']}" for m in MATERI
            )
            await _safe_reply(
                update,
                f"<b>Daftar Modul Pelatihan:</b>\n{daftar}"
            )
        return

    if topic.startswith("kuis"):
        all_q = QUIZ
        total = len(all_q)
        if "kuis_idx" not in context.user_data:
            context.user_data["kuis_idx"] = 0
            context.user_data["kuis_benar"] = 0
            context.user_data["kuis_total"] = 0

        idx = context.user_data["kuis_idx"]
        if idx >= total:
            benar = context.user_data["kuis_benar"]
            skor = round(benar / total * 100, 1) if total else 0
            save_quiz_result(user_id, 0, benar, total)
            await _safe_reply(
                update,
                f"Kuis selesai! Skor: {benar}/{total} ({skor}%)\n"
                f"Ketik /training kuis untuk mengulang."
            )
            context.user_data.pop("kuis_idx", None)
            context.user_data.pop("kuis_benar", None)
            context.user_data.pop("kuis_total", None)
            return

        q = all_q[idx]
        lines = [
            f"<b>Soal {idx+1}/{total}</b>",
            f"{q['question']}\n",
        ]
        for i, opt in enumerate(q["options"]):
            lines.append(f"{i+1}. {opt}")
        lines.append("\nKetik /training jawab <nomor> untuk menjawab.")
        context.user_data["soal_aktif"] = q
        await _safe_reply(update, "\n".join(lines))
        return

    if topic.startswith("jawab"):
        parts = topic.split()
        if len(parts) < 2 or not parts[1].isdigit():
            await _safe_reply(update, "Gunakan: /training jawab <nomor>")
            return
        jawab = int(parts[1]) - 1
        q = context.user_data.get("soal_aktif")
        if not q:
            await _safe_reply(
                update, "Belum ada soal aktif. Ketik /training kuis dulu."
            )
            return

        context.user_data["kuis_total"] += 1
        if jawab == q["answer"]:
            context.user_data["kuis_benar"] += 1
            await _safe_reply(
                update, f"✅ Benar! {q['explanation']}"
            )
        else:
            benar_str = q["options"][q["answer"]]
            await _safe_reply(
                update,
                f"❌ Salah. Jawaban benar: <b>{benar_str}</b>\n\n{q['explanation']}"
            )
        context.user_data["kuis_idx"] += 1
        context.user_data.pop("soal_aktif", None)
        await _safe_reply(
            update,
            f"Ketik /training kuis untuk soal berikutnya."
        )
        return

    if topic.startswith("simulasi"):
        import random
        if "sim_id" not in context.user_data:
            sim = random.choice(SIMULASI)
            context.user_data["sim_id"] = sim["id"]
        else:
            sim = get_simulasi_by_id(context.user_data["sim_id"])
            if not sim:
                sim = random.choice(SIMULASI)
                context.user_data["sim_id"] = sim["id"]
        petunjuk = "\n".join(f"💡 {p}" for p in sim["petunjuk"])
        await _safe_reply(
            update,
            f"<b>Simulasi #{sim['id']}</b>\n\n"
            f"<b>Deskripsi Usaha:</b>\n{sim['deskripsi']}\n\n"
            f"<b>Petunjuk:</b>\n{petunjuk}\n\n"
            f"Ketik /training jawab <kode_5_digit> untuk menjawab."
        )
        return

    if topic.startswith("kasus"):
        parts = topic.split()
        kasus_id = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 1
        kasus = get_studi_kasus_by_id(kasus_id)
        if not kasus:
            await _safe_reply(update, "Studi kasus tidak ditemukan.")
            return
        await _safe_reply(
            update,
            f"<b>📰 {kasus['judul']}</b>\n\n"
            f"<b>Deskripsi:</b>\n{kasus['deskripsi']}\n\n"
            f"<b>Kode KBLI:</b> {kasus['kode']} — {kasus['judul_kbli']}\n"
            f"<b>Seksi:</b> {kasus['seksi']} | <b>Kategori:</b> {kasus['kategori']}\n\n"
            f"<b>Penjelasan:</b>\n{kasus['penjelasan']}"
        )
        return

    if topic.startswith("progres") or topic == "":
        await _safe_reply(update, get_user_summary(user_id))
        return

    await _safe_reply(update,
        "<b>Pelatihan KBLI 2025</b>\n\n"
        "Perintah yang tersedia:\n"
        "  /training materi — daftar modul\n"
        "  /training materi 1 — baca modul\n"
        "  /training kuis — mulai kuis\n"
        "  /training simulasi — simulasi kode KBLI\n"
        "  /training kasus 1 — studi kasus\n"
        "  /training progres — lihat progres"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = update.message.text.strip()

        if not text:
            return

        if await handle_kbli_detail(update, context):
            return
        if await handle_kbli_section_query(update, context):
            return
        if await handle_se2026_faq(update, context):
            return

        await handle_kbli_search(update, context)
    except Exception as exc:
        logger.error(f"Unhandled error in handle_message: {exc}", exc_info=True)
        try:
            await _safe_reply(update,
                "Maaf, terjadi kesalahan yang tidak terduga.\n"
                "Silakan coba lagi atau hubungi administrator."
            )
        except Exception:
            pass


def _ensure_reference_db():
    db_path = os.path.join(os.path.dirname(__file__), "kbli_reference.db")
    if not os.path.exists(db_path):
        logger.info("Database referensi KBLI belum ada, membangun dari CSV...")
        try:
            from utils import create_kbli_reference_db
            count = create_kbli_reference_db()
            if count > 0:
                logger.info(f"Database referensi KBLI siap: {count} baris.")
        except Exception as exc:
            logger.warning(f"Gagal membangun database referensi: {exc}")


if __name__ == '__main__':
    _ensure_reference_db()
    logger.info("MAESTRO TELE-BOT JEMBER starting...")
    logger.info("Versi modul:")
    for mod, ver in BOT_VERSION.items():
        logger.info(f"  {mod}: {ver}")

    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('status', status_command))
    application.add_handler(CommandHandler('kbli', seksi_command))
    application.add_handler(CommandHandler('seksi', seksi_command))
    application.add_handler(CommandHandler('se2026', se2026_command))
    application.add_handler(CommandHandler('training', training_command))
    application.add_handler(
        MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
    )

    logger.info("MAESTRO TELE-BOT JEMBER IS RUNNING...")
    application.run_polling()
