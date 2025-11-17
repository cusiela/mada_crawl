"""

kebudayaan_spider = """
import scrapy
from datetime import datetime
from MADA.items import KebudayaanItem

class KebudayaanSpider(scrapy.Spider):
    name = 'kebudayaan'
    allowed_domains = ['indonesia.travel', 'budaya-indonesia.org', 'kemdikbud.go.id', 
                       'disparbud.jabarprov.go.id']
    
    start_urls = [
        'https://www.indonesia.travel/id/id/ide-liburan/warisan-budaya',
        'https://warisanbudaya.kemdikbud.go.id/',
        # Tambahkan URL situs budaya daerah
    ]
    
    custom_settings = {
        'FEEDS': {
            f'data/kebudayaan/kebudayaan_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json': {
                'format': 'json',
                'encoding': 'utf8',
                'indent': 4,
                'ensure_ascii': False,
            }
        }
    }
    
    def parse(self, response):
        # Parse daftar kebudayaan
        budaya_links = response.css('a.budaya-item::attr(href)').getall()
        
        for link in budaya_links:
            yield response.follow(link, callback=self.parse_kebudayaan)
        
        # Pagination
        next_page = response.css('a.next::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
    
    def parse_kebudayaan(self, response):
        item = KebudayaanItem()
        
        # Informasi dasar
        item['nama_kebudayaan'] = response.css('h1.title::text').get()
        item['jenis_kebudayaan'] = response.css('.type::text').get()
        item['kategori'] = response.css('.category::text').get()
        item['deskripsi'] = ' '.join(response.css('.description p::text').getall())
        item['sejarah'] = ' '.join(response.css('.history p::text').getall())
        
        # Lokasi & asal
        item['daerah_asal'] = response.css('.origin::text').get()
        item['provinsi'] = response.css('.province::text').get()
        item['suku_bangsa'] = response.css('.ethnicity::text').get()
        
        # Detail budaya
        item['filosofi_makna'] = response.css('.philosophy::text').get()
        item['kostum_properti'] = response.css('.costume li::text').getall()
        item['alat_musik'] = response.css('.instruments li::text').getall()
        item['bahasa_daerah'] = response.css('.language::text').get()
        
        # Event & pertunjukan
        item['jadwal_pertunjukan'] = response.css('.schedule::text').get()
        item['lokasi_pertunjukan'] = response.css('.venue::text').get()
        item['durasi_pertunjukan'] = response.css('.duration::text').get()
        item['harga_tiket_pertunjukan'] = response.css('.ticket-price::text').get()
        
        # Pelestarian
        item['status_pelestarian'] = response.css('.preservation-status::text').get()
        item['tahun_penetapan'] = response.css('.year-designated::text').get()
        
        # Media
        item['foto_url'] = response.css('.gallery img::attr(src)').getall()
        item['video_url'] = response.css('.video-embed::attr(src)').get()
        
        # Metadata
        item['tanggal_update_terakhir'] = response.css('.last-update::text').get()
        item['sumber_url'] = response.url
        
        yield item
"""

"""