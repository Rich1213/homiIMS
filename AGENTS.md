# AGENTS.md — 毛與家多通路電商庫存管理系統

> 給所有參與開發的 LLM 的專案說明書。開始任何任務前請先完整閱讀本文件。

**進入專案前先讀：** [CURRENT_STATUS.md](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/CURRENT_STATUS.md)

---

## 專案概述

**HOMI 毛與家**（寵物保健品品牌）的多通路庫存管理系統。
透過三通路（官網 Shopline、momo、PChome）銷售資料，以科學化預測引擎計算建議備貨量，並管理各通路寄倉庫存。

**核心技術棧：** Python 3.11 + Django 5.x + Supabase（PostgreSQL）+ Pandas + Chart.js

> 註：目前程式碼庫仍保留 Flask 原型檔案；本文件自此以下以 **Django 目標架構** 為準。

**Hosting 定案（v1）：** 採用 **Render** 作為部署平台，初期使用免費方案啟動，部署區域固定為 **Singapore**；不採用 Vercel 與 Railway 作為第一階段正式方案。

---

## 快速啟動

```bash
# 安裝套件（首次）
pip3 install -r requirements.txt

# 執行資料庫 migration
python3 manage.py migrate

# 啟動開發伺服器（port 8080）
python3 manage.py runserver 8080
# → 開啟 http://localhost:8080
```

---

## 專案結構

```
毛與家庫存管理/
├── AGENTS.md               ← 你現在在讀的這份文件
├── 系統規格書.md            ← 完整功能規格（v1.2）
├── 開發計畫.md              ← 各 Phase 詳細任務清單
├── manage.py               ← Django 管理指令入口（runserver、migrate、seed）
├── requirements.txt
│
├── config/
│   ├── settings.py         ← Django 全域設定（Supabase、APP、Middleware）
│   ├── urls.py             ← 專案級 URL 路由
│   ├── wsgi.py             ← Gunicorn / WSGI 入口
│   └── asgi.py             ← ASGI 入口（預留）
│
├── apps/
│   ├── catalog/            ← 商品、標籤、通路 SKU 對應
│   ├── inventory/          ← 庫存快照、在途訂單、採購建議
│   ├── sales/              ← 各通路銷售匯入與彙總
│   ├── forecast/           ← 預測引擎模組
│   │   ├── wma.py          ← Layer 1 加權移動平均
│   │   ├── trend.py        ← Layer 2 趨勢偵測
│   │   ├── seasonality.py  ← Layer 3 季節性係數
│   │   ├── promotion.py    ← Layer 4 促銷調整
│   │   ├── traffic.py      ← Layer 5 流量訊號
│   │   └── engine.py       ← 整合 6 層訊號的主引擎
│   ├── promotions/         ← 促銷行事曆與套用規則
│   └── analytics/          ← 儀表板、分析、預警
│
├── templates/              ← Django Templates
│   ├── base.html           ← 共用佈局（導覽列、Flash 訊息）
│   ├── index.html          ← 儀表板
│   ├── upload.html         ← 資料上傳
│   ├── products.html       ← 商品管理
│   ├── tags.html           ← 標籤管理
│   ├── inventory.html      ← 庫存輸入
│   ├── promotions.html     ← 促銷行事曆
│   ├── forecast.html       ← 需求預測詳情
│   ├── purchase.html       ← 採購建議
│   ├── analytics.html      ← 銷售分析
│   └── settings.html       ← 系統設定
│
├── static/
│   ├── css/style.css
│   └── js/
│       ├── charts.js       ← Chart.js 圖表初始化
│       └── app.js          ← 通用 JS
│
├── data/
│   ├── raw/                ← 原始匯入檔案
│   │   └── generate_sample.py
│   └── processed/          ← 處理後暫存
│
├── uploads/                ← 使用者上傳的檔案（不進 git）
├── output/                 ← 系統匯出的 Excel
└── .Codex/
    └── commands/           ← Skill 指令檔
```

---

## 核心業務規則（必讀，勿更動）

| 規則 | 說明 |
|------|------|
| **前置時間預設 180 天（6 個月）** | 自有品牌委外製造，從下生產單到成品入庫約 6 個月；可逐個商品覆蓋 |
| **最小下單量（MOQ）500 瓶** | 每張生產訂單最少 500 瓶，採購建議數量需無條件進位至 500 的倍數 |
| **委外製造兩段工廠** | 製造工廠（保健品生產）→ 包裝工廠（成品包裝），庫存只追蹤成品；原料/包材庫存在工廠端，不納入系統 |
| **預設庫存目標 6 個月** | 所有商品預設備貨 6 個月用量 |
| **魚油類 → 8 個月** | 商品名稱含「魚油」者，目標庫存月份改為 8 個月（透過規則標籤實作，非硬編碼）|
| **組合包需拆解到單品** | 帶「組合包」標籤的商品，採購建議需透過 BOM 表換算成單品採購量 |
| **規則優先序** | 手動設定 > 規則標籤 > 系統預設 |
| **ABC 自動計算** | 依近 3 個月各通路加總銷售額排名：前 20% → A，20%～70% → B，後 30% → C，每月更新 |

---

## 預測引擎架構（6 層訊號）

```
最終預測量 = WMA（L1） × 趨勢係數（L2）
           × 季節性係數（L3，需 12 個月以上資料）
           × 促銷係數（L4，有活動時啟用）
           × 流量修正（L5，新品或有 GA4 資料時啟用）
           ← 人工覆蓋（L6，存在時取代所有層結果）
```

詳細公式見 `系統規格書.md` 第 7 節。

---

## 資料庫

- **引擎：** Supabase（雲端 PostgreSQL）
- **ORM：** Django ORM（各 app 的 `models.py`）
- **初始化：** `python3 manage.py migrate`
- **備份：** 透過 Supabase 自動備份機制與匯出功能管理

**核心資料表：** `products`、`tags`、`product_tags`、`product_channel_mapping`、`sales`、`inventory_snapshot`、`in_transit_detail`、`channel_min_stock`、`promotions`、`promotion_targets`、`forecast_overrides`、`traffic_signals`

---

## Hosting 定案

- **平台：** Render
- **部署區域：** Singapore
- **啟動策略：** 先以免費 Web Service 驗證 MVP 與內部流程
- **資料庫策略：** 正式資料庫以 Supabase Postgres 為主，不使用 Render Free Postgres 作為正式資料庫
- **不採用平台：** Vercel（較偏 frontend / functions）、Railway（免費層限制較多）

**升級條件**
- 內部團隊開始每日使用，需避免免費服務限制
- 需要穩定排程、避免免費資源暫停
- 需要正式自訂網域與較高穩定性
- 需要長期保留正式資料與部署紀錄

---

## 三環境策略（v1）

這套流程**符合一般正式開發流程**，只是依照小團隊與內部系統需求做簡化，不走過重的企業級流程。

- **開發環境（Development）**
- 位置：開發者本機
- 程式碼：以 GitHub 作為版本控制主倉庫
- 應用程式：本機 `python3 manage.py runserver 8080`
- 資料庫：Supabase 開發專案或本機測試資料
- 用途：功能開發、畫面調整、ETL 規則實作

- **測試環境（Staging / UAT）**
- 位置：Render Singapore
- 應用程式：Render Web Service
- 資料庫：Supabase staging / dev 專案
- 用途：內部試用、驗證部署、驗證環境變數、驗證權限與匯入流程

- **正式環境（Production）**
- 位置：Render Singapore
- 應用程式：Render 正式服務
- 資料庫：Supabase production 專案
- 用途：正式內部營運使用

**流程原則**
- GitHub 是版本管理與協作中心，不等於部署平台
- Render 在開發初期不是必需；接近可用時再建立測試環境
- 正式資料不得與開發/測試資料混用
- 環境變數、API keys、資料庫連線字串需分環境管理

## 命名規則（v1）

- **GitHub 分支：** `main`（正式）、`develop`（整合）、`feature/<topic>`（功能開發）
- **Supabase 專案：** `homi-ims-dev`、`homi-ims-staging`、`homi-ims-prod`
- **Render 服務：** `homi-ims-staging`、`homi-ims-prod`
- **環境識別：** `DJANGO_ENV=development|staging|production`
- **設定檔：** 以單一 `.env` 載入對應環境變數，欄位定義以 `.env.example` 為準

**實作參考**
- 詳細骨架與部署規格見 [實作啟動規格_v1.md](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/實作啟動規格_v1.md)
- Render Blueprint 參考見 [render.yaml.example](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/render.yaml.example)

---

## API 路由規範

| 方法 | 路徑 | 說明 |
|------|------|------|
| GET | `/` | 儀表板 |
| GET | `/sales-live/` | 即時銷售總覽 |
| GET/POST | `/upload` | 資料上傳 |
| GET | `/products` | 商品清單 |
| POST | `/products/<id>/tags` | 更新商品標籤 |
| GET | `/tags` | 標籤管理頁 |
| GET | `/inventory` | 庫存輸入頁 |
| POST | `/inventory/update` | 更新庫存快照 |
| GET | `/promotions` | 促銷行事曆 |
| GET | `/forecast` | 預測詳情 |
| GET | `/purchase` | 採購建議 |
| GET | `/purchase/export` | 匯出採購建議 Excel |
| GET | `/analytics` | 銷售分析 |
| GET | `/settings` | 系統設定 |
| GET | `/api/predictions` | JSON 預測結果 |

---

## 開發規範

1. **語言：** 繁體中文介面、程式碼註解可用中文
2. **樣式：** 延續 `static/css/style.css` 現有設計系統（主色 `#2d5a27`，綠色調）
3. **模板：** 所有頁面繼承 `templates/base.html`
4. **資料庫操作：** 統一透過 Django ORM，禁止直接寫 raw SQL
5. **錯誤處理：** 使用 Django messages framework（`success` / `error`）回傳使用者訊息
6. **Excel 匯出：** 統一使用 openpyxl，輸出至 `output/` 資料夾
7. **預測引擎：** 各層訊號獨立成函數，方便單獨測試與替換

---

## 目前開發狀態

> 更新此區塊以追蹤進度

- [x] 專案初始化（資料夾、原型 app、假資料）
- [x] 系統規格書 v1.2 完成
- [x] 開發計畫確認
- [x] Django 架構遷移規劃完成
- [ ] **Phase 1**：資料庫、商品管理、標籤系統、多通路上傳 ← **目前階段**
- [ ] Phase 2：預測引擎、安全庫存、採購建議
- [ ] Phase 3：庫存現況輸入、多通路庫存視圖
- [ ] Phase 4：促銷行事曆、季節性、流量訊號
- [ ] Phase 5：儀表板視覺化、報表匯出

---

## 常用指令

```bash
python3 manage.py runserver 8080  # 啟動開發伺服器
python3 manage.py migrate         # 套用資料庫 migration
python3 manage.py seed            # 載入假資料（自訂 management command）
python3 data/raw/generate_sample.py  # 重新產生假資料 Excel
```

---

## 待補充資料（業主提供後更新）

- [ ] momo 月報範例檔（確認欄位格式）
- [ ] PChome 月報範例檔（確認欄位格式）
- [ ] 組合包 BOM 表（組合包 / 單品 / 數量）
- [ ] 商品分類標籤表（保健功能、目標族群等）
- [ ] 各促銷檔期需求倍數（待實際月銷量確認）
