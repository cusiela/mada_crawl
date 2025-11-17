"""

kesehatan_spider = """
import scrapy
from datetime import datetime
from MADA.items import KesehatanItem

class KesehatanSpider(scrapy.Spider):
    name = 'kesehatan'
    allowed_domains = ['kemkes.go.id', 'halodoc.com']
    
    start_urls = [
        'https://www.kemkes.go.id/fasilitas-kesehatan',
    ]
    
    def parse(self, response):
        # Parse daftar fasilitas kesehatan
        facilities = response.css('.facility-item')
        
        for facility in facilities:
            item = KesehatanItem()
            
            item['nama_fasilitas'] = facility.css('.name::text').get()
            item['jenis_fasilitas'] = facility.css('.type::text').get()
            item['kategori'] = facility.css('.category::text').get()
            
            item['lokasi'] = facility.css('.location::text').get()
            item['alamat_lengkap'] = facility.css('.address::text').get()
            
            item['layanan_tersedia'] = facility.css('.services li::text').getall()
            item['layanan_24jam'] = facility.css('.24h-service::text').get()
            
            item['kontak_darurat'] = facility.css('.emergency-contact::text').get()
            item['kontak_reguler'] = facility.css('.regular-contact::text').get()
            
            item['tanggal_update_terakhir'] = response.css('.update-date::text').get()
            item['sumber_url'] = response.url
            
            yield item
"""

"""