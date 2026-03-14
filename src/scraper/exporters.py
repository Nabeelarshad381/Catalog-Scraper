import csv
import os

def export_to_csv(data, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    if not data:
        return
    keys = data[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)

def generate_summary(products, original_count, filename):
    summary = []
    # Get unique subcategories present in the data
    subcats = sorted(list(set(p['subcategory'] for p in products)))
    
    total_removed = original_count - len(products)
    
    for sub in subcats:
        sub_items = [p for p in products if p['subcategory'] == sub]
        # Ensure we only calculate with numeric prices
        prices = [p['price'] for p in sub_items if isinstance(p['price'], (int, float))]
        
        summary.append({
            'subcategory': sub,
            'total_products': len(sub_items),
            'avg_price': round(sum(prices) / len(prices), 2) if prices else 0.0,
            'min_price': min(prices) if prices else 0.0,
            'max_price': max(prices) if prices else 0.0,
            'missing_descriptions': sum(1 for p in sub_items if p.get('description') == "No description available"),
            'duplicates_removed': total_removed if sub == subcats[0] else 0 # Attribute total to first row
        })
    export_to_csv(summary, filename)