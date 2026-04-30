重新產生毛與家庫存管理系統的假資料 Excel 檔案。

請執行以下步驟：
1. 執行 `python3 data/raw/generate_sample.py`
2. 確認輸出檔案 `data/raw/shopline_orders_sample.xlsx` 存在
3. 回報產生的訂單筆數、商品數、涵蓋月份範圍
4. 提示使用者：可前往 http://localhost:8080/upload 上傳此檔案測試系統
