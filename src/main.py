import requests
from scraper.crawler import discover_structure, get_soup, BASE_URL
from scraper.parsers import parse_listing_page, parse_detail_page
# ADDED resolve_url TO THIS LINE:
from scraper.utils import deduplicate, resolve_url 
from scraper.exporters import export_to_csv, generate_summary

def main():
    print("🚀 Starting Scraper...")
    structure = discover_structure()
    all_products = []

    for item in structure:
        print(f"Crawling {item['category']} > {item['subcategory']}...")
        current_url = item['url']
        
        while current_url:
            soup = get_soup(current_url)
            if not soup: break
            
            # Listing page products
            page_products = parse_listing_page(soup.decode(), BASE_URL, item['category'], item['subcategory'])
            
            # Enrich with detail page info
            for p in page_products:
                detail_soup = get_soup(p['product_url'])
                if detail_soup:
                    p = parse_detail_page(detail_soup.decode(), p)
                all_products.append(p)
            
            # Pagination logic
            next_pg = soup.select_one('a[rel="next"]')
            current_url = resolve_url(BASE_URL, next_pg['href']) if next_pg else None

    original_count = len(all_products)
    final_products = deduplicate(all_products)
    
    # FIX: Updated function calls
    export_to_csv(final_products, 'data/products.csv')
    generate_summary(final_products, original_count, 'data/category_summary.csv')
    
    print(f"✅ Done! Extracted {len(final_products)} unique products.")

if __name__ == "__main__":
    main()