"""

readme_content = """
# Indonesia Tourism Web Crawler

Proyek web crawling untuk mengumpulkan data pariwisata Indonesia (2022-2025) menggunakan Scrapy.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Buat struktur folder data:
```bash
mkdir -p data/{destinasi,kuliner,akomodasi,transportasi,kesehatan}
```

## Cara Menjalankan

### Menjalankan satu spider:
```bash
scrapy crawl destinasi
scrapy crawl kuliner
scrapy crawl akomodasi
scrapy crawl transportasi
scrapy crawl kesehatan
```

### Menjalankan semua spider:
```bash
scrapy crawl destinasi -o data/destinasi/output.json
```

### Dengan custom settings:
```bash
scrapy crawl destinasi -s DOWNLOAD_DELAY=3
```

## Struktur Data

### Destinasi
- Informasi destinasi wisata
- Lokasi & koordinat
- Jam operasional & harga
- Fasilitas yang tersedia

### Kuliner
- Makanan khas daerah
- Tempat makan recommended
- Rentang harga
- Bahan & cara penyajian

### Akomodasi
- Hotel, hostel, villa
- Rating & review
- Harga per tipe kamar
- Fasilitas

### Transportasi
- Rute & jadwal
- Estimasi waktu perjalanan
- Harga tiket
- Operator

### Kesehatan
- Rumah sakit, klinik, puskesmas
- Layanan tersedia
- Kontak darurat
- Lokasi

## Catatan Penting

1. **Sesuaikan Selector**: Semua selector CSS dalam spider adalah CONTOH. 
   Anda harus menyesuaikan dengan struktur HTML situs target yang sebenarnya.

2. **Robots.txt**: Selalu patuhi robots.txt dari setiap situs.

3. **Rate Limiting**: Gunakan delay yang wajar untuk tidak membebani server.

4. **Situs Dinamis**: Untuk situs yang menggunakan JavaScript (Traveloka, Tiket.com),
   pertimbangkan menggunakan Scrapy-Selenium atau Playwright.

5. **Data Temporal**: Setiap item memiliki field `tanggal_crawling` dan 
   `tanggal_update_terakhir` untuk tracking keterbaruan data.

## Pengembangan Lanjut

- Implementasi Scrapy-Selenium untuk situs dinamis
- Integrasi dengan database (MongoDB/PostgreSQL)
- Schedulling otomatis dengan Cron/Airflow
- Data validation & deduplication
- Dashboard monitoring
"""

print("=" * 80)
print("STRUKTUR FOLDER & FILE YANG PERLU DIBUAT")
print("=" * 80)
print("""
MADA_crawler/
├── scrapy.cfg
├── requirements.txt
├── README.md
├── MADA/
│   ├── __init__.py
│   ├── settings.py
│   ├── middlewares.py
│   ├── pipelines.py
│   ├── items.py
│   └── spiders/
│       ├── __init__.py
│       ├── destinasi_spider.py
│       ├── kuliner_spider.py
│       ├── akomodasi_spider.py
│       ├── transportasi_spider.py
│       └── kesehatan_spider.py
└── data/
    ├── destinasi/
    ├── kuliner/
    ├── akomodasi/
    ├── transportasi/
    └── kesehatan/
""")

print("\n" + "=" * 80)
print("COMMAND UNTUK SETUP PROJECT")
print("=" * 80)
print("""
# 1. Buat project Scrapy
scrapy startproject MADA

# 2. Masuk ke folder project
cd MADA

# 3. Buat folder data
mkdir -p data/{destinasi,kuliner,akomodasi,transportasi,kesehatan}

# 4. Install dependencies
pip install -r requirements.txt

# 5. Jalankan spider
scrapy crawl destinasi
""")

print("\n" + "=" * 80)
print("CATATAN PENTING")
print("=" * 80)
print("""
⚠️  PENTING: Kode spider di atas adalah TEMPLATE/CONTOH!

Anda HARUS menyesuaikan:
1. URL start_urls dengan situs pariwisata Indonesia yang ingin di-crawl
2. Selector CSS (.class, #id, dll) sesuai struktur HTML situs target
3. Field extraction sesuai data yang tersedia di halaman
4. Login/authentication jika diperlukan

Situs yang bisa di-crawl:
- indonesia.travel (resmi Kemenparekraf)
- Situs dinas pariwisata provinsi/kota
- TripAdvisor Indonesia
- Google Maps (API)
- Situs travel agent
- Blog travel lokal

Untuk situs dinamis (JavaScript), gunakan:
- Scrapy-Selenium
- Scrapy-Playwright
- Scrapy-Splash
""")