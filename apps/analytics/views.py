from django.shortcuts import render


def analytics_page(request):
    context = {
        "page_title": "銷售分析",
        "highlights": [
            {"label": "近 30 天成長最快", "value": "Omega-3 深海魚油"},
            {"label": "最需注意缺貨", "value": "腸胃益生菌"},
            {"label": "毛利穩定主力", "value": "關節保健粉"},
        ],
    }
    return render(request, "analytics.html", context)
