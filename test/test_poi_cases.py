# -*- coding: utf-8 -*-
"""POI 協議回測 - 三個測試案例"""

import sys
import io
from datetime import datetime

# 強制設定 UTF-8 輸出編碼
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from app.core.weighted_energy_engine import recommend_crystals_with_vedic_safety

# 測試案例
test_cases = [
    {
        'name': 'Case 1',
        'wuxing': {'木': 10.0, '火': 5.0, '土': 5.0, '金': 10.0, '水': 70.0},
        'expected': {
            'poi_trigger': True,
            'reason': '水 70% > 35%',
            'right_hand_elements': ['木', '土'],  # 木克水、土克水
            'left_hand_elements': ['木', '火']    # 補木 10%、補火 5%（土5%被 Overactive Block 排除，因為土可能在右手導流）
        }
    },
    {
        'name': 'Case 2',
        'wuxing': {'木': 20.0, '火': 20.0, '土': 20.0, '金': 20.0, '水': 20.0},
        'expected': {
            'poi_trigger': False,
            'reason': '五行平衡，不觸發 POI',
            'right_hand_elements': [],
            'left_hand_elements': []
        }
    },
    {
        'name': 'Case 3',
        'wuxing': {'木': 0.0, '火': 45.0, '土': 0.0, '金': 45.0, '水': 10.0},
        'expected': {
            'poi_trigger': True,
            'reason': '火+金 = 90% > 70%',
            'right_hand_elements': ['水', '土'],  # 水克火、土洩金
            'left_hand_elements': ['木', '土']    # 補木 0%、補土 0%
        }
    },
    {
        'name': 'Case 4',
        'wuxing': {'木': 16.0, '火': 40.0, '土': 43.0, '金': 1.0, '水': 0.0},
        'expected': {
            'poi_trigger': True,
            'reason': '火+土 = 83% > 60%',
            'right_hand_elements': ['水', '金'],  # 水克火、金洩土
            'left_hand_elements': ['金', '水']    # 補金 1%、補水 0%
        }
    }
]

def run_test_case(case):
    print("=" * 120)
    print(f"🧪 {case['name']}")
    print("=" * 120)
    print(f"五行分布：{case['wuxing']}")
    print(f"預期觸發：{case['expected']['poi_trigger']}")
    print(f"預期原因：{case['expected']['reason']}")
    print()
    
    # 模擬八字分析結果
    # 根據五行分布動態設定喜用神
    wuxing = case['wuxing']
    max_elem = max(wuxing, key=wuxing.get)
    min_elem = min(wuxing, key=wuxing.get)
    
    bazi_analysis = {
        'wuxing_percentages': wuxing,
        'is_strong': True,
        'xi_yong_shen': {'need': min_elem, 'avoid': max_elem},  # 喜最缺的，避最旺的
        'element_summary': '測試案例'
    }
    
    # 模擬吠陀占星盤（所有行星都是 safe，無燃燒）
    vedic_chart = {
        'planets': {
            'Sun': {'sign': 'Aries', 'degree': 10},
            'Moon': {'sign': 'Taurus', 'degree': 20},
            'Mars': {'sign': 'Gemini', 'degree': 15},
            'Mercury': {'sign': 'Cancer', 'degree': 25},
            'Jupiter': {'sign': 'Leo', 'degree': 5},
            'Venus': {'sign': 'Virgo', 'degree': 12},
            'Saturn': {'sign': 'Libra', 'degree': 8}
        },
        'atmakaraka': None
    }
    
    # 模擬人類圖資料
    hd_profile = {'type': 'Generator', 'definition': 'Single', 'authority': 'Sacral'}
    
    # 模擬能量中心
    energy_centers = {'grounding': 0.5, 'intuition': 0.5}
    
    # 執行推薦
    result = recommend_crystals_with_vedic_safety(
        bazi_analysis=bazi_analysis,
        vedic_chart=vedic_chart,
        hd_profile=hd_profile,
        is_paid=True,
        energy_centers=energy_centers
    )
    
    # 驗證結果
    poi_mode = result.get('poi_mode', False)
    poi_reason = result.get('poi_trigger_reason', 'N/A')
    
    print(f"實際觸發：{poi_mode}")
    print(f"實際原因：{poi_reason}")
    print()
    
    if poi_mode:
        # 檢查右手導流組
        right_hand = result.get('right_hand_drain_group', [])
        left_hand = result.get('left_hand_supply_group', [])
        
        print(f"👉 右手導流組（{len(right_hand)} 顆）：")
        right_elements = {}
        for crystal in right_hand:
            elem = crystal['element']
            right_elements[elem] = right_elements.get(elem, 0) + 1
            print(f"  - {crystal['name']}（{elem}）")
        print(f"  元素分布：{right_elements}")
        print()
        
        print(f"👈 左手補給組（{len(left_hand)} 顆）：")
        left_elements = {}
        for crystal in left_hand:
            elem = crystal['element']
            left_elements[elem] = left_elements.get(elem, 0) + 1
            print(f"  - {crystal['name']}（{elem}）")
        print(f"  元素分布：{left_elements}")
        print()
        
        # 驗證
        print("✅ 驗證結果：")
        print(f"  POI 觸發：{'✅ 通過' if poi_mode == case['expected']['poi_trigger'] else '❌ 失敗'}")
        print(f"  右手導流組數量：{len(right_hand)} 顆")
        print(f"  左手補給組數量：{len(left_hand)} 顆")
        print()
    else:
        print("✅ 驗證結果：")
        print(f"  POI 觸發：{'✅ 通過' if poi_mode == case['expected']['poi_trigger'] else '❌ 失敗'}")
        print()
    
    print()

# 執行所有測試案例
print("=" * 120)
print("🔬 POI 協議回測 - 三個測試案例")
print("=" * 120)
print()

for case in test_cases:
    run_test_case(case)

print("=" * 120)
print("🏁 回測完成")
print("=" * 120)
