"""
產生 Shopline 格式假資料，供測試用。
執行：python3 data/raw/generate_sample.py
"""

import random
import pandas as pd
from datetime import datetime, timedelta

random.seed(42)

# 代表性商品（名稱 + 單價 + 每月基礎銷量）
PRODUCTS = [
    ("HOMI毛與家 心樂活 心血管保健粉",          980,  (55, 90)),
    ("HOMI毛與家 肌優股 皮毛x呼吸道保健粉",      980,  (38, 65)),
    ("HOMI毛與家 日日好魚油",                   880,  (42, 70)),   # 魚油 × 8個月
    ("HOMI毛與家 晶亮眼 眼睛保健粉",            980,  (20, 38)),
    ("HOMI毛與家 好關膝 關節保健粉",            980,  (18, 32)),
    ("HOMI毛與家 藻免疫 免疫保健膠囊",           980,  (15, 28)),
    ("HOMI毛與家 腸胃淨 腸胃保健粉",            980,  (14, 26)),
    ("HOMI毛與家 智多星 熟齡思緒保健粉",         980,  (10, 20)),
    ("HOMI毛與家 泌可通 泌尿道保健粉",           980,   (8, 16)),
    ("HOMI毛與家 好腎利 腎臟保健粉",            980,   (6, 14)),
    ("HOMI毛與家 日日好魚油 超值三盒組",        2340,  (12, 22)),   # 魚油 × 8個月
    ("HOMI毛與家【護膚免疫保健組】一口鴨鴨+肌優股+藻免疫", 1680, (8, 16)),
    ("HOMI毛與家【全面守護組】魚油+肌優股+藻免疫", 2280,  (6, 12)),
    ("HOMI毛與家【補氣健心升級組】日日好魚油+心樂活", 1760, (9, 18)),
    ("HOMI毛與家 心樂活 心血管保健粉 超值90入",  1380,  (14, 24)),
]

# 月份範圍：2025-11 ~ 2026-04（6個月）
MONTHS = pd.date_range("2025-11-01", periods=6, freq="MS")

STATUS_OPTIONS = ["已完成", "已完成", "已完成", "已出貨", "處理中"]
PAYMENT_OPTIONS = ["信用卡", "信用卡", "LINE Pay", "超商取貨付款", "ATM 轉帳"]

orders = []
order_id = 240001

for month_start in MONTHS:
    month_str = month_start.strftime("%Y-%m")
    # 每月天數
    if month_start.month == 2:
        days = 28
    elif month_start.month in [4, 6, 9, 11]:
        days = 30
    else:
        days = 31

    for product_name, unit_price, (qty_min, qty_max) in PRODUCTS:
        # 該商品本月訂單數（每張訂單 1~3 件）
        monthly_qty = random.randint(qty_min, qty_max)
        orders_this_month = []
        remaining = monthly_qty
        while remaining > 0:
            qty = min(random.randint(1, 3), remaining)
            remaining -= qty
            day = random.randint(1, days)
            hour = random.randint(8, 22)
            minute = random.randint(0, 59)
            order_date = month_start.replace(day=day, hour=hour, minute=minute)
            orders_this_month.append((order_date, qty))

        for order_date, qty in orders_this_month:
            orders.append({
                "訂單編號": f"SL{order_id:07d}",
                "建立時間": order_date.strftime("%Y/%m/%d %H:%M:%S"),
                "訂單狀態": random.choice(STATUS_OPTIONS),
                "付款方式": random.choice(PAYMENT_OPTIONS),
                "商品名稱": product_name,
                "規格": "",
                "數量": qty,
                "單價": unit_price,
                "小計": unit_price * qty,
            })
            order_id += 1

df = pd.DataFrame(orders)
df = df.sort_values("建立時間").reset_index(drop=True)

output_path = "data/raw/shopline_orders_sample.xlsx"
df.to_excel(output_path, index=False)
print(f"已產生假資料：{output_path}")
print(f"共 {len(df)} 筆訂單明細，涵蓋 {len(PRODUCTS)} 種商品 × 6 個月")
print("\n欄位說明（Shopline 訂單匯出格式）：")
for col in df.columns:
    print(f"  - {col}")
