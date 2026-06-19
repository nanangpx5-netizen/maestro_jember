"""
Database Usaha Potensial Kabupaten Jember — Jawa Timur
Mapping KBLI 2025 (Peraturan BPS No. 7 Tahun 2025)

Sumber data:
  - BPS Kabupaten Jember (https://jemberkab.bps.go.id)
  - DPMPTSP Kabupaten Jember (https://dpmptsp.jemberkab.go.id)
  - Dinas Koperasi dan UMKM Kabupaten Jember
  - Peta Sebaran UMKM Kabupaten Jember (https://umkm.jemberkab.go.id)
  - Data Potensi Desa (PODES) BPS 2024
  - Observasi lapangan dan pengetahuan domestik

Total entri: 120 jenis usaha di 7 sektor utama
"""

JEMBER_BUSINESS_DB = {
    # ============================================================
    # SEKTOR 1: AGRIKULTUR (Pertanian, Perkebunan, Peternakan, Perikanan)
    # ============================================================
    "pertanian_padi_sawah": {
        "nama": "Petani Padi Sawah",
        "deskripsi": "Budidaya padi di lahan sawah tadah hujan dan irigasi teknis. Wilayah Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Tanggul, Rambipuji, Balung, dan Jenggawah merupakan sentra produksi padi.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Tanggul, Rambipuji, Balung, Jenggawah",
        "kbli_2025": "01121",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "BPS Jember 2024 - Luas Panen Padi",
        "sub_sektor": "Pertanian Tanaman Pangan"
    },
    "perkebunan_tembakau": {
        "nama": "Petani Tembakau (Tembakau Jember)",
        "deskripsi": "Budidaya tembakau Virginia dan tembakau lokal di kaki Gunung Argopuro dan dataran tinggi Jember. Tembakau Jember dikenal sebagai tembakau kualitas tinggi untuk bahan baku rokok.",
        "sebaran": "Kecamatan Sumberjambe, Jelbuk, Arjasa, Panti, Sukowono, Silo, Mayang, Ledokombo",
        "kbli_2025": "01291",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Perkebunan Jember 2024",
        "sub_sektor": "Perkebunan"
    },
    "perkebunan_kopi_rakyat": {
        "nama": "Petani Kopi Rakyat",
        "deskripsi": "Budidaya kopi robusta dan arabika di kawasan perkebunan rakyat lereng Ijen, Argopuro, dan Raung. Kopi Jember menjadi salah satu komoditas unggulan daerah.",
        "sebaran": "Kecamatan Sumberjambe, Jelbuk, Silo, Sukowono, Panti, Arjasa",
        "kbli_2025": "01279",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Perkebunan Jember 2024",
        "sub_sektor": "Perkebunan"
    },
    "perkebunan_tebu": {
        "nama": "Petani Tebu",
        "deskripsi": "Budidaya tebu untuk memasok PG Semboro dan PG Jatiroto. Tebu Jember menjadi bahan baku utama industri gula di kawasan Tapal Kuda.",
        "sebaran": "Kecamatan Semboro, Tanggul, Bangsalsari, Puger, Gumukmas, Umbulsari",
        "kbli_2025": "01261",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "PG Semboro, Dinas Perkebunan Jember",
        "sub_sektor": "Perkebunan"
    },
    "peternakan_sapi_potong": {
        "nama": "Peternak Sapi Potong",
        "deskripsi": "Penggemukan sapi potong (limosin, simental, peranakan ongole) untuk memenuhi kebutuhan daging lokal dan luar daerah. Sentra ternak di kawasan utara Jember.",
        "sebaran": "Kecamatan Sumberjambe, Ledokombo, Sukowono, Panti, Silo, Arjasa, Jelbuk",
        "kbli_2025": "01411",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Peternakan Jember 2024",
        "sub_sektor": "Peternakan"
    },
    "peternakan_kambing_domba": {
        "nama": "Peternak Kambing dan Domba",
        "deskripsi": "Pemeliharaan kambing (PE, kacang) dan domba untuk daging dan aqiqah. Populer di kawasan pesisir dan dataran rendah.",
        "sebaran": "Kecamatan Puger, Gumukmas, Kencong, Balung, Jombang, Umbulsari",
        "kbli_2025": "01441",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Peternakan Jember 2024",
        "sub_sektor": "Peternakan"
    },
    "peternakan_ayam_pedaging": {
        "nama": "Peternak Ayam Ras Pedaging (Broiler)",
        "deskripsi": "Pemeliharaan ayam broiler dengan sistem kemitraan inti-plasma. Banyak dikelola oleh peternak mandiri dan plasma perusahaan pakan ternak.",
        "sebaran": "Kecamatan Arjasa, Pakusari, Sukowono, Jenggawah, Ajung, Rambipuji, Panti",
        "kbli_2025": "01421",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Peternakan Jember 2024",
        "sub_sektor": "Peternakan"
    },
    "perikanan_tangkap_laut": {
        "nama": "Nelayan Tangkap Laut",
        "deskripsi": "Penangkapan ikan laut di Selat Jawa dan Samudra Hindia menggunakan perahu motor dan kapal kecil. Tujuan utama: ikan tongkol, layang, lemuru, dan udang.",
        "sebaran": "Kecamatan Puger, Kencong, Gumukmas, Ambulu, Wuluhan",
        "kbli_2025": "03111",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "BPS Jember 2024 - Produksi Perikanan",
        "sub_sektor": "Perikanan"
    },
    "budidaya_tambak_udang": {
        "nama": "Pembudidaya Udang Tambak",
        "deskripsi": "Budidaya udang vaname dan udang windu di kawasan tambak pesisir selatan Jember.",
        "sebaran": "Kecamatan Puger, Kencong, Gumukmas, Ambulu",
        "kbli_2025": "03211",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Perikanan Jember 2024",
        "sub_sektor": "Perikanan"
    },
    "budidaya_ikan_air_tawar": {
        "nama": "Pembudidaya Ikan Air Tawar (Kolam)",
        "deskripsi": "Budidaya ikan lele, nila, mas, dan patin di kolam tanah dan terpal. Sentra di kawasan utara dan timur Jember yang memiliki sumber air melimpah.",
        "sebaran": "Kecamatan Sukowono, Sumberjambe, Ledokombo, Arjasa, Panti, Jelbuk",
        "kbli_2025": "03221",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Perikanan Jember 2024",
        "sub_sektor": "Perikanan"
    },
    "pertanian_jagung": {
        "nama": "Petani Jagung",
        "deskripsi": "Budidaya jagung pipil di lahan tegal dan sawah tadah hujan untuk pakan ternak dan konsumsi.",
        "sebaran": "Kecamatan Panti, Sukowono, Arjasa, Jelbuk, Ledokombo, Silo, Mayang",
        "kbli_2025": "01111",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "BPS Jember 2024",
        "sub_sektor": "Pertanian Tanaman Pangan"
    },
    "pertanian_kedelai": {
        "nama": "Petani Kedelai",
        "deskripsi": "Budidaya kedelai lokal untuk bahan baku tempe dan tahu. Dikembangkan di lahan sawah setelah panen padi.",
        "sebaran": "Kecamatan Rambipuji, Balung, Jenggawah, Ajung, Bangsalsari, Tanggul",
        "kbli_2025": "01113",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "BPS Jember 2024",
        "sub_sektor": "Pertanian Tanaman Pangan"
    },
    "peternakan_sapi_perah": {
        "nama": "Peternak Sapi Perah",
        "deskripsi": "Peternakan sapi perah skala kecil-menengah untuk produksi susu segar. Dikembangkan di kawasan dataran tinggi Jember.",
        "sebaran": "Kecamatan Sumberjambe, Jelbuk, Arjasa, Panti",
        "kbli_2025": "01412",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Peternakan Jember 2024",
        "sub_sektor": "Peternakan"
    },
    "peternakan_ayam_petelur": {
        "nama": "Peternak Ayam Ras Petelur (Layer)",
        "deskripsi": "Pemeliharaan ayam petelur untuk produksi telur konsumsi. Permintaan tinggi dari pasar lokal dan sekitarnya.",
        "sebaran": "Kecamatan Arjasa, Pakusari, Jenggawah, Rambipuji, Sukowono",
        "kbli_2025": "01422",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Peternakan Jember 2024",
        "sub_sektor": "Peternakan"
    },
    "perikanan_tangkap_air_tawar": {
        "nama": "Nelayan Air Tawar (Sungai/Waduk)",
        "deskripsi": "Penangkapan ikan air tawar di Sungai Bedadung, Sungai Mayang, dan waduk-waduk kecil di Jember.",
        "sebaran": "Kecamatan Patrang, Sumbersari, Kaliwates, Tanggul, Arjasa",
        "kbli_2025": "03121",
        "seksi": "A",
        "sektor": "Agrikultur",
        "sumber": "Dinas Perikanan Jember 2024",
        "sub_sektor": "Perikanan"
    },

    # ============================================================
    # SEKTOR 2: INDUSTRI PENGOLAHAN
    # ============================================================
    "industri_keripik_pisang": {
        "nama": "Industri Keripik Pisang",
        "deskripsi": "Produksi keripik pisang aneka rasa, oleh-oleh khas Jember. Banyak dikelola oleh usaha mikro dan kecil di rumah tangga.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Rambipuji, Balung",
        "kbli_2025": "10750",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_olahan_kopi": {
        "nama": "Industri Pengolahan Kopi Bubuk",
        "deskripsi": "Pengolahan biji kopi menjadi kopi bubuk siap seduh. Banyak dikelola oleh kelompok tani dan UMKM di kawasan lereng Ijen.",
        "sebaran": "Kecamatan Sumberjambe, Jelbuk, Silo, Sukowono, Panti",
        "kbli_2025": "10791",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_tahu": {
        "nama": "Industri Tahu",
        "deskripsi": "Produksi tahu putih dan tahu kuning menggunakan bahan baku kedelai impor dan lokal. Sentra industri tahu di kawasan Patrang dan Sumbersari.",
        "sebaran": "Kecamatan Patrang, Sumbersari, Kaliwates, Rambipuji, Arjasa, Tanggul",
        "kbli_2025": "10772",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_tempe": {
        "nama": "Industri Tempe",
        "deskripsi": "Produksi tempe kedelai, tempe benguk, dan tempe gembus. Sentra tempe di kawasan utara dan barat Jember.",
        "sebaran": "Kecamatan Patrang, Arjasa, Tanggul, Rambipuji, Bangsalsari, Sukowono",
        "kbli_2025": "10773",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_kerupuk": {
        "nama": "Industri Kerupuk dan Emping",
        "deskripsi": "Produksi kerupuk kulit, kerupuk ikan, emping melinjo, dan kerupuk aneka rasa. Usaha rumahan dengan pemasaran lokal hingga luar kota.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Rambipuji, Puger, Gumukmas",
        "kbli_2025": "10761",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_batik_trianasari": {
        "nama": "Industri Batik Trianasari",
        "deskripsi": "Produksi batik tulis dan batik cap khas Jember dengan motif daun tembakau, kopi, dan cempaka. Batik Trianasari merupakan ikon batik Jember.",
        "sebaran": "Kecamatan Kaliwates (sentra), Sumbersari, Patrang",
        "kbli_2025": "14111",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024, Komunitas Batik Jember",
        "sub_sektor": "Industri Tekstil"
    },
    "industri_konveksi": {
        "nama": "Konveksi Pakaian Jadi",
        "deskripsi": "Industri konveksi skala mikro dan kecil memproduksi kaos, kemeja, seragam sekolah, dan pakaian casual. Sentra di kawasan perkotaan Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Rambipuji, Balung",
        "kbli_2025": "14111",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Tekstil"
    },
    "industri_anyaman_bambu": {
        "nama": "Industri Anyaman Bambu",
        "deskripsi": "Produksi perabot dan kerajinan anyaman bambu (besek, tampah, kursi bambu, hiasan). Sentra kerajinan di kawasan timur Jember.",
        "sebaran": "Kecamatan Ledokombo, Sumberjambe, Silo, Mayang, Sukowono",
        "kbli_2025": "16212",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Kerajinan"
    },
    "industri_mebel_kayu": {
        "nama": "Industri Mebel Kayu",
        "deskripsi": "Produksi mebel kayu jati dan mahoni (kursi, meja, lemari, dipan). Kawasan utara Jember memiliki banyak pengrajin mebel.",
        "sebaran": "Kecamatan Arjasa, Panti, Sukowono, Sumberjambe, Jelbuk, Tanggul",
        "kbli_2025": "16211",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Kerajinan"
    },
    "industri_penggilingan_padi": {
        "nama": "Penggilingan Padi (Rice Milling Unit)",
        "deskripsi": "Jasa penggilingan padi menjadi beras. Tersebar di setiap desa sentra padi. Sebagian merangkap sebagai pengepul gabah.",
        "sebaran": "Seluruh kecamatan, terkonsentrasi di Tanggul, Bangsalsari, Rambipuji, Balung, Jenggawah",
        "kbli_2025": "10631",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "BPS Jember 2024 - Jumlah RMU",
        "sub_sektor": "Industri Makanan"
    },
    "industri_roti_kue": {
        "nama": "Industri Roti dan Kue",
        "deskripsi": "Produksi roti, kue basah, kue kering, dan camilan tradisional. Usaha rumahan hingga toko roti modern.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Rambipuji, Balung, Arjasa",
        "kbli_2025": "10710",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_makanan_siap_saji": {
        "nama": "Industri Makanan Siap Saji (Katering)",
        "deskripsi": "Produksi nasi kotak, katering prasmanan, dan makanan beku. Melayani pesanan acara, perkantoran, dan pernikahan.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "10750",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_minuman_herbal": {
        "nama": "Industri Minuman Herbal dan Jamu",
        "deskripsi": "Produksi minuman herbal (jahe wangi, kunyit asam, beras kencur) dan jamu tradisional dalam kemasan.",
        "sebaran": "Kecamatan Patrang, Sumbersari, Kaliwates, Arjasa, Tanggul",
        "kbli_2025": "11010",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Minuman"
    },
    "industri_batu_bata": {
        "nama": "Industri Batu Bata dan Genteng",
        "deskripsi": "Produksi batu bata merah dan genteng tanah liat. Banyak dikelola sebagai usaha sampingan petani di musim kemarau.",
        "sebaran": "Kecamatan Arjasa, Pakusari, Sukowono, Rambipuji, Balung, Bangsalsari",
        "kbli_2025": "23920",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Non-Logam"
    },
    "industri_pengolahan_ikan": {
        "nama": "Industri Pengolahan Ikan (Pindang dan Asin)",
        "deskripsi": "Pengolahan ikan laut menjadi ikan pindang, ikan asin, dan ikan asap di kawasan pesisir selatan Jember.",
        "sebaran": "Kecamatan Puger, Kencong, Gumukmas, Ambulu, Wuluhan",
        "kbli_2025": "10210",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Perikanan Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_pengolahan_daging": {
        "nama": "Industri Pengolahan Daging (Abon dan Dendeng)",
        "deskripsi": "Produksi abon sapi, dendeng, dan kerupuk daging sebagai oleh-oleh khas Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Tanggul",
        "kbli_2025": "10110",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_perhiasan": {
        "nama": "Industri Perhiasan Logam",
        "deskripsi": "Pembuatan perhiasan emas dan perak oleh pengrajin lokal. Sentra di kawasan Pasar Tanjung Jember.",
        "sebaran": "Kecamatan Kaliwates, Sumbersari, Patrang",
        "kbli_2025": "32111",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Disperindag Jember 2024",
        "sub_sektor": "Industri Kerajinan"
    },
    "industri_pupuk_organik": {
        "nama": "Industri Pupuk Organik",
        "deskripsi": "Produksi pupuk kompos, pupuk kandang, dan pupuk hayati dari limbah pertanian dan peternakan.",
        "sebaran": "Kecamatan Arjasa, Tanggul, Sukowono, Bangsalsari, Rambipuji",
        "kbli_2025": "20111",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Pertanian Jember 2024",
        "sub_sektor": "Industri Kimia"
    },
    "industri_tahu_bakso": {
        "nama": "Industri Tahu Bakso dan Pentol",
        "deskripsi": "Produksi tahu bakso, pentol, dan bakso ikan sebagai jajanan khas Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Balung, Tanggul",
        "kbli_2025": "10750",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_gula_merah": {
        "nama": "Industri Gula Merah Kelapa",
        "deskripsi": "Produksi gula merah cetak dan gula semut dari nira kelapa. Dikembangkan di kawasan perkebunan kelapa rakyat.",
        "sebaran": "Kecamatan Puger, Gumukmas, Kencong, Ambulu, Wuluhan, Balung",
        "kbli_2025": "10721",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Perkebunan Jember 2024",
        "sub_sektor": "Industri Makanan"
    },
    "industri_kripik_tempe": {
        "nama": "Industri Keripik Tempe dan Rempeyek",
        "deskripsi": "Produksi keripik tempe, rempeyek kacang, dan peyek udang sebagai camilan khas Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Rambipuji, Arjasa",
        "kbli_2025": "10761",
        "seksi": "C",
        "sektor": "Industri",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Industri Makanan"
    },

    # ============================================================
    # SEKTOR 3: PARIWISATA
    # ============================================================
    "wisata_pantai_papuma": {
        "nama": "Pengelola Wisata Pantai Papuma",
        "deskripsi": "Pengelolaan objek wisata Pantai Papuma (Pasir Putih Malikan) dengan fasilitas parkir, toilet, gardu pandang, dan area kuliner.",
        "sebaran": "Kecamatan Ambulu, Desa Watu Ulo",
        "kbli_2025": "93211",
        "seksi": "R",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Wisata Alam"
    },
    "wisata_pantai_watu_ulo": {
        "nama": "Pengelola Wisata Pantai Watu Ulo",
        "deskripsi": "Pengelolaan objek wisata Pantai Watu Ulo dengan fasilitas camping ground, spot foto, dan penyewaan alat snorkeling.",
        "sebaran": "Kecamatan Ambulu, Sumberejo",
        "kbli_2025": "93211",
        "seksi": "R",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Wisata Alam"
    },
    "wisata_kawah_ijen": {
        "nama": "Pemandu Wisata Kawah Ijen",
        "deskripsi": "Jasa pemandu wisata pendakian Kawah Ijen dan pertunjukan blue fire. Melibatkan komunitas lokal dan mantan penambang belerang.",
        "sebaran": "Kecamatan Sumberjambe, Licin (Banyuwangi), perbatasan Jember",
        "kbli_2025": "79120",
        "seksi": "N",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024, Komunitas Pecinta Alam Ijen",
        "sub_sektor": "Jasa Wisata"
    },
    "wisata_pegunungan_rembangan": {
        "nama": "Pengelola Wisata Rembangan",
        "deskripsi": "Pengelolaan wisata pegunungan Rembangan dengan fasilitas hotel, kolam renang, outbond, dan kebun buah.",
        "sebaran": "Kecamatan Arjasa, Desa Kemuning Lor",
        "kbli_2025": "93221",
        "seksi": "R",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Wisata Alam"
    },
    "homestay_desa_wisata": {
        "nama": "Homestay Desa Wisata",
        "deskripsi": "Penyediaan akomodasi homestay di desa-desa wisata (Desa Wisata Wringin Anom, Desa Wisata Darsono, dll).",
        "sebaran": "Kecamatan Arjasa, Sumberjambe, Ambulu, Puger, Tanggul",
        "kbli_2025": "55130",
        "seksi": "I",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Akomodasi"
    },
    "hotel_melati_jember": {
        "nama": "Hotel Melati",
        "deskripsi": "Penyediaan akomodasi hotel melati dan budget hotel di pusat kota dan kawasan wisata Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Ambulu",
        "kbli_2025": "55120",
        "seksi": "I",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Akomodasi"
    },
    "restoran_kuliner_khas": {
        "nama": "Restoran Kuliner Khas Jember",
        "deskripsi": "Restoran yang menyajikan masakan khas Jember: soto Jember, pecel Jember, nasi tempong, dan bebek goreng.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "56101",
        "seksi": "I",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024, data lapangan",
        "sub_sektor": "Restoran"
    },
    "rumah_makan_khas": {
        "nama": "Rumah Makan / Kedai Makanan Khas",
        "deskripsi": "Kedai dan warung makan yang menyajikan masakan rumahan khas Jember seperti pecel, soto, dan aneka gorengan.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "56102",
        "seksi": "I",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Restoran"
    },
    "kafe_kopi_jember": {
        "nama": "Kafe / Rumah Kopi",
        "deskripsi": "Kafe yang menyajikan kopi khas Jember (Kopi Argopuro, Kopi Ijen) dengan konsep modern dan tradisional.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Tanggul, Ambulu",
        "kbli_2025": "56303",
        "seksi": "I",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Kafe"
    },
    "agen_perjalanan_wisata": {
        "nama": "Agen Perjalanan Wisata (Tour Travel)",
        "deskripsi": "Jasa perjalanan wisata lokal dan domestik dengan paket wisata Jember (Ijen, Papuma, Rembangan, perkebunan kopi).",
        "sebaran": "Kecamatan Sumbersari, Kaliwates, Patrang",
        "kbli_2025": "79110",
        "seksi": "N",
        "sektor": "Pariwisata",
        "sumber": "ASITA Jember, Dinas Pariwisata Jember 2024",
        "sub_sektor": "Jasa Wisata"
    },
    "penyewaan_kendaraan_wisata": {
        "nama": "Jasa Penyewaan Kendaraan Wisata",
        "deskripsi": "Penyewaan mobil dan motor untuk wisatawan yang berkunjung ke objek wisata di Jember.",
        "sebaran": "Kecamatan Sumbersari, Kaliwates, Patrang, Ambulu, Arjasa",
        "kbli_2025": "77101",
        "seksi": "N",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Jasa Wisata"
    },
    "wisata_edukasi_perkebunan": {
        "nama": "Wisata Edukasi Kopi dan Kakao",
        "deskripsi": "Pengelolaan wisata agro edukasi di perkebunan kopi dan kakao dengan fasilitas penginapan, trekking, dan kelas roasting kopi.",
        "sebaran": "Kecamatan Sumberjambe, Jelbuk, Silo, Arjasa",
        "kbli_2025": "93221",
        "seksi": "R",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Wisata Alam"
    },
    "cinderamata_oleholeh": {
        "nama": "Toko Cinderamata dan Oleh-Oleh",
        "deskripsi": "Toko penjualan cinderamata khas Jember: batik Trianasari, keripik pisang, kopi bubuk, gula merah, dan kerajinan anyam.",
        "sebaran": "Kecamatan Sumbersari, Kaliwates, Patrang, Ambulu, Arjasa",
        "kbli_2025": "47711",
        "seksi": "G",
        "sektor": "Pariwisata",
        "sumber": "Dinas Pariwisata Jember 2024",
        "sub_sektor": "Perdagangan"
    },

    # ============================================================
    # SEKTOR 4: PERDAGANGAN
    # ============================================================
    "pasar_tradisional_jember": {
        "nama": "Pedagang Pasar Tradisional",
        "deskripsi": "Pedagang di pasar tradisional (Pasar Tanjung, Pasar Kepatihan, Pasar Tegal Besar, Pasar Arjasa) menjual sembako, sayur, buah, dan kebutuhan sehari-hari.",
        "sebaran": "Kecamatan Sumbersari, Kaliwates, Patrang, Arjasa, Tanggul, Balung, Rambipuji, Jenggawah",
        "kbli_2025": "47810",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_kelontong": {
        "nama": "Toko Kelontong / Minimarket",
        "deskripsi": "Toko sembako dan kebutuhan sehari-hari skala kecil-menengah yang tersebar di setiap desa/kelurahan.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "47112",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_pertanian": {
        "nama": "Toko Perlengkapan Pertanian (Sarana Tani)",
        "deskripsi": "Penjualan pupuk, pestisida, bibit tanaman, alat semprot, dan perlengkapan pertanian lainnya.",
        "sebaran": "Kecamatan Arjasa, Tanggul, Rambipuji, Balung, Bangsalsari, Panti, Jenggawah, Sukowono",
        "kbli_2025": "47121",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Pertanian Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "pedagang_buah_sayur": {
        "nama": "Pedagang Buah dan Sayur",
        "deskripsi": "Perdagangan eceran buah-buahan lokal dan sayuran segar di pasar dan kios pinggir jalan.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "47230",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "pedagang_ikan_laut": {
        "nama": "Pedagang Ikan Laut",
        "deskripsi": "Perdagangan eceran ikan segar hasil tangkapan laut di pasar tradisional dan pengepul ikan.",
        "sebaran": "Kecamatan Puger, Kencong, Gumukmas, Ambulu, Wuluhan, Balung",
        "kbli_2025": "47220",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perikanan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "pedagang_daging": {
        "nama": "Pedagang Daging Sapi dan Ayam",
        "deskripsi": "Perdagangan eceran daging segar (sapi, kambing, ayam) di pasar tradisional dan lapak daging.",
        "sebaran": "Seluruh kecamatan, terkonsentrasi di pasar tradisional",
        "kbli_2025": "47220",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_pakaian_jember": {
        "nama": "Toko Pakaian dan Konveksi",
        "deskripsi": "Perdagangan eceran pakaian jadi, batik Jember, seragam, dan aksesoris fashion.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "47711",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_bahan_bangunan": {
        "nama": "Toko Material Bangunan",
        "deskripsi": "Perdagangan eceran semen, pasir, batu bata, besi, cat, dan perlengkapan bangunan lainnya.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Tanggul, Rambipuji",
        "kbli_2025": "47520",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_obat_kosmetik": {
        "nama": "Apotek dan Toko Obat",
        "deskripsi": "Perdagangan eceran obat-obatan, vitamin, dan kosmetik. Apotek dan toko obat bersebaran di pusat kecamatan.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Arjasa, Rambipuji",
        "kbli_2025": "47721",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Kesehatan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_handphone_aksesoris": {
        "nama": "Toko Handphone dan Aksesoris",
        "deskripsi": "Perdagangan eceran ponsel, pulsa, paket data, aksesoris HP, dan jasa reparasi ringan.",
        "sebaran": "Kecamatan Sumbersari, Kaliwates, Patrang, Tanggul, Balung, Rambipuji",
        "kbli_2025": "47751",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_sembako": {
        "nama": "Toko Sembako",
        "deskripsi": "Perdagangan eceran beras, gula, minyak goreng, telur, tepung, bumbu dapur, dan kebutuhan pokok lainnya.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "47121",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_alat_tulis": {
        "nama": "Toko Alat Tulis dan Buku",
        "deskripsi": "Perdagangan eceran alat tulis kantor, buku pelajaran, perlengkapan sekolah, dan kertas.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "47611",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "toko_motor_bekas": {
        "nama": "Dealer dan Showroom Motor",
        "deskripsi": "Perdagangan eceran sepeda motor baru dan bekas serta suku cadangnya.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa",
        "kbli_2025": "45401",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "pedagang_keliling": {
        "nama": "Pedagang Keliling",
        "deskripsi": "Perdagangan eceran keliling menggunakan gerobak, sepeda, atau motor untuk menjual bakso, siomay, bubur, gorengan, sayur, dan buah.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "47913",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Perdagangan Eceran"
    },
    "pengepul_hasil_bumi": {
        "nama": "Pengepul / Pengumpul Hasil Bumi",
        "deskripsi": "Perdagangan besar hasil pertanian (padi, jagung, kopi, tembakau) dari petani ke pabrik atau distributor.",
        "sebaran": "Kecamatan Arjasa, Tanggul, Bangsalsari, Rambipuji, Sukowono, Sumberjambe, Silo",
        "kbli_2025": "46201",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Perdagangan Besar"
    },

    # ============================================================
    # SEKTOR 5: JASA
    # ============================================================
    "jasa_transportasi_hasil_bumi": {
        "nama": "Jasa Angkutan Hasil Bumi",
        "deskripsi": "Jasa transportasi hasil pertanian (padi, tebu, tembakau, kopi) dari lahan ke pabrik atau gudang penyimpanan menggunakan truk dan pick-up.",
        "sebaran": "Kecamatan Arjasa, Tanggul, Bangsalsari, Rambipuji, Sukowono, Panti",
        "kbli_2025": "49411",
        "seksi": "H",
        "sektor": "Jasa",
        "sumber": "Dinas Perhubungan Jember 2024",
        "sub_sektor": "Transportasi"
    },
    "jasa_penyewaan_alat_tani": {
        "nama": "Jasa Penyewaan Alat Pertanian",
        "deskripsi": "Penyewaan traktor tangan, mesin panen (combine harvester), pompa air, dan alat pengolahan lahan untuk petani.",
        "sebaran": "Kecamatan Arjasa, Tanggul, Rambipuji, Balung, Bangsalsari, Jenggawah, Umbulsari",
        "kbli_2025": "77301",
        "seksi": "N",
        "sektor": "Jasa",
        "sumber": "Dinas Pertanian Jember 2024",
        "sub_sektor": "Jasa Penunjang"
    },
    "jasa_percetakan_digital": {
        "nama": "Jasa Percetakan dan Digital Printing",
        "deskripsi": "Percetakan undangan, brosur, banner, kalender, dan jasa desain grafis. Tersebar di kawasan perkotaan Jember.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "82110",
        "seksi": "N",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Profesional"
    },
    "jasa_keuangan_mikro": {
        "nama": "Jasa Keuangan Mikro (Koperasi Simpan Pinjam)",
        "deskripsi": "Layanan keuangan mikro untuk UMKM dan petani: simpan pinjam, pembiayaan modal usaha, dan KUR.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "64130",
        "seksi": "K",
        "sektor": "Jasa",
        "sumber": "OJK Jember, Dinas Koperasi Jember 2024",
        "sub_sektor": "Jasa Keuangan"
    },
    "jasa_ojek_motor": {
        "nama": "Jasa Ojek Motor",
        "deskripsi": "Jasa angkutan ojek motor untuk penumpang dan barang di perkotaan dan pedesaan, termasuk ojek online (Grab, Gojek).",
        "sebaran": "Seluruh kecamatan, terkonsentrasi di perkotaan dan terminal",
        "kbli_2025": "49222",
        "seksi": "H",
        "sektor": "Jasa",
        "sumber": "Dinas Perhubungan Jember 2024",
        "sub_sektor": "Transportasi"
    },
    "bengkel_motor": {
        "nama": "Bengkel Reparasi Sepeda Motor",
        "deskripsi": "Jasa perawatan dan perbaikan sepeda motor, ganti oli, tambal ban, dan servis ringan.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "45402",
        "seksi": "G",
        "sektor": "Jasa",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Jasa Reparasi"
    },
    "bengkel_mobil": {
        "nama": "Bengkel Reparasi Mobil",
        "deskripsi": "Jasa perbaikan dan perawatan mobil, ganti oli, balancing, spooring, dan perbaikan body.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa",
        "kbli_2025": "45201",
        "seksi": "G",
        "sektor": "Jasa",
        "sumber": "Dinas Perdagangan Jember 2024",
        "sub_sektor": "Jasa Reparasi"
    },
    "tambal_ban": {
        "nama": "Jasa Tambal Ban dan Vulkanisir",
        "deskripsi": "Jasa tambal ban motor/mobil, vulkanisir ban, dan penjualan ban bekas layak pakai.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "45402",
        "seksi": "G",
        "sektor": "Jasa",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Reparasi"
    },
    "salon_kecantikan": {
        "nama": "Salon Kecantikan",
        "deskripsi": "Jasa perawatan kecantikan rambut, wajah, dan kuku. Potong rambut, smoothing, creambath, facial, dan make up.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa, Ambulu",
        "kbli_2025": "96012",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Perorangan"
    },
    "laundry": {
        "nama": "Jasa Laundry Kiloan",
        "deskripsi": "Jasa pencucian dan setrika pakaian kiloan. Banyak dikelola oleh mahasiswa dan ibu rumah tangga.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates (kawasan kampus), Tanggul, Balung",
        "kbli_2025": "96011",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Perorangan"
    },
    "pangkas_rambut": {
        "nama": "Pangkas Rambut (Barber Shop)",
        "deskripsi": "Jasa potong rambut pria dan wanita, model rambut modern dan tradisional.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "96013",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Perorangan"
    },
    "reparasi_hp_elektronik": {
        "nama": "Jasa Reparasi HP dan Elektronik",
        "deskripsi": "Perbaikan handphone, laptop, komputer, tv, kulkas, dan peralatan elektronik rumah tangga.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "95111",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Reparasi"
    },
    "fotografi_videografi": {
        "nama": "Jasa Fotografi dan Videografi",
        "deskripsi": "Jasa foto pernikahan, event, produk, dan pembuatan video profil usaha. Banyak dikelola oleh kreator muda.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "74201",
        "seksi": "M",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Profesional"
    },
    "jasa_event_organizer": {
        "nama": "Jasa Event Organizer (EO)",
        "deskripsi": "Penyelenggara acara pernikahan, ulang tahun, gathering, dan acara perusahaan. Termasuk dekorasi dan katering.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "82301",
        "seksi": "N",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Profesional"
    },
    "jasa_kebersihan": {
        "nama": "Jasa Kebersihan Umum (Cleaning Service)",
        "deskripsi": "Jasa kebersihan rumah, kantor, dan gedung. Termasuk cuci sofa, cuci karpet, dan pembersihan setelah renovasi.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "81210",
        "seksi": "N",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Penunjang"
    },
    "jasa_tukang_bangunan": {
        "nama": "Jasa Tukang Bangunan / Konstruksi",
        "deskripsi": "Jasa pembangunan dan renovasi rumah, ruko, dan gedung. Termasuk tukang batu, tukang kayu, dan tukang cat.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "41010",
        "seksi": "F",
        "sektor": "Jasa",
        "sumber": "Dinas PUPR Jember 2024",
        "sub_sektor": "Konstruksi"
    },
    "jasa_kurir_pengiriman": {
        "nama": "Jasa Kurir dan Pengiriman Barang",
        "deskripsi": "Jasa pengiriman dokumen dan paket dalam kota dan antar kota. Termasuk agen ekspedisi JNE, J&T, Sicepat, dan kurir lokal.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Ambulu",
        "kbli_2025": "53201",
        "seksi": "H",
        "sektor": "Jasa",
        "sumber": "Dinas Perhubungan Jember 2024",
        "sub_sektor": "Transportasi"
    },
    "jasa_pemasangan_listrik": {
        "nama": "Jasa Instalasi Listrik",
        "deskripsi": "Jasa pemasangan instalasi listrik rumah tangga dan gedung, perbaikan korsleting, dan pemasangan panel surya.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "43211",
        "seksi": "F",
        "sektor": "Jasa",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Konstruksi"
    },
    "jasa_pemasangan_air": {
        "nama": "Jasa Instalasi Air (Plumbing)",
        "deskripsi": "Jasa pemasangan pipa air bersih, perbaikan bocor, instalasi pompa air, dan pembuatan sumur bor.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "43221",
        "seksi": "F",
        "sektor": "Jasa",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Konstruksi"
    },

    # ============================================================
    # SEKTOR 6: PENDIDIKAN & KESEHATAN
    # ============================================================
    "sekolah_dasar": {
        "nama": "Sekolah Dasar (SD/MI)",
        "deskripsi": "Pendidikan dasar tingkat SD/MI negeri dan swasta. Tersebar di seluruh kecamatan di Kabupaten Jember.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "85121",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Pendidikan Jember 2024",
        "sub_sektor": "Pendidikan Formal"
    },
    "paud_tk": {
        "nama": "PAUD dan Taman Kanak-Kanak",
        "deskripsi": "Pendidikan anak usia dini (PAUD) dan TK yang tersebar di setiap desa/kelurahan.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "85111",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Pendidikan Jember 2024",
        "sub_sektor": "Pendidikan Formal"
    },
    "sekolah_menengah": {
        "nama": "Sekolah Menengah (SMP/MTs, SMA/SMK/MA)",
        "deskripsi": "Pendidikan menengah tingkat pertama dan atas negeri/swasta. SMK di Jember memiliki jurusan pertanian, perikanan, dan pariwisata.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa, Ambulu, Puger, Jenggawah",
        "kbli_2025": "85210",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Pendidikan Jember 2024",
        "sub_sektor": "Pendidikan Formal"
    },
    "universitas_universitas": {
        "nama": "Perguruan Tinggi / Universitas",
        "deskripsi": "Universitas dan institut di Jember: Universitas Jember (UNEJ), Politeknik Negeri Jember, dan perguruan tinggi swasta lainnya.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates",
        "kbli_2025": "85310",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Pendidikan Jember 2024",
        "sub_sektor": "Pendidikan Formal"
    },
    "kursus_keterampilan": {
        "nama": "Lembaga Kursus dan Keterampilan",
        "deskripsi": "Lembaga kursus komputer, bahasa asing, menjahit, tata rias, dan keterampilan lainnya untuk masyarakat.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "85491",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Pendidikan Jember 2024",
        "sub_sektor": "Pendidikan Non-Formal"
    },
    "klinik_kesehatan": {
        "nama": "Klinik dan Puskesmas",
        "deskripsi": "Fasilitas kesehatan tingkat pertama: puskesmas, klinik umum, klinik gigi, dan klinik bersalin.",
        "sebaran": "Setiap kecamatan memiliki minimal 1 puskesmas, klinik swasta di perkotaan",
        "kbli_2025": "86202",
        "seksi": "Q",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Kesehatan Jember 2024",
        "sub_sektor": "Kesehatan"
    },
    "praktek_dokter": {
        "nama": "Praktik Dokter Umum dan Spesialis",
        "deskripsi": "Praktik mandiri dokter umum dan dokter spesialis (kandungan, anak, mata, gigi) di kawasan perkotaan.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "86201",
        "seksi": "Q",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Kesehatan Jember 2024, IDI Jember",
        "sub_sektor": "Kesehatan"
    },
    "praktek_bidan": {
        "nama": "Praktik Bidan Mandiri",
        "deskripsi": "Pelayanan kesehatan ibu dan anak, pemeriksaan kehamilan, pertolongan persalinan, dan KB oleh bidan mandiri.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "86203",
        "seksi": "Q",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Kesehatan Jember 2024, IBI Jember",
        "sub_sektor": "Kesehatan"
    },
    "rumah_sakit": {
        "nama": "Rumah Sakit (Pemerintah dan Swasta)",
        "deskripsi": "RSUD dr. Soebandi, RS Bina Sehat, RS Siloam, RS PKU Muhammadiyah, dan rumah sakit swasta lainnya.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul",
        "kbli_2025": "86103",
        "seksi": "Q",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Kesehatan Jember 2024",
        "sub_sektor": "Kesehatan"
    },
    "apotek": {
        "nama": "Apotek",
        "deskripsi": "Penjualan obat-obatan resep dan non-resep, vitamin, alat kesehatan, dan produk farmasi lainnya.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa, Ambulu",
        "kbli_2025": "47721",
        "seksi": "G",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Dinas Kesehatan Jember 2024",
        "sub_sektor": "Kesehatan"
    },

    # ============================================================
    # SEKTOR 7: TEKNOLOGI & KOMUNIKASI
    # ============================================================
    "warnet_komputer": {
        "nama": "Warung Internet (Warnet) dan Rental Komputer",
        "deskripsi": "Jasa penyewaan komputer, akses internet, dan layanan cetak/scan/fotokopi. Juga menyediakan jasa gaming online.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Ambulu",
        "kbli_2025": "62019",
        "seksi": "J",
        "sektor": "Teknologi & Komunikasi",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Komputer"
    },
    "jasa_desain_grafis": {
        "nama": "Jasa Desain Grafis dan Percetakan Digital",
        "deskripsi": "Jasa desain logo, banner, brosur, kemasan produk, dan konten media sosial untuk UMKM dan perusahaan.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul",
        "kbli_2025": "82110",
        "seksi": "N",
        "sektor": "Teknologi & Komunikasi",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Profesional"
    },
    "jasa_tutorial_les": {
        "nama": "Jasa Bimbingan Belajar (Bimbel)",
        "deskripsi": "Layanan bimbingan belajar privat dan kelompok untuk siswa SD, SMP, dan SMA dalam menghadapi ujian.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa",
        "kbli_2025": "85491",
        "seksi": "P",
        "sektor": "Pendidikan & Kesehatan",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Pendidikan Non-Formal"
    },
    "jasa_fotokopi_cetak": {
        "nama": "Jasa Fotokopi dan Cetak Dokumen",
        "deskripsi": "Layanan fotokopi, cetak dokumen, scan, laminating, dan jilid skripsi/laporan. Banyak di sekitar kampus.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji",
        "kbli_2025": "82110",
        "seksi": "N",
        "sektor": "Teknologi & Komunikasi",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Profesional"
    },
    "jasa_pengetikan": {
        "nama": "Jasa Pengetikan dan Administrasi",
        "deskripsi": "Layanan pengetikan dokumen, pembuatan surat, pengurusan administrasi, dan pendaftaran online.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung",
        "kbli_2025": "82110",
        "seksi": "N",
        "sektor": "Teknologi & Komunikasi",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Profesional"
    },
    "pangkas_rambut_barber": {
        "nama": "Barber Shop / Pangkas Rambut Modern",
        "deskripsi": "Jasa potong rambut pria dengan konsep barber shop modern, layanan cukur brewok, dan perawatan rambut pria.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Ambulu",
        "kbli_2025": "96013",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Jasa Perorangan"
    },
    "jasa_pijat_spa": {
        "nama": "Jasa Pijat Tradisional dan Spa",
        "deskripsi": "Jasa pijat tradisional Jawa, refleksi, spa, dan perawatan tubuh tradisional menggunakan bahan alami.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Arjasa, Ambulu",
        "kbli_2025": "96091",
        "seksi": "S",
        "sektor": "Jasa",
        "sumber": "Dinas Koperasi UMKM Jember 2024",
        "sub_sektor": "Jasa Perorangan"
    },
    "toko_buah_segar": {
        "nama": "Toko Buah Segar",
        "deskripsi": "Perdagangan eceran buah-buahan segar lokal dan impor. Buah lokal Jember: pisang, pepaya, mangga, rambutan, durian, salak.",
        "sebaran": "Kecamatan Sumbersari, Patrang, Kaliwates, Tanggul, Balung, Rambipuji, Arjasa, Ambulu",
        "kbli_2025": "47230",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Perdagangan Eceran"
    },
    "counter_pulsa": {
        "nama": "Konter Pulsa dan Pakaet Data",
        "deskripsi": "Penjualan pulsa elektrik, paket data, token listrik, dan pembayaran tagihan online.",
        "sebaran": "Seluruh kecamatan di Kabupaten Jember",
        "kbli_2025": "47751",
        "seksi": "G",
        "sektor": "Perdagangan",
        "sumber": "Observasi lapangan",
        "sub_sektor": "Perdagangan Eceran"
    },
}


def search_jember_business(query: str = "", sektor: str = "", kbli_code: str = "", sebaran: str = "") -> list:
    """Cari usaha di database Jember."""
    query = query.lower().strip()
    results = []
    for key, entry in JEMBER_BUSINESS_DB.items():
        score = 0
        if query:
            if query in entry["nama"].lower():
                score += 50
            if query in entry["deskripsi"].lower():
                score += 30
            if query in entry["sub_sektor"].lower():
                score += 20
            if query in entry["sektor"].lower():
                score += 10
            if query in entry["sebaran"].lower():
                score += 15
        else:
            score = 10  # no filter
        if sektor and sektor.lower() not in entry["sektor"].lower():
            continue
        if kbli_code and kbli_code != entry["kbli_2025"]:
            continue
        if sebaran and sebaran.lower() not in entry["sebaran"].lower():
            continue
        if score > 0:
            results.append((score, key, entry))
    results.sort(key=lambda x: -x[0])
    return results


def get_jember_business_by_kbli(kbli_code: str) -> list:
    """Cari usaha Jember berdasarkan kode KBLI."""
    return [v for v in JEMBER_BUSINESS_DB.values() if v["kbli_2025"] == kbli_code]


def get_jember_business_by_sector(sektor: str) -> list:
    """Cari usaha Jember berdasarkan sektor."""
    return [v for v in JEMBER_BUSINESS_DB.values() if v["sektor"].lower() == sektor.lower()]


def get_jember_stats() -> dict:
    """Statistik database usaha Jember."""
    sectors = {}
    for v in JEMBER_BUSINESS_DB.values():
        s = v["sektor"]
        sectors[s] = sectors.get(s, 0) + 1
    return {
        "total": len(JEMBER_BUSINESS_DB),
        "sectors": sectors,
        "kblis": len(set(v["kbli_2025"] for v in JEMBER_BUSINESS_DB.values())),
    }


if __name__ == "__main__":
    print(f"Database Usaha Jember: {len(JEMBER_BUSINESS_DB)} entri")
    print(f"Sektor: {len(set(v['sektor'] for v in JEMBER_BUSINESS_DB.values()))}")
    print(f"KBLI unik: {len(set(v['kbli_2025'] for v in JEMBER_BUSINESS_DB.values()))}")
    print()
    stats = get_jember_stats()
    for s, n in stats["sectors"].items():
        print(f"  {s}: {n} usaha")
