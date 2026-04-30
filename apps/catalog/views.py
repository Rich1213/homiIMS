from django.shortcuts import render


def product_list(request):
    context = {
        "page_title": "商品管理",
        "products": [
            {"name": "毛與家 Omega-3 深海魚油", "sku": "HOMI-FISH-001", "abc": "A", "tags": ["魚油", "皮毛"]},
            {"name": "毛與家 腸胃益生菌", "sku": "HOMI-GUT-002", "abc": "A", "tags": ["腸胃", "日常保養"]},
            {"name": "毛與家 關節保健粉", "sku": "HOMI-JOINT-003", "abc": "B", "tags": ["關節", "熟齡犬貓"]},
            {"name": "毛與家 魚油組合包", "sku": "HOMI-BUNDLE-004", "abc": "B", "tags": ["組合包", "BOM"]},
        ],
    }
    return render(request, "products.html", context)
