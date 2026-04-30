"""
庫存預測核心邏輯

支援兩種資料格式：
  1. Shopline 訂單格式：每列一筆訂單明細（含 建立時間、商品名稱、數量）
     → 系統自動按商品×月份彙總後計算
  2. 月銷量彙總格式：每列一筆月銷量（商品名稱、年月、銷售量）

計算方式：近 AVERAGE_MONTHS 個月的銷售均值 × 該商品的庫存月份
"""

from __future__ import annotations

import pandas as pd
from datetime import datetime
from dateutil.relativedelta import relativedelta
from src.config import (
    DEFAULT_STOCK_MONTHS,
    PRODUCT_STOCK_MONTHS_OVERRIDE,
    AVERAGE_MONTHS,
    SALES_COLUMNS,
)

# Shopline 訂單格式的日期欄位候選名稱
SHOPLINE_DATE_COLS = ["建立時間", "訂單日期", "created_at", "order_date"]
# Shopline 格式識別欄位（有這個欄位就視為 Shopline 訂單格式）
SHOPLINE_SIGNATURE_COL = "訂單編號"


def get_stock_months(product_name: str) -> int:
    """依商品名稱取得對應的庫存月份設定。"""
    name_lower = str(product_name).lower()
    for keyword, months in PRODUCT_STOCK_MONTHS_OVERRIDE.items():
        if keyword.lower() in name_lower:
            return months
    return DEFAULT_STOCK_MONTHS


def detect_column(df: pd.DataFrame, candidates: list[str]) -> str | None:
    """從 DataFrame 欄位名稱中，找出與候選清單相符的欄位。"""
    df_cols_lower = {c.lower(): c for c in df.columns}
    for candidate in candidates:
        if candidate.lower() in df_cols_lower:
            return df_cols_lower[candidate.lower()]
    return None


def is_shopline_format(df: pd.DataFrame) -> bool:
    """判斷是否為 Shopline 訂單逐筆格式。"""
    return SHOPLINE_SIGNATURE_COL in df.columns


def parse_shopline_orders(df: pd.DataFrame) -> pd.DataFrame:
    """
    將 Shopline 訂單格式（逐筆明細）彙總為月銷量格式：
    product | year_month | quantity
    """
    col_date = detect_column(df, SHOPLINE_DATE_COLS)
    col_product = detect_column(df, SALES_COLUMNS["product"])
    col_qty = detect_column(df, SALES_COLUMNS["quantity"])

    missing = []
    if not col_date:
        missing.append("建立時間/訂單日期")
    if not col_product:
        missing.append("商品名稱")
    if not col_qty:
        missing.append("數量")
    if missing:
        raise ValueError(f"Shopline 格式缺少欄位：{', '.join(missing)}")

    df = df[[col_product, col_date, col_qty]].copy()
    df.columns = ["product", "order_date", "quantity"]
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])

    # 取月份（截到年-月）
    df["year_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()

    # 彙總：按商品 × 月份加總
    monthly = (
        df.groupby(["product", "year_month"], as_index=False)["quantity"]
        .sum()
    )
    return monthly


def normalize_sales_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    將匯入的銷售資料標準化為固定欄位格式：
    product | year_month | quantity

    自動判斷 Shopline 訂單格式或月銷量彙總格式。
    """
    if is_shopline_format(df):
        return parse_shopline_orders(df)

    # 月銷量彙總格式
    col_product = detect_column(df, SALES_COLUMNS["product"])
    col_ym = detect_column(df, SALES_COLUMNS["year_month"])
    col_qty = detect_column(df, SALES_COLUMNS["quantity"])

    missing = []
    if not col_product:
        missing.append("商品名稱")
    if not col_ym:
        missing.append("年月/月份")
    if not col_qty:
        missing.append("銷售量/數量")
    if missing:
        raise ValueError(f"找不到必要欄位：{', '.join(missing)}")

    result = df[[col_product, col_ym, col_qty]].copy()
    result.columns = ["product", "year_month", "quantity"]
    result["quantity"] = pd.to_numeric(result["quantity"], errors="coerce").fillna(0)
    result["year_month"] = pd.to_datetime(result["year_month"], errors="coerce")
    result = result.dropna(subset=["year_month"])
    return result


def calculate_predictions(df: pd.DataFrame, reference_date: datetime | None = None) -> pd.DataFrame:
    """
    計算各商品的建議備貨量。

    Args:
        df: 已標準化的銷售資料 (product, year_month, quantity)
        reference_date: 計算基準月份，預設為當月

    Returns:
        DataFrame，欄位：
        product | avg_monthly_sales | stock_months | suggested_stock | latest_month
    """
    if reference_date is None:
        reference_date = datetime.now()

    # 取近 AVERAGE_MONTHS 個月的起始月
    start_month = reference_date - relativedelta(months=AVERAGE_MONTHS)

    recent = df[df["year_month"] > start_month].copy()

    results = []
    for product, group in df.groupby("product"):
        recent_group = recent[recent["product"] == product]
        avg_sales = recent_group["quantity"].sum() / AVERAGE_MONTHS
        stock_months = get_stock_months(product)
        suggested = round(avg_sales * stock_months)
        latest_month = group["year_month"].max()

        results.append(
            {
                "product": product,
                "avg_monthly_sales": round(avg_sales, 1),
                "stock_months": stock_months,
                "suggested_stock": suggested,
                "latest_month": latest_month.strftime("%Y-%m") if pd.notna(latest_month) else "-",
            }
        )

    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values("suggested_stock", ascending=False).reset_index(drop=True)
    return result_df


def load_sales_file(filepath: str) -> pd.DataFrame:
    """讀取 CSV 或 Excel 銷售資料檔案並標準化。"""
    if filepath.endswith(".csv"):
        df = pd.read_csv(filepath, encoding="utf-8-sig")
    else:
        df = pd.read_excel(filepath)
    return normalize_sales_df(df)
