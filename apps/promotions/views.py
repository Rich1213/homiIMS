from django.shortcuts import render


def promotions_page(request):
    context = {
        "page_title": "促銷行事曆",
        "campaigns": [
            {"name": "母親節暖身檔", "period": "2026-05-01 ~ 2026-05-10", "impact": "+25%"},
            {"name": "618 大檔預備", "period": "2026-06-01 ~ 2026-06-18", "impact": "+40%"},
        ],
    }
    return render(request, "promotions.html", context)
