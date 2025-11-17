"""

transportasi_spider = """
import scrapy
from datetime import datetime
from MADA.items import TransportasiItem

class TransportasiSpider(scrapy.Spider):
    name = 'transportasi'
    allowed_domains = ['kai.id', 'lionair.co.id', 'damri.co.id']
    
    start_urls = [
        'https://www.kai.id/jadwal-dan-tarif',
        # Tambahkan URL lainnya
    ]
    
    def parse(self, response):
        # Parse jadwal transportasi
        routes = response.css('.route-item')
        
        for route in routes:
            item = TransportasiItem()
            
            item['jenis_transportasi'] = route.css('.transport-type::text').get()
            item['nama_operator'] = route.css('.operator::text').get()
            item['rute'] = route.css('.route-name::text').get()
            item['titik_awal'] = route.css('.origin::text').get()
            item['titik_akhir'] = route.css('.destination::text').get()
            
            item['jadwal_keberangkatan'] = route.css('.schedule::text').getall()
            item['estimasi_waktu'] = route.css('.duration::text').get()
            item['jarak_tempuh'] = route.css('.distance::text').get()
            
            item['harga_tiket'] = route.css('.price::text').get()
            item['kelas_layanan'] = route.css('.class::text').getall()
            
            item['tanggal_update_terakhir'] = response.css('.last-update::text').get()
            item['sumber_url'] = response.url
            
            yield item
"""

"""