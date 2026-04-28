# -*- coding: utf-8 -*-
"""
支付流程測試：驗證免費版與付費版的數據差異
測試 Case 4: 火 40%, 土 43% 觸發 POI
"""
import sys
sys.path.insert(0, 'd:/AI專案/Windsurf/crystal-decision-tool')

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_case_4_free_tier():
    """Case 4 免費版：僅顯示元素方向"""
    payload = {
        "wuxing": {"木": 16.0, "火": 40.0, "土": 43.0, "金": 1.0, "水": 0.0},
        "bazi_info": None,
        "vedic_chart": None,
        "hd_profile": {"type": "Projector", "definition": "Split", "authority": "Emotional"},
        "is_paid": False  # 免費版
    }
    
    response = client.post("/calculate", json=payload)
    assert response.status_code == 200
    
    result = response.json()
    
    # 驗證免費版數據屏蔽
    assert "advice" in result
    assert "付費解鎖" in result["advice"]
    assert "element_recommendation" in result
    
    # 驗證僅有元素方向，無具體晶石名稱
    assert "primary_element" in result["element_recommendation"]
    assert "synergy_elements" in result["element_recommendation"]
    
    # 驗證沒有具體晶石名稱
    assert "primary_recommendation" not in result or "name" not in result.get("primary_recommendation", {})
    assert "synergy_set" not in result
    
    print("\n=== 免費版測試結果 ===")
    print(f"POI 模式: {result.get('poi_mode')}")
    print(f"觸發原因: {result.get('poi_trigger_reason')}")
    print(f"主要元素: {result['element_recommendation']['primary_element']}")
    print(f"協同元素: {result['element_recommendation']['synergy_elements']}")
    print(f"建議: {result['advice']}")
    print("✅ 免費版測試通過 - 僅顯示元素方向，無具體晶石名稱")


def test_case_4_paid_tier():
    """Case 4 付費版：顯示具體晶石名稱與 Survival Amnesty 豁免邏輯"""
    payload = {
        "wuxing": {"木": 16.0, "火": 40.0, "土": 43.0, "金": 1.0, "水": 0.0},
        "bazi_info": None,
        "vedic_chart": None,
        "hd_profile": {"type": "Projector", "definition": "Split", "authority": "Emotional"},
        "is_paid": True  # 付費版
    }
    
    response = client.post("/calculate", json=payload)
    assert response.status_code == 200
    
    result = response.json()
    
    # 驗證 POI 觸發
    assert result.get("poi_mode") is True
    assert "火" in result.get("poi_trigger_reason", "") or "土" in result.get("poi_trigger_reason", "")
    
    # 驗證具體晶石名稱
    assert "primary_recommendation" in result
    assert "name" in result["primary_recommendation"]
    assert "synergy_set" in result
    assert len(result["synergy_set"]) > 0
    
    # 驗證協同套組有具體晶石名稱
    for crystal in result["synergy_set"]:
        assert "name" in crystal
        assert "element" in crystal
    
    # 驗證 Survival Amnesty（水 0%、金 1% 應被強制補充）
    left_hand = result.get("left_hand_supply_group", [])
    if left_hand:
        left_elements = [c["element"] for c in left_hand]
        water_count = left_elements.count("水")
        metal_count = left_elements.count("金")
        
        # 水 0% Critical，必須強制補充
        assert water_count >= 1, f"水 0% Critical，生存特赦應強制補充（實際左手有 {water_count} 顆）"
        
        print("\n=== 付費版測試結果 ===")
        print(f"POI 模式: {result.get('poi_mode')}")
        print(f"觸發原因: {result.get('poi_trigger_reason')}")
        print(f"\n主要推薦: {result['primary_recommendation']['name']} ({result['primary_recommendation']['element']})")
        
        print(f"\n協同套組 ({len(result['synergy_set'])} 顆):")
        for i, crystal in enumerate(result['synergy_set'][:6], 1):
            print(f"  {i}. {crystal['name']} ({crystal['element']})")
        
        if left_hand:
            print(f"\n左手補給組 ({len(left_hand)} 顆):")
            for i, crystal in enumerate(left_hand[:6], 1):
                print(f"  {i}. {crystal['name']} ({crystal['element']})")
            print(f"\n左手元素分布: 水 {water_count} 顆, 金 {metal_count} 顆")
        
        right_hand = result.get("right_hand_drain_group", [])
        if right_hand:
            print(f"\n右手導流組 ({len(right_hand)} 顆):")
            for i, crystal in enumerate(right_hand[:6], 1):
                print(f"  {i}. {crystal['name']} ({crystal['element']})")
        
        print("\n✅ 付費版測試通過 - 顯示具體晶石名稱，Survival Amnesty 生效")
    else:
        print("\n⚠️  非 POI 模式，使用標準推薦")
        print(f"主要推薦: {result['primary_recommendation']['name']} ({result['primary_recommendation']['element']})")
        print(f"協同套組: {len(result['synergy_set'])} 顆")


if __name__ == "__main__":
    print("=" * 80)
    print("支付流程測試：Case 4 (火 40%, 土 43% 觸發 POI)")
    print("=" * 80)
    
    # 測試免費版
    test_case_4_free_tier()
    
    print("\n" + "=" * 80)
    
    # 測試付費版
    test_case_4_paid_tier()
    
    print("\n" + "=" * 80)
    print("所有測試通過！")
    print("=" * 80)
