# main.py
import stripe
import os
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Dict, Optional, List
from app.core.weighted_energy_engine import recommend_crystals_with_vedic_safety

# 初始化 Stripe
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

app = FastAPI(title="Five-Element Crystal Decision API V3.0")

# --- Request Models ---
class CalculationRequest(BaseModel):
    wuxing: Dict[str, float] = Field(..., example={"木": 10.0, "火": 5.0, "土": 5.0, "金": 10.0, "水": 70.0})
    bazi_info: Optional[Dict] = None
    vedic_chart: Optional[Dict] = None
    hd_profile: Optional[Dict] = {"type": "Generator", "definition": "Single", "authority": "Sacral"}
    is_paid: bool = False

# --- API Endpoints ---
@app.post("/calculate")
async def calculate_energy(request: CalculationRequest):
    # 1. 模擬 Bazi Analysis (包裝核心引擎所需格式)
    bazi_payload = {
        'wuxing_percentages': request.wuxing,
        'xi_yong_shen': request.bazi_info.get('xi_yong_shen', {}) if request.bazi_info else {},
        'is_strong': True # 預設啟動，由引擎內部判定
    }
    
    # 2. 呼叫 V3.0 核心引擎
    raw_result = recommend_crystals_with_vedic_safety(
        bazi_analysis=bazi_payload,
        vedic_chart=request.vedic_chart or {},
        hd_profile=request.hd_profile,
        is_paid=request.is_paid
    )

    # 3. 金流單向閥 (Paywall Logic)
    if not request.is_paid:
        return mask_for_free_tier(raw_result)
    
    return raw_result

def mask_for_free_tier(result: Dict) -> Dict:
    """
    免費版數據屏蔽：僅保留五行元素方向與 POI 警示，移除具體晶石名稱與天珠建議。
    """
    masked = {
        "poi_mode": result.get("poi_mode", False),
        "poi_trigger_reason": result.get("poi_trigger_reason"),
        "advice": "能量分析已完成，付費解鎖具體晶石名稱與配置建議。",
        "element_recommendation": {
            "primary_element": result["primary_recommendation"]["element"] if result.get("primary_recommendation") else None,
            "synergy_elements": [c["element"] for c in result.get("synergy_set", [])]
        }
    }
    return masked

# --- Payment Endpoints ---
@app.post("/create-checkout-session")
async def create_checkout_session(payment_method: str = "newebpay"):
    """
    建立支付 Session（支援 Stripe 或藍新金流）
    
    Args:
        payment_method: "stripe" 或 "newebpay"（預設）
    
    Returns:
        {"url": "...", "payment_method": "..."}
    """
    if payment_method == "newebpay":
        return await create_newebpay_checkout()
    else:
        return await create_stripe_checkout()


async def create_stripe_checkout():
    """建立 Stripe 支付 Session"""
    try:
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'twd',
                    'product_data': {
                        'name': '極簡五行晶石詳細分析報告 (V3.0)',
                        'description': '包含具體晶石名稱、天珠配額與深層邏輯日誌',
                    },
                    'unit_amount': 9900,  # $99 TWD
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=os.getenv('SUCCESS_URL', 'https://your-domain.com/?session_id={CHECKOUT_SESSION_ID}'),
            cancel_url=os.getenv('CANCEL_URL', 'https://your-domain.com/'),
        )
        return {"url": checkout_session.url, "payment_method": "stripe"}
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})


async def create_newebpay_checkout():
    """
    建立藍新金流支付表單
    支援：LINE Pay、信用卡、ATM、超商代碼
    """
    import hashlib
    import urllib.parse
    from datetime import datetime
    
    # 藍新金流參數（需在環境變數設定）
    merchant_id = os.getenv('NEWEBPAY_MERCHANT_ID')
    hash_key = os.getenv('NEWEBPAY_HASH_KEY')
    hash_iv = os.getenv('NEWEBPAY_HASH_IV')
    
    if not all([merchant_id, hash_key, hash_iv]):
        return JSONResponse(
            status_code=500, 
            content={"message": "藍新金流環境變數未設定（NEWEBPAY_MERCHANT_ID, HASH_KEY, HASH_IV）"}
        )
    
    # 訂單編號（時間戳 + 隨機碼）
    order_no = f"CRYSTAL{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    # 交易資料
    trade_info = {
        'MerchantID': merchant_id,
        'RespondType': 'JSON',
        'TimeStamp': str(int(datetime.now().timestamp())),
        'Version': '2.0',
        'MerchantOrderNo': order_no,
        'Amt': '99',  # $99 TWD
        'ItemDesc': '極簡五行晶石詳細分析報告 (V3.0)',
        'Email': os.getenv('NOTIFY_EMAIL', 'notify@example.com'),
        'ReturnURL': os.getenv('NEWEBPAY_RETURN_URL', 'https://your-domain.com/api/newebpay/callback'),
        'NotifyURL': os.getenv('NEWEBPAY_NOTIFY_URL', 'https://your-domain.com/api/newebpay/notify'),
        'ClientBackURL': os.getenv('SUCCESS_URL', 'https://your-domain.com/'),
        # 啟用支付方式
        'CREDIT': '1',      # 信用卡
        'LINEPAY': '1',     # LINE Pay
        'ANDROIDPAY': '1',  # Google Pay
        'SAMSUNGPAY': '1',  # Samsung Pay
    }
    
    # 組合交易資料字串
    trade_info_str = urllib.parse.urlencode(trade_info)
    
    # AES 加密（藍新金流要求）
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    import base64
    
    cipher = AES.new(hash_key.encode('utf-8'), AES.MODE_CBC, hash_iv.encode('utf-8'))
    encrypted = cipher.encrypt(pad(trade_info_str.encode('utf-8'), AES.block_size))
    trade_sha = base64.b64encode(encrypted).decode('utf-8')
    
    # 產生檢查碼
    check_value_str = f"HashKey={hash_key}&{trade_info_str}&HashIV={hash_iv}"
    check_value = hashlib.sha256(check_value_str.encode('utf-8')).hexdigest().upper()
    
    # 藍新金流 API URL（測試環境/正式環境）
    is_production = os.getenv('NEWEBPAY_ENV', 'sandbox') == 'production'
    api_url = 'https://core.newebpay.com/MPG/mpg_gateway' if is_production else 'https://ccore.newebpay.com/MPG/mpg_gateway'
    
    return {
        "payment_method": "newebpay",
        "api_url": api_url,
        "merchant_id": merchant_id,
        "trade_info": trade_sha,
        "trade_sha": check_value,
        "version": "2.0",
        "order_no": order_no,
        "message": "請使用返回的參數建立 HTML Form 並自動提交至藍新金流"
    }


@app.get("/verify-payment")
async def verify_payment(
    session_id: str = Query(None, description="Stripe Checkout Session ID"),
    order_no: str = Query(None, description="藍新金流訂單編號")
):
    """
    驗證支付是否成功（支援 Stripe 或藍新金流）
    
    Args:
        session_id: Stripe Checkout Session ID（Stripe 使用）
        order_no: 藍新金流訂單編號（NewebPay 使用）
        
    Returns:
        {"paid": True/False, "payment_method": "..."}
    """
    if session_id:
        # Stripe 驗證
        try:
            session = stripe.checkout.Session.retrieve(session_id)
            if session.payment_status == 'paid':
                return {"paid": True, "session_id": session_id, "payment_method": "stripe"}
            return {"paid": False, "session_id": session_id, "payment_method": "stripe"}
        except Exception as e:
            return JSONResponse(status_code=500, content={"message": str(e)})
    
    elif order_no:
        # 藍新金流驗證（需查詢資料庫或呼叫藍新 API）
        # TODO: 實作藍新金流訂單查詢 API
        return {
            "paid": False, 
            "order_no": order_no, 
            "payment_method": "newebpay",
            "message": "請實作藍新金流訂單查詢 API"
        }
    
    else:
        return JSONResponse(
            status_code=400, 
            content={"message": "請提供 session_id（Stripe）或 order_no（藍新金流）"}
        )


@app.post("/newebpay/callback")
async def newebpay_callback(request: dict):
    """
    藍新金流支付結果回調（ReturnURL）
    用戶支付完成後會跳轉到此端點
    """
    # TODO: 解密並驗證藍新金流回傳的 TradeInfo
    # TODO: 更新訂單狀態到資料庫
    return {"status": "received", "message": "支付結果已接收"}


@app.post("/newebpay/notify")
async def newebpay_notify(request: dict):
    """
    藍新金流支付通知（NotifyURL）
    藍新金流會主動通知此端點支付結果
    """
    # TODO: 解密並驗證藍新金流回傳的 TradeInfo
    # TODO: 更新訂單狀態到資料庫
    return {"status": "received", "message": "支付通知已接收"}