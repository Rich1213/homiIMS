from django.shortcuts import render


def forecast_page(request):
    context = {
        "page_title": "需求預測",
        "layers": [
            {"layer": "L1", "name": "WMA", "status": "待實作", "note": "近 3 個月加權移動平均"},
            {"layer": "L2", "name": "趨勢", "status": "待實作", "note": "判斷成長與衰退"},
            {"layer": "L3", "name": "季節性", "status": "待實作", "note": "需 12 個月以上資料"},
            {"layer": "L4", "name": "促銷", "status": "待實作", "note": "促銷期需求修正"},
            {"layer": "L5", "name": "流量", "status": "待實作", "note": "GA4 / 廣告訊號"},
            {"layer": "L6", "name": "人工覆蓋", "status": "待實作", "note": "高優先權人工調整"},
        ],
    }
    return render(request, "forecast.html", context)
