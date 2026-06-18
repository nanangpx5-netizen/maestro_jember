import pytest

from se2026_knowledge import (
    SE2026_INFO,
    SE2026_METODE,
    SE2026_PARAMETER,
    SE2026_ALUR_KERJA,
    SE2026_VERIFIKASI,
    SE2026_FAQ,
    get_se2026_info,
    get_faq_answer,
)


class TestSe2026Info:
    def test_basic_info(self):
        assert SE2026_INFO["nama_lengkap"] == "Sensus Ekonomi 2026"
        assert SE2026_INFO["penyelenggara"] == "Badan Pusat Statistik (BPS)"
        assert SE2026_INFO["tahun"] == 2026

    def test_legal_basis(self):
        assert len(SE2026_INFO["dasar_hukum"]) >= 1
        assert "Undang-Undang" in SE2026_INFO["dasar_hukum"][0]

    def test_tujuan_has_items(self):
        assert len(SE2026_INFO["tujuan"]) >= 3

    def test_coverage_has_sectors(self):
        assert len(SE2026_INFO["cakupan_sektor"]) >= 10
        assert "Industri Pengolahan" in SE2026_INFO["cakupan_sektor"][1]

    def test_excluded_sectors(self):
        assert "Pendidikan" in SE2026_INFO["tidak_tercakup"][0]

    def test_wilayah(self):
        assert "38 provinsi" in SE2026_INFO["cakupan_wilayah"]

    def test_skala_usaha(self):
        assert "mikro" in SE2026_INFO["skala_usaha"]
        assert "besar" in SE2026_INFO["skala_usaha"]

    def test_summary_info(self):
        result = get_se2026_info("")
        assert result is not None
        assert "SE2026" in result

    def test_summary_all(self):
        result = get_se2026_info("semua")
        assert result is not None


class TestSe2026Metode:
    def test_tahap_1(self):
        assert SE2026_METODE["tahap_1"]["nama"] == "Pendataan Mandiri Online (CAWI)"
        assert "Mei 2026" in SE2026_METODE["tahap_1"]["waktu"]

    def test_tahap_2(self):
        assert SE2026_METODE["tahap_2"]["nama"] == "Pendataan Langsung (CAPI)"
        assert "Juli 2026" in SE2026_METODE["tahap_2"]["waktu"]

    def test_metode_info(self):
        result = get_se2026_info("metode")
        assert result is not None
        assert "CAWI" in result
        assert "CAPI" in result

    def test_metode_cara(self):
        result = get_se2026_info("cara")
        assert result is not None


class TestSe2026Parameter:
    def test_parameter_has_categories(self):
        assert len(SE2026_PARAMETER) >= 5

    def test_identitas_usaha(self):
        assert len(SE2026_PARAMETER["identitas_usaha"]) >= 3

    def test_tenaga_kerja(self):
        assert len(SE2026_PARAMETER["tenaga_kerja"]) >= 3

    def test_parameter_info(self):
        result = get_se2026_info("parameter")
        assert result is not None
        assert "Identitas" in result or "identitas" in result

    def test_parameter_variabel(self):
        result = get_se2026_info("variabel")
        assert result is not None


class TestSe2026AlurKerja:
    def test_alur_has_tahap(self):
        assert len(SE2026_ALUR_KERJA) >= 4

    def test_alur_persiapan(self):
        assert SE2026_ALUR_KERJA[0]["tahap"] == "Perencanaan dan Persiapan"

    def test_alur_cawi(self):
        cawi_tahap = [t for t in SE2026_ALUR_KERJA if "CAWI" in t["tahap"]]
        assert len(cawi_tahap) == 1

    def test_alur_capi(self):
        capi_tahap = [t for t in SE2026_ALUR_KERJA if "CAPI" in t["tahap"]]
        assert len(capi_tahap) == 1

    def test_alur_info(self):
        result = get_se2026_info("alur")
        assert result is not None
        assert "Perencanaan" in result

    def test_alur_jadwal(self):
        result = get_se2026_info("jadwal")
        assert result is not None


class TestSe2026Verifikasi:
    def test_verifikasi_prinsip(self):
        assert len(SE2026_VERIFIKASI["prinsip"]) >= 3
        assert "Akurasi" in SE2026_VERIFIKASI["prinsip"][0]

    def test_verifikasi_lapangan(self):
        assert len(SE2026_VERIFIKASI["standar_verifikasi_lapangan"]) >= 3

    def test_verifikasi_data(self):
        assert len(SE2026_VERIFIKASI["standar_verifikasi_data"]) >= 3

    def test_perlindungan_data(self):
        assert len(SE2026_VERIFIKASI["perlindungan_data"]) >= 3

    def test_verifikasi_info(self):
        result = get_se2026_info("verifikasi")
        assert result is not None

    def test_kerahasiaan_info(self):
        result = get_se2026_info("kerahasiaan")
        assert result is not None
        assert "kerahasiaan" in result.lower() or "rahasia" in result.lower()

    def test_rahasia_info(self):
        result = get_se2026_info("rahasia")
        assert result is not None


class TestSe2026Cakupan:
    def test_cakupan_info(self):
        result = get_se2026_info("cakupan")
        assert result is not None
        assert "Tercakup" in result

    def test_cakupan_sektor(self):
        result = get_se2026_info("sektor")
        assert result is not None

    def test_cakupan_industri(self):
        result = get_se2026_info("industri")
        assert result is not None


class TestSe2026Skala:
    def test_skala_info(self):
        result = get_se2026_info("skala")
        assert result is not None
        assert "MIKRO" in result or "Mikro" in result

    def test_skala_ukuran(self):
        result = get_se2026_info("ukuran")
        assert result is not None


class TestSe2026Tujuan:
    def test_tujuan_info(self):
        result = get_se2026_info("tujuan")
        assert result is not None
        assert len(result.split("\n")) >= 3


class TestSe2026Responden:
    def test_responden_info(self):
        result = get_se2026_info("responden")
        assert result is not None
        assert "pelaku usaha" in result.lower()

    def test_responden_siapa(self):
        result = get_se2026_info("siapa")
        assert result is not None


class TestSe2026FAQ:
    def test_faq_has_items(self):
        assert len(SE2026_FAQ) >= 10

    def test_faq_answer_apa_itu(self):
        answer = get_faq_answer("Apa itu Sensus Ekonomi 2026?")
        assert answer is not None
        assert "SE2026" in answer

    def test_faq_answer_rahasia(self):
        answer = get_faq_answer("Apakah data saya aman?")
        assert answer is not None

    def test_faq_answer_petugas(self):
        answer = get_faq_answer("Bagaimana cara membedakan petugas BPS asli?")
        assert answer is not None
        assert "ID card" in answer or "tanda pengenal" in answer.lower()

    def test_faq_answer_kbli(self):
        answer = get_faq_answer("Apa itu KBLI?")
        assert answer is not None

    def test_faq_answer_pajak(self):
        answer = get_faq_answer("Apakah data SE2026 bisa digunakan untuk pajak?")
        assert answer is not None
        assert "Tidak" in answer

    def test_faq_answer_waktu(self):
        answer = get_faq_answer("Kapan SE2026 dilaksanakan?")
        assert answer is not None
        assert "Mei" in answer

    def test_faq_answer_mikro(self):
        answer = get_faq_answer("Apakah usaha mikro juga wajib didata?")
        assert answer is not None
        assert "Ya" in answer

    def test_faq_answer_cawi_capi(self):
        answer = get_faq_answer("Apa perbedaan CAWI dan CAPI?")
        assert answer is not None
        assert "CAWI" in answer
        assert "CAPI" in answer

    def test_faq_answer_siapkan(self):
        answer = get_faq_answer("Apa yang harus saya siapkan jika didatangi petugas?")
        assert answer is not None
        assert "omzet" in answer.lower()

    def test_faq_answer_tidak_dikenal(self):
        answer = get_faq_answer("pertanyaan acak tidak jelas")
        assert answer is None


class TestSe2026FAQKeywordMatch:
    def test_faq_by_partial_match(self):
        answer = get_faq_answer("data usaha dirahasiakan")
        assert answer is not None
        assert "dirahasiakan" in answer.lower() or "rahasia" in answer.lower()

    def test_faq_by_partial_match_2(self):
        answer = get_faq_answer("apa perbedaan cawi dengan capi")
        assert answer is not None
