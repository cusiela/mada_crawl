"""

pipelines_content = """
import json
import re
from datetime import datetime
from itemadapter import ItemAdapter

class DateValidationPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        # Set tanggal crawling
        adapter['tanggal_crawling'] = datetime.now().isoformat()
        
        # Extract tahun data dari tanggal update atau set tahun sekarang
        if 'tanggal_update_terakhir' in adapter and adapter['tanggal_update_terakhir']:
            try:
                year = self.extract_year(adapter['tanggal_update_terakhir'])
                adapter['tahun_data'] = year
            except:
                adapter['tahun_data'] = datetime.now().year
        else:
            adapter['tahun_data'] = datetime.now().year
        
        return item
    
    def extract_year(self, date_string):
        # Extract tahun dari berbagai format tanggal
        year_match = re.search(r'20(2[2-5])', str(date_string))
        if year_match:
            return int(year_match.group(0))
        return datetime.now().year


class DataCleaningPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        # Clean text fields
        for field in adapter.field_names():
            value = adapter.get(field)
            if isinstance(value, str):
                # Remove extra whitespace
                value = ' '.join(value.split())
                # Remove special characters if needed
                adapter[field] = value.strip()
        
        return item


class JsonExportPipeline:
    def open_spider(self, spider):
        import os
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        # Path direktori
        directory = f"data/{spider.name}"
        os.makedirs(directory, exist_ok=True)  # ← Tambahkan ini

        # Buka file setelah folder dipastikan ada
        self.file = open(f'{directory}/{spider.name}_{timestamp}.json', 'w', encoding='utf-8')
        self.items = []
    
    def close_spider(self, spider):
        json.dump(self.items, self.file, ensure_ascii=False, indent=4)
        self.file.close()
    
    def process_item(self, item, spider):
        self.items.append(ItemAdapter(item).asdict())
        return item

"""

"""