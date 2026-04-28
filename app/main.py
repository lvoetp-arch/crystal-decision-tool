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

# --- Stripe Payment Endpoints ---
@app.post("/create-checkout-session")
async def create_checkout_session():
    """
    建立 Stripe 支付 Session
    
    Returns:
        {"url": "https://checkout.stripe.com/..."}
    """
    try:
        # 建立支付 Session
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
        return {"url": checkout_session.url}
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})


@app.get("/verify-payment")
async def verify_payment(session_id: str = Query(..., description="Stripe Checkout Session ID")):
    """
    驗證支付是否成功
    
    Args:
        session_id: Stripe Checkout Session ID
        
    Returns:
        {"paid": True/False}
    """
    try:
        session = stripe.checkout.Session.retrieve(session_id)
        if session.payment_status == 'paid':
            return {"paid": True, "session_id": session_id}
        return {"paid": False, "session_id": session_id}
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})