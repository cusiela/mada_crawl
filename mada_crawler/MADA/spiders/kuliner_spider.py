"""

kuliner_spider = """
import scrapy
from datetime import datetime
from MADA.items import KulinerItem

class KulinerSpider(scrapy.Spider):
    name = 'kuliner'
    allowed_domains = ['indonesia.travel', 'pergikuliner.com']
    
    start_urls = [
        'https://www.indonesia.travel/id/id/ide-liburan/kuliner-nusantara',
        # Tambahkan URL lainnya
    ]
    
    def parse(self, response):
        # Parse daftar kuliner
        kuliner_links = response.css('a.kuliner-item::attr(href)').getall()
        
        for link in kuliner_links:
            yield response.follow(link, callback=self.parse_kuliner)
    
    def parse_kuliner(self, response):
        item = KulinerItem()
        
        item['nama_kuliner'] = response.css('h1::text').get()
        item['jenis_kuliner'] = response.css('.jenis::text').get()
        item['kategori'] = response.css('.kategori::text').get()
        item['deskripsi'] = ' '.join(response.css('.deskripsi p::text').getall())
        
        item['nama_tempat'] = response.css('.tempat::text').get()
        item['lokasi'] = response.css('.lokasi::text').get()
        item['provinsi'] = response.css('.provinsi::text').get()
        
        item['bahan_utama'] = response.css('.bahan li::text').getall()
        item['rentang_harga'] = response.css('.harga::text').get()
        
        item['tanggal_update_terakhir'] = response.css('.update-date::text').get()
        item['sumber_url'] = response.url
        
        yield item
"""

"""