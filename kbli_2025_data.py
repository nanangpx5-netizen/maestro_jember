"""
KBLI 2025 Knowledge Base
Sumber: Peraturan BPS No. 7 Tahun 2025, ISIC Rev. 5
21 seksi (A-U), 205 kode KBLI umum diimplementasikan (dari 1.559 total kode resmi)
"""
import re
from functools import lru_cache

KBLI_SECTIONS = {
    "A": {
        "title": "Pertanian, Kehutanan, dan Perikanan",
        "title_en": "Agriculture, Forestry and Fisheries",
        "divisions": ["01", "02", "03"],
        "description": "Mencakup kegiatan pertanian tanaman, peternakan, perburuan, kehutanan, dan perikanan tangkap/budidaya.",
    },
    "B": {
        "title": "Pertambangan dan Penggalian",
        "title_en": "Mining and Quarrying",
        "divisions": ["05", "06", "07", "08", "09"],
        "description": "Mencakup kegiatan pertambangan minyak bumi, gas alam, batubara, bijih logam, mineral, dan penggalian.",
    },
    "C": {
        "title": "Industri Pengolahan",
        "title_en": "Manufacturing",
        "divisions": ["10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33"],
        "description": "Mencakup perubahan bahan baku menjadi produk baru secara fisik atau kimia, termasuk perakitan komponen.",
    },
    "D": {
        "title": "Pengadaan Listrik, Gas, Uap/Air Panas Dan Udara Dingin",
        "title_en": "Electricity, Gas, Steam and Air Conditioning Supply",
        "divisions": ["35"],
        "description": "Mencakup penyediaan tenaga listrik, gas alam, uap/air panas, dan udara dingin.",
    },
    "E": {
        "title": "Penyediaan Air; Pengelolaan Air Limbah, Penanganan Limbah, dan Remediasi",
        "title_en": "Water Supply, Sewerage, Waste Management and Remediation Activities",
        "divisions": ["36", "37", "38", "39"],
        "description": "Mencakup pengadaan air bersih, pengelolaan limbah, dan kegiatan remediasi.",
    },
    "F": {
        "title": "Konstruksi",
        "title_en": "Construction",
        "divisions": ["41", "42", "43"],
        "description": "Mencakup konstruksi gedung, konstruksi sipil, dan konstruksi khusus.",
    },
    "G": {
        "title": "Perdagangan Besar Dan Eceran",
        "title_en": "Wholesale and Retail Trade; Repair of Motor Vehicles and Motorcycles",
        "divisions": ["45", "46", "47"],
        "description": "Mencakup perdagangan besar dan eceran segala jenis barang, serta reparasi kendaraan bermotor.",
    },
    "H": {
        "title": "Transportasi dan Penyimpanan",
        "title_en": "Transportation and Storage",
        "divisions": ["49", "50", "51", "52", "53"],
        "description": "Mencakup transportasi darat, air, udara, pergudangan, dan pos/kurir.",
    },
    "I": {
        "title": "Penyediaan Akomodasi dan Penyediaan Makan Minum",
        "title_en": "Accommodation and Food Service Activities",
        "divisions": ["55", "56"],
        "description": "Mencakup penyediaan akomodasi jangka pendek dan penyediaan makanan/minuman.",
    },
    "J": {
        "title": "Aktivitas Penerbitan, Penyiaran, Produksi dan Distribusi Konten",
        "title_en": "Publishing, Broadcasting, Content Production and Distribution",
        "divisions": ["58", "59", "60", "61", "62", "63"],
        "description": "Mencakup penerbitan, produksi film/video, penyiaran, dan distribusi konten.",
    },
    "K": {
        "title": "Aktivitas Telekomunikasi, Pemrograman Komputer, Konsultansi, Infrastruktur Komputasi, dan Jasa Informasi Lainnya",
        "title_en": "Telecommunications, Computer Programming, Consultancy, Computing Infrastructure and Other Information Service Activities",
        "divisions": ["64", "65", "66"],
        "description": "Mencakup jasa telekomunikasi, pemrograman komputer, konsultasi, dan infrastruktur komputasi.",
    },
    "L": {
        "title": "Aktivitas Keuangan dan Asuransi",
        "title_en": "Financial and Insurance Activities",
        "divisions": ["68"],
        "description": "Mencakup jasa perbankan, asuransi, dan jasa keuangan lainnya.",
    },
    "M": {
        "title": "Real Estat",
        "title_en": "Real Estate Activities",
        "divisions": ["69", "70", "71", "72", "73", "74", "75"],
        "description": "Mencakup jual beli, sewa, dan pengelolaan properti real estat.",
    },
    "N": {
        "title": "Aktivitas Profesional, Ilmiah, dan Teknis",
        "title_en": "Professional, Scientific and Technical Activities",
        "divisions": ["77", "78", "79", "80", "81", "82"],
        "description": "Mencakup jasa hukum, akuntansi, konsultasi, arsitektur, penelitian, dan periklanan.",
    },
    "O": {
        "title": "Aktivitas Administratif dan Penunjang Usaha",
        "title_en": "Administrative and Support Service Activities",
        "divisions": ["84"],
        "description": "Mencakup kegiatan administrasi dan penunjang usaha.",
    },
    "P": {
        "title": "Administrasi Pemerintahan, Pertahanan, dan Jaminan Sosial Wajib",
        "title_en": "Public Administration and Defence; Compulsory Social Security",
        "divisions": ["85"],
        "description": "Mencakup pemerintahan pusat dan daerah, pertahanan, dan jaminan sosial wajib.",
    },
    "Q": {
        "title": "Pendidikan",
        "title_en": "Education",
        "divisions": ["86", "87", "88"],
        "description": "Mencakup pendidikan formal dan nonformal di semua jenjang.",
    },
    "R": {
        "title": "Aktivitas Kesehatan Manusia, dan Aktivitas Sosial",
        "title_en": "Human Health Activities and Social Work Activities",
        "divisions": ["90", "91", "92", "93"],
        "description": "Mencakup jasa kesehatan, rumah sakit, dan kegiatan sosial.",
    },
    "S": {
        "title": "Kesenian, Hiburan, dan Rekreasi",
        "title_en": "Arts, Entertainment and Recreation",
        "divisions": ["94", "95", "96"],
        "description": "Mencakup kegiatan seni, perpustakaan, museum, perjudian, dan olahraga/rekreasi.",
    },
    "T": {
        "title": "Aktivitas Jasa Lainnya",
        "title_en": "Other Service Activities",
        "divisions": ["97", "98"],
        "description": "Mencakup jasa organisasi, reparasi komputer/barang pribadi, dan jasa perorangan lainnya.",
    },
    "U": {
        "title": "Aktivitas Badan Internasional dan Badan Ekstra Internasional Lainnya",
        "title_en": "Activities of Extraterritorial Organizations and Bodies",
        "divisions": ["99"],
        "description": "Mencakup kegiatan badan internasional seperti PBB, kedutaan besar asing, dan organisasi ekstra internasional lainnya.",
    },
}

KBLI_COMMON_CODES = {
    "01111": {
        "judul": "Pertanian Jagung",
        "seksi": "A",
        "deskripsi": "Pertanian jagung termasuk pengolahan lahan, penanaman, pemeliharaan, dan pemanenan.",
    },
    "01113": {
        "judul": "Pertanian Kedelai",
        "seksi": "A",
        "deskripsi": "Pertanian kedelai termasuk pengolahan lahan, penanaman, pemeliharaan, dan pemanenan.",
    },
    "01121": {
        "judul": "Pertanian Padi Hibrida",
        "seksi": "A",
        "deskripsi": "Pertanian padi hibrida termasuk penyemaian, penanaman, pemeliharaan, dan pemanenan.",
    },
    "01122": {
        "judul": "Pertanian Padi Inbrida",
        "seksi": "A",
        "deskripsi": "Pertanian padi inbrida (non-hibrida) termasuk penyemaian, penanaman, dan pemanenan.",
    },
    "01261": {
        "judul": "Perkebunan Tebu",
        "seksi": "A",
        "deskripsi": "Budidaya tanaman tebu untuk produksi gula.",
    },
    "01291": {
        "judul": "Perkebunan Tembakau",
        "seksi": "A",
        "deskripsi": "Budidaya tanaman tembakau termasuk pengeringan daun tembakau.",
    },
    "01411": {
        "judul": "Peternakan Sapi Potong",
        "seksi": "A",
        "deskripsi": "Peternakan sapi untuk produksi daging.",
    },
    "01412": {
        "judul": "Peternakan Sapi Perah",
        "seksi": "A",
        "deskripsi": "Peternakan sapi untuk produksi susu segar.",
    },
    "01421": {
        "judul": "Peternakan Ayam Ras Pedaging",
        "seksi": "A",
        "deskripsi": "Pembesaran ayam ras pedaging (broiler).",
    },
    "01422": {
        "judul": "Peternakan Ayam Ras Petelur",
        "seksi": "A",
        "deskripsi": "Pemeliharaan ayam ras petelur untuk produksi telur konsumsi.",
    },
    "01441": {
        "judul": "Peternakan Kambing dan Domba",
        "seksi": "A",
        "deskripsi": "Peternakan kambing dan domba untuk produksi daging, susu, atau wool.",
    },
    "03111": {
        "judul": "Perikanan Tangkap Laut",
        "seksi": "A",
        "deskripsi": "Penangkapan ikan di laut, termasuk udang, lobster, dan biota laut lainnya.",
    },
    "03121": {
        "judul": "Perikanan Tangkap Air Tawar",
        "seksi": "A",
        "deskripsi": "Penangkapan ikan di sungai, danau, waduk, dan perairan darat lainnya.",
    },
    "03211": {
        "judul": "Budidaya Ikan Laut",
        "seksi": "A",
        "deskripsi": "Budidaya ikan, udang, kerang, dan rumput laut di laut (marikultur).",
    },
    "03221": {
        "judul": "Budidaya Ikan Air Tawar",
        "seksi": "A",
        "deskripsi": "Budidaya ikan di kolam, keramba, jaring apung di air tawar.",
    },
    "05101": {
        "judul": "Pertambangan Batubara",
        "seksi": "B",
        "deskripsi": "Pertambangan dan penggalian batubara, termasuk pengupasan dan pembersihan.",
    },
    "08104": {
        "judul": "Penggalian Batu",
        "seksi": "B",
        "deskripsi": "Penggalian batu gunung, batu kali, batu kapur, dan bahan galian industri.",
    },
    "08991": {
        "judul": "Penggalian Pasir",
        "seksi": "B",
        "deskripsi": "Penggalian pasir, kerikil, dan sirtu untuk bahan bangunan.",
    },
    "10110": {
        "judul": "Industri Pengolahan dan Pengawetan Daging",
        "seksi": "C",
        "deskripsi": "Industri pemotongan hewan, pengolahan dan pengawetan daging.",
    },
    "10210": {
        "judul": "Industri Pengolahan dan Pengawetan Ikan",
        "seksi": "C",
        "deskripsi": "Industri pengolahan dan pengawetan ikan serta biota air lainnya.",
    },
    "10410": {
        "judul": "Industri Minyak Makan",
        "seksi": "C",
        "deskripsi": "Industri minyak makan dari kelapa sawit, kelapa, kedelai, dan lainnya.",
    },
    "10510": {
        "judul": "Industri Susu Olahan",
        "seksi": "C",
        "deskripsi": "Industri pengolahan susu segar menjadi susu olahan, keju, yoghurt.",
    },
    "10531": {
        "judul": "Industri Es Krim",
        "seksi": "C",
        "deskripsi": "Industri es krim dan produk sejenis.",
    },
    "10613": {
        "judul": "Industri Tepung Terigu",
        "seksi": "C",
        "deskripsi": "Industri penggilingan tepung terigu.",
    },
    "10614": {
        "judul": "Industri Tepung Beras dan Tepung Palawija",
        "seksi": "C",
        "deskripsi": "Industri penggilingan tepung beras dan tepung palawija lainnya.",
    },
    "10621": {
        "judul": "Industri Pati Ubi Kayu (Tapioka)",
        "seksi": "C",
        "deskripsi": "Industri pembuatan pati dari ubi kayu (tapioka).",
    },
    "10631": {
        "judul": "Industri Penggilingan Padi dan Penyosohan Beras",
        "seksi": "C",
        "deskripsi": "Industri penggilingan dan pembersihan padi menjadi beras (selep).",
    },
    "10710": {
        "judul": "Industri Roti dan Kue",
        "seksi": "C",
        "deskripsi": "Industri pembuatan roti, kue basah, kue kering, dan produk bakeri lainnya.",
    },
    "10721": {
        "judul": "Industri Gula Pasir",
        "seksi": "C",
        "deskripsi": "Industri pembuatan gula pasir dari tebu.",
    },
    "10731": {
        "judul": "Industri Kakao dan Cokelat",
        "seksi": "C",
        "deskripsi": "Industri pengolahan biji kakao menjadi cokelat.",
    },
    "10740": {
        "judul": "Industri Mie dan Kulit Pangsit",
        "seksi": "C",
        "deskripsi": "Industri pembuatan mie basah, mie kering, bihun, dan kulit pangsit.",
    },
    "10750": {
        "judul": "Industri Makanan dan Masakan Siap Saji",
        "seksi": "C",
        "deskripsi": "Industri makanan siap saji seperti katering, nasi bungkus, lauk siap santap.",
    },
    "10761": {
        "judul": "Industri Kerupuk dan Sejenisnya",
        "seksi": "C",
        "deskripsi": "Industri pembuatan kerupuk, keripik, dan makanan ringan sejenis.",
    },
    "10772": {
        "judul": "Industri Tahu",
        "seksi": "C",
        "deskripsi": "Industri pembuatan tahu dari kedelai.",
    },
    "10773": {
        "judul": "Industri Tempe",
        "seksi": "C",
        "deskripsi": "Industri pembuatan tempe dari kedelai.",
    },
    "10791": {
        "judul": "Industri Kopi Bubuk",
        "seksi": "C",
        "deskripsi": "Industri pengolahan biji kopi menjadi kopi bubuk.",
    },
    "11010": {
        "judul": "Industri Minuman",
        "seksi": "C",
        "deskripsi": "Industri pembuatan minuman ringan, air mineral, dan minuman lainnya.",
    },
    "13111": {
        "judul": "Industri Pemintalan Serat Tekstil",
        "seksi": "C",
        "deskripsi": "Industri pemintalan serat alam dan sintetis menjadi benang.",
    },
    "14111": {
        "judul": "Industri Pakaian Jadi (Konveksi)",
        "seksi": "C",
        "deskripsi": "Industri pembuatan pakaian jadi dari tekstil (konveksi).",
    },
    "14120": {
        "judul": "Industri Alat Pelindung Diri",
        "seksi": "C",
        "deskripsi": "Industri pembuatan pakaian dan alat pelindung diri seperti seragam, rompi anti peluru.",
    },
    "15121": {
        "judul": "Industri Alas Kaki",
        "seksi": "C",
        "deskripsi": "Industri pembuatan sepatu, sandal, dan alas kaki lainnya.",
    },
    "16101": {
        "judul": "Industri Penggergajian Kayu",
        "seksi": "C",
        "deskripsi": "Industri penggergajian kayu untuk bahan bangunan dan mebel.",
    },
    "16211": {
        "judul": "Industri Mebel Kayu",
        "seksi": "C",
        "deskripsi": "Industri pembuatan mebel dan furnitur dari kayu.",
    },
    "16212": {
        "judul": "Industri Mebel Rotan dan Bambu",
        "seksi": "C",
        "deskripsi": "Industri pembuatan mebel dari rotan, bambu, dan bahan sejenis.",
    },
    "20111": {
        "judul": "Industri Pupuk",
        "seksi": "C",
        "deskripsi": "Industri pembuatan pupuk buatan dan pupuk organik.",
    },
    "20211": {
        "judul": "Industri Pestisida",
        "seksi": "C",
        "deskripsi": "Industri pembuatan pestisida, insektisida, herbisida, fungisida.",
    },
    "20231": {
        "judul": "Industri Sabun dan Pembersih",
        "seksi": "C",
        "deskripsi": "Industri pembuatan sabun, deterjen, dan pembersih rumah tangga.",
    },
    "21011": {
        "judul": "Industri Farmasi",
        "seksi": "C",
        "deskripsi": "Industri obat-obatan untuk manusia dan hewan.",
    },
    "21012": {
        "judul": "Industri Obat Tradisional",
        "seksi": "C",
        "deskripsi": "Industri jamu, obat herbal, dan obat tradisional.",
    },
    "22210": {
        "judul": "Industri Plastik",
        "seksi": "C",
        "deskripsi": "Industpembuatan barang plastik untuk pengemasan, konstruksi, dan lainnya.",
    },
    "23920": {
        "judul": "Industri Batu Bata, Genteng, dan Keramik",
        "seksi": "C",
        "deskripsi": "Industri pembuatan batu bata, genteng, dan keramik dari tanah liat.",
    },
    "23940": {
        "judul": "Industri Kapur dan Gips",
        "seksi": "C",
        "deskripsi": "Industri pembuatan kapur dan gips.",
    },
    "24101": {
        "judul": "Industri Besi dan Baja",
        "seksi": "C",
        "deskripsi": "Industri pembuatan besi dan baja dasar.",
    },
    "25111": {
        "judul": "Industri Barang Logam Siap Pasang",
        "seksi": "C",
        "deskripsi": "Industri pembuatan konstruksi logam, pintu, jendela, pagar.",
    },
    "31001": {
        "judul": "Industri Mebel Logam",
        "seksi": "C",
        "deskripsi": "Industri pembuatan mebel dari logam.",
    },
    "32111": {
        "judul": "Industri Perhiasan",
        "seksi": "C",
        "deskripsi": "Industri pembuatan perhiasan dari emas, perak, dan batu mulia.",
    },
    "41010": {
        "judul": "Konstruksi Gedung",
        "seksi": "F",
        "deskripsi": "Konstruksi gedung tempat tinggal dan gedung bukan tempat tinggal.",
    },
    "41020": {
        "judul": "Konstruksi Gedung Perkantoran",
        "seksi": "F",
        "deskripsi": "Konstruksi gedung perkantoran, pusat perbelanjaan, hotel.",
    },
    "42101": {
        "judul": "Konstruksi Jalan Raya",
        "seksi": "F",
        "deskripsi": "Konstruksi jalan raya, jembatan, dan terowongan.",
    },
    "42201": {
        "judul": "Konstruksi Jaringan Irigasi",
        "seksi": "F",
        "deskripsi": "Konstruksi jaringan irigasi, saluran air, dan drainase.",
    },
    "43211": {
        "judul": "Instalasi Listrik",
        "seksi": "F",
        "deskripsi": "Instalasi listrik bangunan, termasuk panel dan penerangan.",
    },
    "43221": {
        "judul": "Instalasi Air (Plumbing)",
        "seksi": "F",
        "deskripsi": "Instalasi air bersih, air kotor, dan sanitasi dalam bangunan.",
    },
    "43301": {
        "judul": "Penyelesaian Akhir Konstruksi",
        "seksi": "F",
        "deskripsi": "Pemasangan lantai, dinding, plafon, pengecatan, dan dekorasi interior.",
    },
    "45101": {
        "judul": "Perdagangan Mobil",
        "seksi": "G",
        "deskripsi": "Perdagangan mobil baru dan bekas.",
    },
    "45201": {
        "judul": "Reparasi Mobil",
        "seksi": "G",
        "deskripsi": "Reparasi dan perawatan kendaraan bermotor (bengkel mobil).",
    },
    "45301": {
        "judul": "Perdagangan Suku Cadang Mobil",
        "seksi": "G",
        "deskripsi": "Perdagangan suku cadang dan aksesoris mobil.",
    },
    "45401": {
        "judul": "Perdagangan Sepeda Motor",
        "seksi": "G",
        "deskripsi": "Perdagangan sepeda motor baru dan bekas.",
    },
    "45402": {
        "judul": "Reparasi dan Perawatan Sepeda Motor",
        "seksi": "G",
        "deskripsi": "Reparasi dan perawatan sepeda motor (bengkel motor).",
    },
    "46100": {
        "judul": "Perdagangan Besar Atas Dasar Balas Jasa",
        "seksi": "G",
        "deskripsi": "Agen, perantara, makelar perdagangan berbagai macam barang.",
    },
    "46201": {
        "judul": "Perdagangan Besar Hasil Pertanian",
        "seksi": "G",
        "deskripsi": "Perdagangan besar padi, palawija, buah, sayur, dan hasil pertanian lainnya.",
    },
    "46310": {
        "judul": "Perdagangan Besar Makanan dan Minuman",
        "seksi": "G",
        "deskripsi": "Perdagangan besar beras, gula, tepung, minyak goreng, dan sembako.",
    },
    "46410": {
        "judul": "Perdagangan Besar Tekstil",
        "seksi": "G",
        "deskripsi": "Perdagangan besar kain, benang, dan barang tekstil.",
    },
    "46493": {
        "judul": "Perdagangan Besar Alat Musik",
        "seksi": "G",
        "deskripsi": "Perdagangan besar alat musik.",
    },
    "46900": {
        "judul": "Perdagangan Besar Berbagai Macam Barang",
        "seksi": "G",
        "deskripsi": "Perdagangan besar berbagai macam barang (general trading).",
    },
    "47111": {
        "judul": "Perdagangan Eceran di Hypermarket",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran berbagai macam barang di hypermarket.",
    },
    "47112": {
        "judul": "Perdagangan Eceran di Minimarket",
        "seksi": "G",
        "deskripsi": "Toko kelontong/minimarket yang menjual kebutuhan sehari-hari.",
    },
    "47121": {
        "judul": "Perdagangan Eceran Sembako",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran beras, gula, minyak, telur, dan sembako lainnya.",
    },
    "47211": {
        "judul": "Perdagangan Eceran Padi dan Palawija",
        "seksi": "G",
        "deskripsi": "Penjualan eceran hasil pertanian seperti beras, jagung, kedelai.",
    },
    "47220": {
        "judul": "Perdagangan Eceran Daging dan Ikan",
        "seksi": "G",
        "deskripsi": "Penjualan eceran daging segar, ikan segar, dan unggas di pasar.",
    },
    "47230": {
        "judul": "Perdagangan Eceran Buah dan Sayur",
        "seksi": "G",
        "deskripsi": "Penjualan eceran buah-buahan dan sayuran segar.",
    },
    "47511": {
        "judul": "Perdagangan Eceran Tekstil",
        "seksi": "G",
        "deskripsi": "Penjualan eceran kain, benang, dan perlengkapan menjahit.",
    },
    "47520": {
        "judul": "Perdagangan Eceran Cat dan Material Bangunan",
        "seksi": "G",
        "deskripsi": "Penjualan eceran cat, semen, besi, kayu, dan material bangunan.",
    },
    "47530": {
        "judul": "Perdagangan Eceran Karpet dan Perlengkapan Rumah",
        "seksi": "G",
        "deskripsi": "Penjualan eceran karpet, permadani, gorden, dan perlengkapan rumah.",
    },
    "47611": {
        "judul": "Perdagangan Eceran Buku dan Alat Tulis",
        "seksi": "G",
        "deskripsi": "Penjualan eceran buku, majalah, alat tulis kantor.",
    },
    "47620": {
        "judul": "Perdagangan Eceran Alat Olahraga",
        "seksi": "G",
        "deskripsi": "Penjualan eceran alat olahraga, pancing, dan perlengkapan rekreasi.",
    },
    "47711": {
        "judul": "Perdagangan Eceran Pakaian",
        "seksi": "G",
        "deskripsi": "Penjualan eceran pakaian jadi, aksesoris, dan perlengkapan busana.",
    },
    "47721": {
        "judul": "Perdagangan Eceran Farmasi",
        "seksi": "G",
        "deskripsi": "Penjualan eceran obat-obatan di apotek dan toko obat.",
    },
    "47730": {
        "judul": "Perdagangan Eceran Kosmetik",
        "seksi": "G",
        "deskripsi": "Penjualan eceran kosmetik, parfum, dan produk kecantikan.",
    },
    "47751": {
        "judul": "Perdagangan Eceran Handphone dan Aksesoris",
        "seksi": "G",
        "deskripsi": "Penjualan eceran telepon seluler, pulsa, dan aksesoris. (konter HP)",
    },
    "47810": {
        "judul": "Perdagangan Eceran Makanan di Pasar",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran makanan dan minuman di kios pasar tradisional.",
    },
    "47820": {
        "judul": "Perdagangan Eceran Tekstil di Pasar",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran tekstil, pakaian, alas kaki di pasar tradisional.",
    },
    "47911": {
        "judul": "Perdagangan Eceran Melalui Media",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran melalui katalog, televisi, radio, dan internet (e-commerce).",
    },
    "47912": {
        "judul": "Perdagangan Eceran Online",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran melalui media elektronik/internet (online shop).",
    },
    "47913": {
        "judul": "Perdagangan Eceran Keliling",
        "seksi": "G",
        "deskripsi": "Perdagangan eceran keliling menggunakan gerobak, sepeda, mobil (pedagang keliling).",
    },
    "49111": {
        "judul": "Angkutan Kereta Api",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dan barang dengan kereta api.",
    },
    "49211": {
        "judul": "Angkutan Bus Antar Kota",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dengan bus antar kota dan antar provinsi.",
    },
    "49221": {
        "judul": "Angkutan Taksi",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dengan taksi, termasuk taksi online.",
    },
    "49222": {
        "judul": "Angkutan Ojek",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dengan sepeda motor (ojek), termasuk ojek online.",
    },
    "49231": {
        "judul": "Angkutan dengan Angkutan Sewa",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dengan kendaraan sewa/travel.",
    },
    "49233": {
        "judul": "Angkutan Darat Lainnya",
        "seksi": "H",
        "deskripsi": "Angkutan penumpang dengan becak, andong, delman.",
    },
    "49411": {
        "judul": "Angkutan Barang Umum",
        "seksi": "H",
        "deskripsi": "Angkutan barang umum dengan truk, pick up, dan kendaraan barang lainnya.",
    },
    "49422": {
        "judul": "Angkutan Khusus",
        "seksi": "H",
        "deskripsi": "Angkutan barang khusus seperti bahan kimia, BBM, dan alat berat.",
    },
    "52101": {
        "judul": "Pergudangan dan Penyimpanan",
        "seksi": "H",
        "deskripsi": "Jasa pergudangan dan penyimpanan barang.",
    },
    "53101": {
        "judul": "Jasa Pos",
        "seksi": "H",
        "deskripsi": "Jasa pos dan kurir tradisional.",
    },
    "53201": {
        "judul": "Jasa Kurir",
        "seksi": "H",
        "deskripsi": "Jasa kurir dan ekspedisi pengiriman barang.",
    },
    "55110": {
        "judul": "Hotel Bintang",
        "seksi": "I",
        "deskripsi": "Penyediaan akomodasi hotel berbintang dengan pelayanan lengkap.",
    },
    "55120": {
        "judul": "Hotel Melati",
        "seksi": "I",
        "deskripsi": "Penyediaan akomodasi hotel non-bintang (melati), losmen, penginapan remaja.",
    },
    "55130": {
        "judul": "Pondok Wisata",
        "seksi": "I",
        "deskripsi": "Penyediaan akomodasi pondok wisata, villa, cottage.",
    },
    "55191": {
        "judul": "Akomodasi Lainnya",
        "seksi": "I",
        "deskripsi": "Penyediaan akomodasi jangka pendek lainnya seperti hostel, guest house.",
    },
    "56101": {
        "judul": "Restoran",
        "seksi": "I",
        "deskripsi": "Restoran dengan pelayanan meja lengkap, termasuk restoran prasmanan.",
    },
    "56102": {
        "judul": "Rumah Makan / Kedai Makanan",
        "seksi": "I",
        "deskripsi": "Warung makan, rumah makan sederhana, depot, kedai makanan siap santap.",
    },
    "56103": {
        "judul": "Kedai Makanan Keliling",
        "seksi": "I",
        "deskripsi": "Pedagang makanan keliling, gerobak, tenda, kaki lima.",
    },
    "56210": {
        "judul": "Jasa Katering",
        "seksi": "I",
        "deskripsi": "Jasa boga/katering untuk pesta, perusahaan, dan institusi.",
    },
    "56301": {
        "judul": "Bar",
        "seksi": "I",
        "deskripsi": "Bar dan pub yang menyajikan minuman beralkohol.",
    },
    "56303": {
        "judul": "Kafe / Rumah Kopi",
        "seksi": "I",
        "deskripsi": "Kafe, kedai kopi (coffee shop), dan rumah minum tidak beralkohol.",
    },
    "58110": {
        "judul": "Penerbitan Buku",
        "seksi": "J",
        "deskripsi": "Penerbitan buku, kamus, ensiklopedia, atlas.",
    },
    "58130": {
        "judul": "Penerbitan Surat Kabar",
        "seksi": "J",
        "deskripsi": "Penerbitan surat kabar, jurnal, majalah, dan tabloid.",
    },
    "59110": {
        "judul": "Produksi Film dan Video",
        "seksi": "J",
        "deskripsi": "Produksi film, video, dan program televisi (rumah produksi).",
    },
    "60101": {
        "judul": "Penyiaran Radio",
        "seksi": "J",
        "deskripsi": "Penyiaran program radio dan siaran audio.",
    },
    "60201": {
        "judul": "Penyiaran Televisi",
        "seksi": "J",
        "deskripsi": "Penyiaran program televisi, termasuk TV kabel dan TV berlangganan.",
    },
    "61101": {
        "judul": "Telekomunikasi",
        "seksi": "J",
        "deskripsi": "Jasa telekomunikasi tetap dan bergerak (seluler).",
    },
    "62011": {
        "judul": "Jasa Teknologi Informasi",
        "seksi": "J",
        "deskripsi": "Jasa konsultasi TI, perangkat lunak, dan implementasi sistem.",
    },
    "62019": {
        "judul": "Jasa Komputer Lainnya",
        "seksi": "J",
        "deskripsi": "Jasa pemrograman komputer, desain web, dan pengembangan aplikasi.",
    },
    "62021": {
        "judul": "Jasa Konsultasi TI",
        "seksi": "J",
        "deskripsi": "Jasa konsultasi bidang teknologi informasi dan manajemen sistem.",
    },
    "63111": {
        "judul": "Jasa Portal Web",
        "seksi": "J",
        "deskripsi": "Portal web, platform digital, dan situs berita online.",
    },
    "63122": {
        "judul": "Platform Digital",
        "seksi": "J",
        "deskripsi": "Platform digital untuk perdagangan, media sosial, dan konten.",
    },
    "64110": {
        "judul": "Bank Sentral",
        "seksi": "K",
        "deskripsi": "Kegiatan bank sentral (Bank Indonesia).",
    },
    "64120": {
        "judul": "Bank Umum",
        "seksi": "K",
        "deskripsi": "Kegiatan perbankan umum, termasuk BPR.",
    },
    "64130": {
        "judul": "Perkreditan Rakyat",
        "seksi": "K",
        "deskripsi": "Kegiatan Bank Perkreditan Rakyat (BPR) dan koperasi simpan pinjam.",
    },
    "64200": {
        "judul": "Perusahaan Holding",
        "seksi": "K",
        "deskripsi": "Kegiatan perusahaan induk (holding company).",
    },
    "65111": {
        "judul": "Asuransi Jiwa",
        "seksi": "K",
        "deskripsi": "Asuransi jiwa dan asuransi kesehatan.",
    },
    "65121": {
        "judul": "Asuransi Non Jiwa",
        "seksi": "K",
        "deskripsi": "Asuransi kerugian, properti, kendaraan, dan asuransi umum.",
    },
    "66121": {
        "judul": "Agen/Pialang Asuransi",
        "seksi": "K",
        "deskripsi": "Agen dan pialang asuransi.",
    },
    "68110": {
        "judul": "Real Estat Milik Sendiri",
        "seksi": "L",
        "deskripsi": "Jual beli properti real estat milik sendiri, termasuk tanah dan bangunan.",
    },
    "68120": {
        "judul": "Sewa Properti",
        "seksi": "L",
        "deskripsi": "Sewa properti real estat milik sendiri atau disewa, termasuk kos-kosan.",
    },
    "68200": {
        "judul": "Jasa Properti",
        "seksi": "L",
        "deskripsi": "Jasa pengelolaan properti dan real estat atas dasar balas jasa.",
    },
    "69101": {
        "judul": "Jasa Hukum",
        "seksi": "M",
        "deskripsi": "Jasa advokat, pengacara, konsultan hukum, dan notaris.",
    },
    "69201": {
        "judul": "Jasa Akuntansi",
        "seksi": "M",
        "deskripsi": "Jasa akuntansi, pembukuan, dan audit.",
    },
    "69202": {
        "judul": "Jasa Pajak",
        "seksi": "M",
        "deskripsi": "Jasa konsultan pajak.",
    },
    "70201": {
        "judul": "Jasa Konsultasi Manajemen",
        "seksi": "M",
        "deskripsi": "Jasa konsultasi bisnis dan manajemen.",
    },
    "71101": {
        "judul": "Jasa Arsitektur",
        "seksi": "M",
        "deskripsi": "Jasa arsitektur dan konsultasi bangunan.",
    },
    "71201": {
        "judul": "Jasa Engineering",
        "seksi": "M",
        "deskripsi": "Jasa teknik dan konsultasi rekayasa (engineering).",
    },
    "72101": {
        "judul": "Penelitian dan Pengembangan",
        "seksi": "M",
        "deskripsi": "Kegiatan litbang ilmu alam, sosial, dan humaniora.",
    },
    "73101": {
        "judul": "Jasa Periklanan",
        "seksi": "M",
        "deskripsi": "Jasa iklan, promosi, dan pemasaran.",
    },
    "74201": {
        "judul": "Jasa Fotografi",
        "seksi": "M",
        "deskripsi": "Jasa fotografi dan videografi.",
    },
    "74901": {
        "judul": "Jasa Profesional Lainnya",
        "seksi": "M",
        "deskripsi": "Jasa penerjemah, desainer grafis, dan jasa profesional lainnya.",
    },
    "77101": {
        "judul": "Jasa Persewaan Kendaraan",
        "seksi": "N",
        "deskripsi": "Persewaan mobil, motor, dan kendaraan tanpa sopir.",
    },
    "77210": {
        "judul": "Persewaan Barang Rekreasi",
        "seksi": "N",
        "deskripsi": "Persewaan alat olahraga, alat pesta, dan barang rekreasi.",
    },
    "77301": {
        "judul": "Persewaan Mesin",
        "seksi": "N",
        "deskripsi": "Persewaan mesin konstruksi, pertanian, dan alat berat.",
    },
    "78101": {
        "judul": "Jasa Penempatan Tenaga Kerja",
        "seksi": "N",
        "deskripsi": "Jasa penempatan tenaga kerja dan rekrutmen.",
    },
    "78200": {
        "judul": "Jasa Tenaga Kerja",
        "seksi": "N",
        "deskripsi": "Jasa penyedia tenaga kerja alih daya (outsourcing).",
    },
    "79110": {
        "judul": "Jasa Agen Perjalanan",
        "seksi": "N",
        "deskripsi": "Jasa biro perjalanan wisata dan travel agent.",
    },
    "79120": {
        "judul": "Jasa Tour Operator",
        "seksi": "N",
        "deskripsi": "Jasa operator tur dan paket wisata.",
    },
    "80100": {
        "judul": "Jasa Keamanan",
        "seksi": "N",
        "deskripsi": "Jasa keamanan dan satpam.",
    },
    "81210": {
        "judul": "Jasa Kebersihan Umum",
        "seksi": "N",
        "deskripsi": "Jasa kebersihan bangunan dan fasilitas umum.",
    },
    "82110": {
        "judul": "Jasa Administrasi Kantor",
        "seksi": "N",
        "deskripsi": "Jasa penunjang administrasi kantor.",
    },
    "82200": {
        "judul": "Jasa Call Center",
        "seksi": "N",
        "deskripsi": "Jasa pusat panggilan (call center).",
    },
    "82301": {
        "judul": "Jasa Penyelenggara Acara",
        "seksi": "N",
        "deskripsi": "Jasa event organizer (EO) dan penyelenggaraan pameran.",
    },
    "84111": {
        "judul": "Pemerintahan Pusat",
        "seksi": "O",
        "deskripsi": "Kegiatan administrasi pemerintahan pusat.",
    },
    "84121": {
        "judul": "Pemerintahan Daerah",
        "seksi": "O",
        "deskripsi": "Kegiatan administrasi pemerintahan provinsi/kabupaten/kota.",
    },
    "85111": {
        "judul": "Pendidikan Taman Kanak-Kanak",
        "seksi": "P",
        "deskripsi": "Pendidikan anak usia dini (PAUD/TK/RA).",
    },
    "85121": {
        "judul": "Pendidikan Dasar",
        "seksi": "P",
        "deskripsi": "Pendidikan dasar SD/MI dan SMP/MTs.",
    },
    "85210": {
        "judul": "Pendidikan Menengah",
        "seksi": "P",
        "deskripsi": "Pendidikan menengah SMA/SMK/MA.",
    },
    "85310": {
        "judul": "Pendidikan Tinggi",
        "seksi": "P",
        "deskripsi": "Pendidikan tinggi akademik dan vokasi (universitas, institut, politeknik).",
    },
    "85410": {
        "judul": "Pendidikan Olahraga",
        "seksi": "P",
        "deskripsi": "Pendidikan olahraga, sanggar tari, dan kursus musik.",
    },
    "85491": {
        "judul": "Pendidikan Keterampilan",
        "seksi": "P",
        "deskripsi": "Kursus keterampilan, LPK, BLK, dan pelatihan kerja.",
    },
    "85493": {
        "judul": "Pendidikan Bahasa Asing",
        "seksi": "P",
        "deskripsi": "Kursus bahasa asing, lembaga bimbingan belajar (bimbel).",
    },
    "86101": {
        "judul": "Rumah Sakit Pemerintah",
        "seksi": "Q",
        "deskripsi": "Rumah sakit umum dan khusus milik pemerintah.",
    },
    "86103": {
        "judul": "Rumah Sakit Swasta",
        "seksi": "Q",
        "deskripsi": "Rumah sakit umum dan khusus milik swasta.",
    },
    "86201": {
        "judul": "Praktik Dokter",
        "seksi": "Q",
        "deskripsi": "Praktik dokter umum, dokter gigi, dan dokter spesialis.",
    },
    "86202": {
        "judul": "Klinik",
        "seksi": "Q",
        "deskripsi": "Klinik kesehatan, puskesmas, dan balai kesehatan.",
    },
    "86203": {
        "judul": "Praktik Bidan",
        "seksi": "Q",
        "deskripsi": "Praktik bidan mandiri dan rumah bersalin.",
    },
    "86901": {
        "judul": "Praktik Tenaga Kesehatan Lain",
        "seksi": "Q",
        "deskripsi": "Praktik perawat, fisioterapis, dan tenaga kesehatan lainnya.",
    },
    "87101": {
        "judul": "Panti Wreda",
        "seksi": "Q",
        "deskripsi": "Panti jompo dan panti sosial lanjut usia.",
    },
    "88911": {
        "judul": "Panti Asuhan",
        "seksi": "Q",
        "deskripsi": "Panti asuhan anak dan panti sosial lainnya.",
    },
    "90011": {
        "judul": "Seni Pertunjukan",
        "seksi": "R",
        "deskripsi": "Seni pertunjukan musik, tari, teater, dan wayang.",
    },
    "91021": {
        "judul": "Museum",
        "seksi": "R",
        "deskripsi": "Kegiatan museum, situs sejarah, dan cagar budaya.",
    },
    "91031": {
        "judul": "Kebun Binatang",
        "seksi": "R",
        "deskripsi": "Kebun binatang, taman safari, dan aquarium.",
    },
    "93111": {
        "judul": "Gedung Olahraga",
        "seksi": "R",
        "deskripsi": "Pengelolaan gedung olahraga, stadion, dan lapangan.",
    },
    "93121": {
        "judul": "Klub Olahraga",
        "seksi": "R",
        "deskripsi": "Klub olahraga, gym, fitness center, dan sanggar bela diri.",
    },
    "93211": {
        "judul": "Taman Hiburan",
        "seksi": "R",
        "deskripsi": "Taman hiburan, tempat rekreasi, dan wahana permainan.",
    },
    "93221": {
        "judul": "Wisata Alam",
        "seksi": "R",
        "deskripsi": "Kegiatan wisata alam dan ekowisata.",
    },
    "94110": {
        "judul": "Organisasi Bisnis",
        "seksi": "S",
        "deskripsi": "Organisasi pengusaha, kamar dagang, dan asosiasi bisnis.",
    },
    "94120": {
        "judul": "Organisasi Profesi",
        "seksi": "S",
        "deskripsi": "Organisasi profesi dan ikatan alumni.",
    },
    "94200": {
        "judul": "Organisasi Buruh",
        "seksi": "S",
        "deskripsi": "Organisasi serikat pekerja/buruh.",
    },
    "94991": {
        "judul": "Organisasi Kemasyarakatan",
        "seksi": "S",
        "deskripsi": "Organisasi keagamaan, sosial, budaya, dan LSM.",
    },
    "95111": {
        "judul": "Reparasi Komputer",
        "seksi": "S",
        "deskripsi": "Reparasi komputer, laptop, dan peralatan TI.",
    },
    "95211": {
        "judul": "Reparasi Elektronik",
        "seksi": "S",
        "deskripsi": "Reparasi TV, lemari es, AC, dan peralatan rumah tangga.",
    },
    "95220": {
        "judul": "Reparasi Alat Rumah Tangga",
        "seksi": "S",
        "deskripsi": "Reparasi sepatu, tas, koper, dan peralatan rumah tangga lainnya.",
    },
    "95230": {
        "judul": "Reparasi Jam dan Perhiasan",
        "seksi": "S",
        "deskripsi": "Reparasi arloji, jam dinding, dan perhiasan.",
    },
    "95241": {
        "judul": "Reparasi Furnitur",
        "seksi": "S",
        "deskripsi": "Reparasi mebel dan furnitur rumah tangga.",
    },
    "96011": {
        "judul": "Laundry",
        "seksi": "S",
        "deskripsi": "Jasa pencucian, dry cleaning, dan binatu.",
    },
    "96012": {
        "judul": "Salon Kecantikan",
        "seksi": "S",
        "deskripsi": "Salon kecantikan, perawatan kulit, dan jasa rias.",
    },
    "96013": {
        "judul": "Pangkas Rambut",
        "seksi": "S",
        "deskripsi": "Jasa potong rambut, barber shop.",
    },
    "96021": {
        "judul": "Jasa Pemakaman",
        "seksi": "S",
        "deskripsi": "Jasa pemakaman dan krematorium.",
    },
    "96091": {
        "judul": "Jasa Pijat dan Spa",
        "seksi": "S",
        "deskripsi": "Jasa pijat tradisional, refleksi, spa, dan wellness.",
    },
    "97001": {
        "judul": "Aktivitas RT sebagai Pemberi Kerja",
        "seksi": "T",
        "deskripsi": "Rumah tangga yang mempekerjakan PRT, sopir, tukang kebun, satpam.",
    },
    "97002": {
        "judul": "Aktivitas RT Mempekerjakan PRT",
        "seksi": "T",
        "deskripsi": "Rumah tangga yang mempekerjakan pembantu rumah tangga.",
    },
    "98111": {
        "judul": "Aktivitas RT Produksi Jasa",
        "seksi": "T",
        "deskripsi": "Rumah tangga yang memproduksi jasa untuk konsumsi sendiri.",
    },
    "35101": {
        "judul": "Ketenagalistrikan",
        "seksi": "D",
        "deskripsi": "Pembangkitan, transmisi, dan distribusi tenaga listrik.",
    },
    "35201": {
        "judul": "Pengadaan Gas",
        "seksi": "D",
        "deskripsi": "Pengadaan dan distribusi gas alam melalui jaringan pipa.",
    },
    "35301": {
        "judul": "Pengadaan Uap dan Udara Dingin",
        "seksi": "D",
        "deskripsi": "Pengadaan uap/air panas dan udara dingin melalui jaringan pipa.",
    },
    "36001": {
        "judul": "Pengadaan Air Bersih",
        "seksi": "E",
        "deskripsi": "Pengadaan, penjernihan, dan distribusi air bersih melalui pipa.",
    },
    "37001": {
        "judul": "Pengelolaan Limbah",
        "seksi": "E",
        "deskripsi": "Pengelolaan limbah padat, cair, dan daur ulang sampah.",
    },
    "38111": {
        "judul": "Pengumpulan Sampah",
        "seksi": "E",
        "deskripsi": "Pengumpulan sampah rumah tangga dan industri untuk dibuang atau didaur ulang.",
    },
    "84111": {
        "judul": "Pemerintahan Pusat",
        "seksi": "O",
        "deskripsi": "Kegiatan administrasi pemerintahan pusat.",
    },
}

KBLI_KEYWORD_MAP = {}
for kode, info in KBLI_COMMON_CODES.items():
    kata_kunci = (
        info["judul"].lower().split()
        + [info["judul"].lower()]
    )
    for kw in kata_kunci:
        if kw not in KBLI_KEYWORD_MAP:
            KBLI_KEYWORD_MAP[kw] = []
        KBLI_KEYWORD_MAP[kw].append(kode)

SECTION_KEYWORDS = {
    "A": ["pertanian", "kebun", "ternak", "tani", "peternak", "perikanan", "nelayan", "ikan", "budidaya", "tanam", "panen", "ladang", "sawah", "hutan", "perkebunan"],
    "B": ["tambang", "galian", "mineral", "batubara", "minyak", "gas", "pertambangan"],
    "C": ["industri", "pabrik", "pengolahan", "produksi", "pembuatan", "manufaktur"],
    "F": ["konstruksi", "bangunan", "pembangun", "kontraktor", "proyek"],
    "G": ["toko", "warung", "jual", "dagang", "eceran", "grosir", "distributor", "agen", "kios"],
    "H": ["angkut", "transport", "kurir", "ekspedisi", "pengiriman", "ojek", "taksi", "travel"],
    "I": ["restoran", "kafe", "kopi", "makan", "minum", "hotel", "penginapan", "katering"],
    "J": ["teknologi", "informasi", "software", "aplikasi", "web", "digital", "media", "penerbit"],
    "K": ["bank", "asuransi", "keuangan", "pinjam", "kredit", "modal"],
    "L": ["properti", "real estat", "rumah", "tanah", "kos"],
    "M": ["konsultan", "hukum", "akuntan", "notaris", "arsitek", "desain", "fotografi"],
    "N": ["sewa", "rental", "travel agent", "keamanan", "cleaning", "outsourcing", "event"],
    "P": ["sekolah", "pendidikan", "kursus", "les", "bimbel", "paud", "pelatihan"],
    "Q": ["dokter", "klinik", "rumah sakit", "bidan", "apotek", "kesehatan"],
    "R": ["hiburan", "wisata", "olahraga", "seni", "budaya", "rekreasi"],
    "S": ["laundry", "salon", "pangkas", "cukur", "reparasi", "service", "pijat", "spa"],
    "D": ["listrik", "gas", "tenaga", "energi", "elektrik", "pembangkit"],
    "E": ["air", "limbah", "daur ulang", "sanitasi", "remediasi", "sampah"],
    "O": ["pemerintah", "pemda", "desa", "kelurahan", "administrasi", "publik"],
    "T": ["rumah tangga", "prt", "sopir pribadi", "pembantu", "asisten rumah"],
    "U": ["internasional", "pbb", "kedutaan", "organisasi asing", "diplomatik"],
}


def get_kbli_by_code(kode: str) -> dict:
    return KBLI_COMMON_CODES.get(kode)


def _build_inverted_index() -> dict:
    """Build inverted index: token → list of (kode, info, keyword_used)."""
    index: dict[str, list] = {}
    for kode, info in KBLI_COMMON_CODES.items():
        judul_lower = info["judul"].lower()
        deskripsi_lower = info["deskripsi"].lower()
        # Index full phrases and individual words from judul
        for phrase in [judul_lower] + judul_lower.split():
            if len(phrase) >= 2:
                index.setdefault(phrase, []).append((kode, info, "judul"))
        # Index individual words from deskripsi
        for word in deskripsi_lower.split():
            if len(word) >= 3:
                index.setdefault(word, []).append((kode, info, "deskripsi"))
        # Index kode itself
        index.setdefault(kode, []).append((kode, info, "kode"))
    return index


@lru_cache(maxsize=1)
def _get_inverted_index() -> dict:
    """Cached inverted index."""
    return _build_inverted_index()


STOP_WORDS = {
    'ke', 'di', 'dan', 'yang', 'atau', 'dari', 'pada', 'untuk',
    'dengan', 'oleh', 'sebagai', 'ini', 'itu', 'akan', 'telah',
    'sudah', 'adalah', 'ialah', 'para', 'saja', 'lagi', 'juga',
    'dalam', 'secara', 'dapat', 'bisa', 'tidak', 'ada', 'dan',
    'serta', 'sejak', 'setelah', 'sampai', 'hingga', 'tentang',
    'antara', 'seperti', 'sebab', 'karena', 'maka', 'yakni',
    'yaitu', 'bahwa', 'saat', 'bila', 'apabila', 'sebelum',
    'sesudah', 'selama', 'semasa', 'demi', 'bagi', 'per',
    'tanpa', 'seluruh', 'sebagian', 'kecuali', 'melainkan',
    'sedangkan', 'adapun', 'mengenai', 'maka', 'pun',
    'si', 'sang', 'para', 'ia', 'dia', 'mereka', 'kami', 'kita',
    'aku', 'kau', 'anda', 'engkau', 'saya', 'waktu', 'saat',
}


def _token_match(query_tokens: set, target: str) -> int:
    """Return number of query tokens found in target as word boundaries."""
    target_lower = target.lower()
    return sum(
        1 for t in query_tokens
        if re.search(r'(?<!\w)' + re.escape(t) + r'(?!\w)', target_lower)
    )


def _prefix_token_match(query_tokens: set, target: str) -> int:
    """Return number of query tokens that are a prefix of any word in target.
    Catches derived forms: 'jualan' -> 'jual', 'penjualan'."""
    target_words = set(re.findall(r'\b\w+\b', target.lower()))
    return sum(
        1 for t in query_tokens
        if any(w.startswith(t) for w in target_words)
    )


# Common Indonesian affixes for stem matching
# Order: longest first to avoid partial matches (e.g., 'pen' before 'pe')
_PREFIXES = ('peng', 'pen', 'mem', 'men', 'meng', 'per', 'ber', 'ter',
             'pe', 'me', 'ke', 'se', 'di')
_SUFFIXES = ('kan', 'an', 'nya', 'i')


def _stem_token_match(query_tokens: set, target: str) -> int:
    """Return number of query tokens whose stem (stripped of affixes) matches
    any word stem in target. Catches: 'jualan' -> 'penjualan' (stem: jual)."""
    def stem(w: str) -> str:
        w = w.lower()
        for p in _PREFIXES:
            if w.startswith(p) and len(w) > len(p) + 1:
                w = w[len(p):]
                break
        for s in _SUFFIXES:
            if w.endswith(s) and len(w) > len(s) + 1:
                w = w[:-len(s)]
                break
        return w

    target_stems = {stem(w) for w in re.findall(r'\b\w+\b', target.lower())}
    return sum(
        1 for t in query_tokens
        if stem(t) in target_stems
    )


# Variant/synonym mapping: query token -> list of alternatives to try
WORD_VARIANTS = {
    'jualan': ['jual', 'berjualan', 'penjualan', 'penjual'],
    'jual': ['jualan', 'berjualan', 'penjualan', 'penjual'],
    'makanan': ['makan', 'pangan'],
    'pangan': ['makanan', 'makan'],
}

# Product-to-category mapping: specific item -> broader category that may appear in KBBI
PRODUCT_SYNONYMS = {
    'pisang': ['buah', 'makanan'],
    'apel': ['buah'],
    'jeruk': ['buah'],
    'mangga': ['buah'],
    'durian': ['buah'],
    'semangka': ['buah'],
    'pepaya': ['buah'],
    'nanas': ['buah'],
    'anggur': ['buah'],
    'salak': ['buah'],
    'rambutan': ['buah'],
    'mengkudu': ['buah'],
    'nangka': ['buah'],
    'singkong': ['makanan', 'pangan'],
    'ubi': ['makanan', 'pangan'],
    'kentang': ['makanan', 'sayur'],
    'wortel': ['sayur'],
    'bayam': ['sayur'],
    'kangkung': ['sayur'],
    'kol': ['sayur'],
    'tomat': ['sayur', 'buah'],
    'cabe': ['sayur', 'bumbu'],
    'cabai': ['sayur', 'bumbu'],
    'bawang': ['bumbu', 'sayur'],
    'jahe': ['bumbu', 'obat'],
    'kunyit': ['bumbu', 'obat'],
    'tempe': ['makanan', 'pangan'],
    'tahu': ['makanan', 'pangan'],
}


@lru_cache(maxsize=128)
def search_kbli_by_keyword(keyword: str) -> list:
    keyword = keyword.lower().strip()
    if not keyword:
        return []
    tokens_raw = set(re.findall(r'\b\w{2,}\b', keyword))
    # Filter stop words
    tokens = {t for t in tokens_raw if t not in STOP_WORDS}
    # If all tokens are stop words, use raw tokens
    if not tokens:
        tokens = tokens_raw
    results: dict[str, tuple] = {}
    index = _get_inverted_index()

    # Exact code match
    if keyword in index:
        for kode, info, _ in index[keyword]:
            results[kode] = (kode, info, 100)
            break

    # Phrase match in judul
    if keyword in index:
        for kode, info, src in index[keyword]:
            if src == "judul" and kode not in results:
                results[kode] = (kode, info, 90)

    # Partial code matching
    if keyword.isdigit():
        for kode in KBLI_COMMON_CODES:
            if kode not in results and kode.startswith(keyword):
                results[kode] = (kode, KBLI_COMMON_CODES[kode], 95)
                break

    # Build expanded token set: original + word variants + product synonyms
    expanded_tokens = set(tokens)
    for t in tokens:
        if t in WORD_VARIANTS:
            expanded_tokens.update(WORD_VARIANTS[t])
        if t in PRODUCT_SYNONYMS:
            expanded_tokens.update(PRODUCT_SYNONYMS[t])

    # Token-level matching via inverted index (with expanded tokens)
    scored = {}
    for token in expanded_tokens:
        if token in index:
            for kode, info, src in index[token]:
                if kode not in results:
                    base = 75 if src == "judul" else 55
                    scored[kode] = max(scored.get(kode, 0), base)

    # Full linear scan with multi-token boost
    for kode, info in KBLI_COMMON_CODES.items():
        if kode in results:
            continue
        judul_lower = info["judul"].lower()
        deskripsi_lower = info["deskripsi"].lower()

        # Direct keyword-in-deskripsi match (keep existing)
        if keyword in deskripsi_lower:
            results[kode] = (kode, info, 60)
            continue
        if not tokens:
            continue

        # Word-boundary token match against judul
        judul_hits = _token_match(tokens, judul_lower)
        # Prefix-match for derived forms (jualan → jual ada di judul)
        judul_prefix = _prefix_token_match(tokens, judul_lower)
        # Stem-match for affixed forms (jualan → penjualan, stem: jual)
        judul_stem = _stem_token_match(tokens, judul_lower)
        # Combined judul score
        judul_combined = max(judul_hits, judul_prefix, judul_stem)

        # Same for deskripsi
        desk_hits = _token_match(tokens, deskripsi_lower)
        desk_prefix = _prefix_token_match(tokens, deskripsi_lower)
        desk_stem = _stem_token_match(tokens, deskripsi_lower)
        desk_combined = max(desk_hits, desk_prefix, desk_stem)

        # Also check expanded tokens (variants) against judul
        expanded_judul = _token_match(expanded_tokens - tokens, judul_lower)
        expanded_desk = _token_match(expanded_tokens - tokens, deskripsi_lower)

        total_hits = judul_combined + desk_combined + expanded_judul + expanded_desk
        if total_hits == 0:
            continue

        # Scoring formula:
        # - Judul match: 40 per hit (more specific)
        # - Deskripsi match: 25 per hit
        # - Expanded/variant match: 15 per hit (less specific but still relevant)
        # - Multi-token boost: 1.5x if 2+ different tokens match
        score = (judul_combined * 40 + desk_combined * 25 +
                 expanded_judul * 15 + expanded_desk * 10)

        # Count distinct original tokens that contributed
        matching_orig = set()
        for t in tokens:
            if re.search(r'(?<!\w)' + re.escape(t) + r'(?!\w)', judul_lower):
                matching_orig.add(t)
            elif re.search(r'(?<!\w)' + re.escape(t) + r'(?!\w)', deskripsi_lower):
                matching_orig.add(t)
            elif any(w.startswith(t) for w in re.findall(r'\b\w+\b', judul_lower + ' ' + deskripsi_lower)):
                matching_orig.add(t)
            elif _stem_token_match({t}, judul_lower + ' ' + deskripsi_lower):
                matching_orig.add(t)
            elif t in PRODUCT_SYNONYMS:
                syns = PRODUCT_SYNONYMS[t]
                if any(re.search(r'(?<!\w)' + re.escape(s) + r'(?!\w)', judul_lower) for s in syns):
                    matching_orig.add(t)
                elif any(re.search(r'(?<!\w)' + re.escape(s) + r'(?!\w)', deskripsi_lower) for s in syns):
                    matching_orig.add(t)
        n_orig = len(matching_orig)
        if n_orig >= 2:
            score = int(score * 1.5)
        if n_orig >= 3:
            score = int(score * 1.3)

        results[kode] = (kode, info, min(score, 98))

    # Gabungkan dengan scored dari inverted index
    for kode, score in scored.items():
        if kode not in results:
            results[kode] = (kode, KBLI_COMMON_CODES[kode], min(score, 85))

    # Re-rank: boost results based on detected business category
    # Higher boost for more specific relevance
    boost_rules = []
    if any(t in tokens for t in ['warung', 'kedai', 'restoran', 'kafe', 'hotel', 'penginapan', 'rumah', 'makan', 'minum']):
        boost_rules.append(('I', 1.4))
    if any(t in tokens for t in ['pabrik', 'konveksi', 'industri', 'produksi', 'penggilingan']):
        boost_rules.append(('C', 1.4))
    if any(t in tokens for t in ['toko', 'jual', 'jualan', 'pedagang', 'kios', 'pasar', 'eceran', 'ecer']):
        boost_rules.append(('G', 1.3))
    if any(t in tokens for t in ['ojek', 'angkutan', 'kurir', 'ekspedisi', 'pengiriman']):
        boost_rules.append(('H', 1.3))
    if any(t in tokens for t in ['sekolah', 'paud', 'kursus', 'bimbel', 'belajar']):
        boost_rules.append(('P', 1.4))
    if any(t in tokens for t in ['dokter', 'klinik', 'bidan', 'puskesmas', 'apotek']):
        boost_rules.append(('Q', 1.4))
    if any(t in tokens for t in ['salon', 'laundry', 'bengkel', 'cukur', 'potong']):
        boost_rules.append(('S', 1.3))
    if any(t in tokens for t in ['tani', 'kebun', 'peternakan', 'nelayan', 'budidaya', 'perkebunan', 'pertanian', 'perikanan']):
        boost_rules.append(('A', 1.3))

    if boost_rules:
        boosted = {}
        for kode, info, score in results.values():
            for seksi, factor in boost_rules:
                if info['seksi'] == seksi:
                    score = int(score * factor)
                    break
            boosted[kode] = (kode, info, min(score, 99))
        results = boosted

    return sorted(results.values(), key=lambda x: (-x[2], x[0]))[:10]


def get_section_info(section_letter: str) -> dict:
    return KBLI_SECTIONS.get(section_letter.upper())


def get_section_by_kbli_code(kode: str) -> str:
    info = KBLI_COMMON_CODES.get(kode)
    if info:
        return info["seksi"]
    if len(kode) >= 2:
        for letter, section in KBLI_SECTIONS.items():
            if kode[:2] in section["divisions"]:
                return letter
    return None
