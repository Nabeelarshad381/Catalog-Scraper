import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class Crawler:
    base_url = "https://webscraper.io/test-sites/e-commerce/static/"

    def __init__(self):
        self.session = requests.Session()

    def get_soup(self, url):
        try:
            resp = self.session.get(url, timeout=10)
            resp.raise_for_status()
            return BeautifulSoup(resp.text, 'html.parser')
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None

    def discover_categories(self):
        soup = self.get_soup(self.base_url)
        if not soup:
            return []
        categories = []
        # Assuming categories are in sidebar or main links
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('/test-sites/e-commerce/static/') and href.count('/') == 4:  # e.g., /test-sites/e-commerce/static/computers
                cat_url = urljoin(self.base_url, href)
                cat_name = a.text.strip()
                if cat_name and cat_url not in [c['url'] for c in categories]:
                    subcats = self.discover_subcategories(cat_url)
                    categories.append({'name': cat_name, 'url': cat_url, 'subcategories': subcats})
        return categories

    def discover_subcategories(self, cat_url):
        soup = self.get_soup(cat_url)
        if not soup:
            return []
        subcats = []
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('/test-sites/e-commerce/static/') and href.count('/') == 5:  # e.g., /test-sites/e-commerce/static/computers/laptops
                sub_url = urljoin(self.base_url, href)
                sub_name = a.text.strip()
                if sub_name and sub_url not in [s['url'] for s in subcats]:
                    subcats.append({'name': sub_name, 'url': sub_url})
        return subcats

    def get_paginated_pages(self, sub_url):
        pages = [sub_url]
        soup = self.get_soup(sub_url)
        if not soup:
            return pages
        pagination = soup.find('ul', class_='pagination')
        if pagination:
            for a in pagination.find_all('a', href=True):
                page_url = urljoin(self.base_url, a['href'])
                if page_url not in pages:
                    pages.append(page_url)
        return pages

    def get_product_links(self, page_url):
        soup = self.get_soup(page_url)
        if not soup:
            return []
        links = []
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('/test-sites/e-commerce/static/') and 'product' in href or href.count('/') >= 6:  # product detail
                link = urljoin(self.base_url, href)
                if link not in links:
                    links.append(link)
        return links