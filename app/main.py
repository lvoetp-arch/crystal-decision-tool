# main.py
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Optional, List
from app.core.weighted_energy_engine import recommend_crystals_with_vedic_safety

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