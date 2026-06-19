import re
from typing import Optional

import pandas as pd

# Urutan prioritas: kategori lebih spesifik di atas agar tidak tertimpa kategori umum
# Urutan prioritas: I (Makan) > Q (Kesehatan) > P (Pendidikan) > S (Jasa) > H (Pengangkutan) > C (Industri) > G (Perdagangan) > A (Pertanian)
RULES_KATEGORI = {
    'I - Penyediaan Akomodasi dan Penyediaan Makan Minum': [
        'makan', 'minum', 'kafe', 'kopi', 'bakso', 'soto', 'gorengan',
        'katering', 'catering', 'restoran', 'warung makan', 'depot', 'warta',
        'rumah makan', 'kedai', 'warung kopi', 'nasi goreng', 'mie goreng', 
        'nasi uduk', 'warung nasi', 'cafe', 'resto', 'minuman', 'jus', 'teh',
        'es krim', 'es campur', 'bubur', 'sate', 'ayam goreng', 'ayam bakar',
        'ikan goreng', 'ikan bakar', 'seafood', 'hotel', 'penginapan', 'homestay',
        'villa', 'guest house', 'losmen', 'kontrakan', 'kos-kosan'
    ],
    'R - Aktivitas Kesehatan Manusia, dan Aktivitas Sosial': [
        'bidan', 'klinik', 'dokter', 'apotek', 'pijat bayi', 'dukun bayi',
        'rumah sakit', 'rs', 'puskesmas', 'posyandu', 'kesehatan', 'perawatan kesehatan',
        'pelayanan kesehatan', 'dokter umum', 'dokter gigi', 'dokter spesialis', 'perawat',
        'apoteker', 'tenaga medis', 'obat', 'obat-obatan', 'farmasi', 'apotik',
        'klinik kesehatan', 'klinik gigi', 'klinik mata', 'klinik kulit', 'klinik kecantikan',
        'spa kesehatan', 'wellness center', 'laboratorium', 'lab medis', 'pemeriksaan kesehatan',
        'cek kesehatan', 'medical check up', 'perawatan medis', 'pengobatan', 'terapi',
        'fisioterapi', 'terapi fisik', 'terapi wicara', 'terapi okupasi', 'jasa kesehatan tradisional',
        'pengobatan tradisional', 'jamu', 'herbal', 'alternatif', 'akupunktur', 'pijat tradisional',
        'pijat urut', 'refleksi'
    ],
    'Q - Pendidikan': [
        'guru', 'les', 'bimbel', 'paud', 'tk', 'sekolah', 'kursus',
        'taman kanak-kanak', 'sd', 'sekolah dasar', 'smp', 'sekolah menengah pertama',
        'sma', 'sekolah menengah atas', 'smk', 'sekolah menengah kejuruan', 'perguruan tinggi',
        'universitas', 'institut', 'akademi', 'politeknik', 'pendidikan', 'pendidikan formal',
        'pendidikan non formal', 'ngaji', 'tpq', 'madrasah', 'pesantren', 'pendidikan agama',
        'pendidikan islam', 'pendidikan kristen', 'pendidikan katolik', 'pendidikan hindu',
        'pendidikan budha', 'pendidikan konghucu', 'pendidikan keagamaan', 'pelatihan', 'training',
        'workshop', 'seminar', 'pelatihan kerja', 'kursus komputer', 'kursus bahasa', 'kursus mengemudi',
        'kursus memasak', 'kursus menjahit', 'kursus kerajinan', 'kursus desain', 'kursus fotografi'
    ],
    'S - Kesenian, Hiburan, dan Rekreasi': [
        'pijat', 'salon', 'laundry', 'cukur', 'jahit', 'bengkel',
        'reparasi', 'service', 'servis', 'pangkas', 'potong rambut', 'makeup',
        'rias', 'pengantin', 'fotografi', 'photography', 'video', 'editing',
        'desain', 'desain grafis', 'web', 'aplikasi', 'software', 'hardware',
        'komputer', 'laptop', 'hp', 'handphone', 'service hp', 'service komputer',
        'service laptop', 'service elektronik', 'ac', 'tv', 'kulkas', 'mesin cuci',
        'jasa bersih', 'cleaning service', 'security', 'satpam', 'pengamanan',
        'jasa konsultasi', 'konsultan', 'jasa hukum', 'pengacara', 'notaris', 'ppat',
        'jasa akuntansi', 'akuntan', 'jasa pajak', 'pajak', 'jasa keuangan',
        'jasa kepegawaian', 'jasa tenaga kerja', 'outsource', 'jasa pelatihan',
        'jasa kecantikan', 'spa', 'wellness', 'jasa olahraga', 'fitness', 'gym',
        'jasa hiburan', 'hiburan', 'musik', 'band', 'singer', 'jasa event',
        'event organizer', 'eo', 'wedding', 'pernikahan', 'ulang tahun', 'acara',
        'dekorasi', 'bunga', 'florist'
    ],
    'H - Transportasi dan Penyimpanan': [
        'angkutan', 'sopir', 'travel', 'ojek', 'truk', 'kurir',
        'ekspedisi', 'tebu', 'jasa angkut', 'angkutan barang', 'angkutan penumpang',
        'bus', 'mini bus', 'travel', 'shuttle', 'taxi', 'angkutan online',
        'grab', 'gocar', 'gosend', 'maxim', 'ojek online', 'ojek motor',
        'angkutan darat', 'angkutan laut', 'angkutan udara', 'pengiriman',
        'pengiriman barang', 'pengiriman paket', 'logistik', 'pergudangan', 'gudang',
        'penyimpanan', 'container', 'depot container', 'terminal', 'stasiun',
        'bandara', 'pelabuhan', 'jasa bongkar muat', 'bongkar muat', 'jasa pemindahan',
        'pindahan rumah', 'pindahan kantor', 'jasa sewa kendaraan', 'sewa mobil',
        'sewa motor', 'sewa truk', 'sewa bus'
    ],
    'C - Industri Pengolahan': [
        'selep', 'penggilingan', 'pabrik', 'kerajinan', 'tempe', 'tahu',
        'mebel', 'konveksi', 'produksi', 'pembuatan', 'penjahit', 'kerupuk',
        'roti', 'kue', 'biskuit', 'snack', 'makanan', 'minuman', 'pengolahan',
        'pabrikasi', 'manufaktur', 'perakitan', 'perajin', 'kerajinan tangan',
        'kayu', 'bambu', 'logam', 'plastik', 'kertas', 'tekstil', 'pakaian',
        'sepatu', 'tas', 'perhiasan', 'perabot', 'peralatan rumah tangga',
        'elektronik', 'mesin', 'peralatan pertanian', 'pupuk', 'pestisida',
        'obat pertanian', 'pakan ternak', 'pakan ikan'
    ],
    'G - Perdagangan Besar Dan Eceran': [
        'toko', 'warung', 'jual', 'jualan', 'eceran', 'peracangan', 'sembako',
        'keliling', 'agen', 'distributor', 'konter', 'pulsa', 'kios',
        'daging', 'sayur', 'buah', 'pisang', 'beras', 'tepung',
        'gula', 'minyak', 'telur', 'bumbu', 'dapur', 'pasar', 'los',
        'pedagang', 'grosir', 'ecer', 'pakaian', 'sepatu', 'elektronik',
        'peralatan', 'rumah tangga', 'obat', 'kosmetik', 'perhiasan', 'emas',
        'perak', 'perabot', 'mebel', 'bahan bangunan', 'cat', 'besi', 'semen',
        'buku', 'atk', 'alat tulis', 'mainan', 'snack', 'makanan ringan',
        'minuman', 'kopi', 'teh', 'rokok', 'tembakau',
        'jual beli', 'dealer', 'showroom',
        'motor', 'mobil', 'second', 'bekas', 'barang bekas', 'cuci', 'setrika',
        'kering', 'dry cleaning'
    ],
    'A - Pertanian, Kehutanan, dan Perikanan': [
        'tani', 'kebun', 'ternak', 'pancing', 'nelayan', 'bibit', 'pupuk',
        'pertanian', 'perkebunan', 'peternakan', 'perikanan', 'budidaya', 'sawah',
        'ladang', 'kebun', 'tebu', 'kopi', 'kakao', 'kelapa', 'padi', 'jagung',
        'kacang', 'kedelai', 'cabai', 'ikan', 'udang', 'lele',
        'nila', 'mujair', 'patin', 'mas', 'ayam', 'bebek', 'sapi', 'kambing',
        'domba', 'kuda', 'babi', 'kelinci', 'pakan ternak', 'pakan ikan', 'hasil tani',
        'hasil ternak', 'hasil perikanan', 'pestisida', 'herbisida', 'insektisida',
        'alat pertanian', 'mesin pertanian', 'traktor', 'pemacu air', 'pompa air'
    ],
}

PREDEFINED_CATEGORIES = list(RULES_KATEGORI.keys())

_compiled_patterns = None


def _get_compiled_patterns():
    global _compiled_patterns
    if _compiled_patterns is None:
        _compiled_patterns = {
            kat: re.compile('|'.join(re.escape(k) for k in keywords))
            for kat, keywords in RULES_KATEGORI.items()
        }
    return _compiled_patterns


def predict_category(text: object) -> str:
    if pd.isna(text) or text == "":
        return "Unidentified"
    t = str(text).lower()
    
    # Pengecekan khusus: jika ada kata peternakan/pembesaran/pemeliharaan/tani/kebun, masuk kategori A terlebih dahulu
    pertanian_keywords = ['peternakan', 'pembesaran', 'pemeliharaan', 'tani', 'kebun', 'perikanan', 'budidaya', 'ternak']
    if any(k in t for k in pertanian_keywords):
        return 'A - Pertanian, Kehutanan, dan Perikanan'
    
    # Pengecekan khusus: jika ada kata "jual" atau "pedagang" dan nama hewan, masuk kategori G
    perdagangan_keywords = ['jual', 'pedagang', 'toko', 'pasar', 'warung']
    hewan_keywords = ['ayam', 'bebek', 'sapi', 'kambing', 'domba', 'ikan', 'udang']
    has_perdagangan = any(k in t for k in perdagangan_keywords)
    has_hewan = any(k in t for k in hewan_keywords)
    if has_perdagangan and has_hewan:
        return 'G - Perdagangan Besar Dan Eceran'
    
    # Jika ada indikator perdagangan kuat (toko, warung, pedagang),
    # preferensikan G di atas C (Industri) dan A (Pertanian)
    strong_trade = any(k in t for k in ['toko', 'warung', 'pedagang', 'kios', 'konter'])
    if strong_trade:
        return 'G - Perdagangan Besar Dan Eceran'
    
    patterns = _get_compiled_patterns()
    for kat, pattern in patterns.items():
        if pattern.search(t):
            return kat
    # Fallback: token-based word boundary matching
    for kat, keywords in RULES_KATEGORI.items():
        t_words = set(re.findall(r'\b\w+\b', t))
        for kw in keywords:
            kw_words = set(re.findall(r'\b\w+\b', kw))
            if kw_words and kw_words.issubset(t_words):
                return kat
    return "Manual Verification Required"


# ── Deteksi Jenis Usaha: Produksi vs Perdagangan ──

# Kata kerja produksi (VERBA) — harus kata kerja, bukan nama produk
PRODUCTION_VERBS = [
    'olah', 'olah sendiri', 'memasak', 'menggoreng', 'merebus', 'membakar', 'menyangrai',
    'membuat', 'membikin', 'bikin', 'memproses', 'memproduksi',
    'mengolah', 'menggiling', 'menumbuk', 'memeras', 'menyuling',
    'pabrik', 'pabrikasi', 'manufaktur', 'perakitan', 'perajin',
    'bahan baku', 'bahan mentah', 'resep sendiri',
    'olahan sendiri', 'buatan sendiri', 'hasil olahan sendiri',
    'selep', 'giling', 'tumbuk',
    'penggilingan', 'penepungan', 'pengolahan padi',
    'produksi', 'pembuatan',
    'konveksi', 'penjahitan', 'jahit sendiri',
]

# Nama produk makanan — ini BUKAN kata kerja produksi
FOOD_PRODUCT_NAMES = [
    'nasi goreng', 'pisang goreng', 'tempe goreng', 'tahu goreng',
    'ayam goreng', 'ikan goreng', 'bakso', 'soto', 'sate',
    'gorengan', 'kerupuk', 'kripik', 'keripik', 'snack',
    'roti', 'kue', 'donat', 'martabak', 'terang bulan',
    'mie ayam', 'mie goreng', 'nasi uduk', 'nasi campur',
    'es campur', 'es doger', 'es teh', 'jus',
]

# Kata perdagangan
TRADE_KEYWORDS = [
    'jual', 'jualan', 'beli', 'reseller', 'dropship', 'agen', 'distributor',
    'toko', 'warung', 'kios', 'pasar', 'grosir', 'eceran',
    'jual kembali', 'beli jual', 'perdagangan', 'dagang',
    'modal', 'untung', 'margin', 'markup',
    'stok', 'simpan', 'gudang', 'penyimpanan',
    'konter', 'showroom', 'dealer',
]

# Kata jasa
SERVICE_KEYWORDS = [
    'jasa', 'layanan', 'pelayanan', 'service', 'servis',
    'bantu', 'bantuan', 'konsultasi', 'konsultan',
    'pijat', 'salon', 'cukur', 'potong', 'jahit',
    'bersih', 'kebersihan', 'cuci', 'setrika',
    'antar', 'kirim', 'pengiriman', 'angkut',
    'sewa', 'rental', 'pinjam',
    'les', 'kursus', 'belajar', 'mengajar', 'tutorial',
    'laundry', 'dry cleaning',
    'konveksi', 'penjahitan',
]

# Kata akomodasi/makan minum
ACCOMMODATION_KEYWORDS = [
    'makan', 'minum', 'saji', 'santap', 'hidang',
    'restoran', 'rumah makan', 'kafe', 'kedai',
    'hotel', 'losmen', 'penginapan', 'homestay',
    'buka', 'sedia', 'sediakan',
]


def detect_usaha_type(text: object) -> dict:
    """
    Deteksi jenis usaha: Produksi/Industri, Perdagangan, Jasa, atau Akomodasi.

    Returns:
        dict dengan keys: jenis, confidence, bukti
    """
    if pd.isna(text) or text == "":
        return {"jenis": "Tidak Teridentifikasi", "confidence": 0, "bukti": []}

    t = str(text).lower()

    # Hitung production VERBS (bukan product names)
    production_hits = []
    for kw in PRODUCTION_VERBS:
        if kw in t:
            # Skip jika keyword produksi terkait nama produk makanan
            # Cek apakah teks mengandung nama produk makanan yang cocok
            t_has_food = any(fp in t for fp in FOOD_PRODUCT_NAMES)
            is_food_product = t_has_food and any(kw in fp.split() for fp in FOOD_PRODUCT_NAMES)
            if not is_food_product:
                production_hits.append(kw)

    trade_hits = []
    for kw in TRADE_KEYWORDS:
        if kw in t:
            trade_hits.append(kw)

    service_hits = []
    for kw in SERVICE_KEYWORDS:
        if kw in t:
            service_hits.append(kw)

    accommodation_hits = []
    for kw in ACCOMMODATION_KEYWORDS:
        if kw in t:
            accommodation_hits.append(kw)

    total = len(production_hits) + len(trade_hits) + len(service_hits) + len(accommodation_hits)

    if total == 0:
        return {"jenis": "Tidak Teridentifikasi", "confidence": 0, "bukti": []}

    # Skor per kategori
    scores = {
        "Industri": len(production_hits),
        "Perdagangan": len(trade_hits),
        "Jasa": len(service_hits),
        "Akomodasi": len(accommodation_hits),
    }

    max_kategori = max(scores, key=scores.get)
    max_score = scores[max_kategori]

    if max_score == 0:
        return {"jenis": "Tidak Teridentifikasi", "confidence": 0, "bukti": []}

    # Confidence = rasio skor max terhadap total keyword ditemukan
    confidence = min(round((max_score / max(total, 1)) * 100), 100)

    # Kumpulkan bukti
    bukti_map = {
        "Industri": production_hits,
        "Perdagangan": trade_hits,
        "Jasa": service_hits,
        "Akomodasi": accommodation_hits,
    }
    bukti = [f"'{kw}' → {max_kategori}" for kw in bukti_map[max_kategori]]

    # ── Aturan khusus ──

    # 1. Jika ada "jual" tapi tidak ada VERBA produksi yang jelas → Perdagangan
    has_jual = any(k in t for k in ['jual', 'beli', 'reseller', 'dropship', 'dagang', 'eceran'])
    has_production_verb = bool(production_hits)
    if has_jual and not has_production_verb:
        max_kategori = "Perdagangan"
        confidence = max(confidence, 70)
        bukti = [f"'jual' → Perdagangan (tidak ada verba produksi)"]

    # 2. Jika ada "jual" + ada verba produksi → Industri (produksi sendiri lalu jual)
    if has_jual and has_production_verb:
        max_kategori = "Industri"
        confidence = min(confidence + 10, 100)
        bukti = [f"'{kw}' → Industri (mengolah sendiri lalu jual)" for kw in production_hits[:2]]

    # 3. Jika ada "olah/masak/buat" tanpa "jual" → Industri
    strong_production = [k for k in production_hits if k in [
        'olah', 'olah sendiri', 'memasak', 'menggoreng', 'membuat',
        'membikin', 'bikin', 'mengolah', 'produksi', 'pembuatan', 'pabrik',
        'konveksi',
    ]]
    if strong_production and not has_jual:
        max_kategori = "Industri"
        confidence = min(confidence + 15, 100)
        bukti = [f"'{kw}' → Industri (produksi mandiri)" for kw in strong_production]

    return {"jenis": max_kategori, "confidence": confidence, "bukti": bukti}
