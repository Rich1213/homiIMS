# ======================================================
# 庫存預測設定
# ======================================================

# 預設庫存月份 (近3個月均值 × 此數值 = 建議備貨量)
DEFAULT_STOCK_MONTHS = 6

# 特定商品的庫存月份覆蓋設定
# key: 商品名稱關鍵字 (模糊比對，不分大小寫)
# value: 庫存月份數
PRODUCT_STOCK_MONTHS_OVERRIDE = {
    "魚油": 8,
}

# 近N個月的銷售均值計算
AVERAGE_MONTHS = 3

# 上傳檔案允許的格式
ALLOWED_EXTENSIONS = {"xlsx", "xls", "csv"}

# 上傳資料夾路徑 (相對於 app.py)
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

# 預期的銷售資料欄位名稱 (可依實際匯出格式調整)
SALES_COLUMNS = {
    "product": ["商品名稱", "品名", "product", "商品", "名稱"],
    "year_month": ["年月", "月份", "year_month", "date", "日期"],
    "quantity": ["銷售量", "銷售數量", "數量", "qty", "quantity", "出貨量"],
}
