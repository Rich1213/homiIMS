from django.shortcuts import render


def inventory_page(request):
    context = {
        "page_title": "庫存現況",
        "snapshots": [
            {"product": "毛與家 Omega-3 深海魚油", "on_hand": 420, "in_transit": 1000, "channel": "主倉"},
            {"product": "毛與家 腸胃益生菌", "on_hand": 260, "in_transit": 500, "channel": "momo 寄倉"},
            {"product": "毛與家 關節保健粉", "on_hand": 188, "in_transit": 0, "channel": "PChome 寄倉"},
        ],
    }
    return render(request, "inventory.html", context)


def purchase_page(request):
    context = {
        "page_title": "採購建議",
        "recommendations": [
            {"product": "毛與家 Omega-3 深海魚油", "forecast": 1488, "lead_time": "180 天", "suggested_order": 1500},
            {"product": "毛與家 腸胃益生菌", "forecast": 812, "lead_time": "180 天", "suggested_order": 1000},
            {"product": "毛與家 魚油組合包", "forecast": 540, "lead_time": "依 BOM", "suggested_order": "拆解為單品"},
        ],
    }
    return render(request, "purchase.html", context)
