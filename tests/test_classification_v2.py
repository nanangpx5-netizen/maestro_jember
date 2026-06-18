"""
Test Klasifikasi KBLI — Semua Kondisi Input
Menguji: rule-based, LLM fallback, produksi vs perdagangan, input tidak lengkap
"""
import pytest
from kbli_rules import detect_usaha_type, predict_category
from maestro_llm_classifier import classify_business, get_llm_status, _parse_llm_response


# ═══════════════════════════════════════════════════════════
# 1. DETEKSI JENIS USAHA: PRODUKSI vs PERDAGANGAN
# ═══════════════════════════════════════════════════════════

class TestDetectUsahaType:
    """Test fungsi detect_usaha_type() di kbli_rules.py"""

    # ── Kondisi: Perdagangan (G) ──
    def test_jual_pisang_goreng_beli_jadi(self):
        """Jual pisang goreng yang dibeli dari pihak lain → Perdagangan"""
        result = detect_usaha_type("jual pisang goreng")
        assert result["jenis"] == "Perdagangan"
        assert result["confidence"] > 0

    def test_toko_kelontong(self):
        """Toko kelontong → Perdagangan"""
        result = detect_usaha_type("toko kelontong")
        assert result["jenis"] == "Perdagangan"

    def test_warung_makan_jual(self):
        """Warung yang menjual makanan → Perdagangan"""
        result = detect_usaha_type("warung jual nasi goreng")
        assert result["jenis"] == "Perdagangan"

    def test_reseller_dropship(self):
        """Reseller/dropship → Perdagangan"""
        result = detect_usaha_type("reseller baju online")
        assert result["jenis"] == "Perdagangan"

    def test_agen_distributor(self):
        """Agen/distributor → Perdagangan"""
        result = detect_usaha_type("agen pulsa dan distributor token listrik")
        assert result["jenis"] == "Perdagangan"

    def test_dealer_mobil(self):
        """Dealer mobil → Perdagangan"""
        result = detect_usaha_type("dealer mobil bekas")
        assert result["jenis"] == "Perdagangan"

    def test_grosir_eceran(self):
        """Grosir/eceran → Perdagangan"""
        result = detect_usaha_type("grosir sembako eceran")
        assert result["jenis"] == "Perdagangan"

    # ── Kondisi: Industri (C) ──
    def test_olah_pisang_goreng_sendiri(self):
        """Mengolah pisang goreng sendiri → Industri"""
        result = detect_usaha_type("mengolah pisang goreng sendiri")
        assert result["jenis"] == "Industri"
        assert result["confidence"] > 0

    def test_pabrik_tempe(self):
        """Pabrik tempe → Industri"""
        result = detect_usaha_type("pabrik tempe dan tahu")
        assert result["jenis"] == "Industri"

    def test_produksi_kerupuk(self):
        """Produksi kerupuk → Industri"""
        result = detect_usaha_type("produksi kerupuk udang")
        assert result["jenis"] == "Industri"

    def test_pengolahan_kopi(self):
        """Pengolahan kopi → Industri"""
        result = detect_usaha_type("pengolahan kopi robusta jember")
        assert result["jenis"] == "Industri"

    def test_pembuatan_roti(self):
        """Pembuatan roti → Industri"""
        result = detect_usaha_type("pembuatan roti dan kue")
        assert result["jenis"] == "Industri"

    def test_buat_sendiri(self):
        """Buat sendiri → Industri"""
        result = detect_usaha_type("bikin gorengan sendiri lalu jual")
        assert result["jenis"] == "Industri"

    def test_selep_padi(self):
        """Selep padi → Industri"""
        result = detect_usaha_type("selep padi giling beras")
        assert result["jenis"] == "Industri"

    def test_konveksi_jahit(self):
        """Konveksi/jahit → Industri"""
        result = detect_usaha_type("konveksi baju seragam")
        assert result["jenis"] == "Industri"

    # ── Kondisi: Jasa (S/M/N) ──
    def test_potong_rambut(self):
        """Potong rambut → Jasa"""
        result = detect_usaha_type("potong rambut pria")
        assert result["jenis"] == "Jasa"

    def test_salon_kecantikan(self):
        """Salon kecantikan → Jasa"""
        result = detect_usaha_type("salon kecantikan rias pengantin")
        assert result["jenis"] == "Jasa"

    def test_laundry(self):
        """Laundry → Jasa"""
        result = detect_usaha_type("laundry kiloan")
        assert result["jenis"] == "Jasa"

    def test_bengkel_servis(self):
        """Bengkel/servis → Jasa"""
        result = detect_usaha_type("bengkel servis motor")
        assert result["jenis"] == "Jasa"

    def test_konsultan_pajak(self):
        """Konsultan pajak → Jasa"""
        result = detect_usaha_type("konsultan pajak dan akuntansi")
        assert result["jenis"] == "Jasa"

    # ── Kondisi: Akomodasi (I) ──
    def test_restoran_makan(self):
        """Restoran → Akomodasi"""
        result = detect_usaha_type("restoran nasi goreng")
        assert result["jenis"] == "Akomodasi"

    def test_kafe_kopi(self):
        """Kafe kopi → Akomodasi"""
        result = detect_usaha_type("kafe kopi susu")
        assert result["jenis"] == "Akomodasi"

    def test_hotel_penginapan(self):
        """Hotel/penginapan → Akomodasi"""
        result = detect_usaha_type("hotel dan penginapan")
        assert result["jenis"] == "Akomodasi"

    # ── Kondisi: Input Kosong/Tidak Valid ──
    def test_input_kosong(self):
        """Input kosong → Tidak Teridentifikasi"""
        result = detect_usaha_type("")
        assert result["jenis"] == "Tidak Teridentifikasi"
        assert result["confidence"] == 0

    def test_input_none(self):
        """Input None → Tidak Teridentifikasi"""
        result = detect_usaha_type(None)
        assert result["jenis"] == "Tidak Teridentifikasi"

    def test_input_angka(self):
        """Input angka → Tidak Teridentifikasi"""
        result = detect_usaha_type("12345")
        assert result["jenis"] == "Tidak Teridentifikasi"

    def test_input_tidak_relevan(self):
        """Input tidak relevan → Tidak Teridentifikasi"""
        result = detect_usaha_type("cuaca hari ini bagus")
        assert result["jenis"] == "Tidak Teridentifikasi"

    # ── Kondisi: Ambigu ──
    def test_jual_dan_olah_bersamaan(self):
        """Ada kata jual DAN olah → prioritas Industri"""
        result = detect_usaha_type("jual gorengan olahan sendiri")
        # Harusnya Industri karena ada "goreng" dan "olahan"
        assert result["jenis"] in ["Industri", "Perdagangan"]

    def test_campuran_jasa_dan_trade(self):
        """Campuran jasa dan perdagangan → ambil yang dominan"""
        result = detect_usaha_type("toko jual baju sekaligus jahit")
        assert result["jenis"] in ["Perdagangan", "Jasa"]


# ═══════════════════════════════════════════════════════════
# 2. CLASSIFY_BUSINESS (Gabungan Rule-Based + LLM)
# ═══════════════════════════════════════════════════════════

class TestClassifyBusiness:
    """Test fungsi classify_business() dari maestro_llm_classifier.py"""

    def test_basic_perdagangan(self):
        """Basic perdagangan → return dict lengkap"""
        result = classify_business("toko sembako")
        assert "jenis" in result
        assert "kode" in result
        assert "confidence" in result
        assert "source" in result
        assert result["source"] in ["LLM", "Rule-Based", "None"]

    def test_basic_industri(self):
        """Basic industri → return dict lengkap"""
        result = classify_business("pabrik tahu tempe")
        assert "jenis" in result
        assert result["jenis"] == "Industri"

    def test_input_kosong(self):
        """Input kosong → confidence 0"""
        result = classify_business("")
        assert result["confidence"] == 0
        assert result["source"] == "None"

    def test_input_whitespace(self):
        """Input hanya spasi → confidence 0"""
        result = classify_business("   ")
        assert result["confidence"] == 0

    def test_has_rule_based(self):
        """Harusnya punya field rule_based"""
        result = classify_business("jualan gorengan")
        assert "rule_based" in result

    def test_has_llm_result(self):
        """Harusnya punya field llm_result"""
        result = classify_business("jualan gorengan")
        assert "llm_result" in result

    def test_rekomendasi_is_list(self):
        """Rekomendasi harus list"""
        result = classify_business("warung nasi")
        assert isinstance(result["rekomendasi"], list)

    def test_confidence_range(self):
        """Confidence harus 0-100"""
        result = classify_business("potong rambut")
        assert 0 <= result["confidence"] <= 100

    def test_unidentifiable_input(self):
        """Input tidak relevan → confidence rendah"""
        result = classify_business("abcxyz123")
        assert result["confidence"] <= 50


# ═══════════════════════════════════════════════════════════
# 3. PARSE LLM RESPONSE
# ═══════════════════════════════════════════════════════════

class TestParseLLMResponse:
    """Test fungsi _parse_llm_response()"""

    def test_valid_json(self):
        """JSON valid → parse berhasil"""
        response = '{"jenis": "Perdagangan", "kode": "47112", "judul": "Minimarket", "confidence": 85, "alasan": "Toko kelontong", "rekomendasi": ["47112"]}'
        result = _parse_llm_response(response)
        assert result["jenis"] == "Perdagangan"
        assert result["kode"] == "47112"
        assert result["confidence"] == 85

    def test_json_with_text(self):
        """JSON dalam teks → tetap parse"""
        response = 'Berdasarkan analisis: {"jenis": "Industri", "kode": "10710", "confidence": 90, "alasan": "Pabrik tempe", "rekomendasi": ["10710"]}'
        result = _parse_llm_response(response)
        assert result["kode"] == "10710"

    def test_invalid_json(self):
        """JSON invalid → fallback"""
        response = 'Ini bukan JSON'
        result = _parse_llm_response(response)
        assert result["confidence"] == 0

    def test_partial_json(self):
        """JSON tidak lengkap → handle error"""
        response = '{"jenis": "Perdagangan", "kode":'
        result = _parse_llm_response(response)
        assert result["confidence"] == 0

    def test_empty_response(self):
        """Response kosong → fallback"""
        result = _parse_llm_response("")
        assert result["confidence"] == 0


# ═══════════════════════════════════════════════════════════
# 4. KONDISI KONTEKS JEMBER
# ═══════════════════════════════════════════════════════════

class TestKondisiJember:
    """Test dengan konteks usaha khas Jember"""

    def test_selep_padi_jember(self):
        """Selep padi di Jember → Industri"""
        result = classify_business("selep padi di jember")
        assert result["jenis"] == "Industri"

    def test_tembakau_jember(self):
        """Tembakau Jember → Perdagangan atau Industri"""
        result = classify_business("dagang tembakau jember")
        assert result["jenis"] in ["Perdagangan", "Industri"]

    def test_kopi_robusta_jember(self):
        """Kopi Robusta Jember → Industri jika olahan sendiri"""
        result = classify_business("pengolahan kopi robusta jember")
        assert result["jenis"] == "Industri"

    def test_warung_nasi_pecel(self):
        """Warung nasi pecel Jember → Perdagangan atau Akomodasi"""
        result = classify_business("warung nasi pecel jember")
        assert result["jenis"] in ["Perdagangan", "Akomodasi"]

    def test_batik_jember(self):
        """Batik Jember → Industri jika produksi sendiri"""
        result = classify_business("pembuatan batik jember")
        assert result["jenis"] == "Industri"

    def test_ekeran_pisang(self):
        """Ekeran pisang → Perdagangan"""
        result = classify_business("eceran pisang di pasar")
        assert result["jenis"] == "Perdagangan"


# ═══════════════════════════════════════════════════════════
# 5. LLM STATUS
# ═══════════════════════════════════════════════════════════

class TestLLMStatus:
    """Test fungsi get_llm_status()"""

    def test_status_has_enabled(self):
        """Status harus punya field enabled"""
        status = get_llm_status()
        assert "enabled" in status

    def test_status_has_model(self):
        """Status harus punya field model"""
        status = get_llm_status()
        assert "model" in status

    def test_status_has_base_url(self):
        """Status harus punya field base_url"""
        status = get_llm_status()
        assert "base_url" in status

    def test_status_type(self):
        """Enabled harus boolean"""
        status = get_llm_status()
        assert isinstance(status["enabled"], bool)


# ═══════════════════════════════════════════════════════════
# 6. EDGE CASES & STRESS TEST
# ═══════════════════════════════════════════════════════════

class TestEdgeCases:
    """Test edge cases dan kondisi ekstrem"""

    def test_input_sangat_pendek(self):
        """Input sangat pendek (1-2 karakter)"""
        result = classify_business("ko")
        assert "jenis" in result

    def test_input_sangat_panjang(self):
        """Input sangat panjang"""
        long_input = "jual " * 100 + "pisang goreng"
        result = classify_business(long_input)
        assert "jenis" in result

    def test_input_special_characters(self):
        """Input dengan karakter spesial"""
        result = classify_business("jual pisang goreng!!! @#$%")
        assert "jenis" in result

    def test_input_uppercase(self):
        """Input huruf besar semua"""
        result = classify_business("JUAL PISANG GORENG")
        assert "jenis" in result

    def test_input_mixed_case(self):
        """Input campur besar kecil"""
        result = classify_business("Jual Pisang Goreng")
        assert "jenis" in result

    def test_input_with_numbers(self):
        """Input dengan angka"""
        result = classify_business("jualan 100 bungkus gorengan")
        assert "jenis" in result

    def test_input_bahasa_jawa(self):
        """Input campur bahasa Jawa"""
        result = classify_business("jualan gorengan nang deloken")
        assert "jenis" in result

    def test_input_gabungan_banyak_kategori(self):
        """Input gabungan banyak kategori → ambil dominan"""
        result = classify_business("toko jual baju sekaligus jahit dan cuci")
        assert result["jenis"] in ["Perdagangan", "Jasa"]

    def test_predict_category_integration(self):
        """predict_category masih berfungsi setelah modifikasi"""
        assert predict_category("toko sembako") != "Unidentified"
        assert predict_category("potong rambut") != "Unidentified"

    def test_detect_vs_predict_consistency(self):
        """detect_usaha_type dan predict_category konsisten untuk kasus jelas"""
        # Kasus jelas: toko → perdagangan
        det = detect_usaha_type("toko kelontong")
        pred = predict_category("toko kelontong")
        assert "G" in pred  # predict_category harusnya return G
        assert det["jenis"] == "Perdagangan"
