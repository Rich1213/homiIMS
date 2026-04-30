"""
毛與家庫存管理系統 - Flask 主應用
"""

import os
import io
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, send_file, jsonify
import pandas as pd

from src.config import UPLOAD_FOLDER, OUTPUT_FOLDER, ALLOWED_EXTENSIONS, DEFAULT_STOCK_MONTHS, PRODUCT_STOCK_MONTHS_OVERRIDE
from src.inventory import load_sales_file, calculate_predictions

app = Flask(__name__)
app.secret_key = "maojiafamily-inventory-2024"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16MB

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# 在記憶體中暫存最近一次的銷售資料與預測結果
_cached_sales_df = None
_cached_predictions = None
_cached_filename = None


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template(
        "index.html",
        predictions=_cached_predictions.to_dict("records") if _cached_predictions is not None else None,
        filename=_cached_filename,
        default_months=DEFAULT_STOCK_MONTHS,
        overrides=PRODUCT_STOCK_MONTHS_OVERRIDE,
        now=datetime.now().strftime("%Y-%m-%d %H:%M"),
    )


@app.route("/upload", methods=["POST"])
def upload():
    global _cached_sales_df, _cached_predictions, _cached_filename

    if "file" not in request.files:
        flash("請選擇檔案", "error")
        return redirect(url_for("index"))

    file = request.files["file"]
    if file.filename == "":
        flash("請選擇檔案", "error")
        return redirect(url_for("index"))

    if not allowed_file(file.filename):
        flash("不支援的檔案格式，請上傳 .xlsx / .xls / .csv", "error")
        return redirect(url_for("index"))

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    try:
        _cached_sales_df = load_sales_file(filepath)
        _cached_predictions = calculate_predictions(_cached_sales_df)
        _cached_filename = file.filename
        flash(f"成功載入 {len(_cached_sales_df)} 筆銷售記錄，共 {_cached_predictions['product'].nunique()} 個商品", "success")
    except ValueError as e:
        flash(f"資料格式錯誤：{e}", "error")
    except Exception as e:
        flash(f"處理失敗：{e}", "error")

    return redirect(url_for("index"))


@app.route("/export")
def export():
    if _cached_predictions is None:
        flash("請先上傳銷售資料", "error")
        return redirect(url_for("index"))

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        _cached_predictions.rename(columns={
            "product": "商品名稱",
            "avg_monthly_sales": f"近{3}個月平均月銷量",
            "stock_months": "庫存月份",
            "suggested_stock": "建議備貨量",
            "latest_month": "最新銷售月份",
        }).to_excel(writer, index=False, sheet_name="庫存預測")

    output.seek(0)
    filename = f"庫存預測_{datetime.now().strftime('%Y%m%d')}.xlsx"
    return send_file(
        output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=filename,
    )


@app.route("/download-sample")
def download_sample():
    sample_path = os.path.join("data", "raw", "shopline_orders_sample.xlsx")
    if not os.path.exists(sample_path):
        flash("範例檔案不存在，請先執行 generate_sample.py", "error")
        return redirect(url_for("index"))
    return send_file(
        sample_path,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name="shopline_orders_sample.xlsx",
    )


@app.route("/api/predictions")
def api_predictions():
    if _cached_predictions is None:
        return jsonify({"error": "尚未載入資料"}), 400
    return jsonify(_cached_predictions.to_dict("records"))


if __name__ == "__main__":
    app.run(debug=True, port=8080)
