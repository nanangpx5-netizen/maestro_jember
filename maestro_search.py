import os
import random

import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz

from kbli_2025_data import KBLI_COMMON_CODES, get_kbli_by_code, search_kbli_by_keyword
from kbli_rules import predict_category, detect_usaha_type
from maestro_llm_classifier import classify_business, get_llm_status
from maestro_training import (
    MATERI, QUIZ, SIMULASI, STUDI_KASUS, DUA_DIGIT,
    get_user_progress, mark_module_completed, save_quiz_result,
    save_simulasi_result, get_user_summary,
    get_module, get_quiz_by_module, get_simulasi_by_id, get_studi_kasus_by_id,
)

# ── Referensi Kategori KBLI (21 Seksi A–U) ──
PENJELASAN_KATEGORI = {
    "A": {
        "kode": "A",
        "nama": "Pertanian, Kehutanan, dan Perikanan",
        "definisi": (
            "Kategori A mencakup kegiatan pengolahan tanah tanaman, "
            "peternakan, perkebunan, kehutanan, dan penangkapan "
            "atau pemeliharaan ikan di perairan."
        ),
        "cakupan": [
            "Pertanian Pangan (A011): penanaman padi, jagung, ubi, sayuran",
            "Hortikultura (A012): buah-buahan, bunga, tanaman hias",
            "Perkebunan (A014): kelapa sawit, karet, kopi, kakao, cengkeh",
            "Peternakan (A015): unggas, sapi, kambing, perlelehan",
            "Kehutanan (A02): penanaman, penebangan, jasa kehutanan",
            "Perikanan (A03): penangkapan ikan laut, budidaya ikan",
        ],
        "alasan": (
            "Kode A digunakan untuk aktivitas utama yang menghasilkan "
            "produk pertanian/kehutanan/perikanan dari proses alami. "
            "Berbeda dengan industri pengolahan (C) yang mengubah "
            "bahan baku menjadi produk olahan."
        ),
        "contoh": [
            "Petani padi (01121)",
            "Perkebunan kelapa sawit (01261)",
            "Peternakan ayam (01471)",
            "Penangkapan ikan laut (03111)",
            "Budidaya ikan lele (03211)",
        ],
    },
    "B": {
        "kode": "B",
        "nama": "Pertambangan dan Penggalian",
        "definisi": (
            "Kategori B mencakup kegiatan pengambilan bahan mineral "
            "yang terdapat di dalam kerak bumi, termasuk kegiatan "
            "penggalian batu, pasir, dan tanah liat."
        ),
        "cakupan": [
            "Pertambangan Batu Bara (B05): penggalian batu bara",
            "Pertambangan Minyak & Gas (B06): eksplorasi dan eksploitasi minyak bumi",
            "Pertambangan Logam (B07): emas, tembaga, timah, besi",
            "Pertambangan Non-Logam (B08): batu kapur, granit, marmer",
            "Penggalian (B09): pasir, kerikil, tanah liat, gambut",
        ],
        "alasan": (
            "Kode B digunakan untuk aktivitas pengambilan sumber daya "
            "alam dari kerak bumi. Berbeda dengan konstruksi (F) "
            "yang menggunakan material, atau industri (C) yang "
            "mengolah material tersebut."
        ),
        "contoh": [
            "Tambang batu bara (05100)",
            "Tambang emas (07100)",
            "Penggalian pasir (08101)",
            "Penggalian batu kapur (08103)",
            "Tambang minyak bumi (06100)",
        ],
    },
    "C": {
        "kode": "C",
        "nama": "Industri Pengolahan",
        "definisi": (
            "Kategori C mencakup kegiatan pengolahan bahan mentah "
            "menjadi barang jadi atau setengah jadi. Proses "
            "pengolahan mengubah bentuk, sifat, atau komposisi "
            "bahan baku."
        ),
        "cakupan": [
            "Industri Makanan (C10): pengolahan padi, tepung, makanan olahan",
            "Industri Minuman (C11): pengolahan teh, kopi, minuman ringan",
            "Industri Tekstil (C13): penggilingan benang, tenun, garmen",
            "Industri Kayu (C16): penggergajian kayu, furnitur, kertas",
            "Industri Kimia (C20): pupuk, cat, farmasi, plastik",
            "Industri Logam (C24-C25): logam dasar, barang logam, mesin",
            "Industri Elektronik (C26-C27): komputer, elektronik, alat listrik",
            "Industri Otomotif (C29): kendaraan bermotor, suku cadang",
            "Industri Makanan Olahan (C107): tempe, tahu, keripik",
        ],
        "alasan": (
            "Kode C digunakan karena ada PROSES PENGOLAHAN yang "
            "mengubah bahan baku menjadi produk baru. Berbeda dengan "
            "perdagangan (G) yang hanya menjual kembali tanpa "
            "pengolahan, atau jasa (S) yang tidak menghasilkan barang."
        ),
        "contoh": [
            "Pabrik tempe/tahu (10710)",
            "Pabrik tahu/tempe (10710)",
            "Pabrik garmen (14110)",
            "Penggergajian kayu (16100)",
            "Industri mebel (31091)",
        ],
    },
    "D": {
        "kode": "D",
        "nama": "Penyediaan Listrik, Gas, Uap, dan Udara Dingin",
        "definisi": (
            "Kategori D mencakup kegiatan pembangkitan, transmisi, "
            "dan distribusi energi listrik, gas alam, uap, serta "
            "udara dingin untuk kebutuhan industri dan rumah tangga."
        ),
        "cakupan": [
            "Pembangkitan Listrik (D351): PLTU, PLTA, PLTS, panel surya",
            "Distribusi Listrik (D352): jaringan transmisi dan distribusi",
            "Produksi & Distribusi Gas (D352): gas alam, LPG",
            "Pemrosesan Uap (D353): penyediaan uap dan air panas",
            "Penyediaan Udara Dingin (D353): pendingin sentral, chiller",
        ],
        "alasan": (
            "Kode D digunakan untuk aktivitas utilitas energi. "
            "Berbeda dengan perdagangan (G) yang menjual peralatan "
            "listrik, atau industri (C) yang menggunakan listrik "
            "untuk produksi."
        ),
        "contoh": [
            "PLTU batu bara (35101)",
            "PLTS panel surya (35101)",
            "Distribusi gas LPG (35200)",
            "Penyediaan air dingin (35301)",
        ],
    },
    "E": {
        "kode": "E",
        "nama": "Penyediaan Air, Pengelolaan Limbah dan Daur Ulang",
        "definisi": (
            "Kategori E mencakup kegiatan penyediaan air bersih, "
            "pengelolaan air limbah, pengumpulan limbah, serta "
            "kegiatan daur ulang limbah padat dan cair."
        ),
        "cakupan": [
            "Penyediaan Air (E36): air minum, air bersih, sumur bor",
            "Pengelolaan Air Limbah (E37): instalasi pengolahan air limbah (IPAL)",
            "Pengumpulan Limbah (E381): pengangkutan sampah, limbah B3",
            "Daur Ulang (E383): daur ulang plastik, kertas, logam",
            "Pengelolaan Limbah Non-B3 (E39): TPA, kompos, biogas",
        ],
        "alasan": (
            "Kode E digunakan untuk aktivitas pengelolaan air dan limbah. "
            "Berbeda dengan konstruksi (F) yang membangun instalasi, "
            "atau industri (C) yang mengolah bahan mentah."
        ),
        "contoh": [
            "PDAM (36001)",
            "Pengolahan air limbah (37000)",
            "Pengumpulan sampah (38111)",
            "Daur ulang plastik (38301)",
        ],
    },
    "F": {
        "kode": "F",
        "nama": "Konstruksi",
        "definisi": (
            "Kategori F mencakup kegiatan pembangunan, renovasi, "
            "dan pemeliharaan gedung, jalan, jembatan, dan "
            "infrastruktur lainnya. Termasuk jasa kontraktor "
            "dan sub-kontraktor."
        ),
        "cakupan": [
            "Konstruksi Gedung (F41): pembangunan rumah, gedung perkantoran",
            "Konstruksi Infrastruktur (F42): jalan raya, jembahan, irigasi",
            "Konstruksi Khusus (F43): instalasi listrik, pipa, pendingin udara",
            "Jasa Konstruksi (F432): pemasangan listrik, AC, pipa ledeng",
            "Pekerjaan Bangunan Sipil (F421): bendungan, pelabuhan",
        ],
        "alasan": (
            "Kode F digunakan untuk aktivitas PEMBANGUNAN atau "
            "RENOVASI struktur fisik. Berbeda dengan industri (C) "
            "yang memproduksi barang di pabrik, atau perdagangan (G) "
            "yang menjual bahan bangunan."
        ),
        "contoh": [
            "Kontraktor bangunan (41001)",
            "Pembangunan jalan (42100)",
            "Pemasangan listrik gedung (43210)",
            "Renovasi rumah (41002)",
        ],
    },
    "G": {
        "kode": "G",
        "nama": "Perdagangan Besar dan Eceran",
        "definisi": (
            "Kategori G mencakup seluruh kegiatan perdagangan, "
            "yaitu membeli barang untuk dijual kembali tanpa "
            "mengubah bentuk atau sifat barang tersebut."
        ),
        "cakupan": [
            "Perdagangan Besar (G46): distributor, agen, pedagang besar",
            "Perdagangan Eceran (G47): toko, minimarket, pasar, warung",
            "Perdagangan Online (G4791): e-commerce, marketplace, toko online",
            "Perdagangan Kendaraan Bermotor (G45): dealer mobil, motor",
            "Perdagangan Khusus (G474): alat telekomunikasi, komputer",
        ],
        "alasan": (
            "Kode G digunakan karena aktivitas utama adalah "
            "MEMBELI untuk DIJUAL KEMBALI. Tidak ada proses "
            "produksi/pengolahan. Berbeda dengan industri (C) "
            "yang mengubah bahan baku, atau jasa (S) yang "
            "menjual tenaga/keahlian."
        ),
        "contoh": [
            "Toko kelontong / minimarket (47112)",
            "Toko bangunan (46630)",
            "Dealer mobil (45101)",
            "Pasar grosir (46301)",
            "Toko online / e-commerce (47911)",
        ],
    },
    "H": {
        "kode": "H",
        "nama": "Pengangkutan dan Pergudangan",
        "definisi": (
            "Kategori H mencakup kegiatan pengangkutan penumpang "
            "dan barang melalui darat, laut, udara, serta "
            "kegiatan pergudangan dan ekspedisi."
        ),
        "cakupan": [
            "Angkutan Darat (H49): bus, taksi, ojek online, kurir",
            "Angkutan Laut (H50): kapal barang, feri, pelayaran",
            "Angkutan Udara (H51): pesawat komersial, kargo udara",
            "Pergudangan (H52): gudang penyimpanan, logistik",
            "Ekspedisi (H53): pengiriman paket, kurir, freight forwarder",
            "Pos (H531): layanan pos, pengiriman surat dan paket",
        ],
        "alasan": (
            "Kode H digunakan untuk aktivitas MEMINDAHKAN barang "
            "atau orang dari satu lokasi ke lokasi lain. Berbeda "
            "dengan perdagangan (G) yang menjual barang, atau "
            "jasa (S) yang tidak bergerak."
        ),
        "contoh": [
            "Ojek online (49221)",
            "Ekspedisi pengiriman (53201)",
            "Perusahaan bus (49211)",
            "Gudang penyimpanan (52100)",
        ],
    },
    "I": {
        "kode": "I",
        "nama": "Penyediaan Akomodasi dan Makan Minum",
        "definisi": (
            "Kategori I mencakup kegiatan penyediaan tempat "
            "menginap (akomodasi) serta penyediaan makanan "
            "dan minuman siap saji untuk konsumen."
        ),
        "cakupan": [
            "Hotel (I551): hotel berbintang,losmen, penginapan",
            "Akomodasi Lain (I552): homestay, vila, kos-kosan",
            "Rumah Makan (I5610): restoran, warung makan, kedai",
            "Kafe (I5611): kafe, kedai kopi, coffee shop",
            "Makanan Keliling (I56103): gerobak, pedagang kaki lima",
            "Bar/Kedai Minuman (I5620): bar, pub, kedai minuman",
        ],
        "alasan": (
            "Kode I digunakan untuk aktivitas MENYEDIAAKAN makanan "
            "siap santap atau tempat menginap. Berbeda dengan "
            "perdagangan (G) yang menjual bahan mentah, atau "
            "industri (C) yang mengolah makanan di pabrik."
        ),
        "contoh": [
            "Rumah makan (56102)",
            "Kafe / kedai kopi (56111)",
            "Hotel berbintang (55101)",
            "Warung nasi (56102)",
            "Bubur ayam keliling (56103)",
        ],
    },
    "J": {
        "kode": "J",
        "nama": "Informasi dan Komunikasi",
        "definisi": (
            "Kategori J mencakup kegiatan produksi, distribusi, "
            "dan penyaluran informasi melalui media elektronik, "
            "telekomunikasi, serta layanan teknologi informasi."
        ),
        "cakupan": [
            "Penerbitan (J58): penerbitan buku, koran, majalah",
            "Produksi Film (J59): produksi film, program TV, iklan",
            "Telekomunikasi (J61): telepon seluler, internet, jaringan",
            "TI (J62): pengembangan software, layanan komputer",
            "Informasi Lain (J63): portal web, mesin pencari, konsultan TI",
        ],
        "alasan": (
            "Kode J digunakan untuk aktivitas yang berfokus pada "
            "informasi dan komunikasi digital. Berbeda dengan "
            "industri (C) yang memproduksi perangkat keras, atau "
            "jasa profesional (M) yang tidak berbasis teknologi."
        ),
        "contoh": [
            "Telekomunikasi seluler (61101)",
            "Pengembangan software (62011)",
            "Warnet (63112)",
            "Perusahaan media online (63120)",
        ],
    },
    "K": {
        "kode": "K",
        "nama": "Jasa Keuangan dan Asuransi",
        "definisi": (
            "Kategori K mencakup kegiatan layanan keuangan seperti "
            "perbankan, asuransi, dana pensiun, serta kegiatan "
            "pasar modal dan investasi."
        ),
        "cakupan": [
            "Perbankan (K641): bank umum, bank syariah, BPR",
            "Asuransi (K651): asuransi jiwa, kerugian, kesehatan",
            "Dana Pensiun (K653): pengelolaan dana pensiun",
            "Jasa Keuangan Lain (K649): koperasi simpan pinjam, fintech",
            "Pasar Modal (K661): broker saham, manajer investasi",
        ],
        "alasan": (
            "Kode K digunakan untuk aktivitas KEUANGAN dan "
            "ASURANSI. Berbeda dengan perdagangan (G) yang "
            "menjual barang, atau jasa profesional (M) yang "
            "memberikan konsultasi."
        ),
        "contoh": [
            "Bank umum (64110)",
            "Asuransi jiwa (65110)",
            "Koperasi simpan pinjam (64191)",
            "Perusahaan pembiayaan (64911)",
        ],
    },
    "L": {
        "kode": "L",
        "nama": "Real Estat",
        "definisi": (
            "Kategori L mencakup kegiatan jual beli, sewa menyewa, "
            "dan pengelolaan properti real estat, termasuk "
            "perantara properti dan pengelolaan gedung."
        ),
        "cakupan": [
            "Jual Beli Properti (L681): agen properti, makelar rumah",
            "Sewa Properti (L682): sewa gedung, apartemen, ruko",
            "Pengelolaan Gedung (L683): property management",
            "Agen Properti (L6820): perantara jual beli tanah/rumah",
        ],
        "alasan": (
            "Kode L digunakan untuk aktivitas yang berhubungan "
            "dengan PROPERTI. Berbeda dengan konstruksi (F) yang "
            "membangun, atau perdagangan (G) yang menjual barang."
        ),
        "contoh": [
            "Agen properti (68201)",
            "Sewa apartemen (68202)",
            "Pengelolaan gedung perkantoran (68321)",
            "Perantara jual beli tanah (68101)",
        ],
    },
    "M": {
        "kode": "M",
        "nama": "Jasa Profesional, Ilmiah, dan Teknis",
        "definisi": (
            "Kategori M mencakup kegiatan jasa berbasis keahlian "
            "profesional, ilmiah, dan teknis, termasuk konsultasi "
            "hukum, akuntansi, teknik, dan riset."
        ),
        "cakupan": [
            "Riset & Pengembangan (M72): laboratorium riset, pengembangan IPTEK",
            "Jasa Hukum (M6910): advokat, pengacara, notaris",
            "Akuntansi (M6920): kantor akuntan publik, konsultan pajak",
            "Konsultansi Manajemen (M7020): konsultan bisnis, HR",
            "Konsultansi Teknik (M7110): konsultan sipil, arsitektur",
            "Desain (M7410): desain interior, grafis, produk",
        ],
        "alasan": (
            "Kode M digunakan untuk aktivitas yang MENJUAL "
            "KEAHLIAN dan PENGETAHUAN profesional. Berbeda dengan "
            "jasa lain (S) yang tidak berbasis keahlian khusus, "
            "atau pendidikan (P) yang bersifat mengajar."
        ),
        "contoh": [
            "Kantor pengacara (69101)",
            "Kantor akuntan publik (69201)",
            "Konsultan pajak (69202)",
            "Konsultan manajemen (70201)",
        ],
    },
    "N": {
        "kode": "N",
        "nama": "Jasa Persewaan dan Ketenagakerjaan",
        "definisi": (
            "Kategori N mencakup kegiatan persewaan barang (tanpa "
            "operator) dan penyediaan tenaga kerja / jasa "
            "kepegawaian untuk kebutuhan organisasi lain."
        ),
        "cakupan": [
            "Sewa Mobil (N7711): sewa kendaraan bermotor tanpa sopir",
            "Sewa Alat Berat (N7712): excavator, bulldozer, crane",
            "Sewa Peralatan (N7730): alat pesta, tenda, meja kursi",
            "Penyediaan Tenaga Kerja (N7810): outsourcing, agen tenaga kerja",
            "Pekerjaan Yang Tidak Dikelompokkan (N8299): jasa outsourcing",
        ],
        "alasan": (
            "Kode N digunakan untuk aktivitas SEWA-MENYEWA "
            "barang atau PENYEDIAAN TENAGA KERJA. Berbeda dengan "
            "perdagangan (G) yang menjual barang, atau jasa "
            "profesional (M) yang menjual keahlian."
        ),
        "contoh": [
            "Rental mobil (77111)",
            "Sewa alat berat (77120)",
            "Penyediaan TK outsourcing (78101)",
            "Sewa tenda pesta (77301)",
        ],
    },
    "O": {
        "kode": "O",
        "nama": "Administrasi Pemerintahan, Pertahanan, dan Jaminan Sosial Wajib",
        "definisi": (
            "Kategori O mencakup kegiatan pemerintahan pusat dan "
            "daerah, pertahanan keamanan, serta jaminan sosial "
            "wajib yang dikelola oleh pemerintah."
        ),
        "cakupan": [
            "Pemerintahan Pusat (O8411): kementerian, lembaga negara",
            "Pemerintahan Daerah (O8412): pemprov, pemkab, pemkot",
            "Pertahanan (O8421): TNI, pertahanan nasional",
            "Keamanan (O8422): Polri, keamanan dalam negeri",
            "Jaminan Sosial (O8430): BPJS, program jaminan sosial",
        ],
        "alasan": (
            "Kode O digunakan untuk aktivitas PEMERINTAHAN "
            "dan PERTAHANAN. Bersifat non-komersial. Berbeda "
            "dengan jasa lain (S) yang bersifat komersial."
        ),
        "contoh": [
            "Kantor Bupati (84111)",
            "Kantor Kelurahan (84112)",
            "Kantor Polisi (84221)",
            "BPJS Kesehatan (84301)",
        ],
    },
    "P": {
        "kode": "P",
        "nama": "Pendidikan",
        "definisi": (
            "Kategori P mencakup kegiatan pendidikan formal dan "
            "non-formal, termasuk sekolah, universitas, kursus, "
            "dan lembaga pelatihan."
        ),
        "cakupan": [
            "Pendidikan Anak Usia Dini (P8520): PAUD, TK",
            "Pendidikan Dasar (P8531): SD, SMP",
            "Pendidikan Menengah (P8532): SMA, SMK",
            "Pendidikan Tinggi (P8541): universitas, institut, akademi",
            "Pendidikan Non-Formal (P8549): bimbel, kursus, pelatihan",
            "Pendidikan Keagamaan (P85493): TPQ, madrasah, pesantren",
        ],
        "alasan": (
            "Kode P digunakan untuk aktivitas MENGAJAR dan "
            "MENDIDIK. Berbeda dengan jasa pelatihan (S) yang "
            "bersifat komersial, atau konsultansi (M) yang "
            "tidak berfokus pada pendidikan."
        ),
        "contoh": [
            "Sekolah SD (85321)",
            "Universitas (85411)",
            "Bimbel (85492)",
            "Kursus komputer (85495)",
        ],
    },
    "Q": {
        "kode": "Q",
        "nama": "Kesehatan dan Kegiatan Sosial",
        "definisi": (
            "Kategori Q mencakup kegiatan pelayanan kesehatan "
            "manusia (rumah sakit, klinik, dokter) serta "
            "kegiatan sosial dan bantuan sosial."
        ),
        "cakupan": [
            "Rumah Sakit (Q8610): rumah sakit umum, spesialis",
            "Klinik (Q8620): klinik umum, klinik gigi, klinik kecantikan",
            "Praktik Dokter (Q8621): dokter umum, dokter spesialis",
            "Kegiatan Sosial (Q8810): panti asuhan, panti jompo",
            "Lembaga Donor (Q8890): lembaga amil zakat, yayasan",
        ],
        "alasan": (
            "Kode Q digunakan untuk aktivitas KESEHATAN dan "
            "SOSIAL. Berbeda dengan industri farmasi (C) yang "
            "memproduksi obat, atau jasa kecantikan (S) yang "
            "tidak berfokus pada kesehatan."
        ),
        "contoh": [
            "Rumah sakit (86101)",
            "Klinik kesehatan (86201)",
            "Dokter praktik (86211)",
            "Panti asuhan (88101)",
        ],
    },
    "R": {
        "kode": "R",
        "nama": "Kesenian, Hiburan, dan Rekreasi",
        "definisi": (
            "Kategori R mencakup kegiatan seni pertunjukan, "
            "hiburan, rekreasi, dan aktivitas terkait "
            "kebudayaan dan pariwisata."
        ),
        "cakupan": [
            "Seni Pertunjukan (R9001): teater, tari, musik, konser",
            "Produksi Film (R9002): perfilman, televisi, video",
            "Hiburan (R9311): diskotek, karaoke, club malam",
            "Taman Hiburan (R9321): taman rekreasi, wahana permainan",
            "Olahraga (R9312): stadion, lapangan, arena olahraga",
            "Museum (R9102): museum, galeri seni, pameran",
        ],
        "alasan": (
            "Kode R digunakan untuk aktivitas HIBURAN dan "
            "KESENIAN. Berbeda dengan pendidikan (P) yang "
            "bersifat edukatif, atau kesehatan (Q) yang "
            "berfokus pada pelayanan medis."
        ),
        "contoh": [
            "Studio rekaman (90011)",
            "Karaoke (93211)",
            "Taman rekreasi (93212)",
            "Galeri seni (91021)",
        ],
    },
    "S": {
        "kode": "S",
        "nama": "Jasa lainnya",
        "definisi": (
            "Kategori S mencakup berbagai jenis jasa lain yang "
            "tidak tergolong dalam seksi lain, termasuk jasa "
            "perorangan, kebersihan, perawatan, dan hiburan."
        ),
        "cakupan": [
            "Jasa Organisasi (S9411): organisasi keagamaan, kemasyarakatan",
            "Jasa Perorangan (S9601): salon, potong rambut, laundry",
            "Jasa Rumah Tangga (S9700): PRT, baby sitter, perawat lansia",
            "Jasa Pemakaman (S97001): pemakaman, kremasi",
            "Jasa Kebersihan (S8121): cleaning service, kebersihan gedung",
            "Jasa Security (S8010): satpam, pengamanan",
        ],
        "alasan": (
            "Kode S digunakan sebagai KATEGORI DEFAULT untuk "
            "aktivitas jasa yang tidak masuk kategori lain. "
            "Berbeda dengan jasa profesional (M) yang berbasis "
            "keahlian, atau persewaan (N) yang menyewakan barang."
        ),
        "contoh": [
            "Salon kecantikan (96021)",
            "Laundry kiloan (96010)",
            "Bengkel las (95220)",
            "Pangkas rambut (96021)",
        ],
    },
    "T": {
        "kode": "T",
        "nama": "Aktivitas Rumah Tangga (Tanpa Imbalan)",
        "definisi": (
            "Kategori T mencakup kegiatan rumah tangga yang "
            "dilakukan untuk kepentingan sendiri dan tidak "
            "menghasilkan barang atau jasa untuk dijual."
        ),
        "cakupan": [
            "Pekerja Rumah Tangga (T97001): PRT yang tinggal di rumah majikan",
            "Pekerja Keluarga (T97002): anggota keluarga yang membantu usaha",
            "Pengelolaan Rumah Tangga (T97003): memasak, membersihkan",
        ],
        "alasan": (
            "Kode T digunakan untuk aktivitas RUMAH TANGGA "
            "yang tidak menghasilkan produk untuk dijual. "
            "Berbeda dengan jasa lain (S) yang menyediakan "
            "jasa untuk konsumen."
        ),
        "contoh": [
            "Pembantu rumah tangga (97001)",
            "Baby sitter (97002)",
            "Pekerja rumah tangga (97001)",
        ],
    },
    "U": {
        "kode": "U",
        "nama": "Organisasi Internasional",
        "definisi": (
            "Kategori U mencakup kegiatan organisasi internasional "
            "yang beroperasi di Indonesia, termasuk kantor "
            "perwakilan PBB, bank internasional, dan NGO global."
        ),
        "cakupan": [
            "Perwakilan PBB (U99001): UNDP, WHO, UNESCO, UNICEF",
            "Bank Internasional (U99002): IMF, World Bank",
            "NGO Global (U99003): Greenpeace, Amnesty International",
            "Organisasi Lain (U99009): organisasi internasional lainnya",
        ],
        "alasan": (
            "Kode U digunakan untuk organisasi yang BERASAL "
            "DARI LUAR NEGERI dan beroperasi di Indonesia. "
            "Berbeda dengan pemerintahan (O) yang merupakan "
            "lembaga pemerintah Indonesia."
        ),
        "contoh": [
            "Kantor UNDP (99001)",
            "Kantor WHO (99001)",
            "Kantor World Bank (99002)",
            "Kantor Greenpeace (99003)",
        ],
    },
}


@st.cache_data
def load_kbli_data():
    try:
        from utils import get_kbli_reference
        df = get_kbli_reference()
        if not df.empty:
            df['judul_kbli'] = df['nama_usaha']
            df['deskripsi'] = df['nama_usaha']
            return df
    except Exception:
        pass
    csv_path = os.path.join(os.path.dirname(__file__), 'kbli_reference.csv')
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df['judul_kbli'] = df['nama_usaha']
        df['deskripsi'] = df['nama_usaha']
        return df
    st.warning("File referensi KBLI tidak ditemukan. Gunakan data terbatas.")
    return pd.DataFrame({
        'kode_kbli': ['56102', '56103', '47211', '47112', '56303', '96112'],
        'judul_kbli': [
            'Rumah Makan', 'Kedai Makanan', 'Perdagangan Eceran Padi',
            'Perdagangan Eceran di Minimarket', 'Rumah Minum/Kafe',
            'Aktivitas Pangkas Rambut',
        ],
        'deskripsi': [
            'Usaha penyediaan makanan siap santap di tempat permanen.',
            'Usaha penyediaan makanan siap santap seperti warung tenda.',
            'Penjualan eceran hasil pertanian seperti beras, jagung.',
            'Toko kelontong atau minimarket kebutuhan sehari-hari.',
            'Penyediaan minuman kopi, teh, dan makanan ringan.',
            'Jasa potong rambut, barber shop, dan salon kecantikan.',
        ],
    })


df_kbli_csv = load_kbli_data()

st.set_page_config(page_title="MAESTRO JEMBER", page_icon="\U0001f50d")

if "page" not in st.session_state:
    st.session_state.page = "Pencarian KBLI"

if "user_nama" not in st.session_state:
    st.session_state.user_nama = ""
if "user_nip" not in st.session_state:
    st.session_state.user_nip = ""

def _get_user_id():
    nip = st.session_state.get("user_nip", "").strip()
    return f"streamlit_{nip}" if nip else "streamlit_default"

def _get_user_label():
    nama = st.session_state.get("user_nama", "").strip()
    nip = st.session_state.get("user_nip", "").strip()
    if nama and nip:
        return f"{nama} ({nip})"
    if nama:
        return nama
    if nip:
        return nip
    return "Pengguna Default"

if "quiz_idx" not in st.session_state:
    st.session_state.quiz_idx = 0
    st.session_state.quiz_correct = 0
    st.session_state.quiz_total = 0
    st.session_state.quiz_done = False
    st.session_state.quiz_wrong = []

if "sim_idx" not in st.session_state:
    st.session_state.sim_idx = 0
    st.session_state.sim_feedback = None

if "kasus_idx" not in st.session_state:
    st.session_state.kasus_idx = 0

st.sidebar.markdown("### \U0001f50d MAESTRO JEMBER")
st.sidebar.info(
    "Aplikasi Inovasi Bidang Pengolahan & TI BPS Jember untuk SE2026."
)
st.sidebar.markdown("---")
st.sidebar.markdown("**\U0001f464 Identitas Petugas**")
col1, col2 = st.sidebar.columns(2)
with col1:
    st.text_input("NIP", key="user_nip", placeholder="NIP", label_visibility="collapsed")
with col2:
    st.text_input("Nama", key="user_nama", placeholder="Nama", label_visibility="collapsed")
user_label = _get_user_label()
st.sidebar.caption(f"Login sebagai: **{user_label}**")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Menu",
    ["\U0001f50d Pencarian KBLI", "\U0001f4da Pelatihan KBLI", "\U0001f4ca Progres Saya"],
    index=0 if st.session_state.page == "Pencarian KBLI" else 1,
)
st.session_state.page = page

st.sidebar.markdown("---")
total_sections = len({info["seksi"] for info in KBLI_COMMON_CODES.values()})
st.sidebar.markdown(
    f"**Database:** {len(KBLI_COMMON_CODES)} kode, {total_sections} seksi"
)

# ── Sidebar: Daftar Kategori KBLI ──
with st.sidebar.expander("\U0001f4cb Daftar Kategori KBLI (21 Seksi)", expanded=False):
    for kode, kat in PENJELASAN_KATEGORI.items():
        st.markdown(f"**{kat['kode']} — {kat['nama']}**")
        st.caption(kat['definisi'][:120] + "...")
        st.markdown("---")

if "\U0001f50d Pencarian KBLI" in page:
    st.title("\U0001f50d MAESTRO SEARCH")
    st.subheader("Pencarian Kode KBLI SE2026 Kabupaten Jember")

    tab_cari, tab_jember = st.tabs(["\U0001f50d Cari KBLI", "\U0001f4cb Database Usaha Jember"])

    with tab_cari:
        st.info(
            f"Database KBLI 2025: {len(KBLI_COMMON_CODES)} kode umum "
            f"tersedia + data referensi dari hasil ekstraksi."
        )

        user_input = st.text_input(
            "Masukkan Jenis Usaha (Contoh: jual gorengan, potong rambut):",
        )

        if user_input:
            st.write("---")
            st.info(f"Hasil pencarian untuk: **{user_input}**")

            results_kbli = search_kbli_by_keyword(user_input)
            if results_kbli:
                st.subheader("Hasil dari database KBLI 2025")
                for kode, info, score in results_kbli[:5]:
                    section = info["seksi"]
                    with st.expander(
                        f"KBLI {kode} — {info['judul']} (Skor: {score}%)"
                    ):
                        st.markdown(f"**Seksi:** {section}")
                        kategori = predict_category(info['judul'])
                        st.markdown(f"**Kategori:** {kategori}")
                        st.markdown(f"**Deskripsi:** {info['deskripsi']}")
                        
                        from se2026_categories import classify_skala_usaha, classify_metode_pendataan
                        skala = classify_skala_usaha(kode, section)
                        metode = classify_metode_pendataan(skala)
                        cakupan = "Di Luar Cakupan SE2026" if section in ['P', 'U'] else "Tercakup dalam SE2026"
                        
                        st.markdown(f"**Cakupan SE2026:** {cakupan}")
                        if cakupan == "Tercakup dalam SE2026":
                            st.markdown(f"**Skala Usaha Default:** {skala}")
                            st.markdown(f"**Metode Pendataan:** {metode}")
                            
                        if score >= 80:
                            st.success("Kecocokan Tinggi")

            if df_kbli_csv is not None and len(df_kbli_csv) > 6:
                choices = df_kbli_csv['judul_kbli'] + " " + df_kbli_csv['deskripsi']
                fuzzy_results = process.extract(
                    user_input, choices, scorer=fuzz.WRatio, limit=3
                )
                has_new = False
                for text, score, index in fuzzy_results:
                    if score > 60:
                        row = df_kbli_csv.iloc[index]
                        if not results_kbli or row['kode_kbli'] not in {r[0] for r in results_kbli}:
                            if not has_new:
                                st.subheader("Hasil dari data referensi lapangan")
                                has_new = True
                            with st.expander(
                                f"KBLI {row['kode_kbli']} — {row['judul_kbli']} "
                                f"(Skor: {int(score)}%)"
                            ):
                                st.markdown(f"**Referensi:** {row['deskripsi']}")
                                
                                try:
                                    from kbli_2025_data import get_kbli_by_code
                                    from se2026_categories import classify_skala_usaha, classify_metode_pendataan
                                    info = get_kbli_by_code(row['kode_kbli'])
                                    seksi = info['seksi'] if info else ''
                                    if seksi:
                                        skala = classify_skala_usaha(row['kode_kbli'], seksi)
                                        metode = classify_metode_pendataan(skala)
                                        cakupan = "Di Luar Cakupan SE2026" if seksi in ['P', 'U'] else "Tercakup dalam SE2026"
                                        st.markdown(f"**Cakupan SE2026:** {cakupan}")
                                        if cakupan == "Tercakup dalam SE2026":
                                            st.markdown(f"**Skala Usaha Default:** {skala}")
                                            st.markdown(f"**Metode Pendataan:** {metode}")
                                except Exception:
                                    pass
                                    
                                if score > 80:
                                    st.success("Rekomendasi Utama")

            if not results_kbli:
                st.warning(
                    "Tidak ditemukan kecocokan spesifik. "
                    "Coba gunakan kata kunci lebih pendek atau berbeda."
                )

            # ── Analisis Mendalam (Rule-Based + LLM) ──
            st.markdown("---")
            st.subheader("Analisis Mendalam")

            # Rule-based analysis - selalu dijalankan (murah, tanpa API)
            rule_result = detect_usaha_type(user_input) if detect_usaha_type else {"jenis": "Tidak Teridentifikasi", "confidence": 0, "bukti": []}
            predicted_category = predict_category(user_input) if predict_category else ""

            # Status LLM
            llm_status = get_llm_status()
            if llm_status["enabled"]:
                st.success(f"LLM siap: {llm_status['model']}")
            else:
                st.info("LLM belum dikonfigurasi. Set env `LLM_API_KEY` untuk mengaktifkan analisis AI.")

            # Metrik rule-based
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Jenis Usaha (Rule)", rule_result.get("jenis", "?"))
            with col2:
                st.metric("Confidence", f"{rule_result.get('confidence', 0)}%")
            with col3:
                st.metric("Kategori", predicted_category)

            # Bukti rule-based
            if rule_result.get("bukti"):
                with st.expander("Bukti Rule-Based"):
                    for b in rule_result["bukti"]:
                        st.markdown(f"- {b}")

            # Tombol Analisis LLM (hanya jika user ingin)
            kol1, kol2 = st.columns([1, 3])
            with kol1:
                run_llm = st.button("Analisis dengan AI", type="primary", key="btn_llm_analysis")

            # Inisialisasi session state untuk hasil LLM
            if "llm_analysis_result" not in st.session_state:
                st.session_state.llm_analysis_result = None

            # Reset hasil LLM jika input berubah
            last_input_key = f"last_input_{st.session_state.get('active_tab', '')}"
            if last_input_key not in st.session_state:
                st.session_state[last_input_key] = ""
            if st.session_state[last_input_key] != user_input:
                st.session_state.llm_analysis_result = None
                st.session_state[last_input_key] = user_input

            if run_llm and llm_status["enabled"]:
                with st.spinner("Menganalisis dengan AI..."):
                    analysis = classify_business(user_input)
                    st.session_state.llm_analysis_result = analysis
                    st.rerun()

            # Tampilkan hasil LLM jika ada
            if st.session_state.llm_analysis_result:
                analysis = st.session_state.llm_analysis_result
                with st.container(border=True):
                    st.markdown("### Hasil Analisis AI")
                    c1, c2, c3 = st.columns(3)
                    with c1:
                        st.metric("Jenis Usaha (AI)", analysis.get("jenis", "?"))
                    with c2:
                        st.metric("Confidence AI", f"{analysis.get('confidence', 0)}%")
                    with c3:
                        st.metric("Sumber", analysis.get("source", "?"))

                    if analysis.get("alasan"):
                        st.info(f"**Analisis:** {analysis['alasan']}")

                    if analysis.get("llm_result"):
                        llm = analysis["llm_result"]
                        with st.expander("Detail Analisis LLM", expanded=True):
                            st.markdown(f"**Jenis:** {llm.get('jenis', '?')}")
                            st.markdown(f"**Kode KBLI:** {llm.get('kode', '?')}")
                            st.markdown(f"**Judul:** {llm.get('judul', '?')}")
                            st.markdown(f"**Confidence:** {llm.get('confidence', '?')}%")
                            st.markdown(f"**Alasan:** {llm.get('alasan', '?')}")
                            if llm.get("rekomendasi"):
                                st.markdown(f"**Rekomendasi:** {', '.join(llm['rekomendasi'])}")

                    # Rekomendasi kode KBLI
                    if analysis.get("rekomendasi"):
                        st.markdown("### Rekomendasi Kode KBLI")
                        for kode in analysis["rekomendasi"][:5]:
                            info = get_kbli_by_code(kode)
                            if info:
                                st.markdown(
                                    f"- **{kode}** — {info['judul']} "
                                    f"(Seksi {info['seksi']})"
                                )

                # Input tidak lengkap — saran perbaikan
                if analysis.get("confidence", 0) < 50:
                    st.warning(
                        "Prediksi confidence rendah. Coba tambahkan detail:\n"
                        "- **Apa yang dijual/diproduksi?** (misal: pisang goreng, nasi goreng)\n"
                        "- **Bagaimana cara membuatnya?** (olah sendiri / beli jadi)\n"
                        "- **Di mana lokasi usaha?** (warung, toko, online)"
                    )

    with tab_jember:
        st.subheader("\U0001f4cb Database Usaha Jember")
        from jember_business_db import (
            search_jember_business, get_jember_business_by_sector,
            get_jember_stats
        )
        stats = get_jember_stats()
        semua_usaha = search_jember_business()
        sectors = sorted(stats["sectors"].keys())
        st.info(f"Database berisi **{stats['total']}** usaha lokal Kabupaten Jember, tersebar di **{len(sectors)}** sektor ekonomi.")
        
        # Reference KBLI untuk lookup judul
        from kbli_2025_data import get_kbli_by_code
        
        def _format_usaha(entry):
            kbli = get_kbli_by_code(entry["kbli_2025"])
            kode = entry["kbli_2025"]
            judul = kbli['judul'] if kbli else ""
            return kode, judul
        
        cari_usaha = st.text_input("Cari usaha di Jember:", placeholder="Contoh: nasi, konter, salon, ternak")
        
        tab_semua, tab_sektor, tab_sebaran = st.tabs(["Semua Usaha", "Berdasarkan Sektor", "Berdasarkan Sebaran"])
        
        with tab_semua:
            if cari_usaha:
                results = search_jember_business(query=cari_usaha)
                if results:
                    st.success(f"Ditemukan {len(results)} usaha")
                    for score, key, entry in results:
                        kode, judul = _format_usaha(entry)
                        with st.expander(f"{entry['nama']} — {kode} {judul}"):
                            st.markdown(f"**Sektor:** {entry['sektor']}")
                            st.markdown(f"**Sub-sektor:** {entry['sub_sektor']}")
                            st.markdown(f"**Sebaran:** {entry['sebaran']}")
                            st.markdown(f"**Deskripsi:** {entry['deskripsi']}")
                            st.markdown(f"**KBLI:** {kode} — {judul}")
                            st.caption(f"Sumber: {entry['sumber']}")
                else:
                    st.warning("Tidak ditemukan usaha dengan kata kunci tersebut.")
            else:
                st.success(f"Total {len(semua_usaha)} usaha")
                for score, key, entry in semua_usaha:
                    kode, judul = _format_usaha(entry)
                    with st.expander(f"{entry['nama']} — {kode} {judul}"):
                        st.markdown(f"**Sektor:** {entry['sektor']}")
                        st.markdown(f"**Sub-sektor:** {entry['sub_sektor']}")
                        st.markdown(f"**Sebaran:** {entry['sebaran']}")
                        st.markdown(f"**Deskripsi:** {entry['deskripsi']}")
                        st.markdown(f"**KBLI:** {kode} — {judul}")
                        st.caption(f"Sumber: {entry['sumber']}")
        
        with tab_sektor:
            sektor_terpilih = st.selectbox("Pilih Sektor", sectors)
            if sektor_terpilih:
                sektor_b = get_jember_business_by_sector(sektor_terpilih)
                st.success(f"{len(sektor_b)} usaha di sektor {sektor_terpilih}")
                for entry in sektor_b:
                    kode, judul = _format_usaha(entry)
                    with st.expander(f"{entry['nama']} — {kode} {judul}"):
                        st.markdown(f"**Sub-sektor:** {entry['sub_sektor']}")
                        st.markdown(f"**Sebaran:** {entry['sebaran']}")
                        st.markdown(f"**Deskripsi:** {entry['deskripsi']}")
                        st.markdown(f"**KBLI:** {kode} — {judul}")
                        st.caption(f"Sumber: {entry['sumber']}")
        
        with tab_sebaran:
            all_sebaran = sorted(set(entry['sebaran'] for _, _, entry in semua_usaha))
            sebaran_terpilih = st.selectbox("Pilih Sebaran", all_sebaran)
            if sebaran_terpilih:
                sebaran_b = search_jember_business(sebaran=sebaran_terpilih)
                st.success(f"{len(sebaran_b)} usaha dengan sebaran {sebaran_terpilih}")
                for score, key, entry in sebaran_b:
                    kode, judul = _format_usaha(entry)
                    with st.expander(f"{entry['nama']} — {kode} {judul}"):
                        st.markdown(f"**Sektor:** {entry['sektor']}")
                        st.markdown(f"**Sub-sektor:** {entry['sub_sektor']}")
                        st.markdown(f"**Deskripsi:** {entry['deskripsi']}")
                        st.markdown(f"**KBLI:** {kode} — {judul}")
                        st.caption(f"Sumber: {entry['sumber']}")

elif "\U0001f4da Pelatihan KBLI" in page:
    st.title("\U0001f4da Pelatihan KBLI 2025")
    st.markdown(
        "Tingkatkan kemampuan Anda dalam menentukan kode KBLI 2025 "
        "melalui materi, kuis, simulasi, dan studi kasus."
    )

    tab_materi, tab_kuis, tab_simulasi, tab_kasus = st.tabs(
        ["\U0001f4d6 Materi", "\u270d\ufe0f Kuis", "\U0001f3af Simulasi", "\U0001f4f0 Studi Kasus"]
    )

    with tab_materi:
        st.subheader("Materi Pembelajaran")
        mod_ids = [m["id"] for m in MATERI]
        selected_mod = st.selectbox(
            "Pilih modul:", mod_ids,
            format_func=lambda x: f"Modul {x}: {get_module(x)['judul']}"
        )
        mod = get_module(selected_mod)
        if mod:
            st.markdown(f"### {mod['judul']}")
            st.markdown(mod["konten"])
            if st.button(f"Tandai Modul {selected_mod} Selesai"):
                mark_module_completed(_get_user_id(), selected_mod)
                st.success(f"Modul {selected_mod} selesai!")
                st.rerun()

    with tab_kuis:
        st.subheader("Kuis Pemahaman")
        mod_filter = st.selectbox(
            "Filter modul:", ["Semua"] + [str(m["id"]) for m in MATERI],
            format_func=lambda x: "Semua Modul" if x == "Semua" else f"Modul {x}"
        )
        questions = QUIZ if mod_filter == "Semua" else get_quiz_by_module(int(mod_filter))

        if not questions:
            st.warning("Tidak ada soal untuk modul ini.")
        elif st.session_state.quiz_done:
            total = st.session_state.quiz_total
            benar = st.session_state.quiz_correct
            skor = round(benar / total * 100, 1) if total > 0 else 0
            st.success(f"Kuis selesai! Skor: {benar}/{total} ({skor}%)")
            lulus = skor >= 80
            st.info(
                f"{'\u2705 LULUS' if lulus else '\u274c BELUM LULUS'} — "
                f"Nilai minimal: 80%"
            )
            if lulus:
                st.balloons()
            if st.session_state.quiz_wrong:
                st.warning(f"Tinjau jawaban yang salah ({len(st.session_state.quiz_wrong)}):")
                for wq in st.session_state.quiz_wrong:
                    with st.expander(f"\u274c {wq['question']}"):
                        st.markdown(f"**Jawaban benar:** {wq['options'][wq['answer']]}")
                        st.markdown(f"**Penjelasan:** {wq['explanation']}")
            if st.button("Ulang Kuis"):
                st.session_state.quiz_idx = 0
                st.session_state.quiz_correct = 0
                st.session_state.quiz_total = 0
                st.session_state.quiz_done = False
                st.session_state.quiz_wrong = []
                st.rerun()
        else:
            q = questions[st.session_state.quiz_idx]
            total_q = len(questions)
            st.progress((st.session_state.quiz_idx) / total_q)
            st.markdown(f"Soal {st.session_state.quiz_idx + 1} dari {total_q}")
            st.markdown(f"**{q['question']}**")
            pilihan = st.radio("Pilih jawaban:", q["options"], key=f"q_{q['id']}")
            if st.button("Jawab"):
                idx_pilih = q["options"].index(pilihan)
                st.session_state.quiz_total += 1
                if idx_pilih == q["answer"]:
                    st.session_state.quiz_correct += 1
                    st.success(f"\u2705 Benar! {q['explanation']}")
                else:
                    st.error(
                        f"\u274c Salah. Jawaban benar: **{q['options'][q['answer']]}**\n\n"
                        f"{q['explanation']}"
                    )
                if idx_pilih != q["answer"]:
                    st.session_state.quiz_wrong.append(q)
                if st.session_state.quiz_idx + 1 >= total_q:
                    st.session_state.quiz_done = True
                    save_quiz_result(
                        _get_user_id(), 0,
                        st.session_state.quiz_correct,
                        st.session_state.quiz_total,
                    )
                else:
                    st.session_state.quiz_idx += 1
                st.rerun()

    with tab_simulasi:
        st.subheader("Simulasi Penentuan Kode KBLI")
        st.markdown(
            "Baca deskripsi usaha, lalu tentukan kode KBLI 5 digit yang tepat!"
        )
        acak = st.button("Acak Skenario")
        if acak or "sim_idx" not in st.session_state:
            st.session_state.sim_idx = random.randint(0, len(SIMULASI) - 1)

        sim = SIMULASI[st.session_state.sim_idx]
        st.markdown(f"**Deskripsi Usaha:**")
        st.info(sim["deskripsi"])
        with st.expander("\U0001f4a1 Petunjuk"):
            for p in sim["petunjuk"]:
                st.markdown(f"- {p}")

        jawaban = st.text_input(
            "Masukkan kode KBLI 5 digit:", key="sim_jawab",
            placeholder="contoh: 56102"
        )
        if st.button("Periksa Jawaban"):
            if jawaban.strip() == sim["kode_benar"]:
                st.success(
                    f"\u2705 Benar! Kode {sim['kode_benar']} — "
                    f"{sim['judul']} (Seksi {sim['seksi']})"
                )
                save_simulasi_result(_get_user_id(), True)
                st.balloons()
            else:
                st.error(
                    f"\u274c Salah. Jawaban yang benar: "
                    f"**{sim['kode_benar']}** — {sim['judul']} "
                    f"(Seksi {sim['seksi']})"
                )
                save_simulasi_result(_get_user_id(), False)
            st.rerun()

    with tab_kasus:
        st.subheader("Studi Kasus Nyata")
        kasus_ids = [k["id"] for k in STUDI_KASUS]
        selected_kasus = st.selectbox(
            "Pilih studi kasus:", kasus_ids,
            format_func=lambda x: get_studi_kasus_by_id(x)["judul"]
        )
        kasus = get_studi_kasus_by_id(selected_kasus)
        if kasus:
            st.markdown(f"### {kasus['judul']}")
            st.markdown("**Deskripsi Usaha:**")
            st.info(kasus["deskripsi"])
            with st.expander("Lihat Jawaban & Penjelasan"):
                st.markdown(f"**Kode KBLI:** {kasus['kode']} — {kasus['judul_kbli']}")
                st.markdown(f"**Seksi:** {kasus['seksi']}")
                st.markdown(f"**Kategori:** {kasus['kategori']}")
                st.markdown(f"**Penjelasan:** {kasus['penjelasan']}")

elif "\U0001f4ca Progres Saya" in page:
    st.title("\U0001f4ca Progres Pelatihan")
    st.markdown(get_user_summary(_get_user_id()), unsafe_allow_html=True)

    prog = get_user_progress(_get_user_id())
    st.subheader("Cepat Referensi: Dua Digit Awal KBLI")
    dua = st.text_input("Masukkan 2 digit awal kode:", max_chars=2, placeholder="cth: 47")
    if dua and dua in DUA_DIGIT:
        seksi, nama = DUA_DIGIT[dua]
        st.info(f"Seksi {seksi} — {nama}")
    elif dua:
        st.warning(f"Kode {dua} tidak ditemukan. Coba 01-99.")

    st.markdown("---")
    st.subheader("Referensi Kategori KBLI (21 Seksi A–U)")

    # Tabel ringkas semua kategori
    kat_data = []
    for kode, kat in PENJELASAN_KATEGORI.items():
        kat_data.append({
            "Kode": kat["kode"],
            "Nama Kategori": kat["nama"],
            "Jumlah Cakupan": len(kat["cakupan"]),
            "Contoh Utama": kat["contoh"][0],
        })
    df_kategori = pd.DataFrame(kat_data)
    st.dataframe(df_kategori, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Detail Kategori")
    selected_kat = st.selectbox(
        "Pilih kategori untuk melihat penjelasan lengkap:",
        options=list(PENJELASAN_KATEGORI.keys()),
        format_func=lambda k: f"{PENJELASAN_KATEGORI[k]['kode']} — {PENJELASAN_KATEGORI[k]['nama']}",
    )
    kat = PENJELASAN_KATEGORI[selected_kat]
    st.markdown(f"### {kat['kode']} — {kat['nama']}")
    st.markdown(f"**Definisi:** {kat['definisi']}")

    st.markdown("**Cakupan Kegiatan:**")
    for item in kat["cakupan"]:
        st.markdown(f"- {item}")

    st.markdown(f"**Alasan Penggunaan Kode {kat['kode']}:**")
    st.info(kat["alasan"])

    st.markdown("**Contoh Jenis Usaha:**")
    for contoh in kat["contoh"]:
        st.markdown(f"- {contoh}")
