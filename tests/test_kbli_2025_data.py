import pytest

from kbli_2025_data import (
    KBLI_COMMON_CODES,
    KBLI_SECTIONS,
    get_kbli_by_code,
    get_section_info,
    search_kbli_by_keyword,
)


class TestKbliSections:
    def test_all_21_sections(self):
        assert len(KBLI_SECTIONS) == 21

    def test_section_a_agriculture(self):
        info = KBLI_SECTIONS["A"]
        assert info["title"].startswith("Pertanian")
        assert "01" in info["divisions"]

    def test_section_c_manufacturing(self):
        info = KBLI_SECTIONS["C"]
        assert info["title"].startswith("Industri")
        assert "10" in info["divisions"]
        assert "33" in info["divisions"]

    def test_section_g_trade(self):
        info = KBLI_SECTIONS["G"]
        assert info["title"].startswith("Perdagangan")
        assert "47" in info["divisions"]

    def test_section_i_accommodation(self):
        info = KBLI_SECTIONS["I"]
        assert info["title"].startswith("Penyediaan Akomodasi")
        assert "56" in info["divisions"]

    def test_section_s_services(self):
        info = KBLI_SECTIONS["S"]
        assert info["title"].startswith("Kesenian")
        assert "96" in info["divisions"]

    def test_section_t_other_services(self):
        info = KBLI_SECTIONS["T"]
        assert info["title"].startswith("Aktivitas Jasa")
        assert "97" in info["divisions"]

    def test_get_section_info_valid(self):
        info = get_section_info("C")
        assert info is not None
        assert info["title_en"] == "Manufacturing"

    def test_get_section_info_lowercase(self):
        info = get_section_info("c")
        assert info is not None

    def test_get_section_info_invalid(self):
        assert get_section_info("Z") is None


class TestKbliCodes:
    def test_total_codes(self):
        assert len(KBLI_COMMON_CODES) >= 196

    def test_kbli_makanan(self):
        info = get_kbli_by_code("56102")
        assert info is not None
        assert "Makan" in info["judul"] or "Kedai" in info["judul"]
        assert info["seksi"] == "I"

    def test_kbli_minimarket(self):
        info = get_kbli_by_code("47112")
        assert info is not None
        assert "Minimarket" in info["judul"]
        assert info["seksi"] == "G"

    def test_kbli_padi(self):
        info = get_kbli_by_code("01122")
        assert info is not None
        assert info["seksi"] == "A"

    def test_kbli_invalid_code(self):
        assert get_kbli_by_code("99999") is None

    def test_kbli_all_codes_have_seksi(self):
        for kode, info in KBLI_COMMON_CODES.items():
            assert info["seksi"] in KBLI_SECTIONS, f"{kode} has invalid seksi {info['seksi']}"

    def test_kbli_all_codes_have_description(self):
        for kode, info in KBLI_COMMON_CODES.items():
            assert info["deskripsi"], f"{kode} missing description"


class TestKbliSearch:
    def test_search_by_exact_code(self):
        results = search_kbli_by_keyword("56102")
        assert len(results) >= 1
        assert results[0][0] == "56102"

    def test_search_by_name_toko(self):
        results = search_kbli_by_keyword("toko")
        assert len(results) >= 1
        kodes = [r[0] for r in results]
        assert "47721" in kodes or "47112" in kodes or "47121" in kodes

    def test_search_by_name_restoran(self):
        results = search_kbli_by_keyword("restoran")
        assert len(results) >= 1
        assert results[0][0] == "56101"

    def test_search_by_name_kop(self):
        results = search_kbli_by_keyword("kopi")
        assert len(results) >= 1
        kodes = [r[0] for r in results]
        assert "10791" in kodes or "56303" in kodes

    def test_search_by_name_pendidikan(self):
        results = search_kbli_by_keyword("pendidikan")
        assert len(results) >= 1

    def test_search_empty_keyword(self):
        results = search_kbli_by_keyword("")
        assert len(results) == 0
        results_nospace = search_kbli_by_keyword("   ")
        assert len(results_nospace) == 0

    def test_search_no_match(self):
        results = search_kbli_by_keyword("zzzzzzz")
        assert len(results) == 0

    def test_search_case_insensitive(self):
        results_upper = search_kbli_by_keyword("TOKO")
        results_lower = search_kbli_by_keyword("toko")
        assert len(results_upper) == len(results_lower)

    def test_search_by_partial_code(self):
        results = search_kbli_by_keyword("561")
        assert len(results) >= 1

    def test_search_sorted_by_score(self):
        results = search_kbli_by_keyword("toko")
        if len(results) >= 2:
            assert results[0][2] >= results[1][2]


class TestKbliSectionKeywords:
    def test_pertanian_keywords(self):
        from kbli_2025_data import SECTION_KEYWORDS
        assert "tani" in SECTION_KEYWORDS["A"]
        assert "ikan" in SECTION_KEYWORDS["A"]

    def test_industri_keywords(self):
        from kbli_2025_data import SECTION_KEYWORDS
        assert "pabrik" in SECTION_KEYWORDS["C"]

    def test_perdagangan_keywords(self):
        from kbli_2025_data import SECTION_KEYWORDS
        assert "toko" in SECTION_KEYWORDS["G"]
        assert "warung" in SECTION_KEYWORDS["G"]


class TestKbliCommonCodesRepresentative:
    def test_ratusan_makan(self):
        info = get_kbli_by_code("56102")
        assert info is not None

    def test_laundry(self):
        info = get_kbli_by_code("96011")
        assert info is not None
        assert info["seksi"] == "S"

    def test_salon(self):
        info = get_kbli_by_code("96012")
        assert info is not None
        assert info["seksi"] == "S"

    def test_klinik(self):
        info = get_kbli_by_code("86202")
        assert info is not None
        assert info["seksi"] == "Q"

    def test_konstruksi(self):
        info = get_kbli_by_code("41010")
        assert info is not None
        assert info["seksi"] == "F"

    def test_kurir(self):
        info = get_kbli_by_code("53201")
        assert info is not None
        assert info["seksi"] == "H"

    def test_ojek(self):
        info = get_kbli_by_code("49222")
        assert info is not None
        assert info["seksi"] == "H"

    def test_pendidikan(self):
        info = get_kbli_by_code("85121")
        assert info is not None
        assert info["seksi"] == "P"

    def test_hotel(self):
        info = get_kbli_by_code("55110")
        assert info is not None
        assert info["seksi"] == "I"

    def test_konveksi(self):
        info = get_kbli_by_code("14111")
        assert info is not None
        assert info["seksi"] == "C"

    def test_sembako(self):
        info = get_kbli_by_code("47121")
        assert info is not None
        assert info["seksi"] == "G"

    def test_elektronik(self):
        info = get_kbli_by_code("95211")
        assert info is not None
        assert info["seksi"] == "S"

    def test_ecommerce(self):
        info = get_kbli_by_code("47912")
        assert info is not None
        assert info["seksi"] == "G"

    def test_iklan(self):
        info = get_kbli_by_code("73101")
        assert info is not None
        assert info["seksi"] == "M"

    def test_security(self):
        info = get_kbli_by_code("80100")
        assert info is not None
        assert info["seksi"] == "N"
