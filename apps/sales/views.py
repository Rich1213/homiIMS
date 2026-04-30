from django.contrib import messages
from django.shortcuts import render


def upload_page(request):
    if request.GET.get("demo") == "1":
        messages.success(request, "這是 Django messages 骨架示範，之後會接真的上傳流程。")

    context = {
        "page_title": "資料上傳",
        "platforms": [
            {"name": "Shopline", "format": "訂單匯出 / 月銷量彙總"},
            {"name": "momo", "format": "月報表"},
            {"name": "PChome", "format": "月報表"},
            {"name": "線下通路", "format": "人工整理 Excel"},
        ],
    }
    return render(request, "upload.html", context)
