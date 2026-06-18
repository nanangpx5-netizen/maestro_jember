import pytest

from se2026_categories import (
    BENTUK_BADAN_HUKUM,
    KATEGORI_WILAYAH,
    SKALA_ORDER,
    SKALA_USAHA,
    STATUS_USAHA,
    classify_metode_pendataan,
    classify_skala_usaha,
    validate_bentuk_badan_hukum,
    validate_kategori_wilayah,
    validate_status_usaha,
)


class TestSkalaUsahaData:
    def test_skala_usaha_has_4_levels(self):
        assert len(SKALA_USAHA) == 4
        assert SKALA_ORDER == ["MIKRO", "KECIL", "MENENGAH", "BESAR"]

    def test_mikro_definition(self):
        info = SKALA_USAHA["MIKRO"]
        assert "aset" in info["definisi"].lower() or "omzet" in info["definisi"].lower()

    def test_besar_definition(self):
        info = SKALA_USAHA["BESAR"]
        assert info["kriteria_aset"][0] == 10_000_000_000

    def test_skala_pekerja_bounds(self):
        assert SKALA_USAHA["MIKRO"]["kriteria_pekerja"] == (0, 4)
        assert SKALA_USAHA["KECIL"]["kriteria_pekerja"] == (5, 19)
        assert SKALA_USAHA["MENENGAH"]["kriteria_pekerja"] == (20, 99)
        assert SKALA_USAHA["BESAR"]["kriteria_pekerja"][0] == 100


class TestClassifySkalaUsaha:
    def test_by_kbli_code_g_toko(self):
        assert classify_skala_usaha("47112", "G") == "KECIL"

    def test_by_kbli_code_i_hotel(self):
        assert classify_skala_usaha("55110", "I") == "MENENGAH"

    def test_by_kbli_code_s_laundry(self):
        assert classify_skala_usaha("96011", "S") == "MIKRO"

    def test_by_kbli_code_c_pabrik(self):
        assert classify_skala_usaha("10761", "C") == "MIKRO"

    def test_by_kbli_code_h_ojek(self):
        assert classify_skala_usaha("49222", "H") == "MIKRO"

    def test_by_kbli_code_q_klinik(self):
        assert classify_skala_usaha("86202", "Q") == "KECIL"

    def test_default_mikro_when_unknown(self):
        assert classify_skala_usaha("", "") == "MIKRO"

    def test_by_pekerja(self):
        assert classify_skala_usaha("", "", jumlah_pekerja=3) == "MIKRO"
        assert classify_skala_usaha("", "", jumlah_pekerja=10) == "KECIL"
        assert classify_skala_usaha("", "", jumlah_pekerja=50) == "MENENGAH"
        assert classify_skala_usaha("", "", jumlah_pekerja=200) == "BESAR"

    def test_pekerja_overrides_kbli(self):
        info = classify_skala_usaha("47112", "G", jumlah_pekerja=50)
        assert info == "MENENGAH"

    def test_kbli_without_seksi(self):
        result = classify_skala_usaha("55110")
        assert result == "MENENGAH"


class TestClassifyMetodePendataan:
    def test_besar_gets_cawi(self):
        assert classify_metode_pendataan("BESAR") == "CAWI"

    def test_menengah_gets_cawi(self):
        assert classify_metode_pendataan("MENENGAH") == "CAWI"

    def test_mikro_gets_capi(self):
        assert classify_metode_pendataan("MIKRO") == "CAPI"

    def test_kecil_gets_capi(self):
        assert classify_metode_pendataan("KECIL") == "CAPI"

    def test_unknown_default_capi(self):
        assert classify_metode_pendataan("") == "CAPI"


class TestValidators:
    def test_validate_bentuk_badan_hukum(self):
        assert validate_bentuk_badan_hukum("PT") is True
        assert validate_bentuk_badan_hukum("CV") is True
        assert validate_bentuk_badan_hukum("Invalid") is False
        assert validate_bentuk_badan_hukum("") is False

    def test_validate_status_usaha(self):
        assert validate_status_usaha("Aktif") is True
        assert validate_status_usaha("Tutup") is True
        assert validate_status_usaha("Unknown") is False

    def test_validate_kategori_wilayah(self):
        assert validate_kategori_wilayah("Perkotaan") is True
        assert validate_kategori_wilayah("Pedesaan") is True
        assert validate_kategori_wilayah("") is False

    def test_bentuk_badan_hukum_list(self):
        assert "PT" in BENTUK_BADAN_HUKUM
        assert "Koperasi" in BENTUK_BADAN_HUKUM

    def test_status_usaha_list(self):
        assert "Aktif" in STATUS_USAHA
        assert "Duplikat" in STATUS_USAHA

    def test_kategori_wilayah_list(self):
        assert len(KATEGORI_WILAYAH) == 2
        assert "Perkotaan" in KATEGORI_WILAYAH


class TestAllSections:
    def test_all_21_sections_have_defaults(self):
        from se2026_categories import KBLI_KE_SKALA
        expected = set("ABCDEFGHIJKLMNOPQRSTU")
        found = set(KBLI_KE_SKALA.keys())
        missing = expected - found
        assert not missing, f"Sections missing from KBLI_KE_SKALA: {missing}"
        assert len(KBLI_KE_SKALA) == 21

    def test_each_section_has_default(self):
        from se2026_categories import KBLI_KE_SKALA
        for seksi, mapping in KBLI_KE_SKALA.items():
            assert "default" in mapping, f"Section {seksi} missing default"
            assert mapping["default"] in ("MIKRO", "KECIL", "MENENGAH", "BESAR")

    def test_kode_khusus_all_valid(self):
        from se2026_categories import KBLI_KE_SKALA
        for seksi, mapping in KBLI_KE_SKALA.items():
            for kode in mapping.get("kode_khusus", {}):
                assert len(kode) == 5 and kode.isdigit(), \
                    f"{seksi}: invalid kode_khusus {kode}"

    def test_two_digit_defaults_valid(self):
        from se2026_categories import KBLI_KE_SKALA
        for seksi, mapping in KBLI_KE_SKALA.items():
            for prefix in mapping.get("two_digit_defaults", {}):
                assert len(prefix) == 2 and prefix.isdigit(), \
                    f"{seksi}: invalid two_digit_default {prefix}"


class TestIntegration:
    def test_full_classification_pipeline_check(self):
        test_cases = [
            # (kode, seksi, pekerja, expected_skala, expected_metode)
            ("56102", "I", None, "KECIL", "CAPI"),
            ("55110", "I", None, "MENENGAH", "CAWI"),
            ("96011", "S", None, "MIKRO", "CAPI"),
            ("47112", "G", None, "KECIL", "CAPI"),
            ("85121", "P", None, "MENENGAH", "CAWI"),
            ("86103", "Q", None, "MENENGAH", "CAWI"),
            ("86202", "Q", None, "KECIL", "CAPI"),
            ("35101", "D", None, "BESAR", "CAWI"),
            ("05101", "B", None, "MENENGAH", "CAWI"),
            ("38111", "E", None, "KECIL", "CAPI"),
            ("64120", "K", None, "BESAR", "CAWI"),
            ("84111", "O", None, "BESAR", "CAWI"),
            ("97001", "T", None, "MIKRO", "CAPI"),
            ("68120", "L", None, "KECIL", "CAPI"),
            ("69101", "M", None, "KECIL", "CAPI"),
        ]
        for kode, seksi, pekerja, expected_skala, expected_metode in test_cases:
            skala = classify_skala_usaha(kode, seksi, jumlah_pekerja=pekerja)
            metode = classify_metode_pendataan(skala)
            assert skala == expected_skala, f"{kode}: expected {expected_skala}, got {skala}"
            assert metode == expected_metode, f"{kode}: expected {expected_metode}, got {metode}"

    def test_no_kbli_still_classifies(self):
        skala = classify_skala_usaha("", "", jumlah_pekerja=7)
        assert skala == "KECIL"
        metode = classify_metode_pendataan(skala)
        assert metode == "CAPI"
