import csv
from collections import defaultdict

def export_products(products):
    with open('data/products.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['category', 'subcategory', 'title', 'price', 'product_url', 'image_url', 'description', 'reviews', 'specs', 'source_page']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in products:
            writer.writerow({k: p.get(k, '') for k in fieldnames})

def export_summary(products, duplicates_removed):
    summary = defaultdict(lambda: {'count': 0, 'prices': [], 'missing_desc': 0})
    for p in products:
        sub = p.get('subcategory', '')
        summary[sub]['count'] += 1
        summary[sub]['prices'].append(p.get('price', 0))
        if not p.get('description', ''):
            summary[sub]['missing_desc'] += 1

    with open('data/category_summary.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['subcategory', 'total_products', 'avg_price', 'min_price', 'max_price', 'missing_descriptions', 'duplicates_removed'])
        for sub, data in summary.items():
            prices = [p for p in data['prices'] if p > 0]
            avg = sum(prices)/len(prices) if prices else 0
            min_p = min(prices) if prices else 0
            max_p = max(prices) if prices else 0
            writer.writerow([sub, data['count'], f"{avg:.2f}", f"{min_p:.2f}", f"{max_p:.2f}", data['missing_desc'], duplicates_removed])