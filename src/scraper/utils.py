import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def get_soup(url):
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def clean_text(text):
    return ' '.join(text.split()) if text else ''

def normalize_price(price_str):
    match = re.search(r'[\d,]+\.?\d*', price_str)
    return float(match.group().replace(',', '')) if match else 0.0

def deduplicate(products):
    seen = set()
    unique = []
    for p in products:
        key = (p.get('title', ''), p.get('price', 0))
        if key not in seen:
            seen.add(key)
            unique.append(p)
    return unique