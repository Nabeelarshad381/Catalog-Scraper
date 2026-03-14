from bs4 import BeautifulSoup
# FIXED: resolve_url and normalize_price are in .utils, but we don't need get_soup here
from .utils import clean_text, normalize_price, resolve_url

def parse_listing_page(html, base_url, category, subcategory):
    soup = BeautifulSoup(html, 'html.parser')
    products = []
    cards = soup.select('.thumbnail')
    
    for card in cards:
        title_tag = card.select_one('a.title')
        price_tag = card.select_one('.price')
        review_tag = card.select_one('.review-count')
        
        if title_tag:
            products.append({
                'category': category,
                'subcategory': subcategory,
                'title': clean_text(title_tag.text),
                'price': normalize_price(price_tag.text if price_tag else "0"),
                'product_url': resolve_url(base_url, title_tag['href']),
                'review_count': clean_text(review_tag.text if review_tag else "0"),
                'page_ref': base_url 
            })
    return products

def parse_detail_page(html, product_data):
    soup = BeautifulSoup(html, 'html.parser')
    
    desc_tag = soup.select_one('.description')
    product_data['description'] = clean_text(desc_tag.text) if desc_tag else "No description available"
    
    spec_tag = soup.select_one('.caption h4 + p')
    product_data['spec'] = clean_text(spec_tag.text) if spec_tag else "N/A"
    
    img_tag = soup.select_one('.thumbnail img')
    product_data['image_url'] = resolve_url("https://webscraper.io", img_tag['src']) if img_tag else ""
    
    return product_data