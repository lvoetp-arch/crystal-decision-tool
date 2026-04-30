"""
維度共振指數計算模組
計算頻率分數和能量中心
"""
from datetime import datetime
from typing import Dict
import math

def calculate_wuxing_balance_score(wuxing_percentages: Dict[str, float]) -> int:
    """
    計算五行平衡度分數
    
    Args:
        wuxing_percentages: {'木': 20.0, '火': 15.0, ...}
        
    Returns:
        平衡度分數 (50-100)
    """
    values = list(wuxing_percentages.values())
    
    # 理想值是每個元素 20%
    ideal = 20.0
    
    # 計算標準差
    mean = sum(values) / len(values)
    variance = sum((x - ideal) ** 2 for x in values) / len(values)
    std_dev = math.sqrt(variance)
    
    # 標準差越小 → 越平衡 → 分數越高
    # 標準差 0（完美平衡）→ 100 分
    # 標準差 10（嚴重失衡）→ 50 分
    score = max(50, min(100, 100 - std_dev * 5))
    
    return int(score)


def calculate_astrology_harmony_score(sun_sign: str = None, rising_sign: str = None, 
                                     element_distribution: Dict = None) -> int:
    """
    計算星座元素和諧度分數（優先使用元素分佈數據）
    
    Args:
        sun_sign: 太陽星座（可選）
        rising_sign: 上升星座（可選）
        element_distribution: 元素分佈數據（優先使用）
        
    Returns:
        和諧度分數 (60-100)
    """
    # 優先使用元素分佈數據
    if element_distribution and 'percentages' in element_distribution:
        percentages = element_distribution['percentages']
        
        # 計算元素平衡度（類似五行平衡度）
        values = [percentages.get('Fire', 0), percentages.get('Earth', 0), 
                  percentages.get('Air', 0), percentages.get('Water', 0)]
        
        # 理想值是每個元素 25%
        ideal = 25.0
        variance = sum((x - ideal) ** 2 for x in values) / len(values)
        std_dev = math.sqrt(variance)
        
        # 標準差越小 → 越平衡 → 分數越高
        # 標準差 0（完美平衡）→ 100 分
        # 標準差 12.5（嚴重失衡）→ 60 分
        score = max(60, min(100, 100 - std_dev * 3.2))
        
        return int(score)
    
    # 降級方案：使用太陽和上升星座
    if sun_sign and rising_sign:
        # 星座元素對照表
        elements = {
            # 火象
            '白羊座': 'fire', 'Aries': 'fire',
            '獅子座': 'fire', 'Leo': 'fire',
            '射手座': 'fire', 'Sagittarius': 'fire',
            # 土象
            '金牛座': 'earth', 'Taurus': 'earth',
            '處女座': 'earth', 'Virgo': 'earth',
            '摩羯座': 'earth', 'Capricorn': 'earth',
            # 風象
            '雙子座': 'air', 'Gemini': 'air',
            '天秤座': 'air', 'Libra': 'air',
            '水瓶座': 'air', 'Aquarius': 'air',
            # 水象
            '巨蟹座': 'water', 'Cancer': 'water',
            '天蠍座': 'water', 'Scorpio': 'water',
            '雙魚座': 'water', 'Pisces': 'water',
        }
        
        sun_element = elements.get(sun_sign, 'unknown')
        rising_element = elements.get(rising_sign, 'unknown')
        
        # 元素相容性
        if sun_element == rising_element:
            # 同元素 → 高度一致
            return 95
        elif sun_element == 'unknown' or rising_element == 'unknown':
            # 資料不足
            return 70
        elif (sun_element in ['fire', 'air'] and rising_element in ['fire', 'air']) or \
             (sun_element in ['earth', 'water'] and rising_element in ['earth', 'water']):
            # 互補元素（火風、土水）
            return 85
        else:
            # 衝突元素（火水、土風）
            return 65
    
    # 預設值
    return 70


def calculate_ziwei_flow_score(main_stars: list) -> int:
    """
    計算紫微斗數流年運勢分數
    
    Args:
        main_stars: 命宮主星列表
        
    Returns:
        流年運勢分數 (60-100)
    """
    # 主星強度對照表
    star_strength = {
        '紫微': 95, '天府': 90, '太陽': 88, '武曲': 87,
        '天機': 82, '天同': 80, '廉貞': 81, '天相': 83,
        '七殺': 75, '破軍': 73, '貪狼': 76,
        '巨門': 78, '天梁': 79
    }
    
    if not main_stars:
        return 70
    
    # 取最高分的主星
    max_score = 70
    for star in main_stars:
        for key, value in star_strength.items():
            if key in star:
                max_score = max(max_score, value)
    
    return max_score


def calculate_base_frequency(wuxing_score: int, numerology_score: int) -> int:
    """
    計算先天基頻 (Base Frequency)
    
    Args:
        wuxing_score: 八字五行平衡度分數 (50-100)
        numerology_score: 生命靈數能量分數 (60-100)
        
    Returns:
        先天基頻分數 (50-100)
    """
    # 權重：八字 70%, 生命靈數 30%
    base = wuxing_score * 0.7 + numerology_score * 0.3
    return int(base)


def calculate_alignment_frequency(astrology_score: int) -> int:
    """
    計算靈魂對齊 (Alignment Frequency)
    
    Args:
        astrology_score: 星座和諧度分數 (60-100)
        
    Returns:
        靈魂對齊分數 (60-100)
    """
    # 階段 1：只有星座，直接返回
    return astrology_score


def calculate_flow_frequency(ziwei_score: int) -> int:
    """
    計算時空能量 (Flow Frequency)
    
    Args:
        ziwei_score: 紫微流年運勢分數 (60-100)
        
    Returns:
        時空能量分數 (60-100)
    """
    # 階段 1：只有紫微，直接返回
    return ziwei_score


def calculate_dimensional_resonance_score(
    wuxing_percentages: Dict[str, float],
    numerology_score: int,
    sun_sign: str,
    rising_sign: str,
    ziwei_main_stars: list,
    element_distribution: Dict = None
) -> Dict:
    """
    計算維度共振指數（頻率分數）
    
    Args:
        wuxing_percentages: 八字五行百分比
        numerology_score: 生命靈數能量分數
        sun_sign: 太陽星座
        rising_sign: 上升星座
        ziwei_main_stars: 紫微主星列表
        element_distribution: 星座元素分佈（優先使用）
    
    Returns:
        {
            'total_score': int,  # 總分 (50-100)
            'base_frequency': int,  # 先天基頻
            'alignment_frequency': int,  # 靈魂對齊
            'flow_frequency': int,  # 時空能量
            'breakdown': {
                'wuxing_balance': int,
                'numerology_energy': int,
                'astrology_harmony': int,
                'ziwei_flow': int
            }
        }
    """
    # 計算各子分數
    wuxing_score = calculate_wuxing_balance_score(wuxing_percentages)
    # 使用元素分佈數據（如果有的話）來計算星座和諧度
    astrology_score = calculate_astrology_harmony_score(
        sun_sign=sun_sign, 
        rising_sign=rising_sign,
        element_distribution=element_distribution
    )
    ziwei_score = calculate_ziwei_flow_score(ziwei_main_stars)
    
    # 計算三大維度
    base_freq = calculate_base_frequency(wuxing_score, numerology_score)
    alignment_freq = calculate_alignment_frequency(astrology_score)
    flow_freq = calculate_flow_frequency(ziwei_score)
    
    # 計算總分（權重：先天 50%, 靈魂 25%, 時空 25%）
    total = base_freq * 0.5 + alignment_freq * 0.25 + flow_freq * 0.25
    
    return {
        'total_score': int(total),
        'base_frequency': base_freq,
        'alignment_frequency': alignment_freq,
        'flow_frequency': flow_freq,
        'breakdown': {
            'wuxing_balance': wuxing_score,
            'numerology_energy': numerology_score,
            'astrology_harmony': astrology_score,
            'ziwei_flow': ziwei_score
        }
    }


def calculate_grounding_index(wuxing_percentages: Dict[str, float], bazi_pillars: list = None, day_master_strength: str = None) -> float:
    """
    計算落地指數 (Grounding Index) - 優化版
    
    考慮因素：
    1. 土元素百分比
    2. 土的性質（濕土 vs 燥土）
    3. 日主強弱（避免土多埋沒）
    
    Args:
        wuxing_percentages: 五行百分比 {'木': 20, '火': 15, '土': 30, '金': 10, '水': 25}
        bazi_pillars: 四柱八字 ['己未', '丙寅', '己未', '己巳']（可選）
        day_master_strength: 日主強弱 '身強' or '身弱'（可選）
    
    Returns:
        落地指數 (0.0-1.0)
    """
    # 土元素百分比
    earth_percent = wuxing_percentages.get('土', 0)
    
    # 1. 基礎落地指數
    if earth_percent == 0:
        base_grounding = 0.3
    elif earth_percent < 20:
        base_grounding = 0.3 + (earth_percent / 20) * 0.3  # 0.3-0.6
    else:
        base_grounding = 0.6 + min((earth_percent - 20) / 20, 1.0) * 0.4  # 0.6-1.0
    
    # 2. 土質調整係數（如果有八字數據）
    quality_modifier = 1.0
    if bazi_pillars:
        earth_quality = _analyze_earth_quality(bazi_pillars)
        if earth_quality == '濕土':
            quality_modifier = 1.1  # 濕土更有生產力
        elif earth_quality == '燥土':
            quality_modifier = 0.9  # 燥土較固執
    
    # 3. 日主強弱調整（如果有強弱數據）
    strength_modifier = 1.0
    if day_master_strength and earth_percent > 30:
        if day_master_strength == '身弱':
            # 土多金埋 / 土多水塞 → 被埋沒，不是真正的落地
            strength_modifier = 0.7
        elif day_master_strength == '身強':
            # 真正的穩固落地
            strength_modifier = 1.2
    
    # 4. 最終落地指數
    final_grounding = base_grounding * quality_modifier * strength_modifier
    final_grounding = max(0.2, min(1.0, final_grounding))  # 限制在 0.2-1.0
    
    return round(final_grounding, 2)


def _analyze_earth_quality(bazi_pillars: list) -> str:
    """
    分析土的性質（濕土 vs 燥土）
    
    Args:
        bazi_pillars: 四柱八字 ['己未', '丙寅', '己未', '己巳']
        
    Returns:
        '濕土' | '燥土' | '混合'
    """
    wet_earth = ['辰', '丑']  # 濕土（生產力的落地）
    dry_earth = ['未', '戌']  # 燥土（固執的落地）
    
    wet_count = 0
    dry_count = 0
    
    for pillar in bazi_pillars:
        if len(pillar) >= 2:
            zhi = pillar[1]  # 地支
            if zhi in wet_earth:
                wet_count += 1
            elif zhi in dry_earth:
                dry_count += 1
    
    if wet_count > dry_count:
        return '濕土'
    elif dry_count > wet_count:
        return '燥土'
    else:
        return '混合'


def calculate_intuition_index(numerology_data: Dict) -> float:
    """
    計算直覺中心 (Intuition Index)
    
    主要基於生命靈數的靈性數字
    
    Args:
        numerology_data: {
            'is_master_number': bool,
            'is_spiritual_number': bool,
            'life_path_number': int
        }
        
    Returns:
        直覺中心 (0.0-1.0)
    """
    base_intuition = 0.5
    
    # 卓越數（11, 22, 33）
    if numerology_data.get('is_master_number', False):
        base_intuition = 0.9
    # 靈性數字（7, 9）
    elif numerology_data.get('is_spiritual_number', False):
        base_intuition = 0.8
    # 其他數字根據特性調整
    else:
        life_path = numerology_data.get('life_path_number', 5)
        intuition_map = {
            1: 0.5, 2: 0.6, 3: 0.6, 4: 0.4,
            5: 0.5, 6: 0.6, 7: 0.8, 8: 0.5, 9: 0.8
        }
        base_intuition = intuition_map.get(life_path, 0.5)
    
    return round(base_intuition, 2)


def calculate_energy_centers(
    wuxing_percentages: Dict[str, float],
    numerology_data: Dict,
    bazi_pillars: list = None,
    day_master_strength: str = None
) -> Dict:
    """
    計算能量中心（優化版）
    
    Args:
        wuxing_percentages: 五行百分比
        numerology_data: 生命靈數數據
        bazi_pillars: 四柱八字（可選，用於優化落地指數）
        day_master_strength: 日主強弱（可選，用於優化落地指數）
    
    Returns:
        {
            'grounding': float,  # 落地指數 (0.0-1.0)
            'intuition': float   # 直覺中心 (0.0-1.0)
        }
    """
    return {
        'grounding': calculate_grounding_index(
            wuxing_percentages, 
            bazi_pillars=bazi_pillars,
            day_master_strength=day_master_strength
        ),
        'intuition': calculate_intuition_index(numerology_data)
    }


def calculate_multi_dimensional_alignment(
    zodiac: str,
    hd_type: str,
    profile: str,
    authority: str,
    definition: str = "Single"
) -> Dict:
    """
    計算人類圖多維度對齊分數（載體共振引擎 v2.1）
    
    公式：Final_Score = Base_Resonance + Definition_Mod
    
    Base_Resonance = (S_Zodiac × 0.5) + (S_Profile × 0.3) + (S_Authority × 0.2)
    Definition_Mod = 定義修正分數 (-5 到 +2)
    
    Args:
        zodiac: 星座名稱（中文或英文）
        hd_type: 人類圖類型（Manifestor/Generator/Manifesting_Generator/Projector/Reflector）
        profile: 人生角色（1/3, 1/4, 2/4, 2/5, 3/5, 3/6, 4/6, 4/1, 5/1, 5/2, 6/2, 6/3）
        authority: 內在權威（Emotional/Sacral/Splenic/Ego/Self_Projected/Mental/Lunar）
        definition: 定義類型（Single/Split/Triple/Quadruple/None）
        
    Returns:
        {
            "total_score": float,           # 最終總分（Base + Definition）
            "base_resonance": float,        # 基礎共振分數
            "definition_modifier": int,     # 定義修正分數
            "diagnostic_tags": list,        # 診斷標籤（包含類型屬性）
            "type_attributes": dict,        # 類型屬性綁定（策略、非自己主題）
            "breakdown": {
                "zodiac_hd_score": int,
                "profile_score": int,
                "authority_score": int,
                "definition_score": int
            }
        }
    """
    from .lookup_tables import (
        get_zodiac_hd_alignment,
        get_hd_type_profile_alignment,
        get_hd_type_authority_alignment,
        get_hd_type_attributes,
        get_hd_definition_modifier
    )
    
    # 1. 從 lookup_tables 抓取基礎分數
    zodiac_result = get_zodiac_hd_alignment(zodiac, hd_type)
    profile_result = get_hd_type_profile_alignment(hd_type, profile)
    authority_result = get_hd_type_authority_alignment(hd_type, authority)
    
    s_zodiac = zodiac_result.get('score', 0)
    s_profile = profile_result.get('score', 0)
    s_authority = authority_result.get('score', 0)
    
    # 2. 計算基礎共振分數（Base Resonance）
    base_resonance = (s_zodiac * 0.5) + (s_profile * 0.3) + (s_authority * 0.2)
    
    # 3. 獲取定義修正（Definition Modifier）
    definition_result = get_hd_definition_modifier(definition)
    definition_mod = definition_result.get('score', 0)
    
    # 4. 計算最終總分（Final Score = Base + Definition）
    total_score = base_resonance + definition_mod
    
    # 5. 獲取類型屬性綁定（不參與評分，作為背景標籤）
    type_attrs = get_hd_type_attributes(hd_type)
    
    # 6. 組合診斷標籤（Diagnostic Tags）
    diagnostic_tags = []
    
    # 6.1 星座 × 類型對齊標籤
    zodiac_tag = zodiac_result.get('tag', '')
    if zodiac_tag:
        if s_zodiac >= 15:
            diagnostic_tags.append(f"【星座共振】{zodiac_tag}")
        elif s_zodiac <= -15:
            diagnostic_tags.append(f"【星座衝突】{zodiac_tag}")
        else:
            diagnostic_tags.append(f"【星座中性】{zodiac_tag}")
    
    # 6.2 人生角色標籤
    profile_tag = profile_result.get('tag', '')
    if profile_tag:
        diagnostic_tags.append(f"【人生角色】{profile_tag}")
    
    # 6.3 內在權威標籤
    authority_tag = authority_result.get('tag', '')
    if authority_tag:
        diagnostic_tags.append(f"【內在權威】{authority_tag}")
    
    # 6.4 定義修正標籤
    definition_tag = definition_result.get('tag', '')
    if definition_tag:
        diagnostic_tags.append(f"【內在連通】{definition_tag}")
    
    # 6.5 類型屬性背景標籤（物理常數）
    background_tag = type_attrs.get('background_tag', '')
    if background_tag:
        diagnostic_tags.append(f"【物理常數】{background_tag}")
    
    return {
        "total_score": round(total_score, 2),
        "base_resonance": round(base_resonance, 2),
        "definition_modifier": definition_mod,
        "diagnostic_tags": diagnostic_tags,
        "type_attributes": {
            "strategy": type_attrs.get('strategy', ''),
            "not_self_theme": type_attrs.get('not_self_theme', '')
        },
        "breakdown": {
            "zodiac_hd_score": s_zodiac,
            "profile_score": s_profile,
            "authority_score": s_authority,
            "definition_score": definition_mod
        }
    }


# ========== 脈輪對應系統（Chakra Mapping）==========

def map_to_chakra(grounding_index: float, intuition_index: float) -> Dict:
    """
    根據「直覺中心」與「落地指數」對應七大脈輪
    
    Args:
        grounding_index: 落地指數 (0.0-1.0)
        intuition_index: 直覺中心 (0.0-1.0)
        
    Returns:
        {
            'chakra_needs': [
                {
                    'chakra': 'Root',
                    'chakra_zh': '海底輪',
                    'color': ['Black', 'Red'],
                    'crystals': ['黑曜石', '紅石榴石', '煙晶'],
                    'reason': '落地指數偏低，需要強化海底輪能量',
                    'priority': 'high'
                },
                ...
            ],
            'chakra_status': {
                'Root': 0.35,  # 海底輪能量指數
                'Sacral': 0.5,
                ...
            }
        }
    """
    chakra_needs = []
    chakra_status = {}
    
    # 七大脈輪基礎配置
    chakra_config = {
        'Root': {
            'zh': '海底輪',
            'colors': ['Black', 'Red'],
            'crystals': ['黑曜石', '紅石榴石', '煙晶', '紅瑪瑙'],
            'energy': '安全感、落地、生存',
            'index_source': 'grounding'
        },
        'Sacral': {
            'zh': '臍輪',
            'colors': ['Orange'],
            'crystals': ['紅瑪瑙', '太陽石'],
            'energy': '創造力、情感、性能量',
            'index_source': 'balanced'
        },
        'Solar_Plexus': {
            'zh': '太陽神經叢',
            'colors': ['Yellow'],
            'crystals': ['黃水晶', '虎眼石'],
            'energy': '意志力、自信、行動力',
            'index_source': 'balanced'
        },
        'Heart': {
            'zh': '心輪',
            'colors': ['Green', 'Pink'],
            'crystals': ['粉晶', '綠幽靈', '綠東陵'],
            'energy': '愛、同理心、療癒',
            'index_source': 'balanced'
        },
        'Throat': {
            'zh': '喉輪',
            'colors': ['Blue'],
            'crystals': ['海藍寶', '青金石', '天河石'],
            'energy': '溝通、表達、真實',
            'index_source': 'balanced'
        },
        'Third_Eye': {
            'zh': '眉心輪',
            'colors': ['Indigo', 'Purple'],
            'crystals': ['紫水晶', '拉長石'],
            'energy': '直覺、洞察、靈視',
            'index_source': 'intuition'
        },
        'Crown': {
            'zh': '頂輪',
            'colors': ['Purple', 'White'],
            'crystals': ['白水晶', '紫龍晶'],
            'energy': '靈性、連結、開悟',
            'index_source': 'intuition'
        }
    }
    
    # 計算各脈輪能量指數
    for chakra_name, config in chakra_config.items():
        source = config['index_source']
        
        if source == 'grounding':
            chakra_status[chakra_name] = grounding_index
        elif source == 'intuition':
            chakra_status[chakra_name] = intuition_index
        else:  # balanced
            # 平衡型脈輪：取兩者平均
            chakra_status[chakra_name] = (grounding_index + intuition_index) / 2
    
    # 判斷需要強化的脈輪
    # 1. 落地指數低 → 海底輪需要強化
    if grounding_index < 0.4:
        chakra_needs.append({
            'chakra': 'Root',
            'chakra_zh': '海底輪',
            'color': ['Black', 'Red'],
            'crystals': ['黑曜石', '紅石榴石', '煙晶', '紅瑪瑙'],
            'reason': f'落地指數偏低（{grounding_index:.0%}），需要強化海底輪能量，建立安全感與穩定性',
            'priority': 'high',
            'energy_index': grounding_index
        })
    
    # 2. 直覺指數高 → 眉心輪、頂輪活躍
    if intuition_index > 0.7:
        chakra_needs.append({
            'chakra': 'Third_Eye',
            'chakra_zh': '眉心輪',
            'color': ['Indigo', 'Purple'],
            'crystals': ['紫水晶', '拉長石'],
            'reason': f'直覺中心活躍（{intuition_index:.0%}），適合開發靈性能量，強化直覺洞察力',
            'priority': 'medium',
            'energy_index': intuition_index
        })
        
        chakra_needs.append({
            'chakra': 'Crown',
            'chakra_zh': '頂輪',
            'color': ['Purple', 'White'],
            'crystals': ['白水晶', '紫龍晶'],
            'reason': f'靈性能量強（{intuition_index:.0%}），適合連結高我意識，開啟靈性覺知',
            'priority': 'medium',
            'energy_index': intuition_index
        })
    
    # 3. 兩者都偏低 → 心輪需要平衡
    if grounding_index < 0.5 and intuition_index < 0.5:
        chakra_needs.append({
            'chakra': 'Heart',
            'chakra_zh': '心輪',
            'color': ['Green', 'Pink'],
            'crystals': ['粉晶', '綠幽靈', '綠東陵'],
            'reason': '能量中心需要平衡，建議從心輪開始調整，建立內在和諧',
            'priority': 'medium',
            'energy_index': (grounding_index + intuition_index) / 2
        })
    
    return {
        'chakra_needs': chakra_needs,
        'chakra_status': chakra_status
    }
