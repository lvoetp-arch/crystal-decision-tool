import os
import time
import urllib.parse
import hashlib
import json
from typing import Dict, Optional
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from supabase import create_client, Client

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

# Supabase client
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY) if SUPABASE_URL else None

# --- Request Models ---
class CalculationRequest(BaseModel):
    wuxing: Dict[str, float] = Field(..., example={"木": 10.0, "火": 5.0, "土": 5.0, "金": 10.0, "水": 70.0})
    bazi_info: Optional[Dict] = None
    vedic_chart: Optional[Dict] = None
    hd_profile: Optional[Dict] = {"type": "Generator", "definition": "Single", "authority": "Sacral"}
    is_paid: bool = False

class CreateOrderRequest(BaseModel):
    wuxing: Dict[str, float]
    customer_email: Optional[str] = None

# ==========================================
# 1. 首頁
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
      <li>POST /create-order — 建立訂單並取得藍新付款資料</li>
      <li>POST /newebpay/notify — 藍新付款通知</li>
      <li>GET /order/{order_no} — 查詢訂單報告</li>
    </ul>
    </body></html>
    """)

@app.get("/health")
async def health():
    return {"status": "ok"}

# ==========================================
# 2. 核心運算 API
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
# 3. 建立訂單 + 藍新付款資料
# ==========================================
@app.post("/create-order")
async def create_order(request: Request, body: CreateOrderRequest):
    merchant_id = os.getenv("NEWEBPAY_MERCHANT_ID")
    hash_key = os.getenv("NEWEBPAY_HASH_KEY")
    hash_iv = os.getenv("NEWEBPAY_HASH_IV")

    if not all([merchant_id, hash_key, hash_iv]):
        return JSONResponse(status_code=500, content={"message": "伺服器金流變數尚未設定完成。"})

    order_no = f"CRYSTAL{int(time.time())}"
    client_ip = request.client.host if request.client else None

    # 寫入 Supabase
    if supabase:
        supabase.table("orders").insert({
            "order_no": order_no,
            "wuxing": body.wuxing,
            "status": "pending",
            "customer_email": body.customer_email,
            "ip_address": client_ip
        }).execute()

    return_url = os.getenv("NEWEBPAY_RETURN_URL", "https://crystal-decision-tooling.netlify.app")
    notify_url = os.getenv("NEWEBPAY_NOTIFY_URL", "https://web-production-611ea8.up.railway.app/newebpay/notify")

    trade_info_dict = {
        "MerchantID": merchant_id,
        "RespondType": "JSON",
        "TimeStamp": str(int(time.time())),
        "Version": "2.0",
        "MerchantOrderNo": order_no,
        "Amt": 99,
        "ItemDesc": "阿卡西晶石能量完整報告",
        "ReturnURL": f"{return_url}?order={order_no}",
        "NotifyURL": notify_url,
        "LoginType": 0,
        "CREDIT": 1,
    }

    url_encoded_str = urllib.parse.urlencode(trade_info_dict)
    cipher = AES.new(hash_key.encode('utf-8'), AES.MODE_CBC, hash_iv.encode('utf-8'))
    encrypted_bytes = cipher.encrypt(pad(url_encoded_str.encode('utf-8'), AES.block_size))
    trade_info = encrypted_bytes.hex()

    hash_raw = f"HashKey={hash_key}&{trade_info}&HashIV={hash_iv}"
    trade_sha = hashlib.sha256(hash_raw.encode('utf-8')).hexdigest().upper()

    return {
        "order_no": order_no,
        "MerchantID": merchant_id,
        "TradeInfo": trade_info,
        "TradeSha": trade_sha,
        "Version": "2.0"
    }

# ==========================================
# 4. 藍新付款通知（NotifyURL）
# ==========================================
@app.post("/newebpay/notify")
async def newebpay_notify(request: Request):
    try:
        form_data = await request.form()
        trade_info_hex = form_data.get("TradeInfo", "")
        hash_key = os.getenv("NEWEBPAY_HASH_KEY")
        hash_iv = os.getenv("NEWEBPAY_HASH_IV")

        # AES 解密
        encrypted_bytes = bytes.fromhex(trade_info_hex)
        cipher = AES.new(hash_key.encode('utf-8'), AES.MODE_CBC, hash_iv.encode('utf-8'))
        decrypted = unpad(cipher.decrypt(encrypted_bytes), AES.block_size).decode('utf-8')
        trade_data = dict(urllib.parse.parse_qsl(decrypted))

        status = trade_data.get("Status")
        order_no = trade_data.get("MerchantOrderNo")
        trade_no = trade_data.get("TradeNo", "")           # 藍新交易序號
        payment_method = trade_data.get("PaymentType", "") # 付款方式

        if order_no and supabase:
            if status == "SUCCESS":
                # 查詢原始五行資料
                result = supabase.table("orders").select("wuxing").eq("order_no", order_no).single().execute()
                if result.data:
                    wuxing = result.data["wuxing"]
                    bazi_payload = {'wuxing_percentages': wuxing, 'xi_yong_shen': {}, 'is_strong': True}
                    report = recommend_crystals_with_vedic_safety(
                        bazi_analysis=bazi_payload,
                        vedic_chart={},
                        hd_profile={"type": "Generator", "definition": "Single", "authority": "Sacral"},
                        is_paid=True
                    )
                    # 更新訂單：付款成功，完整記錄藍新回傳
                    supabase.table("orders").update({
                        "status": "paid",
                        "report": report,
                        "paid_at": "now()",
                        "trade_no": trade_no,
                        "payment_method": payment_method,
                        "notify_raw": dict(trade_data)  # 完整保留原始資料
                    }).eq("order_no", order_no).execute()
            else:
                # 付款失敗：記錄失敗原因
                supabase.table("orders").update({
                    "status": "failed",
                    "notify_raw": dict(trade_data)
                }).eq("order_no", order_no).execute()

        return JSONResponse(content={"status": "ok"})
    except Exception as e:
        return JSONResponse(content={"status": "error", "message": str(e)})

# ==========================================
# 5. 查詢訂單報告
# ==========================================
@app.get("/order/{order_no}")
async def get_order(order_no: str):
    if not supabase:
        return JSONResponse(status_code=500, content={"message": "資料庫未設定"})

    result = supabase.table("orders").select("status,report,wuxing,trade_no,paid_at").eq("order_no", order_no).single().execute()

    if not result.data:
        return JSONResponse(status_code=404, content={"message": "訂單不存在"})

    order = result.data
    if order["status"] == "failed":
        return JSONResponse(status_code=402, content={"status": "failed", "message": "付款失敗，請重新嘗試"})
    if order["status"] != "paid":
        return JSONResponse(status_code=402, content={"status": order["status"], "message": "尚未付款完成"})

    return {
        "status": "paid",
        "trade_no": order.get("trade_no"),
        "paid_at": order.get("paid_at"),
        "report": order["report"]
    }


# ==========================================
# DEBUG：確認內部計算（上線前移除）
# ==========================================
@app.post("/debug/calc")
async def debug_calc(request: CalculationRequest):
    from crystal_database import CRYSTAL_PROPERTIES, analyze_element_balance
    
    wuxing = request.wuxing
    excess_elements = [e for e, p in wuxing.items() if p > 35.0]
    lacking_tiers = {}
    for e, p in wuxing.items():
        if p < 7.0: lacking_tiers[e] = 'critical'
        elif p < 15.0: lacking_tiers[e] = 'lacking'
        elif p < 25.0: lacking_tiers[e] = 'minor'
    
    WUXING_RELATIONS = {
        '木': {'生': '火', '克': '土', '洩': '火', '被克': '金', '被生': '水'},
        '火': {'生': '土', '克': '金', '洩': '土', '被克': '水', '被生': '木'},
        '土': {'生': '金', '克': '水', '洩': '金', '被克': '木', '被生': '火'},
        '金': {'生': '水', '克': '木', '洩': '水', '被克': '火', '被生': '土'},
        '水': {'生': '木', '克': '火', '洩': '木', '被克': '土', '被生': '金'}
    }
    
    # drain_pool keys
    drain_pool_keys = set()
    for excess_elem in excess_elements:
        relations = WUXING_RELATIONS.get(excess_elem, {})
        for method, drain_elem in [('洩', relations.get('洩')), ('克', relations.get('被克'))]:
            if drain_elem and drain_elem not in excess_elements:
                drain_pool_keys.add(drain_elem)
    
    survival_amnesty = {e for e, t in lacking_tiers.items() if t == 'critical'}
    
    # Veto-1
    left_hand_veto = set()
    for elem in drain_pool_keys:
        if elem in survival_amnesty:
            continue
        left_hand_veto.add(f"{elem}(克制工具)")
    
    # 金系晶石分數
    jin_crystals = {k: v for k, v in CRYSTAL_PROPERTIES.items() if v.get('element') == '金'}
    jin_scores = {}
    for name, props in list(jin_crystals.items())[:10]:
        score = 0
        if lacking_tiers.get('金') == 'critical': score += 50 + 80
        for excess in excess_elements:
            rel = WUXING_RELATIONS.get('金', {})
            if rel.get('洩') == excess or rel.get('被克') == excess:
                score += 40
            if WUXING_RELATIONS.get('金', {}).get('生') == excess:
                score -= 100
        jin_scores[name] = score
    
    return {
        "wuxing": wuxing,
        "excess_elements": excess_elements,
        "lacking_tiers": lacking_tiers,
        "survival_amnesty": list(survival_amnesty),
        "drain_pool_keys": list(drain_pool_keys),
        "left_hand_veto": list(left_hand_veto),
        "jin_sample_scores": jin_scores,
        "jin_in_supply": '金' in [e for e, t in lacking_tiers.items() if t in ['critical','lacking']]
    }


@app.post("/debug/safe_candidates")
async def debug_safe_candidates(request: CalculationRequest):
    from crystal_database import CRYSTAL_PROPERTIES, analyze_element_balance
    wuxing = request.wuxing
    excess_elements = [e for e, p in wuxing.items() if p > 35.0]
    lacking_tiers = {}
    for e, p in wuxing.items():
        if p < 7.0: lacking_tiers[e] = 'critical'
        elif p < 15.0: lacking_tiers[e] = 'lacking'
        elif p < 25.0: lacking_tiers[e] = 'minor'

    WUXING_RELATIONS = {
        '木': {'生': '火', '克': '土', '洩': '火', '被克': '金', '被生': '水'},
        '火': {'生': '土', '克': '金', '洩': '土', '被克': '水', '被生': '木'},
        '土': {'生': '金', '克': '水', '洩': '金', '被克': '木', '被生': '火'},
        '金': {'生': '水', '克': '木', '洩': '水', '被克': '火', '被生': '土'},
        '水': {'生': '木', '克': '火', '洩': '木', '被克': '土', '被生': '金'}
    }

    jin_in_safe = []
    jin_blocked = []
    for crystal_name, props in CRYSTAL_PROPERTIES.items():
        if props.get('element') != '金':
            continue
        score = 0
        blocked_reason = []
        # 過旺直接排除
        if '金' in excess_elements:
            jin_blocked.append({"name": crystal_name, "reason": "金本身過旺"})
            continue
        # 副作用阻斷
        for excess_elem in excess_elements:
            if WUXING_RELATIONS.get('金', {}).get('生') == excess_elem:
                score -= 100
                blocked_reason.append(f"金生{excess_elem}(過旺)，副作用阻斷-100")
        # 缺失加分
        tier = lacking_tiers.get('金')
        if tier == 'critical':
            score += 50 + 80  # critical + 4星加成基準
        elif tier == 'lacking':
            score += 30
        # 導流加分
        for excess_elem in excess_elements:
            rel = WUXING_RELATIONS.get(excess_elem, {})
            if '金' == rel.get('洩'):
                score += 35
            if '金' == rel.get('被克'):
                score += 40

        if score > 0:
            jin_in_safe.append({"name": crystal_name, "score": score})
        else:
            jin_blocked.append({"name": crystal_name, "score": score, "reason": "; ".join(blocked_reason) or "score<=0"})

    return {
        "jin_in_safe_count": len(jin_in_safe),
        "jin_blocked_count": len(jin_blocked),
        "jin_in_safe_sample": jin_in_safe[:5],
        "jin_blocked_sample": jin_blocked[:5],
        "金_relations": WUXING_RELATIONS.get('金'),
        "excess_elements": excess_elements,
        "金生X": WUXING_RELATIONS.get('金', {}).get('生'),
        "金生X_is_excess": WUXING_RELATIONS.get('金', {}).get('生') in excess_elements
    }
