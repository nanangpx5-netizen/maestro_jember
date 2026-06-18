"""
MAESTRO LLM Classifier — Integrasi LLM untuk Klasifikasi KBLI
Menggunakan OpenAI-compatible API untuk analisis mendalam usaha.
Fallback ke rule-based jika LLM tidak tersedia.
"""
import json
import logging
import os
import re

logger = logging.getLogger(__name__)

# ── Konfigurasi LLM ──
LLM_API_KEY = os.environ.get("LLM_API_KEY", "")
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1")
LLM_MODEL = os.environ.get("LLM_MODEL", "gpt-3.5-turbo")
LLM_ENABLED = bool(LLM_API_KEY)

# ── Fallback rule-based ──
try:
    from kbli_rules import detect_usaha_type, predict_category
    from kbli_2025_data import get_kbli_by_code, search_kbli_by_keyword
except ImportError:
    detect_usaha_type = None
    predict_category = None
    get_kbli_by_code = None
    search_kbli_by_keyword = None


def _sanitize_input(text: str, max_length: int = 1000) -> str:
    """Sanitasi input user untuk mencegah prompt injection."""
    if not text:
        return ""
    # Batasi panjang
    text = text[:max_length]
    # Escape karakter berbahaya untuk JSON dan prompt
    text = text.replace('"', '\\"').replace("'", "\\'").replace("\n", " ").replace("\r", " ")
    # Hapus karakter kontrol
    text = "".join(char for char in text if ord(char) >= 32 or char in "\t")
    return text.strip()


def _build_prompt(user_input: str) -> str:
    safe_input = _sanitize_input(user_input)
    return (
        "Anda adalah ahli klasifikasi KBLI 2025 untuk Kabupaten Jember. "
        "Analisis deskripsi usaha berikut dan tentukan klasifikasi KBLI-nya.\n\n"
        f"Deskripsi usaha: \"{safe_input}\"\n\n"
        "Tentukan:\n"
        "1. Apakah ini usaha PRODUKSI/INDUSTRI (mengolah bahan baku sendiri "
        "menjadi produk jadi) atau PERDAGANGAN (menjual produk dari pihak "
        "lain tanpa mengubah bentuk)?\n"
        "2. Kode KBLI 5 digit yang paling sesuai dari database KBLI 2025.\n"
        "3. Nama/judul KBLI yang sesuai.\n"
        "4. Confidence level (0-100).\n"
        "5. Alasan pemilihan kode tersebut.\n\n"
        "Aturan:\n"
        "- Jika usaha MEMBELI produk jadi lalu MENJUAL KEMBALI = Perdagangan (G)\n"
        "- Jika usaha MENGOLAH/MEMBUAT produk sendiri dari bahan mentah = Industri (C)\n"
        "- Jika usaha MENYEDIAAKAN MAKANAN SIAP SAJI = Akomodasi/Makan Minum (I)\n"
        "- Jika usaha memberikan JASA/PELAYANAN = Jasa (S/M/N)\n"
        "- Jika usaha MENGANGKUT barang/orang = Pengangkutan (H)\n\n"
        "Contoh:\n"
        "- 'jualan pisang goreng' → Perdagangan (G) jika membeli dari pihak lain\n"
        "- 'mengolah pisang goreng' → Industri (C) jika mengolah sendiri\n"
        "- 'toko kelontong' → Perdagangan (G)\n"
        "- 'pabrik tempe' → Industri (C)\n"
        "- 'potong rambut' → Jasa (S)\n"
        "- 'ojek online' → Pengangkutan (H)\n\n"
        "Balas HANYA dalam format JSON yang valid:\n"
        "{\n"
        '  "jenis": "Perdagangan" atau "Industri" atau "Jasa" atau "Pengangkutan" atau "Akomodasi" atau "Lainnya",\n'
        '  "kode": "kode KBLI 5 digit",\n'
        '  "judul": "nama/judul KBLI",\n'
        '  "confidence": angka 0-100,\n'
        '  "alasan": "penjelasan singkat",\n'
        '  "rekomendasi": ["kode1", "kode2"]\n'
        "}\n"
    )


def _parse_llm_response(response_text: str) -> dict:
    """Parse JSON response dari LLM dengan validasi ketat."""
    text = response_text.strip()

    # Coba parse langsung sebagai JSON
    try:
        data = json.loads(text)
        return _validate_llm_response(data)
    except json.JSONDecodeError:
        pass

    # Coba cari JSON object pertama dalam response (non-greedy)
    json_match = re.search(r'\{.*?\}', text, re.DOTALL)
    if json_match:
        try:
            data = json.loads(json_match.group())
            return _validate_llm_response(data)
        except (json.JSONDecodeError, ValueError):
            pass

    # Fallback: return error response
    return {
        "jenis": "Tidak Teridentifikasi",
        "kode": "",
        "judul": "",
        "confidence": 0,
        "alasan": "Gagal memparse respons LLM: format JSON tidak valid.",
        "rekomendasi": [],
        "source": "LLM (parse error)",
    }


def _validate_llm_response(data: dict) -> dict:
    """Validasi dan normalisasi response LLM."""
    # Validasi field wajib
    jenis = str(data.get("jenis", "Tidak Teridentifikasi")).strip()
    kode = str(data.get("kode", "")).strip()
    judul = str(data.get("judul", "")).strip()
    
    # Validasi confidence
    try:
        confidence = int(data.get("confidence", 50))
        confidence = max(0, min(100, confidence))  # clamp 0-100
    except (ValueError, TypeError):
        confidence = 50

    alasan = str(data.get("alasan", "")).strip()
    rekomendasi = data.get("rekomendasi", [])
    if not isinstance(rekomendasi, list):
        rekomendasi = [str(rekomendasi)] if rekomendasi else []
    rekomendasi = [str(k).strip() for k in rekomendasi if str(k).strip()]

    return {
        "jenis": jenis,
        "kode": kode,
        "judul": judul,
        "confidence": confidence,
        "alasan": alasan,
        "rekomendasi": rekomendasi[:5],  # max 5 rekomendasi
        "source": "LLM",
    }


def _call_llm(prompt: str) -> str:
    """Panggil LLM API (OpenAI-compatible) dengan SSL verification."""
    # Redact API key untuk logging
    redacted_key = f"{LLM_API_KEY[:8]}...{LLM_API_KEY[-4:]}" if len(LLM_API_KEY) > 12 else "***"
    logger.debug("Calling LLM API: model=%s, key=%s", LLM_MODEL, redacted_key)

    try:
        import httpx
        headers = {
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": LLM_MODEL,
            "messages": [
                {"role": "system", "content": "Anda adalah ahli klasifikasi KBLI. Jawab dalam format JSON."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.3,
            "max_tokens": 500,
        }
        # Gunakan client dengan SSL verification eksplisit
        with httpx.Client(verify=True, timeout=30.0) as client:
            resp = client.post(
                f"{LLM_BASE_URL}/chat/completions",
                json=payload,
                headers=headers,
            )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]
    except ImportError:
        # Fallback ke urllib dengan SSL context
        import urllib.request
        import ssl
        req = urllib.request.Request(
            f"{LLM_BASE_URL}/chat/completions",
            data=json.dumps({
                "model": LLM_MODEL,
                "messages": [
                    {"role": "system", "content": "Anda adalah ahli klasifikasi KBLI. Jawab dalam format JSON."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.3,
                "max_tokens": 500,
            }).encode(),
            headers={
                "Authorization": f"Bearer {LLM_API_KEY}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        # SSL context dengan verification
        ssl_context = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=30, context=ssl_context) as resp:
            data = json.loads(resp.read().decode())
            return data["choices"][0]["message"]["content"]
    except Exception as exc:
        # Log error tanpa expose API key
        logger.error("LLM API error: %s (model=%s, url=%s)", type(exc).__name__, LLM_MODEL, LLM_BASE_URL)
        raise


def classify_business(user_input: str) -> dict:
    """
    Analisis lengkap: rule-based + LLM.
    Returns dict dengan keys: jenis, kode, judul, confidence, alasan,
    rekomendasi, source, rule_based, llm_result
    """
    if not user_input or not user_input.strip():
        return {
            "jenis": "Tidak Teridentifikasi",
            "kode": "",
            "judul": "",
            "confidence": 0,
            "alasan": "Input kosong.",
            "rekomendasi": [],
            "source": "None",
            "rule_based": None,
            "llm_result": None,
        }

    text = user_input.strip()

    # 1. Rule-based analysis
    rule_result = None
    if detect_usaha_type:
        rule_result = detect_usaha_type(text)

    # 2. LLM analysis
    llm_result = None
    if LLM_ENABLED:
        try:
            prompt = _build_prompt(text)
            raw_response = _call_llm(prompt)
            llm_result = _parse_llm_response(raw_response)
        except Exception as exc:
            logger.warning("LLM gagal, fallback ke rule-based: %s", exc)
            llm_result = None

    # 3. Gabungkan hasil
    if llm_result and llm_result.get("kode"):
        # LLM berhasil → gunakan hasil LLM
        result = {
            "jenis": llm_result.get("jenis", "Tidak Teridentifikasi"),
            "kode": llm_result.get("kode", ""),
            "judul": llm_result.get("judul", ""),
            "confidence": llm_result.get("confidence", 50),
            "alasan": llm_result.get("alasan", ""),
            "rekomendasi": llm_result.get("rekomendasi", []),
            "source": "LLM",
            "rule_based": rule_result,
            "llm_result": llm_result,
        }
    elif rule_result:
        # LLM gagal → gunakan rule-based
        # Prediksi kode dari rule-based
        predicted_category = predict_category(text) if predict_category else ""
        kbli_results = search_kbli_by_keyword(text) if search_kbli_by_keyword else []

        kode_rekomendasi = [r[0] for r in kbli_results[:3]] if kbli_results else []
        judul_rekomendasi = kbli_results[0][1].get("judul", "") if kbli_results else ""

        result = {
            "jenis": rule_result.get("jenis", "Tidak Teridentifikasi"),
            "kode": kode_rekomendasi[0] if kode_rekomendasi else "",
            "judul": judul_rekomendasi,
            "confidence": rule_result.get("confidence", 50),
            "alasan": (
                f"Berdasarkan analisis aturan: {rule_result.get('jenis', '?')}. "
                f"Bukti: {', '.join(rule_result.get('bukti', []))}. "
                f"Kategori: {predicted_category}"
            ),
            "rekomendasi": kode_rekomendasi,
            "source": "Rule-Based",
            "rule_based": rule_result,
            "llm_result": None,
        }
    else:
        # Tidak ada yang berhasil
        result = {
            "jenis": "Tidak Teridentifikasi",
            "kode": "",
            "judul": "",
            "confidence": 0,
            "alasan": "Tidak dapat mengklasifikasikan usaha ini.",
            "rekomendasi": [],
            "source": "None",
            "rule_based": None,
            "llm_result": None,
        }

    return result


def get_llm_status() -> dict:
    """Info status LLM."""
    return {
        "enabled": LLM_ENABLED,
        "model": LLM_MODEL if LLM_ENABLED else "N/A",
        "base_url": LLM_BASE_URL if LLM_ENABLED else "N/A",
    }
