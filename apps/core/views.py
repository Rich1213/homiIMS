from __future__ import annotations

from datetime import datetime

from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render


def health_check(request):
    db_status = "disconnected"
    try:
        connection.ensure_connection()
        db_status = "connected"
    except Exception:
        db_status = "disconnected"

    return JsonResponse(
        {
            "status": "ok",
            "env": settings.DJANGO_ENV,
            "db": db_status,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
    )


def dashboard(request):
    sample_predictions = [
        {
            "product": "毛與家 Omega-3 深海魚油",
            "channel": "Shopline",
            "avg_monthly_sales": 186,
            "stock_months": 8,
            "suggested_stock": 1500,
            "latest_month": "2026-03",
            "status": "需補貨",
        },
        {
            "product": "毛與家 腸胃益生菌",
            "channel": "momo",
            "avg_monthly_sales": 128,
            "stock_months": 6,
            "suggested_stock": 1000,
            "latest_month": "2026-03",
            "status": "觀察中",
        },
        {
            "product": "毛與家 關節保健粉",
            "channel": "PChome",
            "avg_monthly_sales": 74,
            "stock_months": 6,
            "suggested_stock": 500,
            "latest_month": "2026-03",
            "status": "穩定",
        },
    ]
    context = {
        "page_title": "營運儀表板",
        "kpi_cards": [
            {"label": "商品 SKU", "value": 38, "hint": "含單品與組合包"},
            {"label": "本月缺貨風險", "value": 5, "hint": "需優先追蹤"},
            {"label": "待補貨品項", "value": 8, "hint": "依 MOQ 進位後計算"},
            {"label": "最近匯入", "value": "Shopline", "hint": "2026-04-29 21:40"},
        ],
        "sample_predictions": sample_predictions,
        "default_months": 6,
        "overrides": {"魚油": 8, "組合包": "依 BOM 拆解"},
        "timeline_steps": [
            "先建立 Django 骨架與頁面框架",
            "再接商品主檔與標籤資料",
            "之後串接 Shopline / momo / PChome 匯入",
            "最後接預測與採購建議引擎",
        ],
    }
    return render(request, "index.html", context)


def sales_live(request):
    trend_points = [
        {"date": "04/01", "sales": 42},
        {"date": "04/02", "sales": 38},
        {"date": "04/03", "sales": 44},
        {"date": "04/04", "sales": 47},
        {"date": "04/05", "sales": 41},
        {"date": "04/06", "sales": 40},
        {"date": "04/07", "sales": 49},
        {"date": "04/08", "sales": 51},
        {"date": "04/09", "sales": 46},
        {"date": "04/10", "sales": 45},
        {"date": "04/11", "sales": 43},
        {"date": "04/12", "sales": 48},
        {"date": "04/13", "sales": 50},
        {"date": "04/14", "sales": 44},
        {"date": "04/15", "sales": 39},
        {"date": "04/16", "sales": 41},
        {"date": "04/17", "sales": 46},
        {"date": "04/18", "sales": 52},
        {"date": "04/19", "sales": 55},
        {"date": "04/20", "sales": 53},
        {"date": "04/21", "sales": 49},
        {"date": "04/22", "sales": 58},
        {"date": "04/23", "sales": 57},
        {"date": "04/24", "sales": 54},
        {"date": "04/25", "sales": 56},
        {"date": "04/26", "sales": 59},
        {"date": "04/27", "sales": 61},
        {"date": "04/28", "sales": 60},
        {"date": "04/29", "sales": 63},
        {"date": "04/30", "sales": 62},
    ]
    max_sales = max(point["sales"] for point in trend_points)
    min_sales = min(point["sales"] for point in trend_points)
    value_span = max(max_sales - min_sales, 1)
    chart_width = 860
    chart_height = 240
    left_padding = 18
    right_padding = 18
    top_padding = 16
    bottom_padding = 20
    inner_width = chart_width - left_padding - right_padding
    inner_height = chart_height - top_padding - bottom_padding

    svg_points = []
    chart_markers = []
    for index, point in enumerate(trend_points):
        x = left_padding + (inner_width * index / (len(trend_points) - 1))
        normalized = (point["sales"] - min_sales) / value_span
        y = top_padding + inner_height - (normalized * inner_height)
        svg_points.append(f"{x:.2f},{y:.2f}")
        if index in {0, 6, 13, 20, 29}:
            chart_markers.append(
                {
                    "left": f"{(index / (len(trend_points) - 1)) * 100:.2f}%",
                    "label": point["date"],
                }
            )

    context = {
        "page_title": "即時銷售",
        "summary_cards": [
            {"label": "YTD 累積營收", "value": "NT$ 12.48M", "hint": "含 Shopline、momo、PChome、線下通路"},
            {"label": "MTD 本月營收", "value": "NT$ 1.32M", "hint": "截至 2026-04-30 11:20"},
            {"label": "月目標達成率", "value": "88%", "hint": "本月目標 NT$ 1.50M"},
            {"label": "轉換率", "value": "--", "hint": "需串 GA4 / 廣告資料後正式啟用"},
            {"label": "ROAS", "value": "--", "hint": "需串 Meta / Google Ads 後正式啟用"},
        ],
        "month_context": {
            "focus_month": "2026 年 4 月",
            "update_policy": "API 通路自動同步，無 API 通路以 Excel 補登",
            "last_sync": "2026-04-30 11:10",
        },
        "channel_cards": [
            {"name": "Shopline 官網", "sales": "NT$ 620K", "share": "47%", "status": "API 自動同步"},
            {"name": "momo", "sales": "NT$ 310K", "share": "24%", "status": "API / 匯入待確認"},
            {"name": "PChome", "sales": "NT$ 185K", "share": "14%", "status": "Excel 匯入"},
            {"name": "線下通路", "sales": "NT$ 205K", "share": "15%", "status": "Excel 補登"},
        ],
        "trend_points": trend_points,
        "trend_svg_points": " ".join(svg_points),
        "chart_markers": chart_markers,
        "chart_max_sales": max_sales,
        "chart_mid_sales": round((max_sales + min_sales) / 2),
        "chart_min_sales": min_sales,
        "manager_report": [
            "今日銷售主力仍由官網魚油系列帶動，支撐本月 MTD 維持在目標的 88%。",
            "momo 本週有回穩跡象，但 PChome 仍偏弱，建議優先檢查活動曝光與商品排序。",
            "若月底熱度延續到下月上旬，日日好魚油與心樂活建議提早關注補貨節奏。",
        ],
        "top_products": [
            {"name": "日日好魚油", "revenue": "NT$ 248K", "units": 332, "trend": "成長 +18%"},
            {"name": "心樂活 心血管保健粉", "revenue": "NT$ 198K", "units": 251, "trend": "穩定"},
            {"name": "肌優股 皮毛保健粉", "revenue": "NT$ 166K", "units": 229, "trend": "成長 +9%"},
            {"name": "腸胃淨 腸胃保健粉", "revenue": "NT$ 142K", "units": 207, "trend": "觀察"},
        ],
        "sync_records": [
            {"source": "Shopline API", "window": "2026-04-01 ~ 2026-04-30", "result": "成功", "time": "11:10"},
            {"source": "momo 月報", "window": "2026-04", "result": "待補最新檔", "time": "09:20"},
            {"source": "PChome 月報", "window": "2026-04", "result": "人工上傳成功", "time": "08:55"},
            {"source": "線下通路 Excel", "window": "2026-04", "result": "人工上傳成功", "time": "08:40"},
        ],
    }
    return render(request, "sales_live.html", context)


def settings_page(request):
    context = {
        "page_title": "系統設定",
        "env": settings.DJANGO_ENV,
        "timezone": settings.TIME_ZONE,
        "language_code": settings.LANGUAGE_CODE,
        "supabase_url": settings.SUPABASE_URL or "尚未設定",
        "render_hostname": settings.RENDER_EXTERNAL_HOSTNAME or "本機開發中",
    }
    return render(request, "settings.html", context)
