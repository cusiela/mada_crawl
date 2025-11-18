# Lokasi file: mada_crawler/MADA/spiders/akomodasi_spider.py

import scrapy
import yaml
from scrapy.loader import ItemLoader
from MADA.items import AkomodasiItem
from scrapy_selenium import SeleniumRequest
import time # <-- DITAMBAHKAN: Diperlukan untuk script scroll

class AkomodasiSpider(scrapy.Spider):
    name = 'akomodasi'
    
    # Tentukan path ke file konfigurasi Anda
    config_file = 'scripts/akomodasi.yaml' 
    
    custom_settings = {
        'DOWNLOAD_DELAY': 3,
        'RANDOMIZE_DOWNLOAD_DELAY': True,
        # Pastikan middleware Selenium aktif di settings.py
    }

    def __init__(self, *args, **kwargs):
        """Muat file konfigurasi YAML saat spider diinisiasi."""
        super(AkomodasiSpider, self).__init__(*args, **kwargs)
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f)
            self.logger.info(f"Berhasil memuat konfigurasi dari {self.config_file}")
        except FileNotFoundError:
            self.logger.error(f"ERROR: File konfigurasi '{self.config_file}' tidak ditemukan.")
            self.config = {}
        except Exception as e:
            self.logger.error(f"ERROR: Gagal memuat YAML. Periksa sintaks file. Error: {e}")
            self.config = {}

    def start_requests(self):
        """
        Mulai request untuk setiap situs di file konfigurasi.
        """
        if not self.config:
            self.logger.error("Tidak ada konfigurasi untuk dijalankan. Spider berhenti.")
            return

        for site_key, site_data in self.config.items():
            if not site_data:
                self.logger.warning(f"Konfigurasi untuk '{site_key}' kosong. Dilewati.")
                continue

            self.logger.info(f"Memulai crawl untuk: {site_data.get('name', site_key)}")
            
            use_selenium = site_data.get('use_selenium', False)
            Request_class = SeleniumRequest if use_selenium else scrapy.Request
            
            if use_selenium:
                self.logger.info(f"Menggunakan SeleniumRequest untuk {site_key}")

            # Simpan metadata untuk diteruskan ke callback
            callback_kwargs = {
                'selectors': site_data.get('selectors', {}),
                'use_selenium': use_selenium
            }
            
            # <-- DITAMBAHKAN: Script JavaScript untuk menangani infinite scroll -->
            # Script ini akan scroll ke bawah, menunggu, dan mengulang
            # hingga tinggi halaman tidak bertambah lagi (semua hotel dimuat).
            scroll_script = """
            let lastHeight = document.body.scrollHeight;
            let scrollCount = 0;
            const maxScrolls = 50; // Batas aman agar tidak loop selamanya

            while (scrollCount < maxScrolls) {
                window.scrollTo(0, document.body.scrollHeight);
                // Tunggu konten baru dimuat
                await new Promise(resolve => setTimeout(resolve, 3000)); // Tunggu 3 detik
                
                let newHeight = document.body.scrollHeight;
                if (newHeight === lastHeight) {
                    break; // Berhenti jika tinggi halaman tidak bertambah
                }
                lastHeight = newHeight;
                scrollCount++;
            }
            return true; // Kembalikan source code setelah scroll selesai
            """
            # <-- AKHIR BAGIAN DITAMBAHKAN -->

            for url in site_data.get('start_urls', []):
                if use_selenium:
                    yield Request_class(
                        url=url, 
                        callback=self.parse_list, 
                        cb_kwargs=callback_kwargs,
                        script=scroll_script,  # <-- DITAMBAHKAN: Jalankan script scroll
                        wait_time=15 # <-- DIUBAH: Waktu tunggu awal lebih lama
                    )
                else:
                    yield Request_class(
                        url=url, 
                        callback=self.parse_list, 
                        cb_kwargs=callback_kwargs
                    )

    def parse_list(self, response, selectors, use_selenium):
        """
        Parse halaman daftar (list page) menggunakan selector dari config.
        """
        list_selectors = selectors.get('list_page', {})
        hotel_card_selector = list_selectors.get('hotel_card')
        
        if not hotel_card_selector:
            self.logger.warning(f"Selector 'hotel_card' tidak ditemukan di config untuk {response.url}")
            return

        # <-- DIUBAH: Logika loop diperbaiki -->
        # 1. Pilih semua elemen KARTU
        hotel_cards = response.css(hotel_card_selector)
        self.logger.info(f"Ditemukan {len(hotel_cards)} kartu hotel di {response.url}")

        Request_class = SeleniumRequest if use_selenium else scrapy.Request
        
        # Metadata untuk detail page
        detail_kwargs = {
            'detail_selectors': selectors.get('detail_page', {}),
            'use_selenium': use_selenium
        }

        # 2. Loop melalui setiap KARTU
        for card in hotel_cards:
            # 3. Cari link <a> di DALAM setiap kartu
            #    (Selector ini SANGAT PENTING dan spesifik untuk HTML Traveloka)
            hotel_link = card.css('a[href*="/id-id/hotel/"]::attr(href)').get()

            if not hotel_link:
                self.logger.warning("Ditemukan satu kartu hotel tanpa link, dilewati.")
                continue
            
            # 4. Yield request ke halaman detail untuk setiap link yang ditemukan
            if use_selenium:
                yield Request_class(
                    url=response.urljoin(hotel_link), 
                    callback=self.parse_hotel,
                    cb_kwargs=detail_kwargs,
                    wait_time=5 # Waktu tunggu lebih singkat untuk detail
                )
            else:
                yield Request_class(
                    url=response.urljoin(hotel_link), 
                    callback=self.parse_hotel,
                    cb_kwargs=detail_kwargs
                )
        
        # <-- DIHAPUS: Blok 'next_page' dihapus -->
        # Penanganan 'next_page' tidak diperlukan lagi karena
        # 'start_requests' sudah menangani SEMUA scroll.
        # Fungsi 'parse_list' ini sekarang hanya berjalan SATU KALI
        # dengan HTML halaman yang sudah dimuat penuh.

    def parse_hotel(self, response, detail_selectors, use_selenium):
        """
        Parse halaman detail hotel menggunakan selector dari config.
        Menggunakan ItemLoader untuk membersihkan data.
        """
        self.logger.info(f"Mem-parse halaman detail: {response.url}")
        loader = ItemLoader(item=AkomodasiItem(), response=response)
        
        if not detail_selectors:
            self.logger.warning(f"Tidak ada 'detail_page' selector di config untuk {response.url}")

        # Tambahkan metadata
        loader.add_value('sumber_url', response.url)
        
        # Loop melalui semua selector di config dan tambahkan ke loader
        for field_name, selector in detail_selectors.items():
            if not selector:  # Lewati jika selector 'null'
                continue
            
            # <-- DITAMBAHKAN: Penanganan khusus untuk 'bintang_rating' -->
            # Kita perlu MENGHITUNG jumlah elemen SVG, bukan mengambil teksnya
            if field_name == 'bintang_rating':
                bintang_count = len(response.css(selector).getall())
                if bintang_count > 0:
                    # 'loader.add_value' Menerima string atau list, 
                    # jadi kita ubah angka (int) ke string
                    loader.add_value(field_name, str(bintang_count))
            
            # Untuk semua field lain (termasuk list seperti fasilitas, tipe_kamar)
            # 'add_css' sudah bisa menanganinya dengan benar
            else:
                loader.add_css(field_name, selector)
        
        yield loader.load_item()