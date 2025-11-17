"""

estimasi_waktu_spider = """
import scrapy
from datetime import datetime
from MADA.items import EstimasiWaktuItem
import re

class EstimasiWaktuSpider(scrapy.Spider):
    name = 'estimasi_waktu'
    allowed_domains = ['google.com', 'maps.google.com', 'rome2rio.com', 
                       'indonesia.travel', 'kai.id', 'lionair.co.id']
    
    # CATATAN: Untuk Google Maps, sebaiknya gunakan Google Maps API
    # Untuk Rome2Rio, bisa scrape halaman hasil pencarian
    
    start_urls = [
        'https://www.rome2rio.com/id/s/Jakarta/Bali',
        'https://www.kai.id/information/time-table',
        # URL lain yang menyediakan info waktu tempuh
    ]
    
    custom_settings = {
        'sLAY': 4,
        'FEEDS': {
            f'data/estimasi_waktu/estimasi_waktu_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json': {
                'format': 'json',
                'encoding': 'utf8',
                'indent': 4,
                'ensure_ascii': False,
            }
        }
    }
    
    def parse(self, response):
        # Parse hasil pencarian rute
        routes = response.css('.route-item')
        
        for route in routes:
            item = EstimasiWaktuItem()
            
            # Identifikasi rute
            item['nama_rute'] = route.css('.route-name::text').get()
            item['titik_awal'] = route.css('.origin::text').get()
            item['titik_akhir'] = route.css('.destination::text').get()
            item['titik_transit'] = route.css('.transit li::text').getall()
            
            # Jarak
            jarak_text = route.css('.distance::text').get()
            item['jarak_km'] = self.extract_distance(jarak_text)
            
            # Estimasi waktu berdasarkan moda
            item['waktu_pesawat_menit'] = self.extract_time_minutes(
                route.css('.flight-time::text').get()
            )
            item['waktu_kereta_menit'] = self.extract_time_minutes(
                route.css('.train-time::text').get()
            )
            item['waktu_bus_menit'] = self.extract_time_minutes(
                route.css('.bus-time::text').get()
            )
            item['waktu_mobil_menit'] = self.extract_time_minutes(
                route.css('.car-time::text').get()
            )
            
            # Convert ke jam
            if item['waktu_pesawat_menit']:
                item['waktu_pesawat_jam'] = round(item['waktu_pesawat_menit'] / 60, 2)
            if item['waktu_kereta_menit']:
                item['waktu_kereta_jam'] = round(item['waktu_kereta_menit'] / 60, 2)
            
            # Kondisi
            item['kondisi_jalan'] = route.css('.road-condition::text').get()
            item['tingkat_kemacetan'] = route.css('.traffic-level::text').get()
            item['medan_perjalanan'] = route.css('.terrain::text').get()
            
            # Rekomendasi
            item['waktu_berangkat_terbaik'] = route.css('.best-time::text').get()
            item['hindari_jam'] = route.css('.avoid-hours::text').getall()
            
            # Alternatif
            item['rute_alternatif'] = route.css('.alt-route::text').getall()
            item['rute_tercepat'] = route.css('.fastest::text').get()
            
            # Tips
            item['catatan_perjalanan'] = route.css('.notes::text').get()
            item['tips_perjalanan'] = route.css('.tips li::text').getall()
            
            # Metadata
            item['tanggal_update_terakhir'] = response.css('.updated::text').get()
            item['sumber_url'] = response.url
            
            yield item
    
    def extract_distance(self, distance_text):
        '''Extract distance in km'''
        if not distance_text:
            return None
        match = re.search(r'(\d+(?:\.\d+)?)', distance_text)
        return float(match.group(1)) if match else None
    
    def extract_time_minutes(self, time_text):
        '''Extract time and convert to minutes'''
        if not time_text:
            return None
        
        hours = re.search(r'(\d+)\s*(?:jam|hour|h)', time_text, re.IGNORECASE)
        minutes = re.search(r'(\d+)\s*(?:menit|minute|min|m)', time_text, re.IGNORECASE)
        
        total_minutes = 0
        if hours:
            total_minutes += int(hours.group(1)) * 60
        if minutes:
            total_minutes += int(minutes.group(1))
        
        return total_minutes if total_minutes > 0 else None