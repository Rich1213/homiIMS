# CURRENT_STATUS

> 最後更新：2026-04-30
>
> 這份文件是多人 / 多 AI 換手時的**現況單一入口**。  
> 先看這份，再看 `AGENTS.md`、`開發計畫.md`、`實作啟動規格_v1.md`。

---

## 1. 專案目前狀態

- **文件架構已定案為 Django**
- **Django 專案骨架已建立並可啟動**
- **Django 預設 migration 已完成**
- **首頁、/health 與第一版 UI skeleton 已落地**
- **Flask 原型檔仍存在，但不再是主開發入口**
- **尚未開始第一批業務 models / migrations 實作**
- **尚未接上正式 Supabase 三環境**
- **尚未部署到 Render**

一句話描述：

> **規劃已收斂，Django 骨架與 UI skeleton 已起跑。**

---

## 2. 已完成的定案

### 技術棧

- Python 3.11
- Django 5.x
- Supabase Postgres
- Django ORM
- Django Auth
- Django Templates
- Pandas
- openpyxl
- Chart.js
- Gunicorn
- Render

### Hosting

- 平台：Render
- 區域：Singapore
- 初期：免費 Web Service 啟動
- 正式資料庫：Supabase Postgres

### 三環境策略

- `development`：本機 + Supabase dev
- `staging`：Render Singapore + Supabase staging
- `production`：Render Singapore + Supabase prod

### 命名規則

- GitHub 分支：`main` / `develop` / `feature/<topic>`
- Supabase：`homi-ims-dev` / `homi-ims-staging` / `homi-ims-prod`
- Render：`homi-ims-staging` / `homi-ims-prod`

---

## 3. 目前 repo 真實狀況

### 已存在

- `app.py`：Flask 原型入口
- `src/inventory.py`：現有預測/處理邏輯來源之一
- `src/config.py`：舊 Flask 設定
- `manage.py`
- `config/`：Django settings / urls / wsgi / asgi
- `apps/`：core、catalog、sales、inventory、forecast、promotions、analytics 骨架
- `templates/base.html` 與多個 Django 頁面骨架
- `templates/index.html`：已改為 Django dashboard skeleton
- `static/js/app.js`
- `static/js/charts.js`
- `requirements.txt`：已切換為 Django 版依賴
- `.env.example`
- `.gitignore`
- `CURRENT_STATUS.md`
- `Django_skeleton_任務清單_v1.md`
- `render.yaml.example`
- `實作啟動規格_v1.md`

### 尚未存在 / 尚未完成

- 第一批業務 model 欄位定義
- 自訂 app migrations
- Django Admin 註冊
- Supabase dev / staging / prod 實際連線
- Render staging 正式部署設定

---

## 4. 文件與程式的差異

這是目前最容易讓接手者誤判的地方：

- `AGENTS.md` / `CLAUDE.md` / `開發計畫.md` 已經以 **Django 目標架構** 為準
- repo 現在同時存在 **Flask 舊原型** 與 **Django 新骨架**

因此：

- **不要再把 Flask 當成主要開發入口**
- **新功能一律落在 Django skeleton 上**
- 若需參考舊邏輯，可讀 `src/inventory.py`，但要搬到 Django app 架構內

---

## 5. 下一步優先順序

1. 建立 `homi-ims-dev` Supabase 專案
2. 建立第一批核心 models 與 migration
3. 先補 `匯入驗證中心` 與 `即時銷售正式資料串接`
4. 補 `操作稽核 log` 與 `人工覆核流程`
5. 再接 Django Admin 與 Render staging

---

## 6. 本次已完成

- `SKELETON-01`：建立 `manage.py`、`config/settings.py`、`config/urls.py`、`wsgi.py`、`asgi.py`
- `SKELETON-02`：建立 `apps/core`、`catalog`、`sales`、`inventory`、`forecast`、`promotions`、`analytics`
- `SKELETON-03`：`.env.example` 欄位已接入 `settings.py`
- `SKELETON-04`：`GET /health` 可回傳 `status`、`env`、`db`
- `SKELETON-05`：首頁已接到 Django
- `IMS-07` ~ `IMS-09`：已建立 base layout、導覽列、Dashboard、商品管理、上傳、庫存、預測、採購頁骨架
- 已新增 `即時銷售` prototype 頁面，含 YTD、MTD、目標達成率、轉換率、ROAS、通路表現與同步紀錄骨架
- 即時銷售頁已改為更接近圖表的趨勢呈現，並新增「AI 店長一日戰報」摘要區
- UI 配色已同步 HOMI 官網主色系，主色改為 `#936c43`，強調色改為 `#e35b00`
- UI 與主要文件詞彙已統一改用台灣慣用的「通路」，不再使用「渠道」
- MVP 已重新分成三層優先級，並正式納入：匯入驗證中心、操作稽核 log、例外處理工作台、人工覆核後寫入關鍵決策
- Notion `毛與家庫存管理` 專案已新增 `IMS-17`～`IMS-20`，並以 `截止日期` 日期區間完成 gantt 排程；未完成任務皆已避開週六、週日
- 驗證結果：
  - `manage.py check` 成功
  - `manage.py migrate` 成功
  - `GET /health` 成功
  - `GET /` 成功

---

## 7. 本機環境提醒

- 這台機器的系統 `python3` 是 **3.9.6**
- Django 5.x 需使用較新的 Python runtime
- 本次驗證使用的 runtime：
  - `/Users/richmac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`
- 若其他 AI 接手後發現 `python3 manage.py ...` 裝不起 Django 5.x，先檢查 Python 版本，不要誤以為專案設定有問題

---

## 8. 多 AI 協作提醒

- 文件修改前，先以 `CURRENT_STATUS.md` 為準
- 若任務會改架構，先同步更新 `AGENTS.md` / `開發計畫.md`
- 若任務只是實作，不要私自改技術棧
- 若發現文件與程式不一致，優先在這份文件補註記

---

## 9. 相關文件入口

- 協作規則：[AGENTS.md](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/AGENTS.md)
- 任務主清單：[開發計畫.md](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/開發計畫.md)
- 實作規格：[實作啟動規格_v1.md](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/實作啟動規格_v1.md)
- Render 範本：[render.yaml.example](/Users/richmac/Library/CloudStorage/GoogleDrive-chun.hsin2009@gmail.com/我的雲端硬碟/工作/Mediadrive/毛與家庫存管理/render.yaml.example)
