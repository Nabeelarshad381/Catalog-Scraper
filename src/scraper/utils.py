import re
from urllib.parse import urljoin

def clean_text(text):
    """Fixes whitespace and handles empty text."""
    if not text:
        return ""
    return " ".join(text.split()).strip()

def normalize_price(price_str):
    """Extracts numeric price from strings like '$1,234.56'."""
    if not price_str:
        return 0.0
    # Search for digits, commas, and decimals
    match = re.search(r'[\d,]+\.?\d*', str(price_str))
    if match:
        try:
            return float(match.group().replace(',', ''))
        except ValueError:
            return 0.0
    return 0.0

def resolve_url(base, path):
    """Correctly joins relative links to the base URL."""
    if not path:
        return ""
    return urljoin(base, path)

def deduplicate(products):
    """Removes duplicate products based on their unique URL."""
    seen = set()
    unique = []
    for p in products:
        url = p.get('product_url')
        if url and url not in seen:
            seen.add(url)
            unique.append(p)
    return unique