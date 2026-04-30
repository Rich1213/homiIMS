# Django Skeleton 任務清單 v1

> 目的：把第一版 Django 骨架拆成可以分派、可以換手、可以逐步驗收的任務。

---

## 任務原則

- 先求 Django 專案可啟動
- 先把骨架建立好，再搬 Flask 功能
- 不要一開始就把所有頁面與資料模型一次塞進去

---

## SKELETON-01 建立 Django 專案入口

**目標**

建立最小可啟動 Django 專案。

**涉及檔案**

- `manage.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `config/wsgi.py`
- `config/asgi.py`

**完成標準**

- [ ] `python3 manage.py check` 成功
- [ ] `python3 manage.py runserver 8080` 可啟動

---

## SKELETON-02 建立基礎 app 結構

**目標**

建立 app 目錄與最小檔案。

**涉及 app**

- `apps/core`
- `apps/catalog`
- `apps/sales`
- `apps/inventory`
- `apps/forecast`
- `apps/promotions`
- `apps/analytics`

**每個 app 至少建立**

- `__init__.py`
- `apps.py`
- `urls.py`
- 視需要建立 `views.py`, `models.py`, `admin.py`

**完成標準**

- [ ] 所有 app 已加入 `INSTALLED_APPS`
- [ ] 專案可正常啟動

---

## SKELETON-03 接好基礎設定

**目標**

讓 Django 正式使用 `.env` 設定。

**重點**

- `DJANGO_ENV`
- `DJANGO_DEBUG`
- `DJANGO_SECRET_KEY`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `DATABASE_URL`
- `TIME_ZONE`
- `LANGUAGE_CODE`

**完成標準**

- [ ] `.env.example` 欄位可被 `settings.py` 正確讀取
- [ ] 沒有 `.env` 時，開發模式仍可清楚報錯或合理 fallback

---

## SKELETON-04 建立 `/health`

**目標**

提供 Render 與人工檢查用的健康檢查端點。

**涉及檔案**

- `apps/core/views.py`
- `apps/core/urls.py`
- `config/urls.py`

**完成標準**

- [ ] `GET /health` 回傳 JSON
- [ ] 至少包含 `status`, `env`
- [ ] 若 DB 可連線，回傳 `db=connected`

---

## SKELETON-05 接首頁

**目標**

先把現有首頁模板接到 Django，不重做 UI。

**涉及檔案**

- `apps/core/views.py`
- `templates/index.html`

**完成標準**

- [ ] `GET /` 可正常顯示首頁
- [ ] 靜態檔 `static/` 可被 Django 載入

---

## SKELETON-06 建立資料庫連線

**目標**

讓 Django 能連到 Supabase dev。

**涉及檔案**

- `config/settings.py`

**完成標準**

- [ ] `python3 manage.py migrate` 可執行
- [ ] Django 預設資料表可成功建立

---

## SKELETON-07 建立第一批 model 空殼

**目標**

先建立最核心的資料模型空殼，不急著把所有欄位一次補滿。

**第一批建議**

- `Product`
- `ProductTag`
- `ProductChannelMapping`
- `SalesMonthlyAgg`
- `InventorySnapshot`

**完成標準**

- [ ] `makemigrations` 成功
- [ ] `migrate` 成功
- [ ] Django admin 可看到這些 model

---

## SKELETON-08 建立 Django Admin 基礎後台

**目標**

讓主檔先能透過 admin 管理。

**完成標準**

- [ ] 可建立 superuser
- [ ] admin 可登入
- [ ] Product / Tag 等模型可於 admin 看到

---

## SKELETON-09 Render staging 對接

**目標**

把最小 Django 專案部署到 Render Singapore。

**涉及檔案**

- `render.yaml.example` 轉正式配置
- Render Dashboard env vars

**完成標準**

- [ ] staging 可部署成功
- [ ] `/health` 正常
- [ ] 首頁正常

---

## 建議分工

- AI-1：`SKELETON-01` ~ `SKELETON-04`
- AI-2：`SKELETON-05` ~ `SKELETON-06`
- AI-3：`SKELETON-07` ~ `SKELETON-08`
- AI-4：`SKELETON-09`

---

## 建議執行順序

1. `SKELETON-01`
2. `SKELETON-02`
3. `SKELETON-03`
4. `SKELETON-04`
5. `SKELETON-05`
6. `SKELETON-06`
7. `SKELETON-07`
8. `SKELETON-08`
9. `SKELETON-09`
