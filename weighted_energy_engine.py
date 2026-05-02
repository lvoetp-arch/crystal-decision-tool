# -*- coding: utf-8 -*-
"""
能量平衡引擎 v3.0 - Universal Energy Arbitrator
整合八字、吠陀占星、人類圖、脈輪的晶石推薦系統
新增：通用能量仲裁器（支援所有五行的動態導流與補給）
"""

from typing import Dict, List, Tuple, Optional
from crystal_database import CRYSTAL_PROPERTIES, NAVAGRAHA_MAPPING, analyze_element_balance
from vedic_calculator import check_planet_combustion, check_planet_affliction
from resonance_calculator import map_to_chakra

# ========== DEBUG 開關 ==========
# True: 顯示詳細追蹤（開發/測試）
# False: 關閉 debug 輸出（生產環境）
DEBUG_MODE = False


def recommend_crystals_with_vedic_safety(
    bazi_analysis: dict,
    vedic_chart: dict,
    hd_profile: dict,
    is_paid: bool = False,
    energy_centers: dict = None
) -> dict:
    """
    三層過濾邏輯推薦晶石（整合脈輪對應）
    
    Args:
        bazi_analysis: 八字五行分析結果
        vedic_chart: 吠陀占星盤
        hd_profile: 人類圖資料 {"type": "Projector", "definition": "Split", "authority": "Emotional"}
        is_paid: 是否為付費用戶
        energy_centers: 能量中心 {"grounding": 0.35, "intuition": 0.8}
        
    Returns:
        {
            "primary_recommendation": {...},  # 核心晶石
            "synergy_set": [...],  # 1+3 套組（付費版）
            "veto_details": [...],  # 避險詳情（付費版）
            "veto_hint": "...",  # 避險提示（免費版）
            "chakra_mapping": {...}  # 脈輪對應（新增）
        }
    """
    
    # ========== 第一層：八字過濾（The Base）- 精確版 ==========
    wuxing_percentages = bazi_analysis.get('wuxing_percentages', {})
    is_strong = bazi_analysis.get('is_strong', False)
    xi_yong_shen = bazi_analysis.get('xi_yong_shen', {})
    
    # 優先使用喜用神數據
    need_element = xi_yong_shen.get('need')  # 喜用神推薦的元素
    avoid_element = xi_yong_shen.get('avoid')  # 喜用神避免的元素
    
    # 如果沒有喜用神數據，使用元素平衡分析（備用方案）
    if not need_element:
        element_balance = analyze_element_balance(bazi_analysis.get('element_summary', ''))
        need_element = element_balance.get('need')
        avoid_element = element_balance.get('avoid')
    
    # ========== Universal Energy Arbitrator v3.1 ==========
    # 新標準：平均值20%，輕微15-25%不處理，缺7-15%，極缺0-7%，旺25-35%，過旺>35%
    MEAN = 20.0
    
    # 條件1：單一元素過旺 (>25%)
    excess_elements = []  # 旺（洩克）: 25-35%
    critical_excess_elements = []  # 過旺（強制洩克）: >35%
    
    for element, percentage in wuxing_percentages.items():
        if percentage > 35.0:
            critical_excess_elements.append(element)
            excess_elements.append(element)
        elif percentage >= 25.0:
            excess_elements.append(element)
    
    # 條件2：雙元素壟斷 (任意兩元素之和 >60%，降低閾值以更早介入)
    dual_excess = []
    elements_list = list(wuxing_percentages.keys())
    for i in range(len(elements_list)):
        for j in range(i + 1, len(elements_list)):
            e1, e2 = elements_list[i], elements_list[j]
            total = wuxing_percentages[e1] + wuxing_percentages[e2]
            if total > 60.0:
                dual_excess.append((e1, e2, total))
    
    DRAIN_MODE = len(excess_elements) > 0 or len(dual_excess) > 0
    
    # ========== POI 壓力溢位中斷協議 (Pressure Overflow Interrupt) ==========
    # 條件：任意兩元素之和 > 60% 或 單一元素 > 35%
    POI_MODE = False
    POI_TRIGGER_REASON = ""
    
    if dual_excess:
        POI_MODE = True
        worst_pair = max(dual_excess, key=lambda x: x[2])
        POI_TRIGGER_REASON = f"{worst_pair[0]}+{worst_pair[1]} = {worst_pair[2]:.1f}% > 60%"
        if DEBUG_MODE: print(f">>> [🚨 POI Protocol] 壓力溢位中斷啟動！{POI_TRIGGER_REASON}")
    
    if not POI_MODE and critical_excess_elements:
        worst_single = max(critical_excess_elements, key=lambda e: wuxing_percentages[e])
        POI_MODE = True
        POI_TRIGGER_REASON = f"{worst_single} = {wuxing_percentages[worst_single]:.1f}% > 35%"
    
    if DEBUG_MODE: print(f">>> [Universal Arbitrator v3.1] 過旺(>35%): {critical_excess_elements}")
    if DEBUG_MODE: print(f">>> [Universal Arbitrator v3.1] 旺(25-35%): {[e for e in excess_elements if e not in critical_excess_elements]}")
    if DEBUG_MODE: print(f">>> [Universal Arbitrator v3.1] 雙元素壟斷(>60%): {dual_excess}")
    if DEBUG_MODE: print(f">>> [Universal Arbitrator v3.1] DRAIN_MODE = {DRAIN_MODE}")
    
    # ========== 三級缺失軌制判定（v3.1）==========
    # 極缺（強制補）: 0-7% / 缺（補）: 7-15% / 輕微（不處理）: 15-25%
    lacking_tiers = {}
    for element, percentage in wuxing_percentages.items():
        if percentage < 7.0:
            lacking_tiers[element] = 'critical'  # 極缺（強制補）
        elif percentage < 15.0:
            lacking_tiers[element] = 'lacking'   # 缺（補）
        elif percentage < 25.0:
            lacking_tiers[element] = 'minor'     # 輕微（不處理）
    lacking_elements = list(lacking_tiers.keys())
    if DEBUG_MODE: print(f">>> [晶石推薦 v3.1] 缺失軌制: {lacking_tiers}")
    
    # 五行相生相剋關係（標準對照表）
    WUXING_RELATIONS = {
        '木': {'生': '火', '克': '土', '洩': '火', '被克': '金', '被生': '水'},
        '火': {'生': '土', '克': '金', '洩': '土', '被克': '水', '被生': '木'},
        '土': {'生': '金', '克': '水', '洩': '金', '被克': '木', '被生': '火'},
        '金': {'生': '水', '克': '木', '洩': '水', '被克': '火', '被生': '土'},
        '水': {'生': '木', '克': '火', '洩': '木', '被克': '土', '被生': '金'}
    }
    
    # ========== 通用導流函數（Universal Drain Logic）==========
    def get_drain_elements_for(excess_element: str) -> dict:
        """
        根據過旺元素，自動計算需要的導流元素
        返回：{'洩': '土', '克': '水'} (以火過旺為例)
        """
        relations = WUXING_RELATIONS.get(excess_element, {})
        return {
            '洩': relations.get('洩'),  # 洩是溫和導流（火生土，洩火氣）
            '克': relations.get('被克')  # 克是暴力壓制（水克火）
        }
    
    def get_fill_element_for(lacking_element: str) -> str:
        """
        根據缺失元素，自動計算需要補充的元素
        返回：直接補充該元素
        """
        return lacking_element
    
    # 初步篩選：基於五行需求（智能判定）
    base_candidates = []
    for crystal_name, props in CRYSTAL_PROPERTIES.items():
        crystal_element = props['element']
        score = 0
        reason = []
        
        # 中性五行適合所有人
        if crystal_element == '中性':
            base_candidates.append({
                'name': crystal_name,
                'props': props,
                'score': 20,
                'reason': '能量平衡，適合所有人'
            })
            continue
        
        # 判定1：如果是喜用神推薦的元素 → 高分
        if crystal_element == need_element:
            score += 50
            reason.append(f'補充你所需的{need_element}性能量（喜用神）')
        
        # 判定2：如果是喜用神避免的元素 → 跳過
        if crystal_element == avoid_element:
            continue

        # 判定2.5：如果晶石本身五行已過旺 → 直接排除
        if crystal_element in excess_elements:
            continue

        # 判定3：如果某元素過旺，推薦克洩它的元素
        for excess_elem in excess_elements:
            relations = WUXING_RELATIONS.get(excess_elem, {})
            if crystal_element == relations.get('被克'):  # 克制過旺元素
                score += 40
                reason.append(f'克制過旺的{excess_elem}（{wuxing_percentages.get(excess_elem, 0):.1f}%）')
            elif crystal_element == relations.get('洩'):  # 洩掉過旺元素
                score += 35
                reason.append(f'洩掉過旺的{excess_elem}（{wuxing_percentages.get(excess_elem, 0):.1f}%）')
        
        # 判定4：缺失軌制加分（v3.1 依嚴重程度分級）
        tier = lacking_tiers.get(crystal_element)
        if tier == 'critical':
            score += 50
            reason.append(f'極缺{crystal_element}（{wuxing_percentages.get(crystal_element, 0):.1f}%），強制補充')
        elif tier == 'lacking':
            score += 30
            reason.append(f'缺{crystal_element}（{wuxing_percentages.get(crystal_element, 0):.1f}%），需要補充')
        elif tier == 'minor':
            # 輕微不處理，不加分
            pass
        
        # ========== P0 級別修正：星級加權 (Performance Factor) ==========
        energy_stars = props.get('energy_stars', 3)  # 預設 3 星
        score *= (1 + energy_stars / 5)  # 公式：Final_Score = Base_Score * (1 + Stars/5)
        
        # ========== P0 級別修正：副作用阻斷 (Side Effect Block) ==========
        # 如果該晶石的五行會「生旺」目前已過旺的元素，則大幅扣分或剔除
        for excess_elem in excess_elements:
            if WUXING_RELATIONS.get(crystal_element, {}).get('生') == excess_elem:
                score -= 100  # 強力阻斷（例如：火旺時禁止木系）
                reason.append(f"⚠️ 副作用阻斷：{crystal_element}會生旺過盛的{excess_elem}，防止系統過熱")
        
        # ========== P0 級別修正：暴力冷卻權重 ==========
        # 針對 critical 缺失且高星級的組件，強制提升優先級
        if tier == 'critical' and energy_stars >= 4:
            score += 80  # 強制讓 4-5 星級水系/金系組件進入核心
        
        # 只加入有分數的候選
        if score > 0:
            base_candidates.append({
                'name': crystal_name,
                'props': props,
                'score': score,
                'reason': '；'.join(reason)
            })
        elif crystal_element not in [avoid_element] + excess_elements:
            # 其他無害元素，低分加入
            base_candidates.append({
                'name': crystal_name,
                'props': props,
                'score': 10,
                'reason': '輔助能量'
            })
    
    # ========== 第二層：吠陀安檢（The Safety Valve）==========
    combustion_status = check_planet_combustion(vedic_chart)
    affliction_status = check_planet_affliction(vedic_chart)
    
    # 提取 Atmakaraka（靈魂指標星）
    atmakaraka_planet = vedic_chart.get('atmakaraka', {}).get('planet') if vedic_chart.get('atmakaraka') else None
    
    safe_candidates = []
    veto_list = []
    
    for candidate in base_candidates:
        crystal_name = candidate['name']
        props = candidate['props']
        vedic_planet_raw = props.get('vedic_planet', '')

        if not vedic_planet_raw:
            # 沒有九曜對應，直接通過
            safe_candidates.append(candidate)
            continue

        # ========== 複合行星旁路協議（v2.4）==========
        vedic_planets = [p.strip() for p in vedic_planet_raw.replace('/', ',').split(',') if p.strip()]

        # 掃描所有行星：找出最佳可用端口
        best_status = 'combust'
        best_planet = vedic_planets[0]
        best_combustion = {}
        best_dignity = {}

        for planet in vedic_planets:
            p_combustion = combustion_status.get(planet, {})
            p_status = p_combustion.get('status', 'safe')
            p_dignity = p_combustion.get('dignity', {})

            if p_status == 'cazimi':
                best_status = 'cazimi'
                best_planet = planet
                best_combustion = p_combustion
                best_dignity = p_dignity
                break
            elif p_status == 'refined' and best_status not in ('cazimi',):
                best_status = 'refined'
                best_planet = planet
                best_combustion = p_combustion
                best_dignity = p_dignity
            elif p_status == 'safe' and best_status == 'combust':
                best_status = 'safe'
                best_planet = planet
                best_combustion = p_combustion
                best_dignity = p_dignity

        vedic_planet = best_planet
        planet_combustion = best_combustion
        planet_status = best_status
        dignity = best_dignity

        # 若有多個行星且主行星被旁路，記錄旁路事件
        if len(vedic_planets) > 1 and vedic_planet != vedic_planets[0]:
            blocked = vedic_planets[0]
            candidate['reason'] += f" | ⚡ 旁路協議：{blocked}端口受損，切換至{vedic_planet}行星路徑"
            if DEBUG_MODE: print(f">>> [旁路協議] {crystal_name}：{blocked}→{vedic_planet}")

        # Cazimi（太陽心臟）→ 強烈推薦
        if planet_status == 'cazimi':
            candidate['score'] += 100
            candidate['reason'] += f" | ✨ 天選之光：{vedic_planet} 進入太陽心臟，能量獲得奇蹟般加持"
            candidate['tone'] = 'cazimi'
            safe_candidates.append(candidate)
            continue

        # Refined（煉化）→ 特殊推薦
        if planet_status == 'refined':
            candidate['score'] += 40
            candidate['reason'] += f" | 🔥 靈魂煉化：{dignity.get('description', '')}，這場磨難將轉化為你的天賦"
            candidate['tone'] = 'refined'
            safe_candidates.append(candidate)
            continue

        # Combust（燃燒）→ 避險過濾
        if planet_status == 'combust':
            planet_affliction = affliction_status.get(vedic_planet, {})
            is_afflicted = planet_affliction.get('is_afflicted', False)

            veto_reason = planet_combustion.get('reason', f"⚠️ {vedic_planet} 被太陽燃燒，能量轉向內在或受損")
            if len(vedic_planets) > 1:
                veto_reason += f"（已嘗試所有端口：{'/'.join(vedic_planets)}，均受損）"
            if is_afflicted:
                affliction_reasons = planet_affliction.get('reasons', [])
                veto_reason += f" | 受克：{', '.join(affliction_reasons)}"

            veto_list.append({
                'crystal': crystal_name,
                'vedic_planet': '/'.join(vedic_planets),
                'reason': veto_reason
            })
            continue

        # Safe（安全）→ 檢查是否受克
        planet_affliction = affliction_status.get(vedic_planet, {})
        is_afflicted = planet_affliction.get('is_afflicted', False)

        if is_afflicted:
            candidate['tone'] = 'defensive'
            candidate['reason'] += f" | ⚠️ 防禦性推薦：{vedic_planet} 受克，需要保護能量"
        else:
            candidate['tone'] = 'offensive'

        # Atmakaraka（靈魂指標星）加分
        if atmakaraka_planet and vedic_planet == atmakaraka_planet:
            candidate['score'] += 30
            candidate['reason'] += f" | 🌟 靈魂功課：{vedic_planet} 是你的 Atmakaraka（靈魂指標星），配戴此晶石能幫助你完成靈魂使命"
            candidate['tone'] = 'soul_mission'

        safe_candidates.append(candidate)
    
    # ========== 第三層：人類圖定錨（The Anchor）==========
    hd_type = hd_profile.get('type', 'Generator')
    hd_definition = hd_profile.get('definition', 'Single')
    hd_authority = hd_profile.get('authority', 'Sacral')
    hd_incarnation_cross = hd_profile.get('incarnation_cross', '')
    
    # 為每個候選晶石添加 HD 心理錨點匹配度
    for candidate in safe_candidates:
        crystal_name = candidate['name']
        props = candidate['props']
        hd_anchor = props.get('hd_anchor', '')
        
        # 根據 HD 定義調整分數
        if hd_definition == 'Split' and '二分人' in hd_anchor:
            candidate['score'] += 30
            candidate['hd_match'] = True
        elif hd_definition in ['Triple', 'Quadruple'] and ('多核' in hd_anchor or '整合' in hd_anchor):
            candidate['score'] += 20
            candidate['hd_match'] = True
        elif hd_definition == 'None' and ('接收' in hd_anchor or '放大' in hd_anchor):
            candidate['score'] += 25
            candidate['hd_match'] = True
        else:
            candidate['hd_match'] = False
        
        # 輪迴交叉主題加分（+5分）
        if hd_incarnation_cross:
            cross_theme_bonus = _get_incarnation_cross_bonus(crystal_name, hd_incarnation_cross)
            if cross_theme_bonus > 0:
                candidate['score'] += cross_theme_bonus
                candidate['cross_match'] = True
    
    # ========== 緊急繞過協議（Emergency Bypass）v2.3 ==========
    safe_elements_in_pool = set(c['props']['element'] for c in safe_candidates)
    critical_elements = [e for e, t in lacking_tiers.items() if t == 'critical']
    bypassed_crystals = []

    for critical_elem in critical_elements:
        if critical_elem in safe_elements_in_pool:
            continue

        vetoed_same_elem = [v for v in veto_list if
            CRYSTAL_PROPERTIES.get(v['crystal'], {}).get('element') == critical_elem]

        if not vetoed_same_elem:
            continue

        blocked_planets = set(v.get('vedic_planet', '') for v in vetoed_same_elem)
        vetoed_names = set(v['crystal'] for v in veto_list)
        bypass_found = False
        
        for crystal_name, props in CRYSTAL_PROPERTIES.items():
            if props['element'] != critical_elem:
                continue
            if crystal_name in vetoed_names:
                continue
            if crystal_name in [c['name'] for c in safe_candidates]:
                continue
            bypass_planet = props.get('vedic_planet', '')
            if bypass_planet in blocked_planets:
                continue

            bypass_score = 80
            bypass_reason = (
                f'🚨 緊急補水協議：{critical_elem}極度缺失（{wuxing_percentages.get(critical_elem, 0):.1f}%），'
                f'原{critical_elem}系晶石因{list(blocked_planets)}行星燃燒被剔除，'
                f'改用{bypass_planet}對應的{crystal_name}作為替代引入'
            )
            bypassed_crystals.append({
                'name': crystal_name,
                'props': props,
                'score': bypass_score,
                'reason': bypass_reason,
                'tone': 'bypass',
                'is_bypass': True
            })
            safe_elements_in_pool.add(critical_elem)
            if DEBUG_MODE: print(f">>> [緊急繞過] {critical_elem}缺失，繞過{blocked_planets}，使用 {crystal_name}({bypass_planet})")
            bypass_found = True
            break

        if not bypass_found:
            if DEBUG_MODE: print(f">>> [緊急繞過] {critical_elem}缺失，但資料庫無替代晶石，建議擴充晶石資料庫")

    safe_candidates.extend(bypassed_crystals)
    safe_candidates.sort(key=lambda x: x['score'], reverse=True)
    
    # ========== 第四層：脈輪對應（Chakra Mapping）==========
    chakra_mapping = None
    if energy_centers:
        grounding = energy_centers.get('grounding', 0.5)
        intuition = energy_centers.get('intuition', 0.5)
        chakra_mapping = map_to_chakra(grounding, intuition)
        
        if chakra_mapping and chakra_mapping.get('chakra_needs'):
            for chakra_need in chakra_mapping['chakra_needs']:
                if chakra_need['priority'] == 'high':
                    chakra_crystals = chakra_need['crystals']
                    for candidate in safe_candidates:
                        if candidate['name'] in chakra_crystals:
                            candidate['score'] += 50
                            candidate['chakra_boost'] = True
                            candidate['reason'] += f" | 🔴 脈輪強化：{chakra_need['reason']}"

    safe_candidates.sort(key=lambda x: x['score'], reverse=True)
    
    # ========== 通用導流池建立（Universal Drain Pool + 極端過旺雙路徑）==========
    drain_pool = {}
    
    # 🔥 極端過旺判定（雙路觸發條件）
    extreme_excess_elements = [e for e in excess_elements if wuxing_percentages.get(e, 0) > 70]  # 單路：>70%
    
    # 🔥 連環過旺判定（母子元素相生且合計>80%）
    wuxing_sheng = {'木': '火', '火': '土', '土': '金', '金': '水', '水': '木'}  # 相生關係
    chain_excess_pairs = []  # 連環過旺對 [(母, 子, 合計%)]
    
    for mother, child in wuxing_sheng.items():
        mother_pct = wuxing_percentages.get(mother, 0)
        child_pct = wuxing_percentages.get(child, 0)
        total_pct = mother_pct + child_pct
        
        # 母子元素皆 >35% 且合計 >80%
        if mother_pct > 35 and child_pct > 35 and total_pct > 80:
            chain_excess_pairs.append((mother, child, total_pct))
            # 將母子元素都標記為極端過旺
            if mother not in extreme_excess_elements:
                extreme_excess_elements.append(mother)
            if child not in extreme_excess_elements:
                extreme_excess_elements.append(child)
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔥🔥 連環過旺（焦土政策）：{mother}({mother_pct:.1f}%) → {child}({child_pct:.1f}%) = {total_pct:.1f}% > 80%")
    
    if DRAIN_MODE:
        for excess_elem in excess_elements:
            drain_methods = get_drain_elements_for(excess_elem)
            
            # 🔥 極端過旺協議：>70% 時，強制同時開啟「洩」與「克」雙路徑
            is_extreme = excess_elem in extreme_excess_elements
            if is_extreme:
                if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 極端過旺協議：{excess_elem} ({wuxing_percentages.get(excess_elem, 0):.1f}% > 70%)，開啟雙路徑（洩+克）")
            
            for method_type, drain_elem in drain_methods.items():
                if not drain_elem:
                    continue
                
                # 🔥 關鍵修正：過旺元素不能用來導流其他過旺元素
                if drain_elem in excess_elements:
                    if DEBUG_MODE: print(f">>> [Universal Arbitrator] 跳過 {drain_elem}（本身過旺 {wuxing_percentages.get(drain_elem, 0):.1f}%），不能用來導流 {excess_elem}")
                    continue
                    
                if drain_elem not in drain_pool:
                    drain_pool[drain_elem] = []
                
                for crystal_name, props in CRYSTAL_PROPERTIES.items():
                    if props['element'] == drain_elem:
                        # 極端過旺時，洩和克同等重要
                        if is_extreme:
                            drain_score = 50  # 雙路徑同等分數
                        else:
                            drain_score = 55 if method_type == '克' else 45  # 一般情況克優先
                        
                        drain_pool[drain_elem].append({
                            'name': crystal_name,
                            'props': props,
                            'score': drain_score * (1 + props.get('energy_stars', 3) / 5),
                            'method': method_type,
                            'target': excess_elem,
                            'reason': f'{method_type}制過旺的{excess_elem}（導流）',
                            'is_extreme_path': is_extreme  # 標記是否為極端過旺路徑
                        })
        
        for elem in drain_pool:
            drain_pool[elem].sort(key=lambda x: x['score'], reverse=True)
    
    if DEBUG_MODE: print(f">>> [Universal Arbitrator] 導流池建立完成: {list(drain_pool.keys())}")
    
    drain_only = [e for e in drain_pool.keys() if e not in lacking_tiers]
    
    # ========== Slot 模式組裝（v3.0）==========
    def _fill_slot(slot_idx: int, target_pool: list, used_names: set, role: str) -> dict:
        is_core = (slot_idx == 0)
        candidates = []
        
        for item in target_pool:
            if item['name'] in used_names:
                continue
            stars = item['props'].get('energy_stars', 3)
            
            if is_core and stars < 4:
                continue
            if not is_core and stars < 3:
                continue
            
            candidates.append(item)
            if len(candidates) >= 3:
                break
        
        if not candidates:
            return None
        
        for c in candidates:
            c['role'] = role
        
        used_names.add(candidates[0]['name'])
        return {
            'slot': f"核心槽" if is_core else f"輔助槽 {slot_idx}",
            'primary': candidates[0],
            'alternates': candidates[1:] if len(candidates) > 1 else []
        }
    
    # Slot 1 優先級仲裁
    primary = None
    primary_role = 'fill'
    primary_is_poi_drain = False  # 標記是否為 POI 導流組件
    
    if POI_MODE:
        # ========== POI 協議：強制右手導流 ==========
        if DEBUG_MODE: print(f">>> [🚨 POI Protocol] 壓力溢位中斷啟動！{POI_TRIGGER_REASON}")
        if DEBUG_MODE: print(f">>> [🚨 POI Protocol] Slot 1 強制分配右手導流，無視星級限制")
        
        if not drain_pool:
            if DEBUG_MODE: print(f">>> [🚨 POI Protocol] ⚠️ 警告：導流池為空，無法執行 POI 協議！")
        else:
            best_drain = None
            best_score = 0
            
            for elem, crystals in drain_pool.items():
                if crystals and crystals[0]['score'] > best_score:
                    best_drain = crystals[0]
                    best_score = crystals[0]['score']
            
            if best_drain:
                primary = best_drain
                primary_role = 'drain'
                primary_is_poi_drain = True
                if DEBUG_MODE: print(f">>> [🚨 POI Protocol] Slot 1 鎖定導流晶石: {primary['name']} ({primary['method']}→{primary['target']}) | 強制右手")
    
    elif DRAIN_MODE and drain_pool:
        if DEBUG_MODE: print(f">>> [Universal Arbitrator] DRAIN_MODE 啟動，Slot 1 優先導流")
        best_drain = None
        best_score = 0
        
        for elem, crystals in drain_pool.items():
            if crystals and crystals[0]['score'] > best_score:
                best_drain = crystals[0]
                best_score = crystals[0]['score']
        
        if best_drain:
            primary = best_drain
            primary_role = 'drain'
            if DEBUG_MODE: print(f">>> [Universal Arbitrator] Slot 1 選擇導流晶石: {primary['name']} ({primary['method']}→{primary['target']})")
    
    if not primary:
        if DEBUG_MODE: print(f">>> [Universal Arbitrator] 退回補給模式，Slot 1 選擇補缺晶石")
        primary = safe_candidates[0] if safe_candidates else None
        primary_role = 'fill'
    
    if primary:
        primary['role'] = primary_role
        primary['is_poi_drain'] = primary_is_poi_drain
    
    # ========== POI 協議：分組推薦系統 ==========
    right_hand_crystals = []  # 右手導流組
    left_hand_crystals = []   # 左手補給組
    synergy_set = []
    used_names = {primary['name']} if primary else set()
    
    if POI_MODE:
        if DEBUG_MODE: print(f">>> [🚨 POI Protocol] 啟動分組推薦系統 v3.0")
        
        # ========== Step 1：收集所有需要補給的元素（極缺 + 缺）==========
        supply_elements = []
        for elem, tier in lacking_tiers.items():
            if tier in ['critical', 'lacking']:  # 極缺 (<7%) + 缺 (7-15%)
                supply_elements.append((elem, tier, wuxing_percentages.get(elem, 0)))
        
        # 按缺失程度排序（極缺優先，同級按百分比升序）
        supply_elements.sort(key=lambda x: (0 if x[1] == 'critical' else 1, x[2]))
        if DEBUG_MODE: print(f">>> [POI v2.0] 需要補給的元素：{[(e, f'{p:.1f}%') for e, _, p in supply_elements]}")
        
        # ========== Step 1.5：識別左手 Veto 清單（含生存特赦）==========
        left_hand_veto = set()
        survival_amnesty = set()  # 生存特赦清單
        
        # 🔥 生存特赦 (Survival Amnesty)：Critical (<7%) 元素豁免所有 Veto
        for elem, tier in lacking_tiers.items():
            if tier == 'critical':
                survival_amnesty.add(elem)
                if DEBUG_MODE: print(f">>> [POI v3.0] 🛡️ 生存特赦：{elem} ({wuxing_percentages.get(elem, 0):.1f}% < 7%) 豁免所有 Veto")
        
        # Veto 1：克制工具（Control Tool）- 但排除生存特赦
        for elem in drain_pool.keys():
            if elem in survival_amnesty:
                continue  # 生存特赦，跳過
            for crystal in drain_pool[elem]:
                if crystal['method'] == '克':
                    left_hand_veto.add(elem)
                    if DEBUG_MODE: print(f">>> [POI v3.0] 🔒 Veto-1 克制工具：{elem}（左手禁止補給）")
                    break
        
        # Veto 2：資敵行為（Feeding the Enemy）- 但排除生存特赦
        for excess_elem in excess_elements:
            # 找出「生旺」過旺元素的元素
            for elem, relations in WUXING_RELATIONS.items():
                if elem in survival_amnesty:
                    continue  # 生存特赦，跳過
                if relations.get('生') == excess_elem:
                    left_hand_veto.add(elem)
                    if DEBUG_MODE: print(f">>> [POI v3.0] 🚫 Veto-2 資敵行為：{elem}生{excess_elem}（過旺 {wuxing_percentages.get(excess_elem, 0):.1f}%），左手禁止補給")
        
        if DEBUG_MODE: print(f">>> [POI v3.0] 左手 Veto 清單：{list(left_hand_veto)}")
        if DEBUG_MODE: print(f">>> [POI v3.0] 生存特赦清單：{list(survival_amnesty)}")
        
        # ========== Step 2：左手補給組（Round-Robin + 生存特赦 + 焦土政策）==========
        # 🔥 焦土政策：連環過旺時，Lacking 元素暫停補給，但左手仍建立 6 顆
        is_scorched_earth = len(chain_excess_pairs) > 0
        left_hand_max_slots = 6  # 永遠建立 6 顆，讓客人自由選擇
        
        if is_scorched_earth:
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔥🔥 焦土政策啟動：連環過旺 {chain_excess_pairs}，Lacking 元素暫停補給")
        else:
            if DEBUG_MODE: print(f">>> [POI v3.0] 建立左手補給組（目標：6 顆，Critical 優先平分，Lacking 次之平分）")
        
        left_hand_elements_used = {}  # 記錄左手已使用的元素及數量 {elem: count}
        
        # 分離 critical 和 lacking 元素，並排除 Veto 清單（但保留生存特赦）
        critical_elements = [(e, t, p) for e, t, p in supply_elements if t == 'critical' and e not in left_hand_veto]
        lacking_elements = [(e, t, p) for e, t, p in supply_elements if t == 'lacking' and e not in left_hand_veto]
        
        if DEBUG_MODE: print(f">>> [POI v3.0] Critical 元素（含生存特赦）: {[e for e, _, _ in critical_elements]}")
        if not is_scorched_earth:
            if DEBUG_MODE: print(f">>> [POI v3.0] Lacking 元素（已排除 Veto）: {[e for e, _, _ in lacking_elements]}")
        else:
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 焦土政策：Lacking 元素暫停補給，減少系統熱量")
        
        # 🔥 Phase 1：優先補給 critical 元素（公平分配，每個最多 2 顆）
        round_robin_index = 0
        left_hand_tianzhu_count = 0  # 左手天珠總數
        left_hand_elem_tianzhu = {}  # 每個元素的天珠數量 {elem: count}
        
        # 計算 critical 元素的公平配額
        critical_quota = 2  # 每個 critical 元素最多 2 顆
        if critical_elements:
            total_critical_slots = min(left_hand_max_slots, len(critical_elements) * critical_quota)
            if DEBUG_MODE: print(f">>> [POI v3.0] Critical 元素配額：{len(critical_elements)} 個元素 × {critical_quota} 顆 = {total_critical_slots} 顆")
        
        while len(left_hand_crystals) < left_hand_max_slots and critical_elements:
            elem, tier, pct = critical_elements[round_robin_index % len(critical_elements)]
            
            # 🔥 Overactive Block：左手絕對禁止補給任何 >35% 的元素（除非生存特赦）
            if elem in excess_elements and elem not in survival_amnesty:
                if DEBUG_MODE: print(f">>> [POI v3.0] ⛔ Overactive Block：{elem} 過旺 ({pct:.1f}% > 35%)，左手禁止補給")
                critical_elements.remove((elem, tier, pct))
                continue
            
            # 檢查該元素是否已補滿配額
            if left_hand_elements_used.get(elem, 0) >= critical_quota:
                round_robin_index += 1
                # 如果所有 critical 元素都補滿配額，跳出
                if all(left_hand_elements_used.get(e, 0) >= critical_quota for e, _, _ in critical_elements):
                    break
                continue
            
            # 找該元素的晶石候選（優先選擇非天珠）
            elem_candidates = [c for c in safe_candidates 
                             if c['props']['element'] == elem 
                             and c['name'] not in used_names]
            
            # 🔥 天珠配額控制
            # 規則1：單手最多 2 顆天珠
            # 規則2：單一元素最多 1 顆天珠
            selected_crystal = None
            for candidate in elem_candidates:
                is_tianzhu = '天珠' in candidate['name']
                
                if is_tianzhu:
                    # 檢查天珠配額
                    if left_hand_tianzhu_count >= 2:
                        continue  # 左手天珠已滿，跳過
                    if left_hand_elem_tianzhu.get(elem, 0) >= 1:
                        continue  # 該元素天珠已滿，跳過
                
                selected_crystal = candidate
                break
            
            if selected_crystal:
                is_tianzhu = '天珠' in selected_crystal['name']
                selected_crystal['hand'] = 'left'
                selected_crystal['hand_reason'] = f"POI 補給：{elem} {tier} ({pct:.1f}%)"
                left_hand_crystals.append(selected_crystal)
                used_names.add(selected_crystal['name'])
                left_hand_elements_used[elem] = left_hand_elements_used.get(elem, 0) + 1
                
                if is_tianzhu:
                    left_hand_tianzhu_count += 1
                    left_hand_elem_tianzhu[elem] = left_hand_elem_tianzhu.get(elem, 0) + 1
                    if DEBUG_MODE: print(f">>> [POI v3.0] 左手補給 [{len(left_hand_crystals)}/6]：{selected_crystal['name']} ({elem} {left_hand_elements_used[elem]}/{critical_quota}) 🔮天珠 {left_hand_tianzhu_count}/2")
                else:
                    if DEBUG_MODE: print(f">>> [POI v3.0] 左手補給 [{len(left_hand_crystals)}/6]：{selected_crystal['name']} ({elem} {left_hand_elements_used[elem]}/{critical_quota})")
            else:
                if DEBUG_MODE: print(f">>> [POI v3.0] ⚠️  {elem} 沒有可用的晶石候選（天珠配額已滿或無候選）")
                # 從清單移除無法補給的元素
                critical_elements.remove((elem, tier, pct))
                continue
            
            round_robin_index += 1
            
            # 防止無限迴圈
            if round_robin_index > len(critical_elements) * 10:
                break
        
        # 🔥 Phase 2：如果還有空位，補給 lacking 元素（焦土政策時跳過）
        if not is_scorched_earth and len(left_hand_crystals) < 6 and lacking_elements:
            remaining_slots = 6 - len(left_hand_crystals)
            lacking_quota = max(1, remaining_slots // len(lacking_elements))  # 每個 lacking 元素的配額
            if DEBUG_MODE: print(f">>> [POI v3.0] Critical 元素已補完，開始補給 Lacking 元素（剩餘 {remaining_slots} 顆，{len(lacking_elements)} 個元素，每個 {lacking_quota} 顆）")
            
            round_robin_index = 0
            while len(left_hand_crystals) < 6 and lacking_elements:
                elem, tier, pct = lacking_elements[round_robin_index % len(lacking_elements)]
                
                # Overactive Block
                if elem in excess_elements:
                    if DEBUG_MODE: print(f">>> [POI v3.0] ⛔ Overactive Block：{elem} 過旺，左手禁止補給")
                    lacking_elements.remove((elem, tier, pct))
                    continue
                
                # 檢查該元素是否已補滿配額
                if left_hand_elements_used.get(elem, 0) >= lacking_quota:
                    round_robin_index += 1
                    if all(left_hand_elements_used.get(e, 0) >= lacking_quota for e, _, _ in lacking_elements):
                        break
                    continue
                
                elem_candidates = [c for c in safe_candidates 
                                 if c['props']['element'] == elem 
                                 and c['name'] not in used_names]
                
                # 🔥 天珠配額控制
                selected_crystal = None
                for candidate in elem_candidates:
                    is_tianzhu = '天珠' in candidate['name']
                    
                    if is_tianzhu:
                        if left_hand_tianzhu_count >= 2:
                            continue
                        if left_hand_elem_tianzhu.get(elem, 0) >= 1:
                            continue
                    
                    selected_crystal = candidate
                    break
                
                if selected_crystal:
                    is_tianzhu = '天珠' in selected_crystal['name']
                    selected_crystal['hand'] = 'left'
                    selected_crystal['hand_reason'] = f"POI 補給：{elem} {tier} ({pct:.1f}%)"
                    left_hand_crystals.append(selected_crystal)
                    used_names.add(selected_crystal['name'])
                    left_hand_elements_used[elem] = left_hand_elements_used.get(elem, 0) + 1
                    
                    if is_tianzhu:
                        left_hand_tianzhu_count += 1
                        left_hand_elem_tianzhu[elem] = left_hand_elem_tianzhu.get(elem, 0) + 1
                        if DEBUG_MODE: print(f">>> [POI v3.0] 左手補給 [{len(left_hand_crystals)}/6]：{selected_crystal['name']} ({elem} {left_hand_elements_used[elem]}/{lacking_quota}) 🔮天珠 {left_hand_tianzhu_count}/2")
                    else:
                        if DEBUG_MODE: print(f">>> [POI v3.0] 左手補給 [{len(left_hand_crystals)}/6]：{selected_crystal['name']} ({elem} {left_hand_elements_used[elem]}/{lacking_quota})")
                else:
                    lacking_elements.remove((elem, tier, pct))
                    continue
                
                round_robin_index += 1
                if round_robin_index > len(lacking_elements) * 10:
                    break
        
        if DEBUG_MODE: print(f">>> [POI v3.0] 左手補給組已建立：{len(left_hand_crystals)} 顆，元素分布：{dict((e, sum(1 for c in left_hand_crystals if c['props']['element'] == e)) for e in left_hand_elements_used)}")
        
        # ========== Step 3：右手導流組（Tool Unlock + 極端過旺雙路徑）==========
        if DEBUG_MODE: print(f">>> [POI v3.0] 建立右手導流組（目標：6 顆，極端過旺時洩+克各半）")
        
        # 🔥 檢查是否有極端過旺元素（包含連環過旺）
        extreme_excess = extreme_excess_elements  # 使用全局判定的極端過旺清單
        
        if chain_excess_pairs:
            # 🔥🔥 連環過旺雙模導流：針對母子元素分別導流
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔥🔥 連環過旺雙模導流：{chain_excess_pairs}")
            
            right_hand_tianzhu_count = 0
            right_hand_elem_tianzhu = {}
            right_hand_elem_count = {}
            
            # 針對每個連環過旺對，分別導流母和子
            for mother, child, total_pct in chain_excess_pairs:
                if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 處理連環過旺：{mother}({wuxing_percentages.get(mother, 0):.1f}%) → {child}({wuxing_percentages.get(child, 0):.1f}%)")
                
                # 1. 克母元素（3顆）
                mother_ke_crystals = []
                for elem in drain_pool.keys():
                    for crystal in drain_pool[elem]:
                        if crystal['target'] == mother and crystal['method'] == '克':
                            mother_ke_crystals.append(crystal)
                
                if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 克制母元素 {mother}：需要 3 顆")
                for crystal in mother_ke_crystals[:6]:
                    if len(right_hand_crystals) >= 6:
                        break
                    if crystal['name'] in used_names:
                        continue
                    
                    elem = crystal['props']['element']
                    is_tianzhu = '天珠' in crystal['name']
                    
                    if is_tianzhu:
                        if right_hand_tianzhu_count >= 2:
                            continue
                        if right_hand_elem_tianzhu.get(elem, 0) >= 1:
                            continue
                    
                    crystal['hand'] = 'right'
                    crystal['hand_reason'] = f"POI 導流：{crystal['method']}制{crystal['target']}（連環過旺-母）"
                    right_hand_crystals.append(crystal)
                    used_names.add(crystal['name'])
                    right_hand_elem_count[elem] = right_hand_elem_count.get(elem, 0) + 1
                    
                    if is_tianzhu:
                        right_hand_tianzhu_count += 1
                        right_hand_elem_tianzhu[elem] = right_hand_elem_tianzhu.get(elem, 0) + 1
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']}) 🔮天珠 {right_hand_tianzhu_count}/2")
                    else:
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']})")
                    
                    # 克母元素最多3顆
                    if sum(1 for c in right_hand_crystals if c.get('target') == mother and c.get('method') == '克') >= 3:
                        break
                
                # 2. 洩子元素（3顆）
                child_xie_crystals = []
                for elem in drain_pool.keys():
                    for crystal in drain_pool[elem]:
                        if crystal['target'] == child and crystal['method'] == '洩':
                            child_xie_crystals.append(crystal)
                
                if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 洩制子元素 {child}：需要 3 顆")
                for crystal in child_xie_crystals[:6]:
                    if len(right_hand_crystals) >= 6:
                        break
                    if crystal['name'] in used_names:
                        continue
                    
                    elem = crystal['props']['element']
                    is_tianzhu = '天珠' in crystal['name']
                    
                    if is_tianzhu:
                        if right_hand_tianzhu_count >= 2:
                            continue
                        if right_hand_elem_tianzhu.get(elem, 0) >= 1:
                            continue
                    
                    crystal['hand'] = 'right'
                    crystal['hand_reason'] = f"POI 導流：{crystal['method']}制{crystal['target']}（連環過旺-子）"
                    right_hand_crystals.append(crystal)
                    used_names.add(crystal['name'])
                    right_hand_elem_count[elem] = right_hand_elem_count.get(elem, 0) + 1
                    
                    if is_tianzhu:
                        right_hand_tianzhu_count += 1
                        right_hand_elem_tianzhu[elem] = right_hand_elem_tianzhu.get(elem, 0) + 1
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']}) 🔮天珠 {right_hand_tianzhu_count}/2")
                    else:
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']})")
                    
                    # 洩子元素最多3顆
                    if sum(1 for c in right_hand_crystals if c.get('target') == child and c.get('method') == '洩') >= 3:
                        break
        
        elif extreme_excess:
            # 🔥 單一極端過旺：洩+克各半名額
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔥 極端過旺雙路徑：{extreme_excess} 需要洩+克雙路徑")
            
            # 分離洩和克的晶石
            xie_crystals = []  # 洩法晶石
            ke_crystals = []   # 克法晶石
            
            for elem in drain_pool.keys():
                for crystal in drain_pool[elem]:
                    if crystal.get('is_extreme_path'):
                        if crystal['method'] == '洩':
                            xie_crystals.append(crystal)
                        elif crystal['method'] == '克':
                            ke_crystals.append(crystal)
            
            # 洩法 3 顆
            right_hand_tianzhu_count = 0
            right_hand_elem_tianzhu = {}
            right_hand_elem_count = {}
            
            for crystal in xie_crystals[:6]:  # 最多 6 顆備選
                if len(right_hand_crystals) >= 3:
                    break
                if crystal['name'] in used_names:
                    continue
                
                elem = crystal['props']['element']
                is_tianzhu = '天珠' in crystal['name']
                
                if is_tianzhu:
                    if right_hand_tianzhu_count >= 2:
                        continue
                    if right_hand_elem_tianzhu.get(elem, 0) >= 1:
                        continue
                
                crystal['hand'] = 'right'
                crystal['hand_reason'] = f"POI 導流：{crystal['method']}制{crystal['target']}"
                right_hand_crystals.append(crystal)
                used_names.add(crystal['name'])
                right_hand_elem_count[elem] = right_hand_elem_count.get(elem, 0) + 1
                
                if is_tianzhu:
                    right_hand_tianzhu_count += 1
                    right_hand_elem_tianzhu[elem] = right_hand_elem_tianzhu.get(elem, 0) + 1
                    if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']}) 🔮天珠 {right_hand_tianzhu_count}/2")
                else:
                    if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']})")
            
            # 克法 3 顆
            for crystal in ke_crystals[:6]:
                if len(right_hand_crystals) >= 6:
                    break
                if crystal['name'] in used_names:
                    continue
                
                elem = crystal['props']['element']
                is_tianzhu = '天珠' in crystal['name']
                
                if is_tianzhu:
                    if right_hand_tianzhu_count >= 2:
                        continue
                    if right_hand_elem_tianzhu.get(elem, 0) >= 1:
                        continue
                
                crystal['hand'] = 'right'
                crystal['hand_reason'] = f"POI 導流：{crystal['method']}制{crystal['target']}"
                right_hand_crystals.append(crystal)
                used_names.add(crystal['name'])
                right_hand_elem_count[elem] = right_hand_elem_count.get(elem, 0) + 1
                
                if is_tianzhu:
                    right_hand_tianzhu_count += 1
                    right_hand_elem_tianzhu[elem] = right_hand_elem_tianzhu.get(elem, 0) + 1
                    if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']}) 🔮天珠 {right_hand_tianzhu_count}/2")
                else:
                    if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']})")
        
        else:
            # 一般模式：Tool Unlock
            priority_drain_elements = []
            for elem in drain_pool.keys():
                if elem in left_hand_elements_used:
                    priority_drain_elements.insert(0, elem)
                else:
                    priority_drain_elements.append(elem)
            
            if DEBUG_MODE: print(f">>> [POI v3.0] 🔓 Tool Unlock：優先導流元素 = {priority_drain_elements[:2]}（左手正在補給）")
            
            right_hand_elem_count = {}
            right_hand_tianzhu_count = 0
            right_hand_elem_tianzhu = {}
            
            for elem in priority_drain_elements:
                count = 0
                elem_tianzhu_count = 0
                
                for crystal in drain_pool[elem]:
                    if crystal['name'] in used_names:
                        continue
                    if count >= 3:
                        break
                    
                    is_tianzhu = '天珠' in crystal['name']
                    if is_tianzhu:
                        if right_hand_tianzhu_count >= 2:
                            continue
                        if elem_tianzhu_count >= 1:
                            continue
                    
                    crystal['hand'] = 'right'
                    crystal['hand_reason'] = f"POI 導流：{crystal['method']}制{crystal['target']}"
                    right_hand_crystals.append(crystal)
                    used_names.add(crystal['name'])
                    count += 1
                    
                    if is_tianzhu:
                        right_hand_tianzhu_count += 1
                        elem_tianzhu_count += 1
                        right_hand_elem_tianzhu[elem] = elem_tianzhu_count
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']}) 🔮天珠 {right_hand_tianzhu_count}/2")
                    else:
                        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流 [{len(right_hand_crystals)}/6]：{crystal['name']} ({elem} {crystal['method']}→{crystal['target']})")
                    
                    if len(right_hand_crystals) >= 6:
                        break
                
                right_hand_elem_count[elem] = count
                
                if len(right_hand_crystals) >= 6:
                    break
        
        if DEBUG_MODE: print(f">>> [POI v3.0] 右手導流組已建立：{len(right_hand_crystals)} 顆，元素分布：{right_hand_elem_count}")
        
        # 合併到 synergy_set（POI 模式：返回完整 12 顆，讓客人自由選擇）
        # 前 6 顆：左手補給組
        # 後 6 顆：右手導流組
        synergy_set = left_hand_crystals[:6] + right_hand_crystals[:6]
        if DEBUG_MODE: print(f">>> [POI v3.0] 最終推薦：左手 {len(left_hand_crystals[:6])} 顆 + 右手 {len(right_hand_crystals[:6])} 顆 = {len(synergy_set)} 顆")
        
    else:
        # ========== 一般模式：原有邏輯 ==========
        priority_elements = []
        def _add_if_new(e):
            if e and e not in priority_elements:
                priority_elements.append(e)
        
        if DRAIN_MODE:
            for e in drain_only:
                _add_if_new(e)
        
        _add_if_new(need_element)
        for e in [e for e, t in lacking_tiers.items() if t == 'critical']:
            _add_if_new(e)
        for e in [e for e, t in lacking_tiers.items() if t == 'lacking']:
            _add_if_new(e)
        # minor（輕微）不處理
        
        if DEBUG_MODE: print(f">>> [Universal Arbitrator] Slot 2-3 優先元素順序: {priority_elements}")
        
        for slot_idx in range(1, 3):
            if len(synergy_set) >= 2:
                break
            
            for target_elem in priority_elements:
                if target_elem in [c['props']['element'] for c in synergy_set]:
                    continue
                
                if DRAIN_MODE and target_elem in drain_pool:
                    slot_result = _fill_slot(slot_idx, drain_pool[target_elem], used_names, 'drain')
                    if slot_result:
                        synergy_set.append(slot_result['primary'])
                        break
                
                elem_candidates = [c for c in safe_candidates if c['props']['element'] == target_elem]
                if elem_candidates:
                    slot_result = _fill_slot(slot_idx, elem_candidates, used_names, 'fill')
                    if slot_result:
                        synergy_set.append(slot_result['primary'])
                        break
        
        if len(synergy_set) < 2:
            for candidate in safe_candidates:
                if len(synergy_set) >= 2:
                    break
                if candidate['name'] in used_names:
                    continue
                candidate['role'] = 'support'
                synergy_set.append(candidate)
                used_names.add(candidate['name'])
    
    summary = [(c['name'] + '(' + c['props']['element'] + '/' + c.get('role', 'support') + ')') for c in synergy_set]
    if DEBUG_MODE: print(f">>> [Universal Arbitrator] 最終套組: Primary={primary['name'] if primary else 'None'}, Synergy={summary}")
    
    # ========== 左右手判定函數（v3.1 - POI 協議整合）==========
    def _determine_wearing_hand(candidate: dict, lacking_tiers: dict, 
                                excess_elements: list, wuxing_pcts: dict, 
                                is_poi_mode: bool = False, is_poi_drain: bool = False) -> dict:
        element = candidate['props'].get('element')
        energy_stars = candidate['props'].get('energy_stars', 3)

        # ========== POI-0：壓力溢位中斷協議（最高優先級）==========
        if is_poi_mode and is_poi_drain:
            return {
                'hand': 'right',
                'hand_zh': '右手 (POI 導流端口)',
                'hand_reason': f"🚨 POI-0 壓力溢位中斷：{POI_TRIGGER_REASON}，強制右手導流，無視星級限制。"
            }

        # ========== POI-1：POI 模式下的左手補給限制 ==========
        if is_poi_mode:
            # POI 模式下，左手只補 critical (<7%) 缺失
            if lacking_tiers.get(element) == 'critical':
                return {
                    'hand': 'left',
                    'hand_zh': '左手 (POI 生存補給)',
                    'hand_reason': f"🚨 POI-1 生存補給：{element} 極缺 (<7%)，執行暴力補給以防止系統乾燒。"
                }
            else:
                # POI 模式下，非 critical 缺失不配戴（或配戴右手輔助導流）
                is_drain_component = any(
                    (WUXING_RELATIONS[e].get('被克') == element or WUXING_RELATIONS[e].get('洩') == element)
                    for e in excess_elements
                )
                if is_drain_component:
                    return {
                        'hand': 'right',
                        'hand_zh': '右手 (POI 輔助導流)',
                        'hand_reason': f"🚨 POI-1 輔助導流：{element} 可協助導流過盛元素。"
                    }
                else:
                    return {
                        'hand': 'left',
                        'hand_zh': '左手 (POI 待命)',
                        'hand_reason': f"🚨 POI-1 待命：非 critical 缺失，暫時待命。"
                    }

        # ========== P0-1：導流優先 (右手) - 一般模式 ==========
        is_drain_component = any(
            (WUXING_RELATIONS[e].get('被克') == element or WUXING_RELATIONS[e].get('洩') == element)
            for e in excess_elements
        )
        
        if is_drain_component and energy_stars >= 4:
            return {
                'hand': 'right',
                'hand_zh': '右手 (導流端口)',
                'hand_reason': f"P0-1 導流優先：利用高頻 {element} 能清淤過盛元素，先清淤再補給。"
            }

        # ========== P0-2：生存優先 (左手) - 一般模式 ==========
        if lacking_tiers.get(element) == 'critical':
            return {
                'hand': 'left',
                'hand_zh': '左手 (補給端口)',
                'hand_reason': f"P0-2 生存優先：{element} 極缺 (<7%)，執行暴力補給以防止系統乾燒。"
            }

        # ========== P2：輔助與定錨 (左手) ==========
        return {
            'hand': 'left',
            'hand_zh': '左手',
            'hand_reason': "P2 輔助引入：日常能量維護。"
        }

    primary_hand = _determine_wearing_hand(
        primary, lacking_tiers, excess_elements, wuxing_percentages,
        is_poi_mode=POI_MODE, is_poi_drain=primary_is_poi_drain
    ) if primary else {}

    # ========== 構建返回結構 ==========
    result = {
        'primary_recommendation': {
            'name': primary['name'],
            'element': primary['props']['element'],
            'vedic_planet': primary['props'].get('vedic_planet', 'N/A'),
            'energy': primary['props']['energy'],
            'props': primary['props'],  # 加入完整 props 以便取得 energy_stars
            'score': primary['score'],
            'wearing_hand': primary_hand,
            'vedic_safety_analysis': _generate_vedic_analysis(primary, combustion_status, affliction_status),
            'hd_psychological_anchor': primary['props'].get('hd_anchor', ''),
            'energy_activation_ritual': _generate_activation_ritual(primary, hd_authority),
            'description': primary['props']['description']
        } if primary else None,
        'synergy_set': [
            {
                'name': c['name'],
                'element': c['props']['element'],
                'energy': c['props']['energy'],
                'props': c['props'],  # 加入完整 props 以便取得 energy_stars
                'reason': c['reason'],
                'tone': c.get('tone', 'offensive'),
                'wearing_hand': _determine_wearing_hand(
                    c, lacking_tiers, excess_elements, wuxing_percentages,
                    is_poi_mode=POI_MODE, is_poi_drain=False
                ) if not POI_MODE else {
                    'hand': c.get('hand', 'left'),
                    'hand_zh': f"{c.get('hand', '左')}手",
                    'hand_reason': c.get('hand_reason', '')
                }
            }
            for c in synergy_set
        ],
        'veto_details': veto_list,
        'total_vetoed': len(veto_list),
        'chakra_mapping': chakra_mapping
    }
    
    # ========== POI 協議：加入分組資訊 ==========
    if POI_MODE:
        result['poi_mode'] = True
        result['poi_trigger_reason'] = POI_TRIGGER_REASON
        result['right_hand_drain_group'] = [
            {
                'name': c['name'],
                'element': c['props']['element'],
                'energy': c['props']['energy'],
                'reason': c.get('hand_reason', ''),
                'score': c['score']
            }
            for c in right_hand_crystals
        ]
        result['left_hand_supply_group'] = [
            {
                'name': c['name'],
                'element': c['props']['element'],
                'energy': c['props']['energy'],
                'reason': c.get('hand_reason', ''),
                'score': c['score']
            }
            for c in left_hand_crystals
        ]
    
    return result


def _generate_vedic_analysis(candidate: dict, combustion_status: dict, affliction_status: dict) -> str:
    vedic_planet = candidate['props'].get('vedic_planet')
    if not vedic_planet:
        return "此晶石無九曜對應，安全使用。"
    
    planet_combustion = combustion_status.get(vedic_planet, {})
    planet_affliction = affliction_status.get(vedic_planet, {})
    
    status = planet_combustion.get('status', 'safe')
    distance = planet_combustion.get('distance', 0)
    
    analysis = []
    
    if status == 'cazimi':
        analysis.append(f"✨ {vedic_planet} 進入太陽心臟（距離 {distance}°），這是極為罕見的天選之光！")
        analysis.append(f"能量獲得奇蹟般的放射性加持，此時配戴 {candidate['name']} 能發揮最大效果。")
    elif status == 'safe':
        analysis.append(f"✅ {vedic_planet} 未燃燒（距離太陽 {distance}°），能量暢通無阻。")
    
    if planet_affliction.get('is_afflicted'):
        reasons = planet_affliction.get('reasons', [])
        analysis.append(f"⚠️ {vedic_planet} 受克：{', '.join(reasons)}")
        analysis.append(f"建議以防禦性方式使用 {candidate['name']}，專注於保護與穩定能量。")
    else:
        analysis.append(f"✅ {vedic_planet} 無受克，能量純淨穩定。")
    
    return ' '.join(analysis)


def _generate_activation_ritual(candidate: dict, authority: str) -> str:
    crystal_name = candidate['name']
    
    rituals = {
        'Sacral': f"薦骨權威啟動儀式：握住 {crystal_name}，閉上眼睛，感受你的腹部是否有「嗯哼」的回應。如果感到擴張與喜悅，這是你的薦骨在說「YES」。每天早晨握住晶石，問自己：「今天我想做什麼？」並聆聽薦骨的回應。",
        'Emotional': f"情緒權威啟動儀式：將 {crystal_name} 放在心輪位置，深呼吸三次。在情緒波動時，握住晶石，不做任何決定，只是觀察情緒的起伏。等待情緒的浪潮平靜後，你會知道真正的答案。切記：沒有自發性的真理，只有時間帶來的清晰。",
        'Splenic': f"直覺權威啟動儀式：將 {crystal_name} 放在左側脾臟位置（肋骨下方），靜心冥想。直覺是瞬間的，像閃電一樣。當你握住晶石時，第一個念頭就是答案，不要懷疑，不要重複確認。信任你的直覺，它只說一次。",
        'Ego': f"自我投射權威啟動儀式：將 {crystal_name} 放在心臟位置，感受你的意志力。問自己：「這件事我真的想要嗎？」如果你的心臟有力量的回應，那就去做。記住：你的意志力是有限的，只用在真正重要的事情上。",
        'Self-Projected': f"自我投射權威啟動儀式：握住 {crystal_name}，對著鏡子或信任的人說出你的想法。聆聽自己的聲音，你會從自己的話語中聽到真理。你的 G 中心會透過聲音告訴你方向。",
        'Mental': f"心智投射權威啟動儀式：將 {crystal_name} 放在頭頂，與信任的人討論你的想法。你的權威不在內在，而在外在的反射。透過與他人的對話，你會聽到自己真正的聲音。記住：你需要他人作為你的共鳴板。",
        'Lunar': f"月亮權威啟動儀式：將 {crystal_name} 放在床邊，每晚記錄你的感受。等待一個完整的月亮週期（29.5天），觀察你的感受如何變化。在月圓之夜，握住晶石，你會知道答案。反映者需要時間，不要急。",
        'None': f"無內在權威啟動儀式：將 {crystal_name} 放在心輪，深呼吸，感受當下的環境。你的權威來自環境的反射，觀察周圍的人事物如何回應你。在對的環境中，你會自然知道該怎麼做。"
    }
    
    return rituals.get(authority, f"握住 {crystal_name}，靜心冥想，感受它的能量與你共振。")


def _get_incarnation_cross_bonus(crystal_name: str, cross: str) -> int:
    return 5


def get_crystal_by_vedic_planet(planet_name: str) -> List[str]:
    return NAVAGRAHA_MAPPING.get(planet_name, [])


def analyze_vedic_crystal_conflicts(vedic_chart: dict) -> dict:
    combustion_status = check_planet_combustion(vedic_chart)
    affliction_status = check_planet_affliction(vedic_chart)
    
    conflicts = []
    safe_planets = []
    cazimi_planets = []
    
    for planet, status_data in combustion_status.items():
        status = status_data.get('status')
        
        if status == 'cazimi':
            cazimi_planets.append({
                'planet': planet,
                'crystals': get_crystal_by_vedic_planet(planet),
                'reason': status_data.get('reason')
            })
        elif status == 'combust':
            conflicts.append({
                'planet': planet,
                'crystals': get_crystal_by_vedic_planet(planet),
                'reason': status_data.get('reason')
            })
        elif status == 'safe':
            safe_planets.append({
                'planet': planet,
                'crystals': get_crystal_by_vedic_planet(planet)
            })
    
    return {
        'cazimi_planets': cazimi_planets,
        'safe_planets': safe_planets,
        'conflict_planets': conflicts,
        'total_conflicts': len(conflicts)
    }
