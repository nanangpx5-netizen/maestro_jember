"""
SE2026 Business Categories
Kategori tambahan untuk klasifikasi usaha di luar KBLI:
- Skala Usaha, Bentuk Badan Hukum, Metode Pendataan, Status Usaha, Wilayah
"""

SKALA_USAHA = {
    "MIKRO": {
        "definisi": "Modal <= 1 Miliar atau omzet <= 2 Miliar/tahun (PP 7/2021)",
        "kriteria_aset": (0, 1_000_000_000),
        "kriteria_omzet": (0, 2_000_000_000),
        "kriteria_pekerja": (0, 4),
    },
    "KECIL": {
        "definisi": "Modal 1-5 Miliar atau omzet 2-15 Miliar/tahun (PP 7/2021)",
        "kriteria_aset": (1_000_000_000, 5_000_000_000),
        "kriteria_omzet": (2_000_000_000, 15_000_000_000),
        "kriteria_pekerja": (5, 19),
    },
    "MENENGAH": {
        "definisi": "Modal 5-10 Miliar atau omzet 15-50 Miliar/tahun (PP 7/2021)",
        "kriteria_aset": (5_000_000_000, 10_000_000_000),
        "kriteria_omzet": (15_000_000_000, 50_000_000_000),
        "kriteria_pekerja": (20, 99),
    },
    "BESAR": {
        "definisi": "Modal > 10 Miliar atau omzet > 50 Miliar/tahun (PP 7/2021)",
        "kriteria_aset": (10_000_000_000, float("inf")),
        "kriteria_omzet": (50_000_000_000, float("inf")),
        "kriteria_pekerja": (100, float("inf")),
    },
}

SKALA_ORDER = ["MIKRO", "KECIL", "MENENGAH", "BESAR"]

BENTUK_BADAN_HUKUM = [
    "Perorangan",
    "CV",
    "PT",
    "Koperasi",
    "UD",
    "Firma",
    "Yayasan",
    "BUMN/BUMD",
    "Lainnya",
]

METODE_PENDATAAN = {
    "CAWI": {
        "nama": "Computer Assisted Web Interviewing",
        "target": "Usaha Menengah dan Besar dengan akses internet",
    },
    "CAPI": {
        "nama": "Computer Assisted Personal Interviewing",
        "target": "Usaha Mikro, Kecil, dan sebagian Menengah",
    },
}

STATUS_USAHA = ["Aktif", "Tutup", "Pindah", "Tidak Ditemukan", "Duplikat"]

KATEGORI_WILAYAH = ["Perkotaan", "Pedesaan"]

KBLI_KE_SKALA = {
    # A — Pertanian, Kehutanan, Perikanan (01-03)
    "A": {
        "default": "KECIL",
        "two_digit_defaults": {"01": "KECIL", "02": "KECIL", "03": "MIKRO"},
        "kode_khusus": {"01121": "MENENGAH", "01421": "BESAR", "01422": "BESAR", "03111": "MIKRO", "03221": "MIKRO"},
    },
    # B — Pertambangan dan Penggalian (05-09)
    "B": {
        "default": "MENENGAH",
        "kode_khusus": {"08104": "KECIL", "08991": "KECIL"},
    },
    # C — Industri Pengolahan (10-33)
    "C": {
        "default": "MENENGAH",
        "two_digit_defaults": {"10": "MENENGAH", "11": "KECIL", "13": "BESAR", "14": "KECIL",
                                "15": "KECIL", "16": "KECIL", "20": "BESAR", "21": "BESAR",
                                "24": "BESAR", "25": "KECIL", "31": "KECIL", "32": "MIKRO"},
        "kode_khusus": {"10631": "KECIL", "10761": "MIKRO", "10772": "MIKRO", "10773": "MIKRO",
                         "10791": "MIKRO", "13111": "BESAR", "14111": "MENENGAH", "16211": "KECIL",
                         "16212": "MIKRO", "23920": "KECIL", "31001": "KECIL", "32111": "MIKRO"},
    },
    # D — Pengadaan Listrik, Gas, Uap (35)
    "D": {
        "default": "BESAR",
        "kode_khusus": {"35301": "MENENGAH"},
    },
    # E — Pengadaan Air, Limbah, Daur Ulang (36-39)
    "E": {
        "default": "MENENGAH",
        "kode_khusus": {"38111": "KECIL"},
    },
    # F — Konstruksi (41-43)
    "F": {
        "default": "MENENGAH",
        "two_digit_defaults": {"41": "BESAR", "42": "BESAR", "43": "KECIL"},
        "kode_khusus": {"43211": "MIKRO", "43221": "MIKRO", "43301": "KECIL"},
    },
    # G — Perdagangan Besar dan Eceran (45-47)
    "G": {
        "default": "KECIL",
        "two_digit_defaults": {"45": "MENENGAH", "46": "MENENGAH", "47": "KECIL"},
        "kode_khusus": {"45201": "KECIL", "45401": "KECIL", "45402": "MIKRO",
                         "47111": "BESAR", "47121": "MIKRO",
                         "47220": "MIKRO", "47751": "MIKRO", "47810": "MIKRO",
                         "47820": "MIKRO", "47913": "MIKRO"},
    },
    # H — Transportasi dan Pergudangan (49-53)
    "H": {
        "default": "KECIL",
        "two_digit_defaults": {"49": "BESAR", "50": "BESAR", "51": "BESAR", "52": "MENENGAH", "53": "KECIL"},
        "kode_khusus": {"49221": "KECIL", "49222": "MIKRO", "49233": "MIKRO", "49411": "KECIL"},
    },
    # I — Penyediaan Akomodasi dan Makan Minum (55-56)
    "I": {
        "default": "KECIL",
        "two_digit_defaults": {"55": "MENENGAH", "56": "KECIL"},
        "kode_khusus": {"55110": "MENENGAH", "55191": "KECIL", "56103": "MIKRO", "56303": "MIKRO"},
    },
    # J — Penerbitan, Penyiaran, TI (58-63)
    "J": {
        "default": "MENENGAH",
        "two_digit_defaults": {"58": "KECIL", "59": "KECIL", "60": "MENENGAH", "61": "BESAR",
                                "62": "KECIL", "63": "BESAR"},
        "kode_khusus": {"58110": "KECIL", "58130": "MENENGAH", "59110": "KECIL",
                         "62011": "KECIL", "62019": "MIKRO", "63111": "MENENGAH"},
    },
    # K — Aktivitas Keuangan dan Asuransi (64-66)
    "K": {
        "default": "BESAR",
        "two_digit_defaults": {"64": "BESAR", "65": "BESAR", "66": "KECIL"},
        "kode_khusus": {"64130": "KECIL", "66121": "KECIL"},
    },
    # L — Real Estat (68)
    "L": {
        "default": "KECIL",
        "kode_khusus": {"68110": "MENENGAH", "68120": "KECIL", "68200": "MIKRO"},
    },
    # M — Aktivitas Profesional, Ilmiah, Teknis (69-75)
    "M": {
        "default": "KECIL",
        "kode_khusus": {"69101": "KECIL", "69201": "KECIL", "71101": "MENENGAH",
                         "72101": "BESAR", "73101": "KECIL", "74201": "MIKRO", "74901": "MIKRO"},
    },
    # N — Aktivitas Administratif dan Jasa Penunjang (77-82)
    "N": {
        "default": "MENENGAH",
        "two_digit_defaults": {"77": "KECIL", "78": "MENENGAH", "79": "KECIL",
                                "80": "MENENGAH", "81": "MENENGAH", "82": "KECIL"},
        "kode_khusus": {"77101": "KECIL", "78200": "BESAR", "79110": "KECIL",
                         "79120": "KECIL", "80100": "MENENGAH", "82301": "KECIL"},
    },
    # O — Administrasi Pemerintahan (84)
    "O": {
        "default": "BESAR",
    },
    # P — Pendidikan (85)
    "P": {
        "default": "MENENGAH",
        "two_digit_defaults": {"85": "MENENGAH"},
        "kode_khusus": {"85410": "KECIL", "85491": "KECIL", "85493": "KECIL"},
    },
    # Q — Kesehatan dan Pekerjaan Sosial (86-88)
    "Q": {
        "default": "MENENGAH",
        "two_digit_defaults": {"86": "MENENGAH", "87": "MENENGAH", "88": "KECIL"},
        "kode_khusus": {"86201": "KECIL", "86202": "KECIL", "86203": "MIKRO", "86901": "KECIL",
                         "88911": "KECIL"},
    },
    # R — Kesenian, Hiburan, Rekreasi (90-93)
    "R": {
        "default": "KECIL",
        "two_digit_defaults": {"90": "KECIL", "91": "MENENGAH", "92": "MENENGAH", "93": "KECIL"},
        "kode_khusus": {"90011": "MIKRO", "91021": "MENENGAH", "93111": "MENENGAH",
                         "93121": "KECIL", "93211": "MENENGAH", "93221": "KECIL"},
    },
    # S — Aktivitas Jasa Lainnya (94-96)
    "S": {
        "default": "MIKRO",
        "two_digit_defaults": {"94": "KECIL", "95": "MIKRO", "96": "MIKRO"},
        "kode_khusus": {"95111": "MIKRO", "95211": "MIKRO", "96091": "MIKRO"},
    },
    # T — Aktivitas Rumah Tangga sebagai Pemberi Kerja (97-98)
    "T": {
        "default": "MIKRO",
    },
    # U — Aktivitas Badan Internasional (99)
    "U": {
        "default": "BESAR",
    },
}

SEKSI_KE_METODE = {
    "CAWI": ["BESAR", "MENENGAH"],
    "CAPI": ["MIKRO", "KECIL"],
}


def _lookup_skala(kbli_5_digit: str, seksi: str) -> str:
    if not kbli_5_digit or seksi not in KBLI_KE_SKALA:
        return "MIKRO"
    mapping = KBLI_KE_SKALA[seksi]
    if kbli_5_digit in mapping.get("kode_khusus", {}):
        return mapping["kode_khusus"][kbli_5_digit]
    two_digit = kbli_5_digit[:2]
    if two_digit in mapping.get("two_digit_defaults", {}):
        return mapping["two_digit_defaults"][two_digit]
    return mapping["default"]


def classify_skala_usaha(
    kbli_5_digit: str, seksi: str = "",
    jumlah_pekerja: float = None, omzet: float = None, aset: float = None,
) -> str:
    if not seksi and kbli_5_digit:
        from kbli_2025_data import get_kbli_by_code
        info = get_kbli_by_code(kbli_5_digit)
        if info:
            seksi = info["seksi"]

    def _is_valid_float(val):
        return val is not None and (isinstance(val, (int, float))) and val == val

    if _is_valid_float(omzet) or _is_valid_float(aset):
        for s in reversed(SKALA_ORDER):
            aset_min, _ = SKALA_USAHA[s]["kriteria_aset"]
            omzet_min, _ = SKALA_USAHA[s]["kriteria_omzet"]
            
            fit_aset = _is_valid_float(aset) and (aset > aset_min)
            fit_omzet = _is_valid_float(omzet) and (omzet > omzet_min)
            
            if fit_aset or fit_omzet:
                return s
        if (_is_valid_float(aset) and aset >= 0) or (_is_valid_float(omzet) and omzet >= 0):
            return "MIKRO"

    if _is_valid_float(jumlah_pekerja):
        for s in reversed(SKALA_ORDER):
            p_min, _ = SKALA_USAHA[s]["kriteria_pekerja"]
            if jumlah_pekerja >= p_min:
                return s

    return _lookup_skala(kbli_5_digit, seksi)


def classify_metode_pendataan(skala: str) -> str:
    for metode, skala_list in SEKSI_KE_METODE.items():
        if skala in skala_list:
            return metode
    return "CAPI"


def validate_bentuk_badan_hukum(value: str) -> bool:
    return value in BENTUK_BADAN_HUKUM


def validate_status_usaha(value: str) -> bool:
    return value in STATUS_USAHA


def validate_kategori_wilayah(value: str) -> bool:
    return value in KATEGORI_WILAYAH
