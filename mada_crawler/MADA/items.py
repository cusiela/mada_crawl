"""

items_content = """
import scrapy
from datetime import datetime

class DestinasiItem(scrapy.Item):
    # Informasi dasar
    nama_destinasi = scrapy.Field()
    lokasi = scrapy.Field()
    provinsi = scrapy.Field()
    kategori = scrapy.Field()
    deskripsi = scrapy.Field()
    
    # Informasi kontak & akses
    alamat_lengkap = scrapy.Field()
    koordinat_lat = scrapy.Field()
    koordinat_long = scrapy.Field()
    kontak = scrapy.Field()
    website = scrapy.Field()
    
    # Informasi operasional
    jam_operasional = scrapy.Field()
    hari_operasional = scrapy.Field()
    harga_tiket = scrapy.Field()
    
    # Fasilitas
    fasilitas = scrapy.Field()
    aksesibilitas = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class KulinerItem(scrapy.Item):
    # Informasi dasar
    nama_kuliner = scrapy.Field()
    jenis_kuliner = scrapy.Field()
    kategori = scrapy.Field()
    deskripsi = scrapy.Field()
    
    # Lokasi
    nama_tempat = scrapy.Field()
    lokasi = scrapy.Field()
    provinsi = scrapy.Field()
    alamat_lengkap = scrapy.Field()
    
    # Detail makanan
    bahan_utama = scrapy.Field()
    cara_penyajian = scrapy.Field()
    
    # Harga & ketersediaan
    rentang_harga = scrapy.Field()
    ketersediaan = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class AkomodasiItem(scrapy.Item):
    # Informasi dasar
    nama_akomodasi = scrapy.Field()
    tipe_akomodasi = scrapy.Field()
    bintang_rating = scrapy.Field()
    rating_review = scrapy.Field()
    jumlah_review = scrapy.Field()
    
    # Lokasi
    lokasi = scrapy.Field()
    provinsi = scrapy.Field()
    alamat_lengkap = scrapy.Field()
    koordinat_lat = scrapy.Field()
    koordinat_long = scrapy.Field()
    
    # Fasilitas & layanan
    fasilitas = scrapy.Field()
    jumlah_kamar = scrapy.Field()
    tipe_kamar = scrapy.Field()
    
    # Harga
    harga_min = scrapy.Field()
    harga_max = scrapy.Field()
    harga_per_tipe_kamar = scrapy.Field()
    
    # Kontak
    kontak = scrapy.Field()
    email = scrapy.Field()
    website = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class TransportasiItem(scrapy.Item):
    # Informasi dasar
    jenis_transportasi = scrapy.Field()
    nama_operator = scrapy.Field()
    rute = scrapy.Field()
    titik_awal = scrapy.Field()
    titik_akhir = scrapy.Field()
    
    # Jadwal & durasi
    jadwal_keberangkatan = scrapy.Field()
    frekuensi = scrapy.Field()
    estimasi_waktu = scrapy.Field()
    jarak_tempuh = scrapy.Field()
    
    # Harga
    harga_tiket = scrapy.Field()
    kelas_layanan = scrapy.Field()
    
    # Kontak & booking
    kontak = scrapy.Field()
    website_booking = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class KesehatanItem(scrapy.Item):
    # Informasi dasar
    nama_fasilitas = scrapy.Field()
    jenis_fasilitas = scrapy.Field()
    kategori = scrapy.Field()
    
    # Lokasi
    lokasi = scrapy.Field()
    provinsi = scrapy.Field()
    alamat_lengkap = scrapy.Field()
    koordinat_lat = scrapy.Field()
    koordinat_long = scrapy.Field()
    
    # Layanan
    layanan_tersedia = scrapy.Field()
    layanan_24jam = scrapy.Field()
    
    # Kontak
    kontak_darurat = scrapy.Field()
    kontak_reguler = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class KebudayaanItem(scrapy.Item):
    # Informasi dasar
    nama_kebudayaan = scrapy.Field()
    jenis_kebudayaan = scrapy.Field()  # Tarian, Upacara, Kesenian, Festival, dll
    kategori = scrapy.Field()  # Tradisional, Modern, Religius, dll
    deskripsi = scrapy.Field()
    sejarah = scrapy.Field()
    
    # Lokasi & asal
    daerah_asal = scrapy.Field()
    provinsi = scrapy.Field()
    suku_bangsa = scrapy.Field()
    
    # Detail budaya
    filosofi_makna = scrapy.Field()
    kostum_properti = scrapy.Field()
    alat_musik = scrapy.Field()
    bahasa_daerah = scrapy.Field()
    
    # Event & pertunjukan
    jadwal_pertunjukan = scrapy.Field()
    lokasi_pertunjukan = scrapy.Field()
    durasi_pertunjukan = scrapy.Field()
    harga_tiket_pertunjukan = scrapy.Field()
    
    # Pelestarian
    status_pelestarian = scrapy.Field()  # UNESCO, Warisan Budaya Nasional, dll
    tahun_penetapan = scrapy.Field()
    
    # Media
    foto_url = scrapy.Field()
    video_url = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class EstimasiBiayaItem(scrapy.Item):
    # Identifikasi perjalanan
    nama_paket = scrapy.Field()
    tipe_perjalanan = scrapy.Field()  # Solo, Couple, Family, Group
    durasi_hari = scrapy.Field()
    
    # Lokasi
    kota_asal = scrapy.Field()
    kota_tujuan = scrapy.Field()
    destinasi_list = scrapy.Field()  # List destinasi yang dikunjungi
    
    # Breakdown biaya transportasi
    biaya_transportasi_pesawat = scrapy.Field()
    biaya_transportasi_kereta = scrapy.Field()
    biaya_transportasi_bus = scrapy.Field()
    biaya_transportasi_lokal = scrapy.Field()
    total_biaya_transportasi = scrapy.Field()
    
    # Breakdown biaya akomodasi
    biaya_hotel_per_malam = scrapy.Field()
    jumlah_malam = scrapy.Field()
    total_biaya_akomodasi = scrapy.Field()
    tipe_akomodasi = scrapy.Field()
    
    # Breakdown biaya konsumsi
    biaya_makan_per_hari = scrapy.Field()
    total_biaya_makan = scrapy.Field()
    
    # Breakdown biaya aktivitas
    biaya_tiket_masuk = scrapy.Field()
    biaya_tour_guide = scrapy.Field()
    biaya_aktivitas_tambahan = scrapy.Field()
    total_biaya_aktivitas = scrapy.Field()
    
    # Biaya lain-lain
    biaya_suvenir = scrapy.Field()
    biaya_asuransi = scrapy.Field()
    biaya_darurat = scrapy.Field()
    biaya_lain_lain = scrapy.Field()
    
    # Total
    total_biaya_minimum = scrapy.Field()
    total_biaya_maksimum = scrapy.Field()
    total_biaya_rata_rata = scrapy.Field()
    biaya_per_orang = scrapy.Field()
    
    # Kategori budget
    kategori_budget = scrapy.Field()  # Backpacker, Budget, Mid-range, Luxury
    
    # Periode harga
    musim = scrapy.Field()  # High season, Low season, Peak season
    periode_berlaku = scrapy.Field()
    
    # Tips & catatan
    tips_hemat = scrapy.Field()
    catatan_tambahan = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()


class EstimasiWaktuItem(scrapy.Item):
    # Identifikasi rute
    nama_rute = scrapy.Field()
    titik_awal = scrapy.Field()
    titik_akhir = scrapy.Field()
    titik_transit = scrapy.Field()  # List titik transit jika ada
    
    # Koordinat
    koordinat_awal_lat = scrapy.Field()
    koordinat_awal_long = scrapy.Field()
    koordinat_akhir_lat = scrapy.Field()
    koordinat_akhir_long = scrapy.Field()
    
    # Jarak
    jarak_km = scrapy.Field()
    jarak_mil = scrapy.Field()
    
    # Estimasi waktu berdasarkan moda transportasi
    waktu_pesawat_menit = scrapy.Field()
    waktu_pesawat_jam = scrapy.Field()
    waktu_kereta_menit = scrapy.Field()
    waktu_kereta_jam = scrapy.Field()
    waktu_bus_menit = scrapy.Field()
    waktu_bus_jam = scrapy.Field()
    waktu_mobil_menit = scrapy.Field()
    waktu_mobil_jam = scrapy.Field()
    waktu_motor_menit = scrapy.Field()
    waktu_motor_jam = scrapy.Field()
    waktu_kapal_menit = scrapy.Field()
    waktu_kapal_jam = scrapy.Field()
    
    # Waktu tambahan
    waktu_check_in = scrapy.Field()
    waktu_boarding = scrapy.Field()
    waktu_transit = scrapy.Field()
    waktu_kemacetan_estimasi = scrapy.Field()
    
    # Total waktu tempuh
    total_waktu_minimum_menit = scrapy.Field()
    total_waktu_maksimum_menit = scrapy.Field()
    total_waktu_rata_rata_menit = scrapy.Field()
    
    # Kondisi jalan/rute
    kondisi_jalan = scrapy.Field()  # Baik, Sedang, Rusak
    tingkat_kemacetan = scrapy.Field()  # Lancar, Padat, Macet
    medan_perjalanan = scrapy.Field()  # Datar, Pegunungan, Perbukitan
    
    # Rekomendasi waktu keberangkatan
    waktu_berangkat_terbaik = scrapy.Field()
    hindari_jam = scrapy.Field()
    hari_terbaik = scrapy.Field()
    
    # Alternatif rute
    rute_alternatif = scrapy.Field()
    rute_tercepat = scrapy.Field()
    rute_ternyaman = scrapy.Field()
    
    # Faktor cuaca
    pengaruh_cuaca = scrapy.Field()
    musim_terbaik = scrapy.Field()
    
    # Catatan
    catatan_perjalanan = scrapy.Field()
    tips_perjalanan = scrapy.Field()
    
    # Metadata
    sumber_url = scrapy.Field()
    tanggal_crawling = scrapy.Field()
    tanggal_update_terakhir = scrapy.Field()
    tahun_data = scrapy.Field()
"""

"""