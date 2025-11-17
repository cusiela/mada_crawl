"""

estimasi_biaya_spider = """
import scrapy
from datetime import datetime
from MADA.items import EstimasiBiayaItem
import re

class EstimasiBiayaSpider(scrapy.Spider):
    name = 'estimasi_biaya'
    allowed_domains = ['traveloka.com', 'tiket.com', 'pegipegi.com', 
                       'wisato.id', 'jejakpiknik.com', 'traveltriangle.com']
    
    start_urls = [
        'https://www.jejakpiknik.com/estimasi-biaya-liburan/',
        'https://www.wisato.id/paket-wisata/',
        # Tambahkan URL blog travel yang ada estimasi biaya
    ]
    
    custom_settings = {
        'DOWNLOAD_DELAY': 3,
        'FEEDS': {
            f'data/estimasi_biaya/estimasi_biaya_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json': {
                'format': 'json',
                'encoding': 'utf8',
                'indent': 4,
                'ensure_ascii': False,
            }
        }
    }
    
    def parse(self, response):
        # Parse artikel/halaman estimasi biaya
        artikel_links = response.css('a.artikel-item::attr(href)').getall()
        
        for link in artikel_links:
            if any(keyword in link.lower() for keyword in ['biaya', 'budget', 'estimasi', 'paket']):
                yield response.follow(link, callback=self.parse_estimasi)
    
    def parse_estimasi(self, response):
        item = EstimasiBiayaItem()
        
        # Identifikasi perjalanan
        item['nama_paket'] = response.css('h1::text').get()
        item['tipe_perjalanan'] = response.css('.travel-type::text').get()
        item['durasi_hari'] = self.extract_duration(response.css('.duration::text').get())
        
        # Lokasi
        item['kota_asal'] = response.css('.origin-city::text').get()
        item['kota_tujuan'] = response.css('.destination-city::text').get()
        item['destinasi_list'] = response.css('.destinations li::text').getall()
        
        # Breakdown biaya transportasi
        item['biaya_transportasi_pesawat'] = self.extract_price(
            response.css('.transport-flight .price::text').get()
        )
        item['biaya_transportasi_kereta'] = self.extract_price(
            response.css('.transport-train .price::text').get()
        )
        item['biaya_transportasi_lokal'] = self.extract_price(
            response.css('.transport-local .price::text').get()
        )
        
        # Breakdown akomodasi
        item['biaya_hotel_per_malam'] = self.extract_price(
            response.css('.hotel-price::text').get()
        )
        item['jumlah_malam'] = response.css('.nights::text').get()
        item['tipe_akomodasi'] = response.css('.accommodation-type::text').get()
        
        # Breakdown konsumsi
        item['biaya_makan_per_hari'] = self.extract_price(
            response.css('.meal-cost::text').get()
        )
        
        # Breakdown aktivitas
        item['biaya_tiket_masuk'] = self.extract_price(
            response.css('.entrance-fee::text').get()
        )
        item['biaya_tour_guide'] = self.extract_price(
            response.css('.guide-fee::text').get()
        )
        
        # Biaya lain-lain
        item['biaya_suvenir'] = self.extract_price(
            response.css('.souvenir-budget::text').get()
        )
        
        # Total
        item['total_biaya_minimum'] = self.extract_price(
            response.css('.total-min::text').get()
        )
        item['total_biaya_maksimum'] = self.extract_price(
            response.css('.total-max::text').get()
        )
        item['biaya_per_orang'] = self.extract_price(
            response.css('.cost-per-person::text').get()
        )
        
        # Kategori budget
        item['kategori_budget'] = response.css('.budget-category::text').get()
        
        # Periode
        item['musim'] = response.css('.season::text').get()
        item['periode_berlaku'] = response.css('.valid-period::text').get()
        
        # Tips
        item['tips_hemat'] = response.css('.saving-tips li::text').getall()
        item['catatan_tambahan'] = response.css('.notes::text').get()
        
        # Metadata
        item['tanggal_update_terakhir'] = response.css('.last-updated::text').get()
        item['sumber_url'] = response.url
        
        yield item
    
    def extract_price(self, price_text):
        '''Extract numeric price from text'''
        if not price_text:
            return None
        # Remove Rp, IDR, dots, commas and extract number
        price = re.sub(r'[Rp.IDR,\s]', '', price_text)
        try:
            return int(re.search(r'\d+', price).group())
        except:
            return price_text
    
    def extract_duration(self, duration_text):
        '''Extract duration in days'''
        if not duration_text:
            return None
        match = re.search(r'(\d+)', duration_text)
        return int(match.group(1)) if match else None
"""

"""