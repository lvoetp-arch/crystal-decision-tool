import os
import time
import urllib.parse
import hashlib
from typing import Dict, Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from pydantic import BaseModel, Field
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# 引入核心邏輯引擎
from weighted_energy_engine import recommend_crystals_with_vedic_safety

app = FastAPI(title="阿卡西綜合命理系統 V3.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://crystal-decision-tooling.netlify.app",
        "http://localhost",
        "http://127.0.0.1",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Request Models ---
class CalculationRequest(BaseModel):
    wuxing: Dict[str, float] = Field(..., example={"木": 10.0, "火": 5.0, "土": 5.0, "金": 10.0, "水": 70.0})
    bazi_info: Optional[Dict] = None
    vedic_chart: Optional[Dict] = None
    hd_profile: Optional[Dict] = {"type": "Generator", "definition": "Single", "authority": "Sacral"}
    is_paid: bool = False

# ==========================================
# 1. 首頁 API + 健康檢查
# ==========================================
@app.get("/", response_class=HTMLResponse)
async def root():
    return HTMLResponse(content="""
    <html><body style="font-family:sans-serif;padding:2rem;background:#0f0f1a;color:#e0d7ff;">
    <h1>🔮 阿卡西綜合命理系統 API</h1>
    <p>服務運行中 ✅</p>
    <ul>
      <li><a href="/docs" style="color:#a78bfa">API 文件 (Swagger)</a></li>
      <li>POST /calculate — 核心命盤運算</li>
      <li>POST /create-newebpay-payload — 藍新金流</li>
    </ul>
    </body></html>
    """)

@app.get("/health")
async def health():
    return {"status": "ok"}

# ==========================================
# 2. 核心運算 API (含免費版數據屏蔽)
# ==========================================
@app.post("/calculate")
async def calculate_energy(request: CalculationRequest):
    bazi_payload = {
        'wuxing_percentages': request.wuxing,
        'xi_yong_shen': request.bazi_info.get('xi_yong_shen', {}) if request.bazi_info else {},
        'is_strong': True
    }
    
    raw_result = recommend_crystals_with_vedic_safety(
        bazi_analysis=bazi_payload,
        vedic_chart=request.vedic_chart or {},
        hd_profile=request.hd_profile,
        is_paid=request.is_paid
    )

    if not request.is_paid:
        return {
            "poi_mode": raw_result.get("poi_mode", False),
            "poi_trigger_reason": raw_result.get("poi_trigger_reason"),
            "advice": "能量分析已完成，付費解鎖具體晶石名稱與配置建議。",
            "element_recommendation": {
                "primary_element": raw_result["primary_recommendation"]["element"] if raw_result.get("primary_recommendation") else None,
                "synergy_elements": [c["element"] for c in raw_result.get("synergy_set", [])]
            }
        }
    return raw_result

# ==========================================
# 3. 藍新金流加密 API (正確的 AES 加密與環境變數抓取)
# ==========================================
@app.post("/create-newebpay-payload")
async def create_newebpay_payload():
    # 這裡括號內只能放變數名稱，真實密碼是在 Railway 後台填寫！
    merchant_id = os.getenv("NEWEBPAY_MERCHANT_ID")
    hash_key = os.getenv("NEWEBPAY_HASH_KEY")
    hash_iv = os.getenv("NEWEBPAY_HASH_IV")
    
    if not all([merchant_id, hash_key, hash_iv]):
        return JSONResponse(status_code=500, content={"message": "伺服器金流變數尚未設定完成。"})

    trade_info_dict = {
        "MerchantID": merchant_id,
        "RespondType": "JSON",
        "TimeStamp": str(int(time.time())),
        "Version": "2.0",
        "MerchantOrderNo": f"CRYSTAL{int(time.time())}",
        "Amt": 99,
        "ItemDesc": "極簡五行晶石詳細分析報告 V3.0",
        "ReturnURL": os.getenv("NEWEBPAY_RETURN_URL", "https://your-domain.railway.app/"),
        "NotifyURL": os.getenv("NEWEBPAY_NOTIFY_URL", "https://your-domain.railway.app/newebpay/notify"),
        "LoginType": 0,
        "CREDIT": 1,
    }

    # 正確的 AES 加密邏輯
    url_encoded_str = urllib.parse.urlencode(trade_info_dict)
    cipher = AES.new(hash_key.encode('utf-8'), AES.MODE_CBC, hash_iv.encode('utf-8'))
    encrypted_bytes = cipher.encrypt(pad(url_encoded_str.encode('utf-8'), AES.block_size))
    trade_info = encrypted_bytes.hex()
    
    # SHA256 雜湊
    hash_raw = f"HashKey={hash_key}&{trade_info}&HashIV={hash_iv}"
    trade_sha = hashlib.sha256(hash_raw.encode('utf-8')).hexdigest().upper()
    
    return {
        "MerchantID": merchant_id,
        "TradeInfo": trade_info,
        "TradeSha": trade_sha,
        "Version": "2.0"
    }