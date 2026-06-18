import pytest

from kbli_rules import predict_category, RULES_KATEGORI


class TestPredictCategory:
    def test_perdagangan_toko(self):
        assert predict_category("toko sembako") == "G - Perdagangan Besar Dan Eceran"

    def test_perdagangan_warung(self):
        assert predict_category("warung kelontong") == "G - Perdagangan Besar Dan Eceran"

    def test_perdagangan_kios(self):
        assert predict_category("kios pulsa") == "G - Perdagangan Besar Dan Eceran"

    def test_makanan_restoran(self):
        assert predict_category("restoran padang") == "I - Penyediaan Akomodasi dan Penyediaan Makan Minum"

    def test_makanan_kafe(self):
        assert predict_category("kafe kopi") == "I - Penyediaan Akomodasi dan Penyediaan Makan Minum"

    def test_makanan_bakso(self):
        assert predict_category("rumah makan bakso") == "I - Penyediaan Akomodasi dan Penyediaan Makan Minum"

    def test_industri_pabrik(self):
        assert predict_category("pabrik tahu") == "C - Industri Pengolahan"

    def test_industri_mebel(self):
        assert predict_category("mebel jati") == "C - Industri Pengolahan"

    def test_industri_tempe(self):
        assert predict_category("pembuatan tempe") == "C - Industri Pengolahan"

    def test_jasa_salon(self):
        assert predict_category("salon kecantikan") == "S - Kesenian, Hiburan, dan Rekreasi"

    def test_jasa_bengkel(self):
        assert predict_category("bengkel motor") == "S - Kesenian, Hiburan, dan Rekreasi"

    def test_jasa_laundry(self):
        assert predict_category("laundry kiloan") == "S - Kesenian, Hiburan, dan Rekreasi"

    def test_transportasi_travel(self):
        assert predict_category("travel surabaya") == "H - Transportasi dan Penyimpanan"

    def test_transportasi_kurir(self):
        assert predict_category("kurir ekspedisi") == "H - Transportasi dan Penyimpanan"

    def test_kesehatan_klinik(self):
        assert predict_category("klinik bersalin") == "R - Aktivitas Kesehatan Manusia, dan Aktivitas Sosial"

    def test_kesehatan_apotek(self):
        assert predict_category("apotek kimia") == "R - Aktivitas Kesehatan Manusia, dan Aktivitas Sosial"

    def test_pendidikan_sekolah(self):
        assert predict_category("sekolah dasar") == "Q - Pendidikan"

    def test_pendidikan_bimbel(self):
        assert predict_category("bimbel privat") == "Q - Pendidikan"

    def test_pertanian_tani(self):
        assert predict_category("pertanian padi") == "A - Pertanian, Kehutanan, dan Perikanan"

    def test_pertanian_ternak(self):
        assert predict_category("peternakan sapi") == "A - Pertanian, Kehutanan, dan Perikanan"

    def test_none_input(self):
        assert predict_category(None) == "Unidentified"

    def test_empty_string(self):
        assert predict_category("") == "Unidentified"

    def test_unrecognized(self):
        assert predict_category("xyzzy fubar") == "Manual Verification Required"

    def test_case_insensitive(self):
        assert predict_category("TOKO SEMBAKO") == "G - Perdagangan Besar Dan Eceran"

    def test_all_categories_covered(self):
        known = set(RULES_KATEGORI.keys())
        assert len(known) == 8
        expected = {
            "G - Perdagangan Besar Dan Eceran",
            "I - Penyediaan Akomodasi dan Penyediaan Makan Minum",
            "C - Industri Pengolahan",
            "S - Kesenian, Hiburan, dan Rekreasi",
            "H - Transportasi dan Penyimpanan",
            "R - Aktivitas Kesehatan Manusia, dan Aktivitas Sosial",
            "Q - Pendidikan",
            "A - Pertanian, Kehutanan, dan Perikanan",
        }
        assert known == expected
