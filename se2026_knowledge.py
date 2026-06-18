"""
SE2026 (Sensus Ekonomi 2026) Knowledge Base
Sumber: BPS RI, UU No. 16/1997, PP No. 51/1999, Perpres No. 86/2024
"""

SE2026_INFO = {
    "nama_lengkap": "Sensus Ekonomi 2026",
    "nama_pendek": "SE2026",
    "penyelenggara": "Badan Pusat Statistik (BPS)",
    "tahun": 2026,
    "dasar_hukum": [
        "Undang-Undang Nomor 16 Tahun 1997 tentang Statistik",
        "Peraturan Pemerintah Nomor 51 Tahun 1999 tentang Penyelenggaraan Statistik",
        "Peraturan Presiden Nomor 86 Tahun 2024 tentang Rencana Kerja Pemerintah",
        "Peraturan Kepala BPS tentang SE2026",
    ],
    "tujuan": [
        "Memotret struktur ekonomi Indonesia secara menyeluruh dan terperinci",
        "Menyediakan data dasar untuk perencanaan dan evaluasi pembangunan ekonomi nasional dan daerah",
        "Mengidentifikasi karakteristik pelaku usaha di seluruh sektor ekonomi (non-pertanian)",
        "Menangkap dinamika ekonomi digital, ekonomi kreatif, dan model bisnis baru",
        "Menyediakan kerangka sampel (sampling frame) untuk survei ekonomi BPS hingga 2030",
    ],
    "cakupan_sektor": [
        "Pertanian, Kehutanan, dan Perikanan (sektor A)",
        "Industri Pengolahan (sektor C)",
        "Perdagangan Besar dan Eceran (sektor G)",
        "Transportasi dan Pergudangan (sektor H)",
        "Penyediaan Akomodasi dan Makan Minum (sektor I)",
        "Informasi dan Komunikasi (sektor J)",
        "Jasa Keuangan dan Asuransi (sektor K)",
        "Real Estat (sektor L)",
        "Jasa Profesional, Ilmiah, dan Teknis (sektor M)",
        "Jasa Administratif dan Penunjang (sektor N)",
        "Pendidikan (sektor P)",
        "Kesehatan dan Pekerjaan Sosial (sektor Q)",
        "Kesenian, Hiburan, dan Rekreasi (sektor R)",
        "Aktivitas Jasa Lainnya (sektor S)",
        "Konstruksi (sektor F)",
        "Pertambangan dan Penggalian (sektor B)",
        "Pengadaan listrik, gas, uap/air panas (sektor D)",
        "Pengelolaan air, limbah, daur ulang (sektor E)",
        "Administrasi Pemerintahan (sektor O)",
        "Aktivitas Rumah Tangga untuk konsumsi sendiri (sektor T)",
    ],
    "tidak_tercakup": [
        "Pendidikan (sektor P)",
        "Aktivitas Badan Internasional (sektor U)",
    ],
    "cakupan_wilayah": "38 provinsi dan 514 kabupaten/kota di seluruh Indonesia",
    "target_responden": "Seluruh pelaku usaha di semua sektor, dari skala mikro hingga besar",
    "skala_usaha": {
        "mikro": {
            "definisi": "Usaha dengan modal <= 1 Miliar (di luar tanah/bangunan) atau omzet <= 2 Miliar/tahun (PP No. 7/2021)",
            "cakupan": "Pedagang kaki lima, warung kecil, home industry, usaha rumahan",
        },
        "kecil": {
            "definisi": "Usaha dengan modal > 1 M s.d. 5 Miliar (di luar tanah/bangunan) atau omzet > 2 M s.d. 15 Miliar/tahun (PP No. 7/2021)",
            "cakupan": "Toko kecil, bengkel, restoran kecil, produsen skala kecil",
        },
        "menengah": {
            "definisi": "Usaha dengan modal > 5 M s.d. 10 Miliar (di luar tanah/bangunan) atau omzet > 15 M s.d. 50 Miliar/tahun (PP No. 7/2021)",
            "cakupan": "Hotel, rumah sakit, pabrik menengah, distributor",
        },
        "besar": {
            "definisi": "Usaha dengan modal > 10 Miliar (di luar tanah/bangunan) atau omzet > 50 Miliar/tahun (PP No. 7/2021)",
            "cakupan": "Perusahaan besar, korporasi, PT terbuka, BUMN",
        },
    },
}

SE2026_METODE = {
    "tahap_1": {
        "nama": "Pendataan Mandiri Online (CAWI)",
        "kepanjangan": "Computer Assisted Web Interviewing",
        "waktu": "1 - 30 Mei 2026",
        "target": "Usaha berskala besar dan menengah yang memiliki alamat email dan akses internet",
        "cara": "Responden mengisi kuesioner secara mandiri melalui portal web BPS",
        "kelebihan": "Efisien, tidak perlu tatap muka, fleksibel waktu pengisian",
    },
    "tahap_2": {
        "nama": "Pendataan Langsung (CAPI)",
        "kepanjangan": "Computer Assisted Personal Interviewing",
        "waktu": "16 Mei - 31 Juli 2026",
        "target": "Usaha mikro, kecil, sebagian menengah, dan usaha besar tanpa alamat email",
        "cara": "Petugas BPS mendatangi langsung lokasi usaha dan mewawancarai responden menggunakan perangkat digital (tablet/handphone)",
        "kelebihan": "Menjangkau usaha tanpa akses internet, verifikasi visual, akurasi tinggi",
    },
    "metode_lanjutan": [
        "Self-enumeration: responden mengisi sendiri secara online",
        "Door-to-door: petugas mendatangi setiap unit usaha",
        "Snowballing: penelusuran usaha dari satu responden ke responden lain yang terkait",
        "Pemanfaatan data administratif dari kementerian/lembaga (K/L) sebagai baseline",
    ],
    "teknologi": [
        "Aplikasi berbasis web dan mobile untuk pendataan",
        "Dashboard real-time monitoring pendataan",
        "Geotagging dan foto lokasi usaha untuk verifikasi",
        "Penggunaan AI untuk validasi data otomatis",
        "Integrasi dengan data OSS, Dukcapil, dan data perpajakan",
    ],
}

SE2026_PARAMETER = {
    "identitas_usaha": [
        "Nama usaha dan alamat lengkap",
        "Nomor induk berusaha (NIB) jika ada",
        "Nomor pokok wajib pajak (NPWP) jika ada",
        "Koordinat geografis lokasi usaha (latitude/longitude)",
        "Status usaha (pusat/cabang)",
        "Bentuk badan hukum (PT/CV/UD/Koperasi/Perorangan)",
    ],
    "karakteristik_usaha": [
        "KBLI 5 digit sesuai kegiatan utama",
        "Lama beroperasi (tahun mulai usaha)",
        "Skala usaha (mikro/kecil/menengah/besar)",
        "Jumlah pekerja (laki-laki dan perempuan)",
        "Jam kerja normal dalam seminggu",
        "Status tempat usaha (milik sendiri/sewa/kontrak)",
    ],
    "kinerja_usaha": [
        "Rata-rata penerimaan per bulan (omzet)",
        "Biaya operasional rata-rata per bulan",
        "Total aset usaha (tidak termasuk tanah dan bangunan)",
        "Kapasitas produksi (untuk industri)",
        "Volume penjualan produk utama",
    ],
    "tenaga_kerja": [
        "Jumlah pekerja laki-laki dan perempuan",
        "Jumlah pekerja tetap dan tidak tetap/harian",
        "Jumlah pekerja dibayar dan tidak dibayar",
        "Rata-rata upah/gaji per pekerja",
        "Tingkat pendidikan tertinggi pekerja",
    ],
    "teknologi_dan_digital": [
        "Penggunaan komputer dalam operasional usaha",
        "Akses internet untuk kegiatan usaha",
        "Penggunaan e-commerce/platform digital untuk penjualan",
        "Penggunaan media sosial untuk promosi",
        "Penggunaan sistem keuangan digital (QRIS, mobile banking)",
    ],
    "kendala_usaha": [
        "Kendala utama dalam menjalankan usaha (modal/pemasaran/bahan baku/tenaga kerja)",
        "Akses terhadap pembiayaan/kredit",
        "Keikutsertaan dalam program pemerintah",
        "Pelatihan yang pernah diikuti",
    ],
}

SE2026_ALUR_KERJA = [
    {
        "tahap": "Perencanaan dan Persiapan",
        "waktu": "2024 - awal 2026",
        "kegiatan": [
            "Penyusunan instrumen/kuesioner SE2026",
            "Pengembangan aplikasi pendataan (CAWI & CAPI)",
            "Penyusunan direktori usaha dari berbagai sumber data",
            "Rekrutmen dan pelatihan petugas sensus (mitra statistik)",
            "Sosialisasi kepada pelaku usaha dan pemerintah daerah",
            "Uji coba instrumen dan sistem aplikasi (pilot survey)",
        ],
    },
    {
        "tahap": "Pemutakhiran Direktori",
        "waktu": "Januari - April 2026",
        "kegiatan": [
            "Pemutakhiran data kontak dan alamat usaha dari OSS dan sumber lain",
            "Verifikasi awal dan pemetaan wilayah pendataan",
            "Pengelompokan usaha berdasarkan skala dan akses internet",
            "Penugasan petugas ke wilayah masing-masing",
        ],
    },
    {
        "tahap": "Pendataan Tahap 1 (CAWI)",
        "waktu": "1 - 30 Mei 2026",
        "kegiatan": [
            "Undangan pengisian mandiri via email/SMS kepada usaha menengah dan besar",
            "Pendampingan teknis pengisian kuesioner online",
            "Monitoring progres pengisian secara real-time",
            "Konfirmasi kelengkasan data yang masuk",
            "Reminder kepada responden yang belum mengisi",
        ],
    },
    {
        "tahap": "Pendataan Tahap 2 (CAPI)",
        "waktu": "16 Mei - 31 Juli 2026",
        "kegiatan": [
            "Petugas mendatangi setiap lokasi usaha di wilayah tugas",
            "Wawancara langsung dengan pemilik/pengelola usaha",
            "Pengisian kuesioner digital menggunakan aplikasi CAPI",
            "Pengambilan foto dan geotagging lokasi usaha",
            "Verifikasi data oleh pengawas lapangan",
        ],
    },
    {
        "tahap": "Pengolahan dan Analisis",
        "waktu": "Agustus - Desember 2026",
        "kegiatan": [
            "Validasi dan cleaning data hasil pendataan",
            "Pengolahan data dan penghitungan indikator ekonomi",
            "Analisis struktur ekonomi nasional dan daerah",
            "Penyusunan publikasi hasil SE2026",
            "Diseminasi data ke publik dan pemangku kepentingan",
        ],
    },
]

SE2026_VERIFIKASI = {
    "prinsip": [
        "Akurasi: data yang dikumpulkan harus sesuai kondisi lapangan",
        "Konsistensi: data antar wilayah dan antar waktu harus bisa dibandingkan",
        "Lengkap: seluruh variabel kuesioner harus terisi",
        "Tepat waktu: pendataan sesuai jadwal yang ditetapkan",
        "Rahasia: data individu responden dijamin kerahasiaannya oleh UU",
    ],
    "standar_verifikasi_lapangan": [
        "Petugas wajib melakukan konfirmasi langsung kepada responden",
        "Koordinat geografis (GPS) dicatat untuk verifikasi lokasi",
        "Foto tempat usaha diambil sebagai bukti keberadaan usaha",
        "Kesesuaian kegiatan usaha dengan KBLI yang dipilih diverifikasi",
        "Wawancara minimal dengan pemilik/pengelola yang mengetahui kondisi usaha",
    ],
    "standar_verifikasi_data": [
        "Range check: nilai numerik harus dalam batas wajar sesuai jenis usaha",
        "Cross-check: konsistensi antar variabel (misal omzet vs jumlah pekerja)",
        "Logical check: tidak ada kontradiksi dalam jawaban responden",
        "Completeness check: semua pertanyaan wajib terisi",
        "Duplicate check: tidak ada data ganda untuk unit usaha yang sama",
    ],
    "sanksi": [
        "Berdasarkan UU No. 16/1997, responden wajib memberikan data yang benar",
        "Penolakan memberikan data dapat dikenakan sanksi sesuai peraturan perundang-undangan",
        "Data yang diberikan tidak digunakan untuk kepentingan perpajakan atau penegakan hukum",
    ],
    "perlindungan_data": [
        "Data individu dilindungi UU No. 16/1997 (Pasal 21)",
        "BPS tidak akan mempublikasikan data perorangan atau per-unit usaha secara spesifik",
        "Hasil sensus disajikan dalam bentuk agregat/ringkasan statistik",
        "Data tidak dapat digunakan untuk kepentingan perpajakan atau hukum",
        "Petugas terikat sumpah jabatan untuk menjaga kerahasiaan data",
    ],
}

SE2026_FAQ = {
    "Apa itu Sensus Ekonomi 2026?": (
        "SE2026 adalah kegiatan pendataan seluruh pelaku usaha di Indonesia "
        "yang diselenggarakan oleh BPS pada tahun 2026. Sensus ini bertujuan memotret struktur "
        "ekonomi nasional secara lengkap sebagai dasar perencanaan pembangunan."
    ),
    "Siapa saja yang menjadi responden SE2026?": (
        "Seluruh pelaku usaha, dari usaha mikro (pedagang keliling, "
        "usaha rumahan) hingga perusahaan besar. Tidak terkecuali usaha digital, ekonomi kreatif, "
        "dan pekerja lepas (freelancer) yang menghasilkan pendapatan."
    ),
    "Apakah petugas BPS berhak mendatangi usaha saya?": (
        "Ya. Berdasarkan UU No. 16/1997, BPS berwenang melakukan pendataan statistik. "
        "Petugas akan dilengkapi identitas resmi dan surat tugas. Pastikan memeriksa identitas "
        "petugas sebelum menerima kunjungan."
    ),
    "Apakah data usaha saya akan dirahasiakan?": (
        "Sangat dijamin. UU No. 16/1997 Pasal 21 melindungi kerahasiaan data individu responden. "
        "BPS tidak akan mempublikasikan data perorangan atau per-unit usaha. Data disajikan "
        "dalam bentuk agregat statistik."
    ),
    "Apakah data SE2026 bisa digunakan untuk pajak?": (
        "Tidak. Data Sensus Ekonomi tidak dapat digunakan untuk kepentingan perpajakan, "
        "penegakan hukum, atau keperluan administratif lainnya. Data hanya untuk keperluan "
        "statistik sesuai UU No. 16/1997."
    ),
    "Kapan SE2026 dilaksanakan?": (
        "Pendataan dilakukan dalam dua tahap:\n"
        "- Tahap 1 (CAWI/online): 1-30 Mei 2026 untuk usaha besar/menengah\n"
        "- Tahap 2 (CAPI/tatap muka): 16 Mei - 31 Juli 2026 untuk semua skala usaha\n"
        "Wilayah Jember: mengikuti jadwal nasional tersebut."
    ),
    "Apa perbedaan CAWI dan CAPI?": (
        "CAWI (Computer Assisted Web Interviewing): responden mengisi sendiri kuesioner online.\n"
        "CAPI (Computer Assisted Personal Interviewing): petugas datang langsung dan "
        "mewawancarai responden menggunakan aplikasi di tablet/handphone."
    ),
    "Apa yang harus saya siapkan jika didatangi petugas?": (
        "Siapkan informasi:\n"
        "1. Nama lengkap pemilik/pengelola usaha\n"
        "2. Nama usaha dan alamat\n"
        "3. NIB (jika ada) dan NPWP (jika ada)\n"
        "4. Perkiraan omzet dan biaya usaha per bulan\n"
        "5. Jumlah pekerja\n"
        "6. Tahun mulai usaha\n"
        "7. Kegiatan usaha utama secara detail"
    ),
    "Apakah usaha mikro (pedagang kecil) juga wajib didata?": (
        "Ya. Usaha mikro, pedagang kaki lima, warung kecil, dan usaha rumahan adalah target "
        "utama SE2026. Tidak ada batasan minimal omzet atau aset untuk didata."
    ),
    "Bagaimana cara membedakan petugas BPS asli dengan penipu?": (
        "Petugas BPS resmi memiliki:\n"
        "1. Surat tugas resmi dari BPS\n"
        "2. Tanda pengenal (ID card) resmi BPS\n"
        "3. Seragam/rompi BPS\n"
        "4. Menggunakan aplikasi pendataan resmi (bukan form kertas)\n"
        "5. Tidak meminta uang, tidak menjual produk, tidak meminta data perbankan/password"
    ),
    "Bagaimana cara mengecek KBLI usaha saya?": (
        "Anda bisa mengetikkan deskripsi kegiatan usaha ke bot MAESTRO ini. Bot akan "
        "membantu mencocokkan dengan kode KBLI 2025 yang paling sesuai. "
        "Anda juga bisa mencari langsung di website BPS atau portal OSS."
    ),
    "Apa itu KBLI?": (
        "KBLI (Klasifikasi Baku Lapangan Usaha Indonesia) adalah standar nasional untuk "
        "mengelompokkan kegiatan ekonomi. KBLI 2025 berisi 1.559 kode 5-digit dalam 21 seksi "
        "(A-U) yang disusun BPS berdasarkan ISIC Rev. 5."
    ),
    "Apa saja sektor yang TIDAK tercakup dalam SE2026?": (
        "Sektor yang tidak didata: Pendidikan (Sektor P) dan Aktivitas Badan Internasional (Sektor U)."
    ),
    "Berapa lama waktu wawancara SE2026?": (
        "Rata-rata wawancara memakan waktu 30-60 menit tergantung kompleksitas usaha. "
        "Usaha mikro biasanya lebih cepat (15-30 menit), usaha besar lebih lama."
    ),
}


def get_se2026_info(topic: str = "") -> str:
    topic = topic.lower().strip()

    if not topic or topic in ["all", "semua", "ringkasan", "summary"]:
        return (
            f"**{SE2026_INFO['nama_lengkap']} ({SE2026_INFO['nama_pendek']})**\n\n"
            f"Penyelenggara: {SE2026_INFO['penyelenggara']}\n"
            f"Dasar Hukum: {SE2026_INFO['dasar_hukum'][0]}\n"
            f"Wilayah: {SE2026_INFO['cakupan_wilayah']}\n"
            f"Tujuan: {SE2026_INFO['tujuan'][0]}\n\n"
            f"Metode: {SE2026_METODE['tahap_1']['nama']} ({SE2026_METODE['tahap_1']['waktu']}) "
            f"dan {SE2026_METODE['tahap_2']['nama']} ({SE2026_METODE['tahap_2']['waktu']})"
        )

    if topic in ["tujuan", "tujuan sensus"]:
        return "\n".join(f"{i+1}. {t}" for i, t in enumerate(SE2026_INFO["tujuan"]))

    if topic in ["metode", "cara", "pelaksanaan", "tahap"]:
        return (
            f"**{SE2026_METODE['tahap_1']['nama']}** ({SE2026_METODE['tahap_1']['waktu']}):\n"
            f"{SE2026_METODE['tahap_1']['cara']}\n\n"
            f"**{SE2026_METODE['tahap_2']['nama']}** ({SE2026_METODE['tahap_2']['waktu']}):\n"
            f"{SE2026_METODE['tahap_2']['cara']}"
        )

    if topic in ["parameter", "variabel", "data yang dikumpulkan"]:
        result = "**Parameter yang dikumpulkan dalam SE2026:**\n"
        for kategori, params in SE2026_PARAMETER.items():
            nama = kategori.replace("_", " ").title()
            result += f"\n**{nama}:**\n"
            for p in params:
                result += f"- {p}\n"
        return result

    if topic in ["alur", "alur kerja", "tahapan", "jadwal"]:
        result = "**Alur Kerja SE2026:**\n"
        for tahap in SE2026_ALUR_KERJA:
            result += f"\n**{tahap['tahap']}** ({tahap['waktu']}):\n"
            for k in tahap["kegiatan"]:
                result += f"- {k}\n"
        return result

    if topic in ["verifikasi", "standar", "kualitas"]:
        result = "**Standar Verifikasi Data SE2026:**\n"
        for v in SE2026_VERIFIKASI["standar_verifikasi_data"]:
            result += f"- {v}\n"
        return result

    if topic in ["perlindungan", "kerahasiaan", "rahasia"]:
        result = "**Perlindungan Kerahasiaan Data:**\n"
        for p in SE2026_VERIFIKASI["perlindungan_data"]:
            result += f"- {p}\n"
        return result

    if topic in ["skala", "ukuran usaha", "kategori usaha", "ukuran"]:
        result = "**Klasifikasi Skala Usaha:**\n"
        for skala, info in SE2026_INFO["skala_usaha"].items():
            result += f"\n**{skala.upper()}**\nDefinisi: {info['definisi']}\nCakupan: {info['cakupan']}\n"
        return result

    if topic in ["cakupan", "sektor", "industri yang didata", "industri"]:
        result = "**Sektor yang Tercakup:**\n"
        for s in SE2026_INFO["cakupan_sektor"]:
            result += f"- {s}\n"
        result += "\n**Tidak Tercakup:**\n"
        for s in SE2026_INFO["tidak_tercakup"]:
            result += f"- {s}\n"
        return result

    if topic in ["responden", "siapa"]:
        return (
            f"Target responden SE2026 adalah seluruh pelaku usaha di semua sektor, "
            f"mencakup {SE2026_INFO['target_responden']}. "
            f"Tidak ada batasan minimal omzet. Usaha mikro, UMKM, hingga perusahaan besar "
            f"semua wajib didata."
        )

    return None


def _tokenize(text: str) -> set:
    import re
    tokens = set(re.findall(r'\b\w{4,}\b', text.lower()))
    return tokens


def get_faq_answer(question: str) -> str:
    question_lower = question.lower().strip()
    question_tokens = _tokenize(question)

    best_match = None
    best_score = 0

    for q, answer in SE2026_FAQ.items():
        q_lower = q.lower()

        if q_lower in question_lower:
            return f"**{q}**\n\n{answer}"

        q_tokens = _tokenize(q)
        if not q_tokens:
            continue

        overlap = len(question_tokens & q_tokens)
        ratio = overlap / len(q_tokens)

        if ratio >= 0.5 and overlap >= 2:
            if ratio > best_score:
                best_score = ratio
                best_match = (q, answer)

    if best_match:
        q, answer = best_match
        return f"**{q}**\n\n{answer}"

    return None
