# 極簡五行晶石決策 API V3.0

基於 POI (Pressure Overflow Interrupt) 協議的五行能量平衡系統，整合吠陀占星、八字命理與人類圖的晶石推薦引擎。

## 🚀 功能特色

- **POI 壓力溢位中斷協議**：自動偵測五行失衡並啟動導流機制
- **生存特赦 (Survival Amnesty)**：Critical 元素 (<7%) 豁免所有禁令
- **焦土政策 (Scorched Earth)**：連環過旺時減少補給名額
- **雙金流支持**：Stripe + 藍新金流（LINE Pay、信用卡、ATM、超商）
- **免費版/付費版**：免費版僅顯示元素方向，付費版顯示具體晶石名稱

## 📦 技術棧

- **後端框架**：FastAPI + Uvicorn
- **測試框架**：Pytest (13 個測試案例，100% 通過)
- **金流整合**：Stripe + 藍新金流 (NewebPay)
- **部署平台**：Render (自動部署)

## 🛠️ 本地開發

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 設定環境變數

複製 `.env.example` 為 `.env` 並填入你的金流參數：

```bash
cp .env.example .env
```

### 3. 啟動開發伺服器

```bash
uvicorn app.main:app --reload
```

API 文件：http://localhost:8000/docs

### 4. 執行測試

```bash
# 執行所有測試
pytest tests/test_api.py -v

# 執行付費流程測試
python tests/test_payment_flow.py
```

## 🌐 部署到 GitHub + Render

### Step 1: 推送到 GitHub

```bash
# 初始化 Git（如果尚未初始化）
git init
git add .
git commit -m "Initial commit: Crystal Decision API V3.0"

# 連接到你的 GitHub 倉庫
git remote add origin https://github.com/your-username/crystal-decision-tool.git
git branch -M main
git push -u origin main
```

### Step 2: 在 Render 建立 Web Service

1. 前往 [Render Dashboard](https://dashboard.render.com/)
2. 點擊 **New +** → **Web Service**
3. 連接你的 GitHub 倉庫
4. 設定如下：

   - **Name**: `crystal-decision-api`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: 自動偵測 `Procfile`（已設定為 `gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app`）
   - **Plan**: Free（或選擇付費方案）

### Step 3: 設定環境變數

在 Render 的 **Environment** 頁籤新增以下環境變數：

#### Stripe 設定
```
STRIPE_SECRET_KEY=sk_live_your_stripe_secret_key
```

#### 藍新金流設定
```
NEWEBPAY_MERCHANT_ID=your_merchant_id
NEWEBPAY_HASH_KEY=your_hash_key
NEWEBPAY_HASH_IV=your_hash_iv
NEWEBPAY_ENV=production
```

#### 回調 URL 設定
```
SUCCESS_URL=https://your-domain.com/success
CANCEL_URL=https://your-domain.com/cancel
NEWEBPAY_RETURN_URL=https://crystal-decision-api.onrender.com/newebpay/callback
NEWEBPAY_NOTIFY_URL=https://crystal-decision-api.onrender.com/newebpay/notify
NOTIFY_EMAIL=your-email@example.com
```

### Step 4: 部署

點擊 **Create Web Service**，Render 會自動：
1. 從 GitHub 拉取代碼
2. 安裝依賴（`requirements.txt`）
3. 啟動服務（`Procfile`）

部署完成後，你的 API 會在：
```
https://crystal-decision-api.onrender.com
```

## 📡 API 端點

### 1. 能量分析

```bash
POST /calculate
```

**請求範例**：
```json
{
  "wuxing": {"木": 16.0, "火": 40.0, "土": 43.0, "金": 1.0, "水": 0.0},
  "is_paid": true
}
```

**回應範例（付費版）**：
```json
{
  "poi_mode": true,
  "poi_trigger_reason": "火+土 = 83.0% > 60%",
  "primary_recommendation": {
    "name": "藍方石",
    "element": "水"
  },
  "synergy_set": [
    {"name": "青金石", "element": "水"},
    {"name": "黑髮晶", "element": "水"},
    {"name": "海藍寶", "element": "水"}
  ],
  "left_hand_supply_group": [...],
  "right_hand_drain_group": [...]
}
```

### 2. 建立支付 Session

```bash
POST /create-checkout-session?payment_method=newebpay
```

**回應範例**：
```json
{
  "payment_method": "newebpay",
  "api_url": "https://ccore.newebpay.com/MPG/mpg_gateway",
  "merchant_id": "your_merchant_id",
  "trade_info": "encrypted_data",
  "order_no": "CRYSTAL20260428153000"
}
```

### 3. 驗證支付狀態

```bash
GET /verify-payment?order_no=CRYSTAL20260428153000
```

## 🧪 測試報告

```bash
pytest tests/test_api.py -v
```

**測試結果**：
- ✅ Case 1: 水過旺 (70%) - POI 觸發
- ✅ Case 2: 火過旺 (60%) - 燃燒警示
- ✅ Case 3: 土過旺 (60%) - 焦土政策
- ✅ Case 4: 金過旺 (60%) - 肅殺之氣
- ✅ Case 5: 木過旺 (65%) - 叢林淤塞
- ✅ Case 6: 缺水 (0%) - 生存特赦
- ✅ Case 7: 缺火 (1%) - 生存特赦
- ✅ Case 8: 五行平衡 (各 20%)
- ✅ Case 9: 木火雙旺 (各 40%) - 雙重資敵禁令
- ✅ Case 10: 火土雙旺 (各 40%) - 雙重淤塞
- ✅ Case 11: 金水連環 (50%+30%) - 循環流向
- ✅ Case 12: 綜合校準 (火 40%, 土 43%)
- ✅ 免費版數據屏蔽測試

**成功率：13/13 (100%)**

## 💳 金流整合

### Stripe（國際信用卡）
- 支援全球信用卡支付
- 自動處理 3D Secure 驗證
- 即時支付結果回調

### 藍新金流（台灣本地）
- ✅ LINE Pay
- ✅ 信用卡（一次付清、分期、紅利）
- ✅ Google Pay / Samsung Pay
- ✅ ATM 轉帳
- ✅ 超商代碼/條碼

## 📝 授權

MIT License

## 🤝 貢獻

歡迎提交 Issue 或 Pull Request！

---

**Made with ❤️ in Taichung, Taiwan**
