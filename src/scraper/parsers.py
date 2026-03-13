from scraper.utils import get_soup, clean_text, normalize_price

def parse_detail_page(url):
    soup = get_soup(url)
    if not soup:
        return {}
    
    title = clean_text(soup.find('a', class_='title').text if soup.find('a', class_='title') else '')
    price_str = clean_text(soup.find('h4', class_='pull-right price').text if soup.find('h4', class_='pull-right price') else '')
    price = normalize_price(price_str)
    description = clean_text(soup.find('p', class_='description').text if soup.find('p', class_='description') else '')
    reviews = clean_text(soup.find('p', class_='pull-right').text if soup.find('p', class_='pull-right') else '0')
    specs = clean_text(' '.join([li.text for li in soup.find_all('li')]) if soup.find_all('li') else '')
    image_url = urljoin(url, soup.find('img')['src']) if soup.find('img') and soup.find('img').get('src') else ''
    
    return {
        'title': title,
        'price': price,
        'description': description,
        'reviews': reviews,
        'specs': specs,
        'image_url': image_url,
        'product_url': url
    }