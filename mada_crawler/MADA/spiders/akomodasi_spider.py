"""

akomodasi_spider = """
import scrapy
from datetime import datetime
from MADA.items import AkomodasiItem

class AkomodasiSpider(scrapy.Spider):
    name = 'akomodasi'
    allowed_domains = ['traveloka.com', 'tiket.com', 'agoda.com']
    
    # CATATAN: Untuk situs seperti Traveloka/Tiket, mungkin perlu Selenium
    start_urls = [
        'https://www.traveloka.com/id-id/hotel',
    ]
    
    custom_settings = {
        'DOWNLOAD_DELAY': 3,
        'RANDOMIZE_DOWNLOAD_DELAY': True,
    }
    
    def parse(self, response):
        # Parse daftar hotel
        hotel_links = response.css('a.hotel-card::attr(href)').getall()
        
        for link in hotel_links:
            yield response.follow(link, callback=self.parse_hotel)
    
    def parse_hotel(self, response):
        item = AkomodasiItem()
        
        item['nama_akomodasi'] = response.css('h1.hotel-name::text').get()
        item['tipe_akomodasi'] = response.css('.hotel-type::text').get()
        item['bintang_rating'] = response.css('.star-rating::attr(data-rating)').get()
        item['rating_review'] = response.css('.review-score::text').get()
        item['jumlah_review'] = response.css('.review-count::text').get()
        
        item['lokasi'] = response.css('.location::text').get()
        item['alamat_lengkap'] = response.css('.full-address::text').get()
        
        item['fasilitas'] = response.css('.facilities li::text').getall()
        item['harga_min'] = response.css('.price-min::text').get()
        item['harga_max'] = response.css('.price-max::text').get()
        
        item['kontak'] = response.css('.contact-phone::text').get()
        item['website'] = response.css('.hotel-website::attr(href)').get()
        
        item['tanggal_update_terakhir'] = datetime.now().strftime('%Y-%m-%d')
        item['sumber_url'] = response.url
        
        yield item
"""

"""