"""
MAESTRO JEMBER — KBLI 2025 Training Module
Pelatihan interaktif untuk meningkatkan akurasi penentuan kode KBLI 2025.
Fitur: Materi panduan, kuis, simulasi, studi kasus, pelacakan progres.
"""
import json
import os
import re
from datetime import datetime
from typing import Optional

TRAINING_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(TRAINING_DIR, "training_progress.json")

# ── Module 1: Pengenalan KBLI 2025 ──
MATERI = [
    {
        "id": 1,
        "judul": "Apa itu KBLI?",
        "konten": (
            "KBLI (Klasifikasi Baku Lapangan Usaha Indonesia) adalah standar "
            "klasifikasi kegiatan ekonomi yang digunakan di Indonesia, "
            "ditetapkan oleh Badan Pusat Statistik (BPS).\n\n"
            "KBLI 2025 merupakan penyempurnaan dari KBLI 2020 dan mengadopsi "
            "ISIC Rev. 5 (International Standard Industrial Classification).\n\n"
            "Tujuan utama KBLI:\n"
            "• Menyeragamkan klasifikasi usaha di seluruh Indonesia\n"
            "• Memudahkan perbandingan data statistik\n"
            "• Menjadi acuan dalam perizinan berusaha\n"
            "• Mendukung pelaksanaan Sensus Ekonomi (SE2026)"
        ),
    },
    {
        "id": 2,
        "judul": "Struktur KBLI 2025",
        "konten": (
            "KBLI 2025 terdiri dari 21 seksi (A–U) yang mencakup seluruh "
            "aktivitas ekonomi:\n\n"
            "A: Pertanian, Kehutanan & Perikanan\n"
            "B: Pertambangan & Penggalian\n"
            "C: Industri Pengolahan\n"
            "D: Listrik, Gas & Uap\n"
            "E: Air, Limbah & Daur Ulang\n"
            "F: Konstruksi\n"
            "G: Perdagangan Besar & Eceran\n"
            "H: Transportasi & Pergudangan\n"
            "I: Akomodasi & Makan Minum\n"
            "J: Informasi & Komunikasi\n"
            "K: Jasa Keuangan & Asuransi\n"
            "L: Real Estat\n"
            "M: Jasa Profesional, Ilmiah & Teknis\n"
            "N: Jasa Persewaan & Ketenagakerjaan\n"
            "O: Administrasi Pemerintahan\n"
            "P: Pendidikan\n"
            "Q: Kesehatan & Kegiatan Sosial\n"
            "R: Kesenian, Hiburan & Rekreasi\n"
            "S: Aktivitas Jasa Lainnya\n"
            "T: Aktivitas Rumah Tangga\n"
            "U: Organisasi Internasional\n\n"
            "Setiap seksi terdiri dari divisi (2 digit), kelompok (3 digit), "
            "dan golongan (5 digit)."
        ),
    },
    {
        "id": 3,
        "judul": "Cara Membaca Kode KBLI",
        "konten": (
            "Kode KBLI terdiri dari 5 digit angka:\n\n"
            "Contoh: 56102\n\n"
            "Digit 1-2 (56): Divisi — Penyediaan Makanan & Minuman\n"
            "Digit 1-3 (561): Kelompok — Restoran\n"
            "Digit 1-5 (56102): Golongan — Rumah Makan\n\n"
            "Aturan umum:\n"
            "• Digit 1-2 menunjukkan sektor utama (divisi)\n"
            "• Digit 3 menunjukkan subsektor\n"
            "• Digit 4-5 menunjukkan aktivitas spesifik\n\n"
            "Tips: Dua digit pertama sudah cukup untuk menentukan "
            "seksi KBLI!"
        ),
    },
    {
        "id": 4,
        "judul": "Prinsip Klasifikasi Usaha",
        "konten": (
            "Prinsip utama dalam menentukan kode KBLI:\n\n"
            "1. Aktivitas Utama vs Sekunder\n"
            "   Pilih kode yang mewakili kegiatan utama yang "
            "menghasilkan nilai tambah terbesar.\n\n"
            "2. Proses Produksi\n"
            "   Klasifikasi didasarkan pada proses produksi, "
            "bukan produk akhir.\n\n"
            "3. Vertikal vs Horizontal\n"
            "   Usaha yang melakukan beberapa tahap produksi "
            "diklasifikasikan ke tahap utama.\n\n"
            "4. Konsistensi\n"
            "   Gunakan kode yang sama untuk aktivitas yang sama "
            "di lokasi berbeda.\n\n"
            "Kesalahan umum:\n"
            "• Mengklasifikasi berdasarkan nama usaha (bukan aktivitas)\n"
            "• Mencampuradukkan perdagangan dengan produksi\n"
            "• Memilih kode terlalu umum"
        ),
    },
]

# ── Bank Soal Kuis ──
QUIZ = [
    {
        "id": 1,
        "module": 1,
        "question": "Apa kepanjangan KBLI?",
        "options": [
            "Klasifikasi Baku Lapangan Usaha Indonesia",
            "Kode Baku Lapangan Usaha Indonesia",
            "Klasifikasi Besar Lapangan Usaha Internasional",
            "Kode Baku Legal Usaha Indonesia",
        ],
        "answer": 0,
        "explanation": (
            "KBLI = Klasifikasi Baku Lapangan Usaha Indonesia, "
            "ditetapkan oleh BPS sebagai standar klasifikasi "
            "kegiatan ekonomi nasional."
        ),
    },
    {
        "id": 2,
        "module": 1,
        "question": "Ada berapa seksi (A–U) dalam KBLI 2025?",
        "options": ["19", "20", "21", "22"],
        "answer": 2,
        "explanation": (
            "KBLI 2025 memiliki 21 seksi, dari A (Pertanian) "
            "hingga U (Organisasi Internasional)."
        ),
    },
    {
        "id": 3,
        "module": 1,
        "question": "Siapa yang menetapkan KBLI di Indonesia?",
        "options": ["Kemenkeu", "BPS", "Kemendag", "BKPM"],
        "answer": 1,
        "explanation": (
            "BPS (Badan Pusat Statistik) adalah lembaga yang "
            "berwenang menetapkan dan memutakhirkan KBLI."
        ),
    },
    {
        "id": 4,
        "module": 2,
        "question": (
            "Seksi mana yang mencakup restoran, rumah makan, dan kafe?"
        ),
        "options": ["G - Perdagangan", "I - Akomodasi & Makan Minum", "S - Jasa Lainnya", "C - Industri"],
        "answer": 1,
        "explanation": (
            "Restoran, rumah makan, dan kafe masuk dalam "
            "Seksi I - Akomodasi & Makan Minum."
        ),
    },
    {
        "id": 5,
        "module": 2,
        "question": "Seksi apa untuk toko kelontong dan minimarket?",
        "options": [
            "G - Perdagangan Besar & Eceran",
            "C - Industri Pengolahan",
            "S - Aktivitas Jasa Lainnya",
            "A - Pertanian",
        ],
        "answer": 0,
        "explanation": (
            "Toko kelontong dan minimarket termasuk "
            "Seksi G - Perdagangan Besar & Eceran."
        ),
    },
    {
        "id": 6,
        "module": 2,
        "question": "Manakah yang termasuk Seksi C - Industri Pengolahan?",
        "options": [
            "Toko pakaian",
            "Pabrik tahu",
            "Jasa kurir",
            "Salon kecantikan",
        ],
        "answer": 1,
        "explanation": (
            "Pabrik tahu termasuk Industri Pengolahan (Seksi C). "
            "Toko pakaian = Seksi G, kurir = Seksi H, salon = Seksi S."
        ),
    },
    {
        "id": 7,
        "module": 2,
        "question": "Aktivitas ojek online masuk seksi apa?",
        "options": ["S - Jasa Lainnya", "H - Transportasi", "G - Perdagangan", "I - Makan Minum"],
        "answer": 1,
        "explanation": (
            "Ojek online adalah jasa transportasi, "
            "masuk Seksi H - Pengangkutan & Pergudangan."
        ),
    },
    {
        "id": 8,
        "module": 3,
        "question": (
            "Prinsip utama dalam klasifikasi KBLI adalah berdasarkan..."
        ),
        "options": [
            "Nama usaha",
            "Proses produksi",
            "Jumlah karyawan",
            "Lokasi usaha",
        ],
        "answer": 1,
        "explanation": (
            "Klasifikasi KBLI didasarkan pada proses produksi "
            "(bagaimana barang/jasa dihasilkan), bukan nama atau produk akhir."
        ),
    },
    {
        "id": 9,
        "module": 3,
        "question": (
            "Seorang petani juga menjual hasil panennya sendiri. "
            "Kode KBLI yang tepat adalah..."
        ),
        "options": [
            "Kode perdagangan (Seksi G)",
            "Kode pertanian (Seksi A)",
            "Kode industri (Seksi C)",
            "Keduanya (didaftarkan dua kali)",
        ],
        "answer": 1,
        "explanation": (
            "Aktivitas utama adalah bertani. Penjualan hasil "
            "panen sendiri dianggap bagian dari aktivitas pertanian "
            "(vertikal), bukan perdagangan."
        ),
    },
    {
        "id": 10,
        "module": 3,
        "question": (
            "Toko sembako yang juga membuat kue sendiri untuk dijual. "
            "Kode KBLI yang tepat?"
        ),
        "options": [
            "47112 (Minimarket) - Perdagangan",
            "10710 (Industri roti/kue) - Industri",
            "56101 (Restoran) - Makan Minum",
            "Didaftarkan dua kode sekaligus",
        ],
        "answer": 0,
        "explanation": (
            "Aktivitas utama adalah perdagangan eceran. "
            "Pembuatan kue adalah aktivitas sekunder. "
            "Klasifikasi berdasarkan aktivitas dengan nilai tambah terbesar."
        ),
    },
    {
        "id": 11,
        "module": 4,
        "question": (
            "Pak Budi memiliki usaha laundry kiloan. Kode KBLI yang tepat?"
        ),
        "options": [
            "47112 - Minimarket",
            "96010 - Laundry & Cuci Pakaian",
            "56102 - Rumah Makan",
            "95220 - Reparasi Alat Rumah Tangga",
        ],
        "answer": 1,
        "explanation": (
            "Laundry kiloan masuk kode 96010 (Aktivitas Laundry), "
            "Seksi S - Aktivitas Jasa Lainnya."
        ),
    },
    {
        "id": 12,
        "module": 4,
        "question": (
            "Seorang nelayan menangkap ikan di laut dan menjualnya "
            "ke TPI. Kode yang tepat?"
        ),
        "options": [
            "03111 - Penangkapan Ikan Laut",
            "47211 - Eceran Ikan",
            "10210 - Pengalengan Ikan",
            "52220 - Jasa Pelabuhan",
        ],
        "answer": 0,
        "explanation": (
            "Aktivitas utama adalah menangkap ikan (produksi), "
            "bukan menjual. Kode 03111, Seksi A."
        ),
    },
    {
        "id": 13,
        "module": 2,
        "question": "Usaha konstruksi bangunan rumah masuk seksi apa?",
        "options": ["F - Konstruksi", "C - Industri", "G - Perdagangan", "S - Jasa"],
        "answer": 0,
        "explanation": "Konstruksi bangunan termasuk Seksi F - Konstruksi."
    },
    {
        "id": 14,
        "module": 2,
        "question": "Jasa konsultan manajemen dan akuntansi masuk seksi?",
        "options": ["M - Jasa Profesional", "K - Keuangan", "N - Persewaan", "S - Jasa Lain"],
        "answer": 0,
        "explanation": "Jasa konsultan, akuntan, dan hukum termasuk Seksi M - Jasa Profesional, Ilmiah & Teknis."
    },
    {
        "id": 15,
        "module": 2,
        "question": "Bank dan perusahaan asuransi termasuk seksi?",
        "options": ["G - Perdagangan", "K - Jasa Keuangan", "M - Profesional", "N - Persewaan"],
        "answer": 1,
        "explanation": "Bank, asuransi, dan jasa keuangan lainnya masuk Seksi K - Jasa Keuangan & Asuransi."
    },
    {
        "id": 16,
        "module": 2,
        "question": "Perusahaan penyedia listrik dan gas termasuk seksi?",
        "options": ["C - Industri", "D - Listrik & Gas", "E - Air & Limbah", "F - Konstruksi"],
        "answer": 1,
        "explanation": "Penyediaan listrik, gas, uap, dan udara dingin termasuk Seksi D."
    },
    {
        "id": 17,
        "module": 2,
        "question": "Jasa persewaan mobil dan alat berat masuk seksi?",
        "options": ["H - Transportasi", "N - Jasa Persewaan", "G - Perdagangan", "S - Jasa Lain"],
        "answer": 1,
        "explanation": "Sewa menyewa tanpa operator termasuk Seksi N - Jasa Persewaan & Ketenagakerjaan."
    },
    {
        "id": 18,
        "module": 2,
        "question": "Kantor desa dan kelurahan termasuk seksi?",
        "options": ["O - Administrasi Pemerintahan", "S - Jasa Lain", "N - Persewaan", "M - Profesional"],
        "answer": 0,
        "explanation": "Semua aktivitas pemerintahan termasuk Seksi O - Administrasi Pemerintahan."
    },
    {
        "id": 19,
        "module": 2,
        "question": "Usaha fitness center dan gym masuk seksi?",
        "options": ["Q - Kesehatan", "R - Hiburan & Olahraga", "S - Jasa Lain", "P - Pendidikan"],
        "answer": 1,
        "explanation": "Fasilitas olahraga dan rekreasi termasuk Seksi R - Kesenian, Hiburan & Rekreasi."
    },
    {
        "id": 20,
        "module": 3,
        "question": "Perusahaan tambang pasir dan batu masuk seksi?",
        "options": ["F - Konstruksi", "B - Pertambangan", "C - Industri", "G - Perdagangan"],
        "answer": 1,
        "explanation": "Kegiatan penggalian dan pertambangan termasuk Seksi B - Pertambangan & Penggalian."
    },
]

# ── Skenario Simulasi ──
SIMULASI = [
    {
        "id": 1,
        "deskripsi": "Saya menjual nasi pecel, soto, dan aneka gorengan di warung dekat pasar.",
        "kode_benar": "56102",
        "seksi": "I",
        "judul": "Rumah Makan",
        "petunjuk": [
            "Apakah usaha ini memproduksi atau menjual?",
            "Aktivitas ini menyediakan makanan siap santap.",
            "Cari di seksi I - Akomodasi & Makan Minum.",
        ],
    },
    {
        "id": 2,
        "deskripsi": "Saya punya toko kelontong yang menjual sembako, rokok, dan kebutuhan rumah tangga.",
        "kode_benar": "47112",
        "seksi": "G",
        "judul": "Minimarket",
        "petunjuk": [
            "Fokusnya adalah menjual, bukan membuat.",
            "Ini perdagangan eceran di tempat permanen.",
            "Cari di seksi G - Perdagangan Besar & Eceran.",
        ],
    },
    {
        "id": 3,
        "deskripsi": "Saya memproduksi tempe dan tahu di rumah, lalu dijual ke pasar dan tetangga.",
        "kode_benar": "10710",
        "seksi": "C",
        "judul": "Industri Tahu/Tempe",
        "petunjuk": [
            "Kata kunci: 'memproduksi' — ada proses produksi.",
            "Tempe dan tahu adalah makanan olahan.",
            "Cari di seksi C - Industri Pengolahan.",
        ],
    },
    {
        "id": 4,
        "deskripsi": "Saya jualan bubur ayam keliling pakai gerobak setiap pagi.",
        "kode_benar": "56103",
        "seksi": "I",
        "judul": "Kedai Makanan Keliling",
        "petunjuk": [
            "Ini menyediakan makanan siap santap.",
            "Bersifat keliling/tidak permanen.",
            "Cari variasi kode di seksi I.",
        ],
    },
    {
        "id": 5,
        "deskripsi": "Saya membuka salon potong rambut dan perawatan kecantikan di rumah.",
        "kode_benar": "96011",
        "seksi": "S",
        "judul": "Salon Kecantikan",
        "petunjuk": [
            "Ini jasa perawatan pribadi.",
            "Bukan jasa kesehatan meskipun ada 'perawatan'.",
            "Cari di seksi S - Aktivitas Jasa Lainnya.",
        ],
    },
    {
        "id": 6,
        "deskripsi": "Saya punya bengkel las dan reparasi besi di pinggir jalan.",
        "kode_benar": "95220",
        "seksi": "S",
        "judul": "Reparasi Logam",
        "petunjuk": [
            "Kata kunci: 'reparasi' — ini jasa perbaikan.",
            "Bukan industri meskipun menggunakan alat las.",
            "Cari di seksi S untuk reparasi barang rumah tangga.",
        ],
    },
    {
        "id": 7,
        "deskripsi": "Saya jadi driver ojek online (Gojek/Grab) di Jember.",
        "kode_benar": "49420",
        "seksi": "H",
        "judul": "Angkutan Ojek",
        "petunjuk": [
            "Ini jasa transportasi orang/barang.",
            "Menggunakan kendaraan roda dua.",
            "Cari di seksi H - Pengangkutan.",
        ],
    },
    {
        "id": 8,
        "deskripsi": "Saya mengajar ngaji dan baca Al-Quran di TPQ dekat rumah.",
        "kode_benar": "85493",
        "seksi": "P",
        "judul": "Pendidikan Keagamaan",
        "petunjuk": [
            "Kata kunci: 'mengajar' — ini aktivitas pendidikan.",
            "Pendidikan non-formal keagamaan.",
            "Cari di seksi P - Pendidikan.",
        ],
    },
    {
        "id": 9,
        "deskripsi": "Saya menanam padi di sawah 2 hektar milik sendiri.",
        "kode_benar": "01111",
        "seksi": "A",
        "judul": "Pertanian Padi",
        "petunjuk": [
            "Kata kunci: 'menanam', 'sawah' — aktivitas produksi pertanian.",
            "Ini tanaman pangan utama.",
            "Cari di seksi A - Pertanian.",
        ],
    },
    {
        "id": 10,
        "deskripsi": "Saya punya klinik bersalin dan perawatan ibu hamil.",
        "kode_benar": "86101",
        "seksi": "Q",
        "judul": "Klinik Bersalin",
        "petunjuk": [
            "Ini jasa kesehatan, ada tenaga medis.",
            "Bersalin dan perawatan ibu hamil.",
            "Cari di seksi Q - Kesehatan.",
        ],
    },
    {
        "id": 11,
        "deskripsi": "Saya menjual pulsa dan kuota internet di konter pinggir jalan.",
        "kode_benar": "47911",
        "seksi": "G",
        "judul": "Eceran Pulsa",
        "petunjuk": [
            "Ini jual beli barang (pulsa/kuota).",
            "Eceran di tempat permanen non-minimarket.",
            "Cari di seksi G - Perdagangan.",
        ],
    },
    {
        "id": 12,
        "deskripsi": "Saya punya usaha jahit pakaian dan konveksi kaos di rumah.",
        "kode_benar": "14110",
        "seksi": "C",
        "judul": "Industri Pakaian Jadi",
        "petunjuk": [
            "Kata kunci: 'jahit', 'konveksi' — ada proses produksi.",
            "Mengubah kain menjadi pakaian = industri.",
            "Cari di seksi C - Industri Pengolahan.",
        ],
    },
    {
        "id": 13, "seksi": "B", "judul": "Pertambangan Pasir & Batu",
        "deskripsi": "Saya punya usaha penambangan pasir dan batu dari sungai, lalu dijual ke toko material dan kontraktor.",
        "kode_benar": "08104",
        "petunjuk": ["Kata kunci: 'penambangan' — ini menggali sumber daya alam.", "Bukan konstruksi meskipun produknya untuk bangunan.", "Cari di seksi B - Pertambangan & Penggalian."],
    },
    {
        "id": 14, "seksi": "D", "judul": "Penyedia Listrik Tenaga Surya",
        "deskripsi": "Saya menyediakan jasa pemasangan panel surya dan menjual listrik ke rumah-rumah warga.",
        "kode_benar": "35101",
        "petunjuk": ["Kata kunci: 'listrik' — ini penyediaan tenaga listrik.", "Bukan perdagangan karena menghasilkan listrik.", "Cari di seksi D - Listrik & Gas."],
    },
    {
        "id": 15, "seksi": "E", "judul": "Pengelolaan Sampah",
        "deskripsi": "Saya punya usaha pengangkutan sampah rumah tangga ke TPA dan pengelolaan daur ulang sampah plastik.",
        "kode_benar": "38111",
        "petunjuk": ["Kata kunci: 'sampah', 'daur ulang' — ini pengelolaan limbah.", "Bukan industri meskipun ada proses pemilahan.", "Cari di seksi E - Air, Limbah & Daur Ulang."],
    },
    {
        "id": 16, "seksi": "F", "judul": "Kontraktor Rumah",
        "deskripsi": "Saya menerima proyek pembangunan rumah tinggal dan renovasi bangunan di Jember.",
        "kode_benar": "41001",
        "petunjuk": ["Kata kunci: 'pembangunan', 'renovasi' — ini konstruksi.", "Bukan industri karena tidak memproduksi barang.", "Cari di seksi F - Konstruksi."],
    },
    {
        "id": 17, "seksi": "J", "judul": "Warnet & Game Online",
        "deskripsi": "Saya membuka warnet yang menyediakan akses internet dan jasa pembuatan website untuk UMKM.",
        "kode_benar": "63112",
        "petunjuk": ["Ini jasa berbasis teknologi informasi.", "Warnet = akses internet untuk publik.", "Cari di seksi J - Informasi & Komunikasi."],
    },
    {
        "id": 18, "seksi": "K", "judul": "Koperasi Simpan Pinjam",
        "deskripsi": "Saya mengelola koperasi simpan pinjam di desa yang melayani tabungan dan pinjaman modal usaha.",
        "kode_benar": "64191",
        "petunjuk": ["Kata kunci: 'simpan pinjam', 'tabungan' — ini jasa keuangan.", "Bukan perdagangan karena memberikan jasa keuangan.", "Cari di seksi K - Jasa Keuangan."],
    },
    {
        "id": 19, "seksi": "L", "judul": "Agen Properti",
        "deskripsi": "Saya menjadi makelar rumah dan tanah, mencari pembeli untuk properti yang dijual pemiliknya.",
        "kode_benar": "68201",
        "petunjuk": ["Ini jasa perantara properti.", "Bukan perdagangan karena tidak membeli barang.", "Cari di seksi L - Real Estat."],
    },
    {
        "id": 20, "seksi": "M", "judul": "Konsultan Pajak",
        "deskripsi": "Saya membantu warga mengisi SPT pajak dan memberikan konsultasi perpajakan untuk UMKM.",
        "kode_benar": "69201",
        "petunjuk": ["Kata kunci: 'konsultasi' — ini jasa profesional.", "Bukan jasa keuangan (tidak mengelola uang).", "Cari di seksi M - Jasa Profesional."],
    },
    {
        "id": 21, "seksi": "N", "judul": "Sewa Alat Pesta",
        "deskripsi": "Saya menyewakan kursi, tenda, piring, dan perlengkapan pesta untuk acara pernikahan dan hajatan.",
        "kode_benar": "77301",
        "petunjuk": ["Kata kunci: 'sewa' — ini jasa persewaan.", "Bukan perdagangan karena barangnya kembali ke pemilik.", "Cari di seksi N - Jasa Persewaan."],
    },
    {
        "id": 22, "seksi": "O", "judul": "Perangkat Desa",
        "deskripsi": "Saya bekerja sebagai perangkat desa yang melayani administrasi kependudukan dan surat-menyurat warga.",
        "kode_benar": "84111",
        "petunjuk": ["Ini aktivitas administrasi pemerintah desa.", "Bukan jasa swasta karena berhubungan dengan pemerintahan.", "Cari di seksi O - Administrasi Pemerintahan."],
    },
    {
        "id": 23, "seksi": "R", "judul": "Penyewaan Video Game",
        "deskripsi": "Saya punya tempat rental PlayStation dan Xbox untuk umum, dengan tarif per jam.",
        "kode_benar": "93210",
        "petunjuk": ["Kata kunci: 'rental', 'game' — ini hiburan/rekreasi.", "Bukan jasa informasi (seksi J) karena fokusnya hiburan.", "Cari di seksi R - Hiburan & Rekreasi."],
    },
    {
        "id": 24, "seksi": "T", "judul": "PRT Rumah Tangga",
        "deskripsi": "Saya bekerja sebagai pembantu rumah tangga (PRT) di rumah majikan, membersihkan rumah dan memasak.",
        "kode_benar": "97001",
        "petunjuk": ["Ini jasa perorangan untuk rumah tangga.", "Bukan jasa kebersihan perusahaan (seksi N).", "Cari di seksi T - Aktivitas Rumah Tangga."],
    },
    {
        "id": 25, "seksi": "U", "judul": "Kantor PBB",
        "deskripsi": "Saya bekerja di kantor perwakilan PBB yang menangani program pembangunan di Indonesia.",
        "kode_benar": "99001",
        "petunjuk": ["Ini organisasi internasional.", "Bukan pemerintahan Indonesia meskipun ada di Indonesia.", "Cari di seksi U - Badan Internasional."],
    },
]

# ── Studi Kasus ──
STUDI_KASUS = [
    {
        "id": 1,
        "judul": "Warung Sembako Ibu Sari",
        "deskripsi": (
            "Ibu Sari memiliki warung kecil di depan rumah yang menjual "
            "beras, gula, minyak, mie instan, sabun, rokok, dan kebutuhan "
            "sehari-hari lainnya. Warung buka setiap hari dari jam 6 pagi "
            "hingga 9 malam. Ibu Sari membeli barang dari distributor dan "
            "menjualnya kembali dengan harga eceran. Ia tidak memproduksi "
            "barang sendiri. Omzet sekitar Rp 500 ribu per hari."
        ),
        "kode": "47112",
        "judul_kbli": "Perdagangan Eceran di Minimarket",
        "seksi": "G",
        "kategori": "G - Perdagangan Besar & Eceran",
        "penjelasan": (
            "Aktivitas utama: menjual kembali barang kebutuhan sehari-hari "
            "tanpa proses produksi. Ini adalah perdagangan eceran di tempat "
            "permanen. Kode 47112 untuk minimarket (toko kelontong modern), "
            "masuk Seksi G - Perdagangan Besar & Eceran."
        ),
    },
    {
        "id": 2,
        "judul": "Penggilingan Padi Pak Harto",
        "deskripsi": (
            "Pak Harto memiliki mesin penggilingan padi di belakang rumahnya. "
            "Petani sekitar membawa gabah ke tempatnya untuk digiling menjadi "
            "beras. Pak Harto mendapatkan bayaran jasa penggilingan per "
            "kilogram. Kadang ia juga membeli gabah, menggilingnya, dan "
            "menjual berasnya ke pedagang pasar."
        ),
        "kode": "10610",
        "judul_kbli": "Industri Penggilingan Padi",
        "seksi": "C",
        "kategori": "C - Industri Pengolahan",
        "penjelasan": (
            "Aktivitas utama: mengubah gabah menjadi beras melalui proses "
            "penggilingan. Ini adalah industri pengolahan (Seksi C), "
            "bukan jasa meskipun ada unsur jasa penggilingan. Kode 10610 "
            "untuk industri penggilingan padi dan penyosohan beras."
        ),
    },
    {
        "id": 3,
        "judul": "Klinik Bidan Desi",
        "deskripsi": (
            "Bidan Desi membuka praktik di rumahnya. Ia melayani periksa "
            "kehamilan, bersalin, KB, imunisasi bayi, dan pengobatan ringan. "
            "Memiliki 2 orang perawat yang membantu. Klinik buka setiap hari "
            "kecuali hari Minggu."
        ),
        "kode": "86101",
        "judul_kbli": "Klinik Bersalin",
        "seksi": "Q",
        "kategori": "Q - Kesehatan & Kegiatan Sosial",
        "penjelasan": (
            "Aktivitas utama: pelayanan kesehatan ibu dan anak. "
            "Klinik bersalin termasuk fasilitas kesehatan. "
            "Kode 86101, Seksi Q - Kesehatan."
        ),
    },
    {
        "id": 4,
        "judul": "Laundry Kiloan Si Cepat",
        "deskripsi": (
            "Usaha laundry kiloan milik Bu Rina. Pelanggan menitipkan "
            "pakaian kotor, dicuci dengan mesin cuci, dikeringkan, "
            "disetrika, dan dilipat. Tarif Rp 7.000 per kilogram. "
            "Buka jam 8 pagi - 8 malam."
        ),
        "kode": "96010",
        "judul_kbli": "Aktivitas Laundry",
        "seksi": "S",
        "kategori": "S - Aktivitas Jasa Lainnya",
        "penjelasan": (
            "Aktivitas utama: jasa pencucian pakaian untuk umum. "
            "Bukan industri (tidak mengubah bentuk fisik), bukan "
            "perdagangan. Kode 96010, Seksi S - Aktivitas Jasa Lainnya."
        ),
    },
    {
        "id": 5,
        "judul": "Bimbingan Belajar Smart Kids",
        "deskripsi": (
            "Bimbel Smart Kids menyediakan kursus matematika, bahasa "
            "Inggris, dan IPA untuk siswa SD-SMA. Kelas diadakan setelah "
            "sekolah dengan durasi 2 jam per pertemuan. Memiliki 5 tenaga "
            "pengajar dan 1 admin."
        ),
        "kode": "85492",
        "judul_kbli": "Bimbingan Belajar",
        "seksi": "P",
        "kategori": "P - Pendidikan",
        "penjelasan": (
            "Aktivitas utama: jasa pendidikan non-formal (bimbingan "
            "belajar). Kode 85492, Seksi P - Pendidikan."
        ),
    },
    {
        "id": 6,
        "judul": "Peternakan Ayam Broiler Makmur",
        "deskripsi": (
            "Pak Agus memiliki kandang ayam broiler di lahan 1 hektar. "
            "Ia memelihara ayam dari DOC (Day Old Chicken) hingga siap "
            "panen (35 hari). Ayam dijual ke pengepul di pasar. "
            "Populasi rata-rata 10.000 ekor per siklus."
        ),
        "kode": "01430",
        "judul_kbli": "Peternakan Ayam Potong",
        "seksi": "A",
        "kategori": "A - Pertanian & Perikanan",
        "penjelasan": (
            "Aktivitas utama: budidaya/pemeliharaan ayam untuk diambil "
            "dagingnya. Kode 01430, Seksi A - Pertanian."
        ),
    },
    {
        "id": 7,
        "judul": "Toko Furniture Mebel Jati",
        "deskripsi": (
            "Toko Mebel Jati milik Pak Eko menjual meja, kursi, lemari, "
            "dan tempat tidur berbahan kayu jati. Sebagian barang dibuat "
            "sendiri di bengkel belakang toko, sebagian dibeli jadi dari "
            "pengrajin lain. Penjualan terbesar dari barang buatan sendiri."
        ),
        "kode": "31001",
        "judul_kbli": "Industri Furniture",
        "seksi": "C",
        "kategori": "C - Industri Pengolahan",
        "penjelasan": (
            "Aktivitas utama: memproduksi furniture. Meskipun juga "
            "menjual barang orang lain, nilai tambah terbesar dari "
            "produksi sendiri. Kode 31001, Seksi C - Industri Pengolahan."
        ),
    },
    {
        "id": 8,
        "judul": "Jasa Kurir SameDay Jember",
        "deskripsi": (
            "Usaha milik Roni ini melayani pengiriman dokumen dan paket "
            "dalam kota Jember. Menggunakan 3 unit motor dan 2 driver. "
            "Tarif berdasarkan jarak dan berat. Melayani antar jemput "
            "langsung ke pelanggan."
        ),
        "kode": "53201",
        "judul_kbli": "Jasa Kurir",
        "seksi": "H",
        "kategori": "H - Pengangkutan & Pergudangan",
        "penjelasan": (
            "Aktivitas utama: jasa pengiriman barang dalam kota. "
            "Termasuk Seksi H - Pengangkutan & Pergudangan. "
            "Kode 53201 untuk jasa kurir."
        ),
    },
]

SKEMA_SEKSI_KE_DIVISI = {s["nama"]: s for s in [
    {"letter": "A", "divisi": "01-03", "nama": "Pertanian, Kehutanan & Perikanan"},
    {"letter": "B", "divisi": "05-09", "nama": "Pertambangan & Penggalian"},
    {"letter": "C", "divisi": "10-33", "nama": "Industri Pengolahan"},
    {"letter": "D", "divisi": "35", "nama": "Listrik, Gas & Uap"},
    {"letter": "E", "divisi": "36-39", "nama": "Air, Limbah & Daur Ulang"},
    {"letter": "F", "divisi": "41-43", "nama": "Konstruksi"},
    {"letter": "G", "divisi": "45-47", "nama": "Perdagangan Besar & Eceran"},
    {"letter": "H", "divisi": "49-53", "nama": "Transportasi & Pergudangan"},
    {"letter": "I", "divisi": "55-56", "nama": "Akomodasi & Makan Minum"},
    {"letter": "J", "divisi": "58-63", "nama": "Informasi & Komunikasi"},
    {"letter": "K", "divisi": "64-66", "nama": "Jasa Keuangan & Asuransi"},
    {"letter": "L", "divisi": "68", "nama": "Real Estat"},
    {"letter": "M", "divisi": "69-75", "nama": "Jasa Profesional, Ilmiah & Teknis"},
    {"letter": "N", "divisi": "77-82", "nama": "Jasa Persewaan & Ketenagakerjaan"},
    {"letter": "O", "divisi": "84", "nama": "Administrasi Pemerintahan"},
    {"letter": "P", "divisi": "85", "nama": "Pendidikan"},
    {"letter": "Q", "divisi": "86-88", "nama": "Kesehatan & Kegiatan Sosial"},
    {"letter": "R", "divisi": "90-93", "nama": "Kesenian, Hiburan & Rekreasi"},
    {"letter": "S", "divisi": "94-96", "nama": "Aktivitas Jasa Lainnya"},
    {"letter": "T", "divisi": "97-98", "nama": "Aktivitas Rumah Tangga"},
    {"letter": "U", "divisi": "99", "nama": "Organisasi Internasional"},
]}

DUA_DIGIT = {
    "01": ("A", "Pertanian Tanaman"), "02": ("A", "Kehutanan"), "03": ("A", "Perikanan"),
    "05": ("B", "Pertambangan Batubara"), "06": ("B", "Minyak & Gas"), "07": ("B", "Bijih Logam"),
    "08": ("B", "Pertambangan Lain"), "09": ("B", "Jasa Pertambangan"),
    "10": ("C", "Industri Makanan"), "11": ("C", "Industri Minuman"), "12": ("C", "Industri Tembakau"),
    "13": ("C", "Industri Tekstil"), "14": ("C", "Industri Pakaian Jadi"),
    "15": ("C", "Industri Kulit & Alas Kaki"), "16": ("C", "Industri Kayu"),
    "17": ("C", "Industri Kertas"), "18": ("C", "Industri Percetakan"),
    "19": ("C", "Industri Batubara & Migas"), "20": ("C", "Industri Kimia"),
    "21": ("C", "Industri Farmasi"), "22": ("C", "Industri Karet & Plastik"),
    "23": ("C", "Industri Galian Bukan Logam"), "24": ("C", "Industri Logam Dasar"),
    "25": ("C", "Industri Barang Logam"), "26": ("C", "Industri Komputer & Elektronik"),
    "27": ("C", "Industri Peralatan Listrik"), "28": ("C", "Industri Mesin"),
    "29": ("C", "Industri Kendaraan Bermotor"), "30": ("C", "Industri Alat Angkut Lain"),
    "31": ("C", "Industri Furniture"), "32": ("C", "Industri Pengolahan Lainnya"),
    "33": ("C", "Reparasi Mesin & Peralatan"),
    "35": ("D", "Listrik & Gas"),
    "36": ("E", "Pengadaan Air"), "37": ("E", "Pengelolaan Limbah"), "38": ("E", "Daur Ulang"),
    "39": ("E", "Remediasi"),
    "41": ("F", "Konstruksi Gedung"), "42": ("F", "Konstruksi Sipil"), "43": ("F", "Konstruksi Khusus"),
    "45": ("G", "Perdagangan Mobil & Motor"), "46": ("G", "Perdagangan Besar"),
    "47": ("G", "Perdagangan Eceran"),
    "49": ("H", "Angkutan Darat"), "50": ("H", "Angkutan Laut"), "51": ("H", "Angkutan Udara"),
    "52": ("H", "Pergudangan & Jasa Penunjang"), "53": ("H", "Pos & Kurir"),
    "55": ("I", "Akomodasi"), "56": ("I", "Makan Minum"),
    "58": ("J", "Penerbitan"), "59": ("J", "Produksi Film & Musik"),
    "60": ("J", "Penyiaran"), "61": ("J", "Telekomunikasi"),
    "62": ("J", "TI & Jasa Komputer"), "63": ("J", "Informasi Lain"),
    "64": ("K", "Jasa Keuangan"), "65": ("K", "Asuransi"), "66": ("K", "Jasa Penunjang Keuangan"),
    "68": ("L", "Real Estat"),
    "69": ("M", "Jasa Hukum & Akuntansi"), "70": ("M", "Jasa Kantor Pusat"),
    "71": ("M", "Jasa Arsitektur & Teknik"), "72": ("M", "Penelitian Ilmiah"),
    "73": ("M", "Periklanan & Riset Pasar"), "74": ("M", "Jasa Profesional Lain"),
    "75": ("M", "Jasa Kedokteran Hewan"),
    "77": ("N", "Jasa Persewaan"), "78": ("N", "Jasa Ketenagakerjaan"),
    "79": ("N", "Jasa Biro Perjalanan"), "80": ("N", "Jasa Keamanan"),
    "81": ("N", "Jasa Kebersihan"), "82": ("N", "Jasa Administrasi Kantor"),
    "84": ("O", "Administrasi Pemerintahan"),
    "85": ("P", "Pendidikan"),
    "86": ("Q", "Kesehatan Manusia"), "87": ("Q", "Panti Sosial"), "88": ("Q", "Kegiatan Sosial"),
    "90": ("R", "Kesenian & Hiburan"), "91": ("R", "Perpustakaan & Museum"),
    "92": ("R", "Perjudian & Taruhan"), "93": ("R", "Olahraga & Rekreasi"),
    "94": ("S", "Organisasi"), "95": ("S", "Reparasi Komputer & Barang Pribadi"),
    "96": ("S", "Aktivitas Jasa Perorangan"),
    "97": ("T", "Aktivitas RT Sebagai Pemberi Kerja"), "98": ("T", "Aktivitas RT Produksi Barang"),
    "99": ("U", "Organisasi Internasional"),
}


def _load_progress() -> dict:
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def _save_progress(progress: dict):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, indent=2, ensure_ascii=False)


def get_user_progress(user_id: str) -> dict:
    progress = _load_progress()
    return progress.get(user_id, {
        "completed_modules": [],
        "quiz_scores": {},
        "simulasi": {"attempts": 0, "correct": 0},
        "last_activity": "",
    })


def update_user_progress(user_id: str, data: dict):
    progress = _load_progress()
    if user_id not in progress:
        progress[user_id] = {
            "completed_modules": [],
            "quiz_scores": {},
            "simulasi": {"attempts": 0, "correct": 0},
            "last_activity": "",
        }
    progress[user_id].update(data)
    progress[user_id]["last_activity"] = datetime.now().isoformat()
    _save_progress(progress)


def mark_module_completed(user_id: str, module_id: int):
    prog = get_user_progress(user_id)
    if module_id not in prog["completed_modules"]:
        prog["completed_modules"].append(module_id)
    update_user_progress(user_id, prog)


def save_quiz_result(user_id: str, module_id: int, correct: int, total: int):
    prog = get_user_progress(user_id)
    prog["quiz_scores"][str(module_id)] = {"correct": correct, "total": total}
    update_user_progress(user_id, prog)


def save_simulasi_result(user_id: str, benar: bool):
    prog = get_user_progress(user_id)
    prog["simulasi"]["attempts"] += 1
    if benar:
        prog["simulasi"]["correct"] += 1
    update_user_progress(user_id, prog)


def get_total_modules() -> int:
    return len(MATERI)


def get_total_quiz() -> int:
    return len(QUIZ)


def get_quiz_by_module(module_id: int) -> list:
    return [q for q in QUIZ if q["module"] == module_id]


def get_module(module_id: int) -> Optional[dict]:
    for m in MATERI:
        if m["id"] == module_id:
            return m
    return None


def check_kbli_answer(kode: str, jawaban: str) -> dict:
    kode = kode.strip()
    jawaban = jawaban.strip()
    benar = kode == jawaban
    skenario = None
    for s in SIMULASI:
        if s["kode_benar"] == kode:
            skenario = s
            break
    return {
        "benar": benar,
        "kode_benar": kode,
        "jawaban_user": jawaban,
        "skenario": skenario,
    }


def get_simulasi_by_id(sim_id: int) -> Optional[dict]:
    for s in SIMULASI:
        if s["id"] == sim_id:
            return s
    return None


def get_studi_kasus_by_id(kasus_id: int) -> Optional[dict]:
    for k in STUDI_KASUS:
        if k["id"] == kasus_id:
            return k
    return None


def get_user_summary(user_id: str) -> str:
    prog = get_user_progress(user_id)
    mod_selesai = len(prog["completed_modules"])
    total_mod = get_total_modules()
    sim = prog["simulasi"]
    akurasi = round(sim["correct"] / sim["attempts"] * 100, 1) if sim["attempts"] > 0 else 0
    skor_kuis = []
    for mid, skor in prog["quiz_scores"].items():
        skor_kuis.append(f"  Modul {mid}: {skor['correct']}/{skor['total']}")
    skor_str = "\n".join(skor_kuis) if skor_kuis else "  Belum ada"
    return (
        f"📊 <b>Progres Training Anda</b>\n\n"
        f"📚 Modul selesai: {mod_selesai}/{total_mod}\n"
        f"✍️  Kuis:\n{skor_str}\n"
        f"🎯 Simulasi: {sim['correct']}/{sim['attempts']} "
        f"(akurasi: {akurasi}%)"
    )
