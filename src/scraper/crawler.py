import requests
from bs4 import BeautifulSoup
from .utils import resolve_url

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"

def get_soup(url):
    try:
        # Added headers to look more like a real browser
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def discover_structure():
    soup = get_soup(BASE_URL)
    structure = []
    if not soup:
        return structure

    # Find side menu categories
    cat_links = soup.select('#side-menu > li > a')[1:]  # Skip 'Home'
    for cat in cat_links:
        cat_name = cat.text.strip()
        cat_url = resolve_url(BASE_URL, cat['href'])
        
        # Visit category to find subcategories
        sub_soup = get_soup(cat_url)
        if sub_soup:
            sub_links = sub_soup.select('.nav-second-level li a')
            for sub in sub_links:
                structure.append({
                    'category': cat_name,
                    'subcategory': sub.text.strip(),
                    'url': resolve_url(BASE_URL, sub['href'])
                })
    return structure