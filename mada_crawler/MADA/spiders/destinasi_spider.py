"""

destinasi_spider = """
import scrapy
from datetime import datetime
from MADA.items import DestinasiItem

class DestinasiSpider(scrapy.Spider):
    name = 'destinasi'
    allowed_domains = ['indonesia.travel', 'disparbud.jabarprov.go.id', 'disbudpar.baliprov.go.id']
    
    start_urls = [
        'https://www.indonesia-tourism.com/',
        # Tambahkan URL situs pariwisata daerah lainnya
    ]
    
    custom_settings = {
        'FEEDS': {
            f'data/destinasi/destinasi_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json': {
                'format': 'json',
                'encoding': 'utf8',
                'indent': 4,
                'ensure_ascii': False,
            }
        }
    }
    
    def parse(self, response):
        # CONTOH: Parse halaman daftar destinasi
        # Sesuaikan selector dengan struktur HTML situs target
        
        destinasi_links = response.css('a.destinasi-link::attr(href)').getall()
        
        for link in destinasi_links:
            yield response.follow(link, callback=self.parse_destinasi)
        
        # Pagination
        next_page = response.css('a.next-page::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
    
    def parse_destinasi(self, response):
        item = DestinasiItem()
        
        # CATATAN: Selector ini adalah contoh, sesuaikan dengan struktur HTML situs target
        item['nama_destinasi'] = response.css('h1.title::text').get()
        item['lokasi'] = response.css('.location::text').get()
        item['provinsi'] = response.css('.province::text').get()
        item['kategori'] = response.css('.category::text').get()
        item['deskripsi'] = ' '.join(response.css('.description p::text').getall())
        
        item['alamat_lengkap'] = response.css('.address::text').get()
        item['kontak'] = response.css('.contact::text').get()
        item['website'] = response.css('.website::attr(href)').get()
        
        # Jam operasional
        item['jam_operasional'] = response.css('.opening-hours::text').get()
        item['hari_operasional'] = response.css('.operating-days::text').get()
        
        # Harga
        item['harga_tiket'] = response.css('.ticket-price::text').get()
        
        # Fasilitas
        item['fasilitas'] = response.css('.facilities li::text').getall()
        
        # Koordinat (jika ada)
        item['koordinat_lat'] = response.css('[data-lat]::attr(data-lat)').get()
        item['koordinat_long'] = response.css('[data-lng]::attr(data-lng)').get()
        
        # Tanggal update (cari di halaman)
        tanggal_update = response.css('.last-update::text').get()
        item['tanggal_update_terakhir'] = tanggal_update
        
        # Metadata
        item['sumber_url'] = response.url
        
        yield item
"""

"""