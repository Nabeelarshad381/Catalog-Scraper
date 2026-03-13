from scraper.crawler import Crawler
from scraper.parsers import parse_detail_page
from scraper.utils import deduplicate
from scraper.exporters import export_products, export_summary

def main():
    crawler = Crawler()
    categories = crawler.discover_categories()
    products = []
    for cat in categories:
        for sub in cat['subcategories']:
            pages = crawler.get_paginated_pages(sub['url'])
            for page_url in pages:
                product_links = crawler.get_product_links(page_url)
                for link in product_links:
                    try:
                        product = parse_detail_page(link)
                        product.update({
                            'category': cat['name'],
                            'subcategory': sub['name'],
                            'source_page': page_url
                        })
                        products.append(product)
                    except Exception as e:
                        print(f"Error parsing {link}: {e}")
                        continue

    original_count = len(products)
    products = deduplicate(products)
    duplicates_removed = original_count - len(products)

    export_products(products)
    export_summary(products, duplicates_removed)

if __name__ == "__main__":
    main()
