"""
KBLI SE2026 Database - Klasifikasi Baku Lapangan Usaha Indonesia 2025
dalam Pelaksanaan Sensus Ekonomi 2026 (SE2026)

Dibangun berdasarkan:
  - PDF BPS RI: 11 KBLI SE2026 1.0.pdf (79 halaman, Mei 2026)
  - PDF BPS RI: 09 Kasus Batas SE2026.pdf (48 halaman)
  - PDF BPS RI: 02 Metodologi 2.0.pdf - Konsep Definisi

Struktur KBLI 2025:
  - 22 Kategori (A - V)
  - 87 Golongan Pokok (2 digit)
  - 257 Golongan (3 digit)
  - 519 Subgolongan (4 digit)
  - 1559 Kelompok/Kode (5 digit)
"""
from __future__ import annotations
from typing import Optional, List, Dict

# ─────────────────────────────────────────────────────────────────────────────
# KBLI 2025 KATEGORI (22 Kategori A-V) - Sesuai PDF hal.4 KBLI SE2026
# Catatan: KBLI 2025 menambah 1 kategori baru (V) dari KBLI 2020 (21 kategori)
# ─────────────────────────────────────────────────────────────────────────────
KBLI_CATEGORIES: Dict[str, dict] = {
    "A": {
        "kode": "A",
        "nama": "Pertanian, Kehutanan, dan Perikanan",
        "golongan_pokok": ["01", "02", "03"],
        "cakupan": (
            "Mencakup pembudidayaan dan pengambilan sumber daya alam nabati dan hewani, "
            "meliputi pertanian tanaman, budi daya dan pembibitan hewan, pemanenan kayu, "
            "penangkapan serta pembudidayaan ikan dan biota air lainnya, dan produksi produk "
            "hewan dari peternakan atau habitat aslinya. Mencakup pertanian organik, budi daya "
            "tanaman tanpa tanah, hidroponik, akuaponik, akuakultur, serta budi daya tanaman "
            "dan hewan rekayasa genetika."
        ),
        "tidak_mencakup": [
            "Pengolahan lanjut hasil pertanian/perikanan menjadi produk baru (Kategori C)",
            "Pembangunan jaringan irigasi atau pembersihan lahan konstruksi (Kategori F)",
            "Aktivitas penangkapan dan penyimpanan emisi karbon secara teknis/industri (Kategori E)",
            "Aktivitas rumah tangga yang memproduksi barang untuk kebutuhan sendiri (Kategori U)",
        ],
        "cakupan_se2026": True,
        "catatan_se2026": "Termasuk cakupan SE2026",
        "keywords": [
            "pertanian", "kehutanan", "perikanan", "tani", "kebun", "ternak", "sawah", "ladang",
            "perkebunan", "peternakan", "nelayan", "ikan", "budidaya", "padi", "jagung", "kedelai",
            "sapi", "kambing", "ayam", "bebek", "udang", "lele", "organik", "hidroponik",
            "akuakultur", "bibit", "pupuk", "kehutanan", "kayu", "hutan",
        ],
    },
    "B": {
        "kode": "B",
        "nama": "Pertambangan dan Penggalian",
        "golongan_pokok": ["05", "06", "07", "08", "09"],
        "cakupan": (
            "Mencakup pengambilan/ekstraksi mineral yang terbentuk secara alami dalam bentuk padat "
            "(batu bara dan bijih logam), cair (minyak bumi), atau gas (gas alam), dari pertambangan, "
            "dasar laut, dan ekstraksi garam dari air laut. Termasuk kegiatan pemecahan, pengasahan, "
            "pembersihan, pengeringan, sortasi, benefisiasi batu bara, konsentrasi bijih logam, dan "
            "pencairan gas alam."
        ),
        "tidak_mencakup": [
            "Proses pengolahan lebih lanjut dari material yang diekstraksi (Kategori C)",
            "Pembersihan lokasi pertambangan yang telah selesai (Kategori E)",
            "Pengupasan lapisan tanah penutup di lokasi tambang (Kategori F)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "tambang", "pertambangan", "penggalian", "batu bara", "minyak bumi", "gas alam",
            "bijih logam", "emas", "tembaga", "nikel", "bauksit", "granit", "pasir", "galian",
            "mendulang", "eksplorasi", "sumur minyak", "kilang", "laterit",
        ],
    },
    "C": {
        "kode": "C",
        "nama": "Industri Pengolahan",
        "golongan_pokok": [str(i).zfill(2) for i in range(10, 34)],
        "cakupan": (
            "Mencakup kegiatan transformasi bahan baku, unsur, atau komponen secara kimia, "
            "fisik, atau biologis menjadi produk baru. Mencakup manufaktur makanan, minuman, "
            "tekstil, pakaian, bahan kimia, farmasi, logam dasar, alat transportasi, furnitur, "
            "termasuk perakitan komponen. Produk baru dari daur ulang juga masuk kategori ini. "
            "Mencakup konsep Factoryless Goods Producers (FGP) - perusahaan outsource manufaktur "
            "tapi tetap memiliki kontrol dan IP produk."
        ),
        "tidak_mencakup": [
            "Kegiatan yang tidak mengubah bentuk dasar barang (penyortiran, pengemasan ulang) masuk Kategori G",
            "Konstruksi bangunan dari bagian prapabrikasi di lokasi proyek (Kategori F)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "pabrik", "industri", "pengolahan", "produksi", "manufaktur", "pembuatan",
            "konveksi", "tempe", "tahu", "kerupuk", "roti", "kue", "mie", "tekstil", "pakaian",
            "furnitur", "mebel", "kayu", "plastik", "kertas", "kimia", "farmasi", "obat",
            "selep", "penggilingan", "percetakan", "perakitan", "bengkel las", "daur ulang",
            "pengolahan makanan", "minuman", "rokok", "tembakau", "kulit", "sepatu",
        ],
    },
    "D": {
        "kode": "D",
        "nama": "Pengadaan Listrik, Gas, Uap/Air Panas, dan Udara Dingin",
        "golongan_pokok": ["35"],
        "cakupan": (
            "Mencakup pengoperasian mesin pembangkit listrik dan gas, serta sistem pemanasan "
            "dan pendinginan. Meliputi ketenagalistrikan (pembangkitan, transmisi, distribusi, "
            "penyimpanan), gas buatan dan alam melalui saluran pipa, produksi uap air dan udara "
            "dingin, serta produksi es batu."
        ),
        "tidak_mencakup": [
            "Ekstraksi gas alam mentah (Kategori B)",
            "Pengangkutan gas melalui pipa bukan jaringan distribusi (Kategori H)",
            "Penyediaan air bersih dan limbah (Kategori E)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "listrik", "PLN", "gas", "energi", "pembangkit", "PLTA", "PLTU", "PLTG", "solar",
            "panel surya", "angin", "panas bumi", "geothermal", "uap", "es batu", "pendingin",
            "SPKLU", "pengisian kendaraan listrik",
        ],
    },
    "E": {
        "kode": "E",
        "nama": "Penyediaan Air; Pengelolaan Air Limbah, Penanganan Limbah, dan Remediasi",
        "golongan_pokok": ["36", "37", "38", "39"],
        "cakupan": (
            "Mencakup: (1) Penyediaan air - pengambilan, pengolahan, distribusi; "
            "(2) Pengelolaan air limbah - sistem pembuangan, tangki septik; "
            "(3) Penanganan limbah - pengumpulan sampah, daur ulang; "
            "(4) Remediasi - pembersihan tanah/air tercemar, penangkapan dan penyimpanan karbon."
        ),
        "tidak_mencakup": [
            "Pembangunan jaringan pipa air atau sistem pembuangan limbah (Kategori F)",
            "Jual beli limbah atau barang bekas (Kategori G)",
            "Pengemasan air mineral alami dalam botol (Kategori C)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "air bersih", "PDAM", "limbah", "sampah", "daur ulang", "bank sampah",
            "pengolahan sampah", "septik tank", "sanitasi", "remediasi", "pemulung",
            "pengumpulan sampah", "pengelolaan lingkungan",
        ],
    },
    "F": {
        "kode": "F",
        "nama": "Konstruksi",
        "golongan_pokok": ["41", "42", "43"],
        "cakupan": (
            "Mencakup pekerjaan baru, perbaikan, penambahan, perubahan bangunan/struktur. "
            "Golongan Pokok 41 (Gedung): hunian dan nonhunian. "
            "Golongan Pokok 42 (Bangunan Sipil): jalan, jembatan, terowongan, bendungan, pipa. "
            "Golongan Pokok 43 (Konstruksi Khusus): persiapan lahan, instalasi listrik/pemipaan, "
            "penyelesaian bangunan."
        ),
        "tidak_mencakup": [
            "Pembuatan furnitur (Kategori C)",
            "Kegiatan arsitektur dan teknik mesin (Kategori N)",
            "Pemasangan instalasi tidak di lokasi konstruksi",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "konstruksi", "bangunan", "kontraktor", "tukang", "membangun", "renovasi",
            "jalan", "jembatan", "gedung", "rumah", "instalasi listrik", "pemipaan",
            "pengeboran sumur", "lahan", "plafon", "cat bangunan", "borongan",
        ],
    },
    "G": {
        "kode": "G",
        "nama": "Perdagangan Besar dan Eceran",
        "golongan_pokok": ["46", "47"],
        "cakupan": (
            "Mencakup kegiatan penjualan kembali barang berwujud (baru maupun bekas) tanpa "
            "perubahan teknis. Perdagangan Besar (46): penjualan ke pengecer/industri/profesional. "
            "Perdagangan Eceran (47): penjualan ke masyarakat umum via toko, kios, online. "
            "Catatan: reparasi kendaraan dipindahkan ke Kategori T dalam KBLI 2025."
        ),
        "tidak_mencakup": [
            "Makanan/minuman yang diproduksi sendiri untuk dikonsumsi segera (Kategori I)",
            "Jasa reparasi kendaraan (Kategori T dalam KBLI 2025)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "toko", "warung", "jual", "dagang", "eceran", "grosir", "distributor",
            "sembako", "kelontong", "minimarket", "pasar", "agen", "konter", "pulsa",
            "daging", "sayur", "buah", "beras", "minyak", "elektronik", "pakaian",
            "motor", "mobil", "dealer", "showroom", "online shop", "e-commerce",
        ],
    },
    "H": {
        "kode": "H",
        "nama": "Transportasi dan Penyimpanan",
        "golongan_pokok": ["49", "50", "51", "52", "53"],
        "cakupan": (
            "Mencakup pemindahan penumpang atau barang melalui rel, darat, perairan, udara, "
            "atau pipa, serta penunjang dan kurir. Termasuk: penyewaan alat angkut dengan "
            "pengemudi/operator, infrastruktur transportasi, gudang, penyimpanan, pos dan kurir."
        ),
        "tidak_mencakup": [
            "Penyewaan alat angkut tanpa pengemudi/operator (Kategori O)",
            "Aktivitas agen perjalanan dan operator tur (Kategori O)",
            "Pembangunan/perbaikan jalan, rel, pelabuhan (Kategori F)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "angkutan", "transportasi", "ojek", "sopir", "truk", "bus", "travel",
            "kurir", "ekspedisi", "pengiriman", "logistik", "gudang", "pos",
            "taxi", "grab", "gojek", "bentor", "becak", "kapal", "pesawat",
        ],
    },
    "I": {
        "kode": "I",
        "nama": "Penyediaan Akomodasi dan Penyediaan Makan Minum",
        "golongan_pokok": ["55", "56"],
        "cakupan": (
            "Mencakup: (1) Akomodasi jangka pendek (<1 tahun): hotel bintang 1-5, hotel nonbintang, "
            "homestay, villa, apartemen hotel, hostel, bumi perkemahan, kos-kosan; "
            "(2) Makan minum (56): penyajian untuk dikonsumsi segera - restoran, rumah makan, "
            "kafe, catering, warteg, kedai, food stall."
        ),
        "tidak_mencakup": [
            "Sewa akomodasi jangka lama >1 tahun (Kategori M Real Estat)",
            "Makanan olahan tidak untuk dikonsumsi segera (Kategori C)",
            "Penjualan makanan via vending machine (Kategori G)",
            "Paket wisata lengkap (Kategori O)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "hotel", "penginapan", "homestay", "villa", "kos", "kost", "losmen",
            "warung makan", "rumah makan", "restoran", "kafe", "cafe", "warteg",
            "depot", "kedai", "catering", "katering", "makan minum", "bakso",
            "soto", "nasi goreng", "ayam goreng", "mie goreng", "gorengan",
        ],
    },
    "J": {
        "kode": "J",
        "nama": "Aktivitas Penerbitan, Penyiaran, serta Produksi dan Distribusi Konten",
        "golongan_pokok": ["58", "59", "60"],
        "cakupan": (
            "Mencakup penciptaan, pengemasan, distribusi produk informasi dan konten budaya. "
            "Golongan 58: penerbitan buku, koran, software, video gim. "
            "Golongan 59: produksi film, video, vlog, rekaman suara, musik. "
            "Golongan 60: siaran radio/TV, streaming, distribusi konten digital, podcast."
        ),
        "tidak_mencakup": [
            "Infrastruktur telekomunikasi dan pemrograman komputer (Kategori K)",
            "Perdagangan CD/DVD di toko (Kategori G)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "penerbitan", "buku", "koran", "majalah", "media", "siaran", "radio",
            "televisi", "TV", "film", "video", "podcast", "musik", "rekaman",
            "streaming", "konten digital", "game", "software", "penerbitan",
        ],
    },
    "K": {
        "kode": "K",
        "nama": "Aktivitas Telekomunikasi, Pemrograman Komputer, Konsultansi, Infrastruktur Komputasi, dan Jasa Informasi Lainnya",
        "golongan_pokok": ["61", "62", "63"],
        "cakupan": (
            "Mencakup: (1) Telekomunikasi - transmisi suara/data/video via kabel/nirkabel/satelit; "
            "(2) Pemrograman dan konsultansi komputer - penulisan/modifikasi software; "
            "(3) Infrastruktur digital - cloud computing, big data, hosting, portal pencarian web."
        ),
        "tidak_mencakup": [
            "Penerbitan perangkat lunak (Kategori J)",
            "Perbaikan komputer dan peralatan komunikasi (Kategori T)",
            "Jasa keuangan fintech (Kategori L)",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "telekomunikasi", "internet", "provider", "ISP", "tower", "BTS",
            "komputer", "software", "IT", "teknologi informasi", "cloud",
            "data center", "startup", "aplikasi", "website", "pemrograman",
        ],
    },
    "L": {
        "kode": "L",
        "nama": "Aktivitas Keuangan dan Asuransi",
        "golongan_pokok": ["64", "65", "66"],
        "cakupan": (
            "Mencakup: (1) Jasa Keuangan (64) - perbankan konvensional/syariah, holding company, "
            "perdagangan aset kripto, karbon; (2) Asuransi (65) - jiwa, umum, penjaminan, dana pensiun; "
            "(3) Penunjang (66) - bursa efek, kepialangan, penasihat investasi, pengelolaan uang rupiah."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "bank", "perbankan", "asuransi", "keuangan", "kredit", "pinjaman",
            "investasi", "saham", "bursa", "leasing", "dana pensiun", "koperasi simpan pinjam",
            "fintech", "paylater", "multifinance", "pegadaian",
        ],
    },
    "M": {
        "kode": "M",
        "nama": "Real Estat",
        "golongan_pokok": ["68"],
        "cakupan": (
            "Mencakup kegiatan kepemilikan, penyewaan, pembelian, penjualan, pengembangan, "
            "atau perbaikan properti. Termasuk pengelolaan kawasan ekonomi khusus (68123), "
            "kawasan industri (68122), penyewaan gudang mandiri (68126)."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "properti", "real estat", "rumah", "tanah", "sewa", "kontrakan",
            "apartemen", "ruko", "gedung", "kawasan industri", "developer",
            "agen properti", "makelar tanah",
        ],
    },
    "N": {
        "kode": "N",
        "nama": "Aktivitas Profesional, Ilmiah, dan Teknis",
        "golongan_pokok": ["69", "70", "71", "72", "73", "74", "75"],
        "cakupan": (
            "Mencakup kegiatan yang membutuhkan tingkat pelatihan tinggi: "
            "(69) Jasa hukum dan akuntansi; (70) Konsultansi manajemen; "
            "(71) Arsitektur, enjinering, pengujian teknis; (72) Penelitian ilmiah; "
            "(73) Periklanan dan riset pasar; (74) Desain, fotografi, terjemahan; "
            "(75) Kesehatan hewan."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "konsultan", "pengacara", "notaris", "akuntan", "arsitek", "insinyur",
            "dokter hewan", "fotografer", "desain grafis", "penelitian", "laboratorium",
            "riset", "iklan", "marketing", "PPAT", "auditor",
        ],
    },
    "O": {
        "kode": "O",
        "nama": "Aktivitas Administratif dan Penunjang Usaha",
        "golongan_pokok": ["77", "78", "79", "80", "81", "82"],
        "cakupan": (
            "Mencakup jasa pendukung operasional bisnis: "
            "(77) Sewa guna usaha operasional; (78) Ketenagakerjaan - rekrutmen, outsourcing; "
            "(79) Agen perjalanan dan tur; (80) Investigasi dan keamanan; "
            "(81) Jasa bangunan dan lanskap; (82) Administrasi kantor, call center, MICE."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "sewa mobil", "rental", "outsourcing", "agen perjalanan", "travel agent",
            "tour operator", "cleaning service", "satpam", "keamanan", "call center",
            "MICE", "pameran", "konvensi", "kebersihan gedung", "taman",
        ],
    },
    "P": {
        "kode": "P",
        "nama": "Administrasi Pemerintahan, Pertahanan, dan Jaminan Sosial Wajib",
        "golongan_pokok": ["84"],
        "cakupan": "Mencakup administrasi pemerintahan umum, pertahanan, kepolisian, jaminan sosial wajib.",
        "cakupan_se2026": False,
        "catatan_se2026": "TIDAK termasuk cakupan SE2026",
        "keywords": ["pemerintah", "TNI", "POLRI", "BPJS", "kepolisian"],
    },
    "Q": {
        "kode": "Q",
        "nama": "Pendidikan",
        "golongan_pokok": ["85"],
        "cakupan": (
            "Mencakup pendidikan formal (prasekolah, dasar, menengah, tinggi) dan nonformal "
            "(kursus, les, hobi, olahraga, bahasa). Juga pelatihan kerja dan sertifikasi profesi. "
            "Termasuk TPQ, madrasah, pesantren, bimbel, kursus mengemudi, kursus memasak."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "sekolah", "pendidikan", "guru", "mengajar", "kursus", "les", "bimbel",
            "TPQ", "ngaji", "madrasah", "pesantren", "universitas", "perguruan tinggi",
            "pelatihan", "PAUD", "TK", "SD", "SMP", "SMA", "SMK",
        ],
    },
    "R": {
        "kode": "R",
        "nama": "Aktivitas Kesehatan Manusia dan Aktivitas Sosial",
        "golongan_pokok": ["86", "87", "88"],
        "cakupan": (
            "Mencakup: (86) Kesehatan - rawat inap RS, puskesmas, klinik, praktik mandiri dokter/bidan, "
            "laboratorium, bank darah, ambulans, kesehatan tradisional; "
            "(87) Panti sosial - lanjut usia, disabilitas, rehab mental; "
            "(88) Jasa sosial tanpa akomodasi - konseling keluarga, zakat, taman penitipan anak."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "dokter", "bidan", "klinik", "puskesmas", "rumah sakit", "apotek",
            "kesehatan", "pijat", "pengobatan", "perawat", "posyandu", "imunisasi",
            "gigi", "mata", "kulit", "laboratorium", "ambulans", "panti",
        ],
    },
    "S": {
        "kode": "S",
        "nama": "Kesenian, Olahraga, dan Rekreasi",
        "golongan_pokok": ["90", "91", "93"],
        "cakupan": (
            "Mencakup: (90) Penciptaan seni dan pertunjukan - sastra, musik, seni rupa, teater, konser; "
            "(91) Perpustakaan, museum, kebun binatang; "
            "(93) Olahraga dan rekreasi - stadion, klub olahraga, taman hiburan, karaoke, wisata."
        ),
        "tidak_mencakup": [
            "Aktivitas Perjudian dan Pertaruhan (golongan pokok 92): TIDAK masuk cakupan SE2026",
        ],
        "cakupan_se2026": True,
        "keywords": [
            "seni", "musik", "pertunjukan", "teater", "konser", "museum", "perpustakaan",
            "olahraga", "futsal", "gym", "fitness", "kolam renang", "stadion",
            "taman hiburan", "karaoke", "wisata", "rekreasi", "arung jeram",
        ],
    },
    "T": {
        "kode": "T",
        "nama": "Aktivitas Jasa Lainnya",
        "golongan_pokok": ["94", "95", "96"],
        "cakupan": (
            "Mencakup: (94) Keanggotaan organisasi - bisnis, serikat buruh, keagamaan, politik; "
            "(95) Reparasi dan pemeliharaan - komputer, HP, elektronik, kendaraan bermotor; "
            "(96) Jasa perorangan - laundry, salon, pangkas rambut, spa, jasa pemakaman."
        ),
        "cakupan_se2026": True,
        "keywords": [
            "laundry", "salon", "pangkas rambut", "cukur", "barbershop", "spa",
            "reparasi", "service", "servis HP", "bengkel motor", "bengkel mobil",
            "pijat", "refleksi", "organisasi", "serikat", "pemakaman",
        ],
    },
    "U": {
        "kode": "U",
        "nama": "Aktivitas Rumah Tangga Sebagai Pemberi Kerja; Aktivitas Yang Menghasilkan Barang Jasa Oleh Rumah Tangga untuk Keperluan Sendiri yang Tak Terdiferensiasi",
        "golongan_pokok": ["97", "98"],
        "cakupan": "Aktivitas rumah tangga sebagai pemberi kerja (pembantu rumah tangga) dan produksi untuk keperluan sendiri.",
        "cakupan_se2026": False,
        "catatan_se2026": "TIDAK termasuk cakupan SE2026",
        "keywords": ["pembantu rumah tangga", "ART", "rumah tangga"],
    },
    "V": {
        "kode": "V",
        "nama": "Aktivitas Badan Internasional dan Badan Ekstra Internasional Lainnya",
        "golongan_pokok": ["99"],
        "cakupan": "Aktivitas kedutaan besar, konsulat, organisasi internasional (PBB, WHO, dll).",
        "cakupan_se2026": False,
        "catatan_se2026": "TIDAK termasuk cakupan SE2026 (kecuali non-kedutaan/konsulat)",
        "keywords": ["kedutaan", "konsulat", "PBB", "WHO", "organisasi internasional"],
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# KBLI 2025 GOLONGAN POKOK (2 DIGIT) - Peta lengkap
# Sumber: PDF 11 KBLI SE2026 hal.4, hal.9-79
# ─────────────────────────────────────────────────────────────────────────────
KBLI_GOLONGAN_POKOK: Dict[str, dict] = {
    "01": {"nama": "Pertanian Tanaman, Peternakan, Perburuan dan Kegiatan YBDI", "kategori": "A"},
    "02": {"nama": "Kehutanan dan Penebangan Kayu", "kategori": "A"},
    "03": {"nama": "Perikanan dan Akuakultur", "kategori": "A"},
    "05": {"nama": "Pertambangan Batubara dan Lignit", "kategori": "B"},
    "06": {"nama": "Pertambangan Minyak Bumi dan Gas Alam", "kategori": "B"},
    "07": {"nama": "Pertambangan Bijih Logam", "kategori": "B"},
    "08": {"nama": "Pertambangan dan Penggalian Lainnya", "kategori": "B"},
    "09": {"nama": "Aktivitas Jasa Penunjang Pertambangan", "kategori": "B"},
    "10": {"nama": "Industri Makanan", "kategori": "C"},
    "11": {"nama": "Industri Minuman", "kategori": "C"},
    "12": {"nama": "Industri Pengolahan Tembakau", "kategori": "C"},
    "13": {"nama": "Industri Tekstil", "kategori": "C"},
    "14": {"nama": "Industri Pakaian Jadi", "kategori": "C"},
    "15": {"nama": "Industri Kulit, Barang dari Kulit dan Alas Kaki", "kategori": "C"},
    "16": {"nama": "Industri Kayu, Barang dari Kayu dan Gabus (Tidak Termasuk Furnitur)", "kategori": "C"},
    "17": {"nama": "Industri Kertas dan Barang dari Kertas", "kategori": "C"},
    "18": {"nama": "Industri Pencetakan dan Reproduksi Media Rekaman", "kategori": "C"},
    "19": {"nama": "Industri Produk dari Batubara dan Pengilangan Minyak Bumi", "kategori": "C"},
    "20": {"nama": "Industri Bahan Kimia dan Barang dari Bahan Kimia", "kategori": "C"},
    "21": {"nama": "Industri Farmasi, Produk Obat Kimia dan Obat Tradisional", "kategori": "C"},
    "22": {"nama": "Industri Karet, Barang dari Karet dan Plastik", "kategori": "C"},
    "23": {"nama": "Industri Barang Galian Bukan Logam", "kategori": "C"},
    "24": {"nama": "Industri Logam Dasar", "kategori": "C"},
    "25": {"nama": "Industri Barang Logam, Bukan Mesin dan Peralatannya", "kategori": "C"},
    "26": {"nama": "Industri Komputer, Barang Elektronik dan Optik", "kategori": "C"},
    "27": {"nama": "Industri Peralatan Listrik", "kategori": "C"},
    "28": {"nama": "Industri Mesin dan Perlengkapan YTDL", "kategori": "C"},
    "29": {"nama": "Industri Kendaraan Bermotor, Trailer dan Semi Trailer", "kategori": "C"},
    "30": {"nama": "Industri Alat Angkutan Lainnya", "kategori": "C"},
    "31": {"nama": "Industri Furnitur", "kategori": "C"},
    "32": {"nama": "Industri Pengolahan Lainnya", "kategori": "C"},
    "33": {"nama": "Reparasi dan Pemasangan Mesin dan Peralatan", "kategori": "C"},
    "35": {"nama": "Pengadaan Listrik, Gas, Uap/Air Panas dan Udara Dingin", "kategori": "D"},
    "36": {"nama": "Pengadaan Air", "kategori": "E"},
    "37": {"nama": "Pengelolaan Air Limbah", "kategori": "E"},
    "38": {"nama": "Pengelolaan dan Pembuangan Sampah, dan Aktivitas Remediasi", "kategori": "E"},
    "39": {"nama": "Aktivitas Remediasi dan Pengelolaan Limbah Lainnya", "kategori": "E"},
    "41": {"nama": "Konstruksi Gedung", "kategori": "F"},
    "42": {"nama": "Konstruksi Bangunan Sipil", "kategori": "F"},
    "43": {"nama": "Konstruksi Khusus", "kategori": "F"},
    "46": {"nama": "Perdagangan Besar, Bukan Mobil dan Sepeda Motor", "kategori": "G"},
    "47": {"nama": "Perdagangan Eceran, Bukan Mobil dan Sepeda Motor", "kategori": "G"},
    "49": {"nama": "Angkutan Darat dan Angkutan melalui Saluran Pipa", "kategori": "H"},
    "50": {"nama": "Angkutan Laut dan Angkutan Sungai Danau dan Penyeberangan", "kategori": "H"},
    "51": {"nama": "Angkutan Udara", "kategori": "H"},
    "52": {"nama": "Pergudangan dan Aktivitas Penunjang Angkutan", "kategori": "H"},
    "53": {"nama": "Aktivitas Pos dan Kurir", "kategori": "H"},
    "55": {"nama": "Penyediaan Akomodasi", "kategori": "I"},
    "56": {"nama": "Penyediaan Makanan dan Minuman", "kategori": "I"},
    "58": {"nama": "Aktivitas Penerbitan", "kategori": "J"},
    "59": {"nama": "Produksi Gambar Bergerak, Video dan Program Televisi, Perekaman Suara dan Penerbitan Musik", "kategori": "J"},
    "60": {"nama": "Pemrograman dan Penyiaran Aktivitas; Produksi Konten Digital", "kategori": "J"},
    "61": {"nama": "Telekomunikasi", "kategori": "K"},
    "62": {"nama": "Aktivitas Pemrograman, Konsultansi Komputer dan Kegiatan YBDI", "kategori": "K"},
    "63": {"nama": "Aktivitas Jasa Informasi", "kategori": "K"},
    "64": {"nama": "Aktivitas Jasa Keuangan, Bukan Asuransi dan Dana Pensiun", "kategori": "L"},
    "65": {"nama": "Asuransi, Reasuransi dan Dana Pensiun, Bukan Jaminan Sosial Wajib", "kategori": "L"},
    "66": {"nama": "Aktivitas Penunjang Jasa Keuangan dan Asuransi", "kategori": "L"},
    "68": {"nama": "Real Estat", "kategori": "M"},
    "69": {"nama": "Aktivitas Hukum dan Akuntansi", "kategori": "N"},
    "70": {"nama": "Aktivitas Kantor Pusat; Aktivitas Konsultansi Manajemen", "kategori": "N"},
    "71": {"nama": "Aktivitas Arsitektur dan Enjiniring; Analisis dan Uji Teknis", "kategori": "N"},
    "72": {"nama": "Penelitian dan Pengembangan Ilmu Pengetahuan", "kategori": "N"},
    "73": {"nama": "Periklanan dan Riset Pasar", "kategori": "N"},
    "74": {"nama": "Aktivitas Profesional, Ilmiah dan Teknis Lainnya", "kategori": "N"},
    "75": {"nama": "Aktivitas Kesehatan Hewan", "kategori": "N"},
    "77": {"nama": "Aktivitas Penyewaan dan Sewa Guna Usaha Tanpa Hak Opsi", "kategori": "O"},
    "78": {"nama": "Aktivitas Ketenagakerjaan", "kategori": "O"},
    "79": {"nama": "Aktivitas Agen Perjalanan, Penyelenggara Tur dan Jasa Reservasi YBDI", "kategori": "O"},
    "80": {"nama": "Aktivitas Investigasi dan Keamanan", "kategori": "O"},
    "81": {"nama": "Aktivitas Jasa untuk Bangunan dan Taman", "kategori": "O"},
    "82": {"nama": "Aktivitas Administrasi Kantor, Kantor Penunjang dan Kegiatan Penunjang Usaha YBDI", "kategori": "O"},
    "84": {"nama": "Administrasi Pemerintahan, Pertahanan dan Jaminan Sosial Wajib", "kategori": "P"},
    "85": {"nama": "Pendidikan", "kategori": "Q"},
    "86": {"nama": "Aktivitas Kesehatan Manusia", "kategori": "R"},
    "87": {"nama": "Aktivitas Perawatan Berbasis Residensial", "kategori": "R"},
    "88": {"nama": "Aktivitas Sosial Tanpa Akomodasi", "kategori": "R"},
    "90": {"nama": "Aktivitas Kesenian dan Hiburan", "kategori": "S"},
    "91": {"nama": "Aktivitas Perpustakaan, Arsip, Museum dan Kegiatan Kebudayaan Lainnya", "kategori": "S"},
    "92": {"nama": "Aktivitas Perjudian dan Pertaruhan", "kategori": "S"},
    "93": {"nama": "Aktivitas Olahraga, Hiburan dan Rekreasi", "kategori": "S"},
    "94": {"nama": "Aktivitas Keanggotaan Organisasi", "kategori": "T"},
    "95": {"nama": "Reparasi Komputer dan Barang Keperluan Pribadi dan Perlengkapan Rumah Tangga", "kategori": "T"},
    "96": {"nama": "Aktivitas Jasa Perorangan Lainnya", "kategori": "T"},
    "97": {"nama": "Aktivitas Rumah Tangga Sebagai Pemberi Kerja dari Personil Domestik", "kategori": "U"},
    "98": {"nama": "Aktivitas yang Menghasilkan Barang dan Jasa oleh Rumah Tangga yang Digunakan Sendiri", "kategori": "U"},
    "99": {"nama": "Aktivitas Badan Internasional dan Badan Ekstra Internasional Lainnya", "kategori": "V"},
}

# KBLI 5-digit codes
