"""
吠陀占星計算模組
使用 Swiss Ephemeris 進行精確的吠陀占星計算
"""
import swisseph as swe
from datetime import datetime, timezone
from typing import Dict, Tuple
from fractions import Fraction

# 設定 Swiss Ephemeris 資料路徑
swe.set_ephe_path(None)  # 使用內建資料

# 設定 Lahiri Ayanamsa（吠陀占星標準）
swe.set_sid_mode(swe.SIDM_LAHIRI)

def calculate_current_dasha(birth_dt: datetime, current_dt: datetime, nakshatra_index: int, nakshatra_degree: float, nakshatra_span: float) -> Dict:
    """
    計算從出生到當前時間的 Vimshottari Dasha
    
    Args:
        birth_dt: 出生日期時間
        current_dt: 當前日期時間
        nakshatra_index: 出生時月亮所在的 Nakshatra 索引 (0-26)
        nakshatra_degree: 月亮在該 Nakshatra 中的度數
        nakshatra_span: 每個 Nakshatra 的度數範圍
        
    Returns:
        {
            'current_lord': str,  # 當前大運主
            'balance': dict  # 大運剩餘時間資訊
        }
    """
    dasha_lords = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
    dasha_years = [7, 20, 6, 10, 7, 18, 16, 19, 17]  # 每個行星的大運年數
    
    # 根據 Nakshatra 決定出生時的起始大運主
    birth_dasha_index = nakshatra_index % 9
    
    # 計算出生時該 Dasha 的剩餘時間
    nakshatra_progress = nakshatra_degree / nakshatra_span
    birth_dasha_elapsed = dasha_years[birth_dasha_index] * nakshatra_progress
    birth_dasha_remaining = dasha_years[birth_dasha_index] - birth_dasha_elapsed
    
    # 計算從出生到當前的總年數
    # 使用 Solar Year (365.2425天) 對齊市面主流吠陀占星系統
    # 註：傳統 Savana Year 為 360天，但現代主流系統（如 onlinejyotish）使用 Solar Year
    age_years = (current_dt - birth_dt).days / 365.2425
    
    # 從出生時的 Dasha 開始，逐步推進到當前時間
    remaining_years = age_years
    current_index = birth_dasha_index
    
    # 先扣除出生時 Dasha 的剩餘時間
    if remaining_years <= birth_dasha_remaining:
        # 仍在出生時的 Dasha 中
        return {
            'current_lord': dasha_lords[birth_dasha_index],
            'balance': {
                'current_lord': dasha_lords[birth_dasha_index],
                'total_years': dasha_years[birth_dasha_index],
                'elapsed_years': round(birth_dasha_elapsed + remaining_years, 2),
                'remaining_years': round(birth_dasha_remaining - remaining_years, 2),
                'progress_percent': round((birth_dasha_elapsed + remaining_years) / dasha_years[birth_dasha_index] * 100, 1)
            }
        }
    
    remaining_years -= birth_dasha_remaining
    current_index = (current_index + 1) % 9
    
    # 繼續推進到當前時間
    while remaining_years > 0:
        if remaining_years <= dasha_years[current_index]:
            # 找到當前的 Dasha
            return {
                'current_lord': dasha_lords[current_index],
                'balance': {
                    'current_lord': dasha_lords[current_index],
                    'total_years': dasha_years[current_index],
                    'elapsed_years': round(remaining_years, 2),
                    'remaining_years': round(dasha_years[current_index] - remaining_years, 2),
                    'progress_percent': round(remaining_years / dasha_years[current_index] * 100, 1)
                }
            }
        remaining_years -= dasha_years[current_index]
        current_index = (current_index + 1) % 9
    
    # 理論上不應該到這裡（120年循環）
    return {
        'current_lord': dasha_lords[current_index],
        'balance': {
            'current_lord': dasha_lords[current_index],
            'total_years': dasha_years[current_index],
            'elapsed_years': 0,
            'remaining_years': dasha_years[current_index],
            'progress_percent': 0
        }
    }

def calculate_vedic_chart(dt: datetime, lat: float, lon: float, timezone_str: str = "Asia/Taipei") -> Dict:
    """
    計算吠陀占星盤
    
    Args:
        dt: 出生日期時間（當地時間）
        lat: 緯度
        lon: 經度
        timezone_str: 時區字串，預設為 Asia/Taipei
        
    Returns:
        {
            'moon_sign': str,  # 月亮星座
            'nakshatra': str,  # 月亮所在 Nakshatra
            'nakshatra_pada': int,  # Nakshatra Pada (1-4)
            'dasha_period': str,  # 當前大運
            'dasha_balance': dict,  # 大運剩餘時間
            'sun_sign': str,  # 太陽星座（吠陀）
            'ascendant': str,  # 上升星座（吠陀）
            'planets': dict  # 行星位置
        }
    """
    # 時區處理（使用標準 datetime / zoneinfo）
    try:
        from zoneinfo import ZoneInfo
    except ImportError:
        from backports.zoneinfo import ZoneInfo

    tz = ZoneInfo(timezone_str)
    dt_aware = dt.replace(tzinfo=tz) if dt.tzinfo is None else dt
    dt_utc = dt_aware.astimezone(timezone.utc)
    timezone_offset = dt_aware.utcoffset().total_seconds() / 3600

    # 轉換為 Julian Day
    jd = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day,
                    dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0)
    
    # 計算 Ayanamsa（歲差）- 使用 Lahiri Ayanamsa
    ayanamsa = swe.get_ayanamsa_ut(jd)
    
    # 計算月亮位置
    moon_pos = swe.calc_ut(jd, swe.MOON)[0][0]  # 黃道經度
    moon_vedic = (moon_pos - ayanamsa) % 360
    
    # 計算太陽位置
    sun_pos = swe.calc_ut(jd, swe.SUN)[0][0]
    sun_vedic = (sun_pos - ayanamsa) % 360
    
    # 計算上升星座（需要經緯度）
    houses = swe.houses(jd, lat, lon, b'P')  # Placidus house system
    asc_pos = houses[1][0]  # 上升點
    asc_vedic = (asc_pos - ayanamsa) % 360
    
    # 星座名稱（吠陀）
    zodiac_signs = [
        "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
        "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
    ]
    
    moon_sign = zodiac_signs[int(moon_vedic / 30)]
    sun_sign = zodiac_signs[int(sun_vedic / 30)]
    ascendant = zodiac_signs[int(asc_vedic / 30)]
    
    # 計算 Nakshatra（27 個月宿）
    nakshatras = [
        "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
        "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni",
        "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha",
        "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha",
        "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"
    ]
    
    # 使用精確的分數計算（360° / 27 = 13°20' = 40/3 度）
    nakshatra_span = Fraction(360, 27)  # 13.333... 度
    nakshatra_index = int(moon_vedic / float(nakshatra_span))
    nakshatra = nakshatras[nakshatra_index]
    
    # 計算 Pada (每個 Nakshatra 分為 4 個 Pada，每個 Pada = 3°20' = 10/3 度)
    pada_span = nakshatra_span / 4  # 3.333... 度
    nakshatra_degree = moon_vedic % float(nakshatra_span)
    pada = int(nakshatra_degree / float(pada_span)) + 1
    
    # 計算 Vimshottari Dasha（120年大運系統）
    # 使用當前時間計算實際的 Dasha
    from datetime import datetime as dt_now
    current_time = dt_now.now()
    dasha_data = calculate_current_dasha(dt, current_time, nakshatra_index, nakshatra_degree, float(nakshatra_span))
    
    current_dasha_lord = dasha_data['current_lord']
    dasha_balance = dasha_data['balance']
    
    # 計算其他行星位置
    planets = {}
    planet_ids = {
        'Mars': swe.MARS,
        'Mercury': swe.MERCURY,
        'Jupiter': swe.JUPITER,
        'Venus': swe.VENUS,
        'Saturn': swe.SATURN
    }
    
    for planet_name, planet_id in planet_ids.items():
        planet_pos = swe.calc_ut(jd, planet_id)[0][0]
        planet_vedic = (planet_pos - ayanamsa) % 360
        planet_sign = zodiac_signs[int(planet_vedic / 30)]
        planets[planet_name] = {
            'sign': planet_sign,
            'degree': planet_vedic % 30
        }
    
    # 加入太陽的詳細位置（用於燃燒判定）
    planets['Sun'] = {
        'sign': sun_sign,
        'degree': sun_vedic % 30
    }
    
    # 加入月亮的詳細位置
    planets['Moon'] = {
        'sign': moon_sign,
        'degree': moon_vedic % 30
    }
    
    # 計算 Rahu（北交點）和 Ketu（南交點）
    # Rahu = Mean Node（平均交點）
    rahu_pos = swe.calc_ut(jd, swe.MEAN_NODE)[0][0]
    rahu_vedic = (rahu_pos - ayanamsa) % 360
    rahu_sign = zodiac_signs[int(rahu_vedic / 30)]
    planets['Rahu'] = {
        'sign': rahu_sign,
        'degree': rahu_vedic % 30
    }
    
    # Ketu = Rahu 對面 180°
    ketu_vedic = (rahu_vedic + 180) % 360
    ketu_sign = zodiac_signs[int(ketu_vedic / 30)]
    planets['Ketu'] = {
        'sign': ketu_sign,
        'degree': ketu_vedic % 30
    }
    
    # 計算 Atmakaraka（靈魂指標星）
    atmakaraka_data = calculate_atmakaraka(planets, sun_vedic, moon_vedic)
    
    return {
        'moon_sign': moon_sign,
        'nakshatra': nakshatra,
        'nakshatra_pada': pada,
        'dasha_period': f"{current_dasha_lord} Dasha",
        'dasha_balance': dasha_balance,
        'sun_sign': sun_sign,
        'ascendant': ascendant,
        'planets': planets,
        'atmakaraka': atmakaraka_data  # 靈魂指標星
    }


def calculate_atmakaraka(planets: Dict, sun_vedic: float, moon_vedic: float) -> Dict:
    """
    計算 Atmakaraka（靈魂指標星）
    
    定義：出生盤中黃道度數最高的行星（不含羅睺、計都）
    意義：代表這一生靈魂要修煉的最高頻率和靈魂功課
    
    Args:
        planets: 行星位置字典 {'Mars': {'sign': 'Aries', 'degree': 15.5}, ...}
        sun_vedic: 太陽吠陀黃道位置（0-360）
        moon_vedic: 月亮吠陀黃道位置（0-360）
        
    Returns:
        {
            'planet': str,  # AK 行星名稱
            'sign': str,  # 所在星座
            'degree': float,  # 星座內度數
            'absolute_degree': float,  # 絕對黃道度數
            'description': str  # 靈魂功課描述
        }
    """
    zodiac_signs = [
        "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
        "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
    ]
    
    # 靈魂功課描述
    ak_descriptions = {
        'Sun': '靈魂功課：學習自我表達、領導力和權威。你這一生要發展真實的自我認同，不依賴外在認可。',
        'Moon': '靈魂功課：學習情感滋養、直覺和母性能量。你這一生要發展內在安全感，學會照顧自己和他人。',
        'Mars': '靈魂功課：學習勇氣、行動力和競爭力。你這一生要發展意志力，學會為自己的信念而戰。',
        'Mercury': '靈魂功課：學習溝通、學習和商業智慧。你這一生要發展心智能力，成為知識的橋樑。',
        'Jupiter': '靈魂功課：學習智慧、擴張和靈性成長。你這一生要發展高等智慧，成為他人的導師。',
        'Venus': '靈魂功課：學習愛、美和和諧。你這一生要發展藝術天賦和關係智慧，創造美好事物。',
        'Saturn': '靈魂功課：學習紀律、責任和成熟。你這一生要發展耐心和毅力，透過限制獲得自由。'
    }
    
    max_degree = -1
    ak_planet = None
    ak_sign = None
    ak_degree_in_sign = 0
    
    # 加入太陽和月亮
    all_planets = {
        'Sun': {'sign': zodiac_signs[int(sun_vedic / 30)], 'degree': sun_vedic % 30, 'absolute': sun_vedic},
        'Moon': {'sign': zodiac_signs[int(moon_vedic / 30)], 'degree': moon_vedic % 30, 'absolute': moon_vedic}
    }
    
    # 加入其他行星
    for planet_name, planet_data in planets.items():
        if planet_name in ['Rahu', 'Ketu']:  # 排除羅睺、計都
            continue
        
        sign_index = zodiac_signs.index(planet_data['sign'])
        absolute_degree = sign_index * 30 + planet_data['degree']
        
        all_planets[planet_name] = {
            'sign': planet_data['sign'],
            'degree': planet_data['degree'],
            'absolute': absolute_degree
        }
    
    # 找出度數最高的行星
    for planet_name, planet_info in all_planets.items():
        # 只比較星座內的度數（0-30），找出最高者
        if planet_info['degree'] > max_degree:
            max_degree = planet_info['degree']
            ak_planet = planet_name
            ak_sign = planet_info['sign']
            ak_degree_in_sign = planet_info['degree']
    
    return {
        'planet': ak_planet,
        'sign': ak_sign,
        'degree': round(ak_degree_in_sign, 2),
        'absolute_degree': round(all_planets[ak_planet]['absolute'], 2),
        'description': ak_descriptions.get(ak_planet, '靈魂功課：學習這顆行星的能量特質。')
    }


def get_nakshatra_description(nakshatra: str) -> str:
    """獲取 Nakshatra 的描述"""
    descriptions = {
        "Ashwini": "快速行動、療癒能力、先鋒精神",
        "Bharani": "創造力、轉化能量、承擔責任",
        "Krittika": "銳利洞察、淨化能力、決斷力",
        "Rohini": "美感、豐盛、物質成功",
        "Mrigashira": "探索精神、好奇心、追尋真理",
        "Ardra": "情緒深度、轉化危機、智慧洞察",
        "Punarvasu": "重生能量、樂觀精神、回歸本源",
        "Pushya": "滋養能力、靈性成長、保護能量",
        "Ashlesha": "神秘力量、深層智慧、蛻變能力",
        "Magha": "王者氣質、祖先連結、權威力量",
        "Purva Phalguni": "創造喜悅、藝術天賦、享受生活",
        "Uttara Phalguni": "慷慨大方、領導能力、建立秩序",
        "Hasta": "技藝精湛、靈巧雙手、實用智慧",
        "Chitra": "美學天賦、創造力、完美主義",
        "Swati": "獨立精神、適應力強、平衡能力",
        "Vishakha": "目標導向、決心堅定、雙重性格",
        "Anuradha": "友誼深厚、忠誠可靠、靈性追求",
        "Jyeshtha": "保護能量、責任感強、領導才能",
        "Mula": "探索根源、深度轉化、哲學思考",
        "Purva Ashadha": "勝利能量、淨化力量、不可戰勝",
        "Uttara Ashadha": "持久力量、道德高尚、最終勝利",
        "Shravana": "聆聽智慧、學習能力、傳播知識",
        "Dhanishta": "財富能量、音樂天賦、社交能力",
        "Shatabhisha": "療癒能力、神秘知識、獨立思考",
        "Purva Bhadrapada": "轉化能量、靈性覺醒、雙面性格",
        "Uttara Bhadrapada": "深層智慧、靈性成熟、慈悲心",
        "Revati": "滋養能量、完成使命、靈性旅程"
    }
    return descriptions.get(nakshatra, "未知 Nakshatra")


# ========== 吠陀能量判定系統（v2.1）==========

# 燃燒閾值（Combustion Thresholds）
COMBUSTION_THRESHOLDS = {
    "Moon": {"direct": 12.0, "retrograde": 12.0},
    "Mars": {"direct": 17.0, "retrograde": 17.0},
    "Mercury": {"direct": 14.0, "retrograde": 12.0},
    "Jupiter": {"direct": 11.0, "retrograde": 11.0},
    "Venus": {"direct": 10.0, "retrograde": 8.0},
    "Saturn": {"direct": 15.0, "retrograde": 15.0}
}

# 太陽心臟閾值（Cazimi Threshold）
CAZIMI_THRESHOLD = 0.28  # 17分弧 = 0.28度

# 白名單：不參與燃燒判定
COMBUSTION_WHITELIST = ["Rahu", "Ketu", "Sun"]

# 入廟對照表（Own House / Moolatrikona）
OWN_HOUSE_MAPPING = {
    "Sun": ["Leo"],
    "Moon": ["Cancer"],
    "Mars": ["Aries", "Scorpio"],
    "Mercury": ["Gemini", "Virgo"],
    "Jupiter": ["Sagittarius", "Pisces"],
    "Venus": ["Taurus", "Libra"],
    "Saturn": ["Capricorn", "Aquarius"]
}

# 耀升對照表（Exaltation）
EXALTATION_MAPPING = {
    "Sun": "Aries",
    "Moon": "Taurus",
    "Mars": "Capricorn",
    "Mercury": "Virgo",
    "Jupiter": "Cancer",
    "Venus": "Pisces",
    "Saturn": "Libra"
}


def check_planet_dignity(planet_name: str, planet_sign: str) -> dict:
    """
    檢查行星尊貴狀態（Dignity）
    
    Args:
        planet_name: 行星名稱（如 "Jupiter"）
        planet_sign: 行星所在星座（如 "Sagittarius"）
        
    Returns:
        {
            "has_dignity": True/False,
            "dignity_type": "own_house/exaltation/none",
            "refinement_bonus": 0.5  # 煉化補償係數（0.5 = 減半）
        }
    """
    # 檢查入廟（Own House）
    own_houses = OWN_HOUSE_MAPPING.get(planet_name, [])
    if planet_sign in own_houses:
        return {
            "has_dignity": True,
            "dignity_type": "own_house",
            "refinement_bonus": 0.5,
            "description": f"{planet_name} 入廟於 {planet_sign}，燃燒負面影響減半"
        }
    
    # 檢查耀升（Exaltation）
    exaltation_sign = EXALTATION_MAPPING.get(planet_name)
    if exaltation_sign == planet_sign:
        return {
            "has_dignity": True,
            "dignity_type": "exaltation",
            "refinement_bonus": 0.5,
            "description": f"{planet_name} 耀升於 {planet_sign}，燃燒負面影響減半"
        }
    
    # 無尊貴狀態
    return {
        "has_dignity": False,
        "dignity_type": "none",
        "refinement_bonus": 1.0,
        "description": f"{planet_name} 無尊貴狀態"
    }


def check_planet_combustion(vedic_chart: dict) -> dict:
    """
    檢查行星燃燒狀態（Asta）和太陽心臟（Cazimi）
    整合入廟/耀升判定，實作煉化補償機制
    
    Args:
        vedic_chart: calculate_vedic_chart() 返回的吠陀星盤
        
    Returns:
        {
            "Moon": {
                "status": "safe/combust/cazimi/refined",
                "distance": 15.5,
                "dignity": {...},
                "reason": "..."
            },
            ...
        }
    """
    result = {}
    
    # 獲取太陽位置（吠陀黃道經度）
    planets = vedic_chart.get('planets', {})
    sun_data = planets.get('Sun', {})
    sun_sign = sun_data.get('sign', 'Aries')
    sun_degree = sun_data.get('degree', 0)
    
    for planet_name, planet_data in planets.items():
        if planet_name in COMBUSTION_WHITELIST:
            result[planet_name] = {
                "status": "whitelist",
                "distance": None,
                "dignity": None,
                "reason": f"{planet_name} 不參與燃燒判定"
            }
            continue
        
        # 計算與太陽的距離
        planet_sign = planet_data.get('sign', 'Aries')
        planet_degree = planet_data.get('degree', 0)
        
        # 計算絕對度數
        planet_abs_degree = _sign_to_absolute_degree(planet_sign, planet_degree)
        sun_abs_degree = _sign_to_absolute_degree(sun_sign, sun_degree)
        
        # 計算最短距離（考慮360度循環）
        distance = abs(planet_abs_degree - sun_abs_degree)
        if distance > 180:
            distance = 360 - distance
        
        # 判斷是否逆行（目前簡化處理，未來可從 Swiss Ephemeris 獲取）
        is_retrograde = False  # TODO: 從星盤數據中獲取逆行狀態
        
        # 獲取燃燒閾值
        threshold_key = "retrograde" if is_retrograde else "direct"
        threshold = COMBUSTION_THRESHOLDS.get(planet_name, {}).get(threshold_key, 15.0)
        
        # 檢查尊貴狀態（入廟/耀升）
        dignity = check_planet_dignity(planet_name, planet_sign)
        
        # 判定狀態
        if distance < CAZIMI_THRESHOLD:
            status = "cazimi"
            reason = f"✨ 天選之光：{planet_name} 進入太陽心臟（距離 {distance:.2f}°），能量獲得奇蹟般的放射性加持"
        elif distance < threshold:
            # 燃燒狀態 - 檢查是否有煉化補償
            if dignity['has_dignity']:
                status = "refined"
                reason = f"🔥 {planet_name} 被太陽燃燒（距離 {distance:.2f}°），但因 {dignity['description']}，這場磨難將轉化為靈魂的煉化過程"
            else:
                status = "combust"
                reason = f"⚠️ {planet_name} 被太陽燃燒（距離 {distance:.2f}° < 閾值 {threshold}°），能量轉向內在或受損"
        else:
            status = "safe"
            reason = f"✅ {planet_name} 安全（距離 {distance:.2f}° > 閾值 {threshold}°）"
        
        result[planet_name] = {
            "status": status,
            "distance": round(distance, 2),
            "threshold": threshold,
            "is_retrograde": is_retrograde,
            "dignity": dignity,
            "reason": reason
        }
    
    return result


def check_planet_affliction(vedic_chart: dict) -> dict:
    """
    檢查行星受克狀態（Affliction）- 使用 Vedic Drishti（宮位視角）系統
    
    判定標準：
    1. 行星落在 6、8、12 宮（困難宮位）
    2. 受到凶星的 Drishti（視角）：
       - 所有行星對第 7 宮有視角（對沖）
       - 火星對第 4, 8 宮有特殊視角
       - 木星對第 5, 9 宮有特殊視角
       - 土星對第 3, 10 宮有特殊視角
    
    Args:
        vedic_chart: calculate_vedic_chart() 返回的吠陀星盤
        
    Returns:
        {
            "Moon": {"is_afflicted": True, "reasons": ["受土星第7宮視角"]},
            "Mars": {...},
            ...
        }
    """
    result = {}
    
    # 困難宮位
    difficult_houses = [6, 8, 12]
    
    # 凶星（Natural Malefics）
    malefic_planets = ["Saturn", "Mars", "Rahu", "Ketu"]
    
    # Drishti 規則（從行星所在宮位看）
    drishti_rules = {
        "all": [7],  # 所有行星對第7宮有視角
        "Mars": [4, 8],  # 火星特殊視角
        "Jupiter": [5, 9],  # 木星特殊視角
        "Saturn": [3, 10]  # 土星特殊視角
    }
    
    planets = vedic_chart.get('planets', {})
    
    # 計算每個行星所在的宮位（基於星座）
    ascendant_sign = vedic_chart.get('ascendant', 'Aries')
    zodiac_signs = [
        "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
        "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
    ]
    asc_index = zodiac_signs.index(ascendant_sign)
    
    # 計算行星宮位
    planet_houses = {}
    for planet_name, planet_data in planets.items():
        planet_sign = planet_data.get('sign', 'Aries')
        sign_index = zodiac_signs.index(planet_sign)
        house = ((sign_index - asc_index) % 12) + 1
        planet_houses[planet_name] = house
    
    # 檢查每個行星
    for planet_name, house in planet_houses.items():
        afflicted = False
        reasons = []
        
        # 檢查是否落在困難宮位
        if house in difficult_houses:
            afflicted = True
            reasons.append(f"落在第 {house} 宮（困難宮位）")
        
        # 檢查是否受到凶星的 Drishti
        for malefic_name in malefic_planets:
            if malefic_name == planet_name or malefic_name not in planet_houses:
                continue
            
            malefic_house = planet_houses[malefic_name]
            
            # 檢查通用視角（第7宮）
            if (malefic_house + 7 - 1) % 12 + 1 == house:
                afflicted = True
                reasons.append(f"受 {malefic_name} 第7宮視角（對沖）")
            
            # 檢查特殊視角
            if malefic_name in drishti_rules:
                for aspect_offset in drishti_rules[malefic_name]:
                    if (malefic_house + aspect_offset - 1) % 12 + 1 == house:
                        afflicted = True
                        reasons.append(f"受 {malefic_name} 第{aspect_offset}宮視角")
        
        result[planet_name] = {
            "is_afflicted": afflicted,
            "reasons": reasons if afflicted else ["無受克"]
        }
    
    return result


def _sign_to_absolute_degree(sign: str, degree: float) -> float:
    """將星座和度數轉換為絕對黃道度數（0-360）"""
    zodiac_signs = [
        "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
        "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
    ]
    
    if sign not in zodiac_signs:
        return 0.0
    
    sign_index = zodiac_signs.index(sign)
    absolute_degree = sign_index * 30 + degree
    
    return absolute_degree


def _get_sign_degree(sign: str) -> float:
    """從星座名稱獲取度數（簡化處理，返回星座中點15度）"""
    # TODO: 從完整星盤數據中獲取精確度數
    return 15.0
