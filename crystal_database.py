# -*- coding: utf-8 -*-
"""
水晶能量屬性資料庫 v2.1
整合吠陀九曜（Navagraha）與人類圖心理錨點
"""

# 這是一份結合吠陀占星（Vedic Astrology）行星系統、五行理論與人體能量流向（左進右出）的 100 項珠寶晶石完整清單.
# 此表邏輯參考您提供的附圖：以「經典九寶石」為核心，延伸出對應的「建議晶石/替代品」，並標註顏色能量與配戴手建議.

# 編號	晶石名稱	吠陀行星	顏色能量	五行	功能簡述	左	右	雙	能量等級
# 1	紅寶石	太陽	深紅/紅	火	增強權威、生命力、自信	✔			★★★★★
# 2	紅石榴石	太陽	酒紅	火	促進循環、增熱情、耐力	✔			★★★☆☆
# 3	紅尖晶石	太陽	鮮紅	火	能量再生、克服困難	✔			★★★★☆
# 4	紅碧璽	太陽/火星	桃紅	火	旺夫運、增魅力、吸引愛	✔			★★★★☆
# 5	太陽石	太陽	橙金/閃光	火	驅散憂鬱、招貴人、正向	✔			★★★★☆
# 6	珍珠	月亮	乳白	水	安定情緒、滋養女性能量	✔			★★★☆☆
# 7	月光石	月亮	虹光/白	水	守護愛情、助眠、柔和	✔			★★★☆☆
# 8	白瑪瑙	月亮	純白	金/水	冰清玉潔、平定心神			✔	★★☆☆☆
# 9	拉長石	月亮/羅睺	灰藍/虹光	水	激發潛能、尋找靈魂伴侶	✔			★★★★☆
# 10	白水晶	月亮/太陽	透明	金	淨化磁場、放大能量、專注			✔	★★★☆☆
# 11	紅珊瑚	火星	橙紅/磚紅	火	增加決斷力、體力、護身	✔			★★★★☆
# 12	紅瑪瑙	火星	紅/橙	火	增加行動力、自信、喜慶	✔			★★☆☆☆
# 13	紅碧玉	火星	磚紅	火/土	接地氣、增強耐力、平安		✔		★★☆☆☆
# 14	紅髮晶	火星	紅髮絲	火	活化氣血、招來熱情愛情	✔			★★★★☆
# 15	紅幽靈	火星	紅色火山泥	火	改善人際、助事業、活力	✔			★★★☆☆
# 16	祖母綠	水星	綠	木	提升智慧、口才、商業運	✔			★★★★★
# 17	橄欖石	水星	黃綠	木	消除焦慮、正財、幸運	✔			★★★☆☆
# 18	綠瑪瑙	水星	翠綠	木	平衡能量、避邪、長壽			✔	★★☆☆☆
# 19	綠幽靈	水星	綠幽靈	木	招正財、事業升遷、活力	✔			★★★★☆
# 20	天河石	水星	天藍/綠	木/水	信心之石、擺脫憂鬱	✔			★★★☆☆
# 21	孔雀石	水星	綠紋	木	擋災避難、淨化心靈		✔		★★★☆☆
# 22	葡萄石	水星/木星	淺綠	木	信心、希望、修補能量	✔			★★★☆☆
# 23	磷灰石	水星	藍綠	木/水	激發創造力、抑止食慾	✔			★★★☆☆
# 24	綠髮晶	水星	綠髮絲	木	助創業、正財、緩解壓力	✔			★★★★☆
# 25	黃寶石	木星	黃/金	土/木	擴張財富、提升智慧名望	✔			★★★★★
# 26	黃水晶	木星	黃/金	土/金	招偏財、提振自信、消化	✔			★★★☆☆
# 27	黃玉	木星	橙黃	土	穩定情緒、賦予希望、招財	✔			★★★☆☆
# 28	琥珀	木星/太陽	蠟黃/金	土	長壽、安神、避邪化煞	✔			★★★★☆
# 29	蜜蠟	木星	黃/乳黃	土	安定經絡、平衡身心、聚財	✔			★★★★☆
# 30	黃虎眼	木星/計都	黃黑紋	土/金	自信、勇氣、招財避邪	✔			★★★☆☆
# 31	鈦晶	木星/太陽	金髮絲	金	能量王者、招財、領導力			✔	★★★★★
# 32	金髮晶	木星/太陽	金髮絲	金	增強意志、招財、正氣	✔			★★★★☆
# 33	金運石	木星/羅睺	黑金閃光	土/金	極速招財、守財、改運			✔	★★★★☆
# 34	鑽石	金星	透明/無色	金	象徵純潔、權力、增魅力	✔			★★★★★
# 35	白鋯石	金星	透明	金	清晰思維、增加親和力	✔			★★★☆☆
# 36	蛋白石	金星	霓彩	水	激發靈感、招桃花、藝術	✔			★★★★☆
# 37	摩根石	金星	粉/橙粉	火/土	溫柔療癒、穩定感情	✔			★★★☆☆
# 38	粉晶	金星	粉紅	火	招桃花、修補關係、人緣	✔			★★☆☆☆
# 39	紅紋石	金星	玫瑰紅	火	吸引真命天子、積極愛情	✔			★★★★☆
# 40	草莓晶	金星	粉紅點狀	火	增強魅力、主動、愛情運	✔			★★★☆☆
# 41	薔薇輝石	金星	玫瑰色	火	寬恕之石、療癒情感傷痛	✔			★★★☆☆
# 42	藍寶石	土星	深藍	土/水	紀律、長壽、沉穩智慧	✔			★★★★★
# 43	青金石	土星	深藍/金點	水	冥想、開天眼、冷靜思考	✔			★★★★☆
# 44	黑曜石	土星	黑	水	吸納負能、擋煞、助眠		✔		★★★☆☆
# 45	舒俱徠	土星	紫/紫紅	火/木	高層次療癒、預防負能量			✔	★★★★★
# 46	堇青石	土星/水星	藍紫	水	減肥、戒癮、冷靜理財	✔			★★★☆☆
# 47	黑瑪瑙	土星	黑	水	堅毅、長壽、排除雜念		✔		★★☆☆☆
# 48	黑髮晶	土星/計都	黑髮絲	水	排除病氣、防小人、事業		✔		★★★★☆
# 49	黑尖晶	土星	黑	水	洞察力、專注、接地氣		✔		★★★☆☆
# 50	藍瑪瑙	土星	淺藍	水	緩解壓力、平靜、守護	✔			★★☆☆☆
# 51	赫索尼石	羅睺	蜜糖/煙褐	土(偏陰)	達成願望、消除恐懼、名利	✔			★★★★☆
# 52	橙色鋯石	羅睺	橙	土	改善交際、增加人緣財	✔			★★★☆☆
# 53	煙晶 (茶晶)	羅睺	煙褐色	土	穩定情緒、沉澱負能量		✔		★★★☆☆
# 54	彼得石	羅睺/計都	藍黃交織	土/金	暴風雨石、勇氣、突破			✔	★★★★☆
# 55	貓眼石	計都	帶光帶紋	火/土	避邪、直覺、守護偏財			✔	★★★★☆
# 56	虎眼石	計都	棕黃紋	土/金	執行力、勇氣、守護	✔			★★★☆☆
# 57	帶眼瑪瑙	計都	圈眼紋	土	排除病氣、護身平安		✔		★★☆☆☆
# 58	紫水晶	木星/火星	紫	火	開發智慧、鎮定、助學業	✔			★★★☆☆
# 59	紫黃晶	木星/火星	紫黃雙色	火/金	協調人際、財富智慧兼具			✔	★★★★☆
# 60	海藍寶	水星	水藍	水	表達能力、喉輪、旅途平安	✔			★★★★☆
# 61	拉利瑪	月亮	海紋藍	水	平和、自由、釋放壓力	✔			★★★★☆
# 62	捷克隕石	諸星外	森林綠	木	強力開啟心輪、轉運			✔	★★★★★
# 63	天鐵	諸星外	銀/鎳色	金	極強避邪、屏障、能量放大			✔	★★★★★
# 64	超七	全方位	紫紅黑等	五行全	招財、感情、全能開發			✔	★★★★★
# 65	極光23	全方位	多色具備	五行全	調整頻率、深度淨化			✔	★★★★★
# 66	斑彩石	諸星外	七彩	五行全	改運王者、聚財、健康			✔	★★★★★
# 67	閃靈鑽	太陽	透明結晶	金/火	淨化、能量倍增、助眠			✔	★★★★☆
# 68	硨磲	月亮	牙白	金	佛教聖物、清心、避邪	✔			★★★☆☆
# 69	藍虎眼	土星/水星	藍黑絲	水	冷靜觀察、加快新陳代謝		✔		★★★☆☆
# 70	紅虎眼	火星	紅黑絲	火	克服恐懼、積極生命力	✔			★★★☆☆
# 71	藍線石	水星	藍色針狀	水	提升自律、獨立思考	✔			★★★☆☆
# 72	蘇打石	水星	深藍/白	水	邏輯、消除恐懼、冷靜	✔			★★★☆☆
# 73	坦桑石	土星/金星	藍紫	水/火	靈性覺醒、社交自信	✔			★★★★☆
# 74	紫鋰雲母	月亮/金星	紫紅鱗片	火/水	舒緩憂鬱、接受改變	✔			★★★☆☆
# 75	櫻花瑪瑙	金星	粉色花紋	火/土	少女心、平靜、自我價值	✔			★★☆☆☆
# 76	藍玉髓	水星	藍	水	平穩心境、咽喉保健	✔			★★☆☆☆
# 77	綠松石	木星/水星	藍綠	木/水	成功、平安、藥效輔助	✔			★★★★☆
# 78	螢石	木星/水星	紫綠色	木	智慧之石、集中專注			✔	★★★☆☆
# 79	透石膏	月亮	絲緞白	金	淨化晶石、平靜、助眠			✔	★★★☆☆
# 80	魚眼石	月亮	透明/白	水	清晰、靈性指引	✔			★★★★☆
# 81	磷鐵鋰石	金星	玫瑰紅	火	療癒心輪、情感平衡	✔			★★★☆☆
# 82	紅兔毛	火星	紅細絲	火	美容養顏、調節情緒	✔			★★★☆☆
# 83	黃兔毛	木星	黃細絲	土/金	招財、保胃部安穩	✔			★★★☆☆
# 84	白兔毛	太陽	白細絲	金	提神、淨化氣場	✔			★★★☆☆
# 85	綠兔毛	水星	綠細絲	木	助事業、正財、健康	✔			★★★☆☆
# 86	黑兔毛	計都	黑細絲	水	避邪、化小人		✔		★★★☆☆
# 87	藍晶石	水星/土星	藍片狀	水	加強表達、斷開舊習	✔			★★★★☆
# 88	血石	火星/木星	綠帶紅點	木/火	淨化血液、賦予勇氣	✔			★★★☆☆
# 89	托帕石(藍)	水星	天藍	水	創造力、表達、友誼	✔			★★★★☆
# 90	銀髮晶	太陽	銀髮絲	金	避邪擋災、高階淨化			✔	★★★★☆
# 91	銅髮晶	土星/木星	銅紅絲	金/土	招財、領導力、果斷	✔			★★★★☆
# 92	龍血石	火星	綠紅交織	木/火	恢復元氣、活力、權威	✔			★★★☆☆
# 93	藍方石	水星	極豔藍	水	直覺、精神覺醒	✔			★★★★★
# 94	天青石	月亮	淺天藍	水	天使頻率、平靜	✔			★★★☆☆
# 95	黑銀鈦	計都/太陽	黑銀絲	金/水	極強避邪、守財化煞		✔		★★★★☆
# 96	透輝石	水星	鉻綠	木	療癒創傷、釋放淚水	✔			★★★☆☆
# 97	磷鋁石	金星	蘋果綠	木/水	舒緩神經、希望	✔			★★★☆☆
# 98	舒香石	月亮	紫/灰	水	放鬆、安穩、平靜	✔			★★☆☆☆
# 99	藍幽靈	水星	藍色火山泥	水	溝通、冷靜、避水險	✔			★★★☆☆
# 100	白幽靈	太陽	白色火山泥	金	清洗潛意識、提神		✔		★★★☆☆

# ========== 天珠系列（26種）==========
# 101	一眼天珠	太陽	黑白	水	專注、智慧、光明	✔			★★★★
# 102	二眼天珠	月亮	黑白	火	和諧、陰陽調和	✔			★★★★
# 103	三眼天珠	火星	黑白	木	財富、增魅力、圓滿	✔			★★★★
# 104	四眼天珠	水星	黑白	金	消除業障、智慧	✔			★★★★
# 105	五眼天珠	土星	黑白	土	五路財神、福祿壽喜財	✔			★★★★
# 106	六眼天珠	金星	黑白	水	消災解厄、六度圓滿	✔			★★★★
# 107	七眼天珠	金星	黑白	火	七星伴月、圓滿吉祥	✔			★★★★
# 108	八眼天珠	羅睺	黑白	木	八吉祥、中道圓通	✔			★★★★
# 109	九眼天珠	全方位	黑白	金	至尊、圓滿、九乘佛法			✔	★★★★★
# 110	十眼天珠	土星	黑白	土	十全十美、功德圓滿	✔			★★★★
# 111	十一眼天珠	木星	黑白	水	慈悲、智慧爆發	✔			★★★★
# 112	十二眼天珠	木星	黑白	火	圓滿具足、勇猛精進	✔			★★★★
# 113	水紋天珠	水星	黑白	水	財源滾滾、川流不息	✔			★★★★
# 114	虎牙天珠	火星	黑白	金	辟邪、勇猛、護身	✔			★★★★
# 115	金錢鉤天珠	金星	黑白	金	招財、守財、聚財	✔			★★★★
# 116	財神天珠	木星	黑白	土	財源廣進、事業順利	✔			★★★★
# 117	蓮花天珠	木星	黑白	木	清淨、出淤泥不染	✔			★★★★
# 118	如意天珠	月亮	黑白	中性	心想事成、吉祥如意	✔			★★★★
# 119	寶瓶天珠	土星	黑白	水	福慧圓滿、財富豐盛	✔			★★★★
# 120	長壽天珠	羅睺	黑白	木	延年益壽、健康平安	✔			★★★★
# 121	菩提天珠	木星	黑白	木	覺悟、智慧、慈悲	✔			★★★★
# 122	法帽天珠	火星	黑白	火	權威、尊貴、護法	✔			★★★★
# 123	金剛杵天珠	火星	黑白	火	降魔、除障、護法	✔			★★★★
# 124	大鵬鳥天珠	火星	黑白	火	勇猛、護法、除障	✔			★★★★
# 125	綠度母天珠	木星	黑白	木	救度、慈悲、智慧	✔			★★★★
# 126	藥師珠天珠	木星	黑白	木	療癒、健康、消災	✔			★★★★

# 水晶五行屬性與能量特徵
CRYSTAL_PROPERTIES = {
    "紅寶石": {
        "element": "火",
        "vedic_planet": "Sun",
        "energy_stars": 5,
        "color": "深紅/紅",
        "energy": "增強權威、生命力、自信",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅寶石具有增強權威、生命力、自信的能量特質。",
        "hd_anchor": "診斷：增強權威、生命力、自信。建議：紅寶石能幫助你在能量場中找到平衡。"
    },
    "紅石榴石": {
        "element": "火",
        "vedic_planet": "Sun",
        "energy_stars": 3,
        "color": "酒紅",
        "energy": "促進循環、增熱情、耐力",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅石榴石具有促進循環、增熱情、耐力的能量特質。",
        "hd_anchor": "診斷：促進循環、增熱情、耐力。建議：紅石榴石能幫助你在能量場中找到平衡。"
    },
    "紅尖晶石": {
        "element": "火",
        "vedic_planet": "Sun",
        "energy_stars": 4,
        "color": "鮮紅",
        "energy": "能量再生、克服困難",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅尖晶石具有能量再生、克服困難的能量特質。",
        "hd_anchor": "診斷：能量再生、克服困難。建議：紅尖晶石能幫助你在能量場中找到平衡。"
    },
    "紅碧璽": {
        "element": "火",
        "vedic_planet": "Sun/火星",
        "energy_stars": 4,
        "color": "桃紅",
        "energy": "旺夫運、增魅力、吸引愛",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅碧璽具有旺夫運、增魅力、吸引愛的能量特質。",
        "hd_anchor": "診斷：旺夫運、增魅力、吸引愛。建議：紅碧璽能幫助你在能量場中找到平衡。"
    },
    "太陽石": {
        "element": "火",
        "vedic_planet": "Sun",
        "energy_stars": 4,
        "color": "橙金/閃光",
        "energy": "驅散憂鬱、招貴人、正向",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "太陽石具有驅散憂鬱、招貴人、正向的能量特質。",
        "hd_anchor": "診斷：驅散憂鬱、招貴人、正向。建議：太陽石能幫助你在能量場中找到平衡。"
    },
    "珍珠": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 3,
        "color": "乳白",
        "energy": "安定情緒、滋養女性能量",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "珍珠具有安定情緒、滋養女性能量的能量特質。",
        "hd_anchor": "診斷：安定情緒、滋養女性能量。建議：珍珠能幫助你在能量場中找到平衡。"
    },
    "月光石": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 3,
        "color": "虹光/白",
        "energy": "守護愛情、助眠、柔和",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "月光石具有守護愛情、助眠、柔和的能量特質。",
        "hd_anchor": "診斷：守護愛情、助眠、柔和。建議：月光石能幫助你在能量場中找到平衡。"
    },
    "白瑪瑙": {
        "element": "金/水",
        "vedic_planet": "Moon",
        "energy_stars": 2,
        "color": "純白",
        "energy": "冰清玉潔、平定心神",
        "suitable_for": ['金不足', '水不足'],
        "avoid_if": ['金過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "白瑪瑙具有冰清玉潔、平定心神的能量特質。",
        "hd_anchor": "診斷：冰清玉潔、平定心神。建議：白瑪瑙能幫助你在能量場中找到平衡。"
    },
    "拉長石": {
        "element": "水",
        "vedic_planet": "Moon/羅睺",
        "energy_stars": 4,
        "color": "灰藍/虹光",
        "energy": "激發潛能、尋找靈魂伴侶",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "拉長石具有激發潛能、尋找靈魂伴侶的能量特質。",
        "hd_anchor": "診斷：激發潛能、尋找靈魂伴侶。建議：拉長石能幫助你在能量場中找到平衡。"
    },
    "白水晶": {
        "element": "金",
        "vedic_planet": "月亮/Sun",
        "energy_stars": 3,
        "color": "透明",
        "energy": "淨化磁場、放大能量、專注",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "白水晶具有淨化磁場、放大能量、專注的能量特質。",
        "hd_anchor": "診斷：淨化磁場、放大能量、專注。建議：白水晶能幫助你在能量場中找到平衡。"
    },
    "紅珊瑚": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 4,
        "color": "橙紅/磚紅",
        "energy": "增加決斷力、體力、護身",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅珊瑚具有增加決斷力、體力、護身的能量特質。",
        "hd_anchor": "診斷：增加決斷力、體力、護身。建議：紅珊瑚能幫助你在能量場中找到平衡。"
    },
    "紅瑪瑙": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 2,
        "color": "紅/橙",
        "energy": "增加行動力、自信、喜慶",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅瑪瑙具有增加行動力、自信、喜慶的能量特質。",
        "hd_anchor": "診斷：增加行動力、自信、喜慶。建議：紅瑪瑙能幫助你在能量場中找到平衡。"
    },
    "紅碧玉": {
        "element": "火/土",
        "vedic_planet": "Mars",
        "energy_stars": 2,
        "color": "磚紅",
        "energy": "接地氣、增強耐力、平安",
        "suitable_for": ['火不足', '土不足'],
        "avoid_if": ['火過多', '土過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅碧玉具有接地氣、增強耐力、平安的能量特質。",
        "hd_anchor": "診斷：接地氣、增強耐力、平安。建議：紅碧玉能幫助你在能量場中找到平衡。"
    },
    "紅髮晶": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 4,
        "color": "紅髮絲",
        "energy": "活化氣血、招來熱情愛情",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅髮晶具有活化氣血、招來熱情愛情的能量特質。",
        "hd_anchor": "診斷：活化氣血、招來熱情愛情。建議：紅髮晶能幫助你在能量場中找到平衡。"
    },
    "紅幽靈": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 3,
        "color": "紅色火山泥",
        "energy": "改善人際、助事業、活力",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅幽靈具有改善人際、助事業、活力的能量特質。",
        "hd_anchor": "診斷：改善人際、助事業、活力。建議：紅幽靈能幫助你在能量場中找到平衡。"
    },
    "祖母綠": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 5,
        "color": "綠",
        "energy": "提升智慧、口才、商業運",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "祖母綠具有提升智慧、口才、商業運的能量特質。",
        "hd_anchor": "診斷：提升智慧、口才、商業運。建議：祖母綠能幫助你在能量場中找到平衡。"
    },
    "橄欖石": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "黃綠",
        "energy": "消除焦慮、正財、幸運",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "橄欖石具有消除焦慮、正財、幸運的能量特質。",
        "hd_anchor": "診斷：消除焦慮、正財、幸運。建議：橄欖石能幫助你在能量場中找到平衡。"
    },
    "綠瑪瑙": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 2,
        "color": "翠綠",
        "energy": "平衡能量、避邪、長壽",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "綠瑪瑙具有平衡能量、避邪、長壽的能量特質。",
        "hd_anchor": "診斷：平衡能量、避邪、長壽。建議：綠瑪瑙能幫助你在能量場中找到平衡。"
    },
    "綠幽靈": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 4,
        "color": "綠幽靈",
        "energy": "招正財、事業升遷、活力",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "綠幽靈具有招正財、事業升遷、活力的能量特質。",
        "hd_anchor": "診斷：招正財、事業升遷、活力。建議：綠幽靈能幫助你在能量場中找到平衡。"
    },
    "天河石": {
        "element": "木/水",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "天藍/綠",
        "energy": "信心之石、擺脫憂鬱",
        "suitable_for": ['木不足', '水不足'],
        "avoid_if": ['木過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "天河石具有信心之石、擺脫憂鬱的能量特質。",
        "hd_anchor": "診斷：信心之石、擺脫憂鬱。建議：天河石能幫助你在能量場中找到平衡。"
    },
    "孔雀石": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "綠紋",
        "energy": "擋災避難、淨化心靈",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "孔雀石具有擋災避難、淨化心靈的能量特質。",
        "hd_anchor": "診斷：擋災避難、淨化心靈。建議：孔雀石能幫助你在能量場中找到平衡。"
    },
    "葡萄石": {
        "element": "木",
        "vedic_planet": "Mercury/木星",
        "energy_stars": 3,
        "color": "淺綠",
        "energy": "信心、希望、修補能量",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "葡萄石具有信心、希望、修補能量的能量特質。",
        "hd_anchor": "診斷：信心、希望、修補能量。建議：葡萄石能幫助你在能量場中找到平衡。"
    },
    "磷灰石": {
        "element": "木/水",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "藍綠",
        "energy": "激發創造力、抑止食慾",
        "suitable_for": ['木不足', '水不足'],
        "avoid_if": ['木過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "磷灰石具有激發創造力、抑止食慾的能量特質。",
        "hd_anchor": "診斷：激發創造力、抑止食慾。建議：磷灰石能幫助你在能量場中找到平衡。"
    },
    "綠髮晶": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 4,
        "color": "綠髮絲",
        "energy": "助創業、正財、緩解壓力",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "綠髮晶具有助創業、正財、緩解壓力的能量特質。",
        "hd_anchor": "診斷：助創業、正財、緩解壓力。建議：綠髮晶能幫助你在能量場中找到平衡。"
    },
    "黃寶石": {
        "element": "土/木",
        "vedic_planet": "Jupiter",
        "energy_stars": 5,
        "color": "黃/金",
        "energy": "擴張財富、提升智慧名望",
        "suitable_for": ['土不足', '木不足'],
        "avoid_if": ['土過多', '木過多'],
        "zodiac_match": [],  # 待補充
        "description": "黃寶石具有擴張財富、提升智慧名望的能量特質。",
        "hd_anchor": "診斷：擴張財富、提升智慧名望。建議：黃寶石能幫助你在能量場中找到平衡。"
    },
    "黃水晶": {
        "element": "土/金",
        "vedic_planet": "Jupiter",
        "energy_stars": 3,
        "color": "黃/金",
        "energy": "招偏財、提振自信、消化",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "黃水晶具有招偏財、提振自信、消化的能量特質。",
        "hd_anchor": "診斷：招偏財、提振自信、消化。建議：黃水晶能幫助你在能量場中找到平衡。"
    },
    "黃玉": {
        "element": "土",
        "vedic_planet": "Jupiter",
        "energy_stars": 3,
        "color": "橙黃",
        "energy": "穩定情緒、賦予希望、招財",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "黃玉具有穩定情緒、賦予希望、招財的能量特質。",
        "hd_anchor": "診斷：穩定情緒、賦予希望、招財。建議：黃玉能幫助你在能量場中找到平衡。"
    },
    "琥珀": {
        "element": "土",
        "vedic_planet": "木星/Sun",
        "energy_stars": 4,
        "color": "蠟黃/金",
        "energy": "長壽、安神、避邪化煞",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "琥珀具有長壽、安神、避邪化煞的能量特質。",
        "hd_anchor": "診斷：長壽、安神、避邪化煞。建議：琥珀能幫助你在能量場中找到平衡。"
    },
    "蜜蠟": {
        "element": "土",
        "vedic_planet": "Jupiter",
        "energy_stars": 4,
        "color": "黃/乳黃",
        "energy": "安定經絡、平衡身心、聚財",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "蜜蠟具有安定經絡、平衡身心、聚財的能量特質。",
        "hd_anchor": "診斷：安定經絡、平衡身心、聚財。建議：蜜蠟能幫助你在能量場中找到平衡。"
    },
    "黃虎眼": {
        "element": "土/金",
        "vedic_planet": "Jupiter/計都",
        "energy_stars": 3,
        "color": "黃黑紋",
        "energy": "自信、勇氣、招財避邪",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "黃虎眼具有自信、勇氣、招財避邪的能量特質。",
        "hd_anchor": "診斷：自信、勇氣、招財避邪。建議：黃虎眼能幫助你在能量場中找到平衡。"
    },
    "鈦晶": {
        "element": "金",
        "vedic_planet": "木星/Sun",
        "energy_stars": 5,
        "color": "金髮絲",
        "energy": "能量王者、招財、領導力",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "鈦晶具有能量王者、招財、領導力的能量特質。",
        "hd_anchor": "診斷：能量王者、招財、領導力。建議：鈦晶能幫助你在能量場中找到平衡。"
    },
    "金髮晶": {
        "element": "金",
        "vedic_planet": "木星/Sun",
        "energy_stars": 4,
        "color": "金髮絲",
        "energy": "增強意志、招財、正氣",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "金髮晶具有增強意志、招財、正氣的能量特質。",
        "hd_anchor": "診斷：增強意志、招財、正氣。建議：金髮晶能幫助你在能量場中找到平衡。"
    },
    "金運石": {
        "element": "土/金",
        "vedic_planet": "Jupiter/羅睺",
        "energy_stars": 4,
        "color": "黑金閃光",
        "energy": "極速招財、守財、改運",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "金運石具有極速招財、守財、改運的能量特質。",
        "hd_anchor": "診斷：極速招財、守財、改運。建議：金運石能幫助你在能量場中找到平衡。"
    },
    "鑽石": {
        "element": "金",
        "vedic_planet": "Venus",
        "energy_stars": 5,
        "color": "透明/無色",
        "energy": "象徵純潔、權力、增魅力",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "鑽石具有象徵純潔、權力、增魅力的能量特質。",
        "hd_anchor": "診斷：象徵純潔、權力、增魅力。建議：鑽石能幫助你在能量場中找到平衡。"
    },
    "白鋯石": {
        "element": "金",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "透明",
        "energy": "清晰思維、增加親和力",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "白鋯石具有清晰思維、增加親和力的能量特質。",
        "hd_anchor": "診斷：清晰思維、增加親和力。建議：白鋯石能幫助你在能量場中找到平衡。"
    },
    "蛋白石": {
        "element": "水",
        "vedic_planet": "Venus",
        "energy_stars": 4,
        "color": "霓彩",
        "energy": "激發靈感、招桃花、藝術",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "蛋白石具有激發靈感、招桃花、藝術的能量特質。",
        "hd_anchor": "診斷：激發靈感、招桃花、藝術。建議：蛋白石能幫助你在能量場中找到平衡。"
    },
    "摩根石": {
        "element": "火/土",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "粉/橙粉",
        "energy": "溫柔療癒、穩定感情",
        "suitable_for": ['火不足', '土不足'],
        "avoid_if": ['火過多', '土過多'],
        "zodiac_match": [],  # 待補充
        "description": "摩根石具有溫柔療癒、穩定感情的能量特質。",
        "hd_anchor": "診斷：溫柔療癒、穩定感情。建議：摩根石能幫助你在能量場中找到平衡。"
    },
    "粉晶": {
        "element": "火",
        "vedic_planet": "Venus",
        "energy_stars": 2,
        "color": "粉紅",
        "energy": "招桃花、修補關係、人緣",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "粉晶具有招桃花、修補關係、人緣的能量特質。",
        "hd_anchor": "診斷：招桃花、修補關係、人緣。建議：粉晶能幫助你在能量場中找到平衡。"
    },
    "紅紋石": {
        "element": "火",
        "vedic_planet": "Venus",
        "energy_stars": 4,
        "color": "玫瑰紅",
        "energy": "吸引真命天子、積極愛情",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅紋石具有吸引真命天子、積極愛情的能量特質。",
        "hd_anchor": "診斷：吸引真命天子、積極愛情。建議：紅紋石能幫助你在能量場中找到平衡。"
    },
    "草莓晶": {
        "element": "火",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "粉紅點狀",
        "energy": "增強魅力、主動、愛情運",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "草莓晶具有增強魅力、主動、愛情運的能量特質。",
        "hd_anchor": "診斷：增強魅力、主動、愛情運。建議：草莓晶能幫助你在能量場中找到平衡。"
    },
    "薔薇輝石": {
        "element": "火",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "玫瑰色",
        "energy": "寬恕之石、療癒情感傷痛",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "薔薇輝石具有寬恕之石、療癒情感傷痛的能量特質。",
        "hd_anchor": "診斷：寬恕之石、療癒情感傷痛。建議：薔薇輝石能幫助你在能量場中找到平衡。"
    },
    "藍寶石": {
        "element": "土/水",
        "vedic_planet": "Saturn",
        "energy_stars": 5,
        "color": "深藍",
        "energy": "紀律、長壽、沉穩智慧",
        "suitable_for": ['土不足', '水不足'],
        "avoid_if": ['土過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍寶石具有紀律、長壽、沉穩智慧的能量特質。",
        "hd_anchor": "診斷：紀律、長壽、沉穩智慧。建議：藍寶石能幫助你在能量場中找到平衡。"
    },
    "青金石": {
        "element": "水",
        "vedic_planet": "Saturn",
        "energy_stars": 4,
        "color": "深藍/金點",
        "energy": "冥想、開天眼、冷靜思考",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "青金石具有冥想、開天眼、冷靜思考的能量特質。",
        "hd_anchor": "診斷：冥想、開天眼、冷靜思考。建議：青金石能幫助你在能量場中找到平衡。"
    },
    "黑曜石": {
        "element": "水",
        "vedic_planet": "Saturn",
        "energy_stars": 3,
        "color": "黑",
        "energy": "吸納負能、擋煞、助眠",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑曜石具有吸納負能、擋煞、助眠的能量特質。",
        "hd_anchor": "診斷：吸納負能、擋煞、助眠。建議：黑曜石能幫助你在能量場中找到平衡。"
    },
    "舒俱徠": {
        "element": "火/木",
        "vedic_planet": "Saturn",
        "energy_stars": 5,
        "color": "紫/紫紅",
        "energy": "高層次療癒、預防負能量",
        "suitable_for": ['火不足', '木不足'],
        "avoid_if": ['火過多', '木過多'],
        "zodiac_match": [],  # 待補充
        "description": "舒俱徠具有高層次療癒、預防負能量的能量特質。",
        "hd_anchor": "診斷：高層次療癒、預防負能量。建議：舒俱徠能幫助你在能量場中找到平衡。"
    },
    "堇青石": {
        "element": "水",
        "vedic_planet": "土星/Mercury",
        "energy_stars": 3,
        "color": "藍紫",
        "energy": "減肥、戒癮、冷靜理財",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "堇青石具有減肥、戒癮、冷靜理財的能量特質。",
        "hd_anchor": "診斷：減肥、戒癮、冷靜理財。建議：堇青石能幫助你在能量場中找到平衡。"
    },
    "黑瑪瑙": {
        "element": "水",
        "vedic_planet": "Saturn",
        "energy_stars": 2,
        "color": "黑",
        "energy": "堅毅、長壽、排除雜念",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑瑪瑙具有堅毅、長壽、排除雜念的能量特質。",
        "hd_anchor": "診斷：堅毅、長壽、排除雜念。建議：黑瑪瑙能幫助你在能量場中找到平衡。"
    },
    "黑髮晶": {
        "element": "水",
        "vedic_planet": "Saturn/計都",
        "energy_stars": 4,
        "color": "黑髮絲",
        "energy": "排除病氣、防小人、事業",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑髮晶具有排除病氣、防小人、事業的能量特質。",
        "hd_anchor": "診斷：排除病氣、防小人、事業。建議：黑髮晶能幫助你在能量場中找到平衡。"
    },
    "黑尖晶": {
        "element": "水",
        "vedic_planet": "Saturn",
        "energy_stars": 3,
        "color": "黑",
        "energy": "洞察力、專注、接地氣",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑尖晶具有洞察力、專注、接地氣的能量特質。",
        "hd_anchor": "診斷：洞察力、專注、接地氣。建議：黑尖晶能幫助你在能量場中找到平衡。"
    },
    "藍瑪瑙": {
        "element": "水",
        "vedic_planet": "Saturn",
        "energy_stars": 2,
        "color": "淺藍",
        "energy": "緩解壓力、平靜、守護",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍瑪瑙具有緩解壓力、平靜、守護的能量特質。",
        "hd_anchor": "診斷：緩解壓力、平靜、守護。建議：藍瑪瑙能幫助你在能量場中找到平衡。"
    },
    "赫索尼石": {
        "element": "土(偏陰)",
        "vedic_planet": "Rahu",
        "energy_stars": 4,
        "color": "蜜糖/煙褐",
        "energy": "達成願望、消除恐懼、名利",
        "suitable_for": ['需要能量平衡'],
        "avoid_if": [],
        "zodiac_match": [],  # 待補充
        "description": "赫索尼石具有達成願望、消除恐懼、名利的能量特質。",
        "hd_anchor": "診斷：達成願望、消除恐懼、名利。建議：赫索尼石能幫助你在能量場中找到平衡。"
    },
    "橙色鋯石": {
        "element": "土",
        "vedic_planet": "Rahu",
        "energy_stars": 3,
        "color": "橙",
        "energy": "改善交際、增加人緣財",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "橙色鋯石具有改善交際、增加人緣財的能量特質。",
        "hd_anchor": "診斷：改善交際、增加人緣財。建議：橙色鋯石能幫助你在能量場中找到平衡。"
    },
    "煙晶 (茶晶)": {
        "element": "土",
        "vedic_planet": "Rahu",
        "energy_stars": 3,
        "color": "煙褐色",
        "energy": "穩定情緒、沉澱負能量",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "煙晶 (茶晶)具有穩定情緒、沉澱負能量的能量特質。",
        "hd_anchor": "診斷：穩定情緒、沉澱負能量。建議：煙晶 (茶晶)能幫助你在能量場中找到平衡。"
    },
    "彼得石": {
        "element": "土/金",
        "vedic_planet": "Rahu/計都",
        "energy_stars": 4,
        "color": "藍黃交織",
        "energy": "暴風雨石、勇氣、突破",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "彼得石具有暴風雨石、勇氣、突破的能量特質。",
        "hd_anchor": "診斷：暴風雨石、勇氣、突破。建議：彼得石能幫助你在能量場中找到平衡。"
    },
    "貓眼石": {
        "element": "火/土",
        "vedic_planet": "Ketu",
        "energy_stars": 4,
        "color": "帶光帶紋",
        "energy": "避邪、直覺、守護偏財",
        "suitable_for": ['火不足', '土不足'],
        "avoid_if": ['火過多', '土過多'],
        "zodiac_match": [],  # 待補充
        "description": "貓眼石具有避邪、直覺、守護偏財的能量特質。",
        "hd_anchor": "診斷：避邪、直覺、守護偏財。建議：貓眼石能幫助你在能量場中找到平衡。"
    },
    "虎眼石": {
        "element": "土/金",
        "vedic_planet": "Ketu",
        "energy_stars": 3,
        "color": "棕黃紋",
        "energy": "執行力、勇氣、守護",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "虎眼石具有執行力、勇氣、守護的能量特質。",
        "hd_anchor": "診斷：執行力、勇氣、守護。建議：虎眼石能幫助你在能量場中找到平衡。"
    },
    "帶眼瑪瑙": {
        "element": "土",
        "vedic_planet": "Ketu",
        "energy_stars": 2,
        "color": "圈眼紋",
        "energy": "排除病氣、護身平安",
        "suitable_for": ['土不足', '需要穩定'],
        "avoid_if": ['土過多'],
        "zodiac_match": [],  # 待補充
        "description": "帶眼瑪瑙具有排除病氣、護身平安的能量特質。",
        "hd_anchor": "診斷：排除病氣、護身平安。建議：帶眼瑪瑙能幫助你在能量場中找到平衡。"
    },
    "紫水晶": {
        "element": "火",
        "vedic_planet": "木星/Mars",
        "energy_stars": 3,
        "color": "紫",
        "energy": "開發智慧、鎮定、助學業",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紫水晶具有開發智慧、鎮定、助學業的能量特質。",
        "hd_anchor": "診斷：開發智慧、鎮定、助學業。建議：紫水晶能幫助你在能量場中找到平衡。"
    },
    "紫黃晶": {
        "element": "火/金",
        "vedic_planet": "木星/Mars",
        "energy_stars": 4,
        "color": "紫黃雙色",
        "energy": "協調人際、財富智慧兼具",
        "suitable_for": ['火不足', '金不足'],
        "avoid_if": ['火過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "紫黃晶具有協調人際、財富智慧兼具的能量特質。",
        "hd_anchor": "診斷：協調人際、財富智慧兼具。建議：紫黃晶能幫助你在能量場中找到平衡。"
    },
    "海藍寶": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 4,
        "color": "水藍",
        "energy": "表達能力、喉輪、旅途平安",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "海藍寶具有表達能力、喉輪、旅途平安的能量特質。",
        "hd_anchor": "診斷：表達能力、喉輪、旅途平安。建議：海藍寶能幫助你在能量場中找到平衡。"
    },
    "拉利瑪": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 4,
        "color": "海紋藍",
        "energy": "平和、自由、釋放壓力",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "拉利瑪具有平和、自由、釋放壓力的能量特質。",
        "hd_anchor": "診斷：平和、自由、釋放壓力。建議：拉利瑪能幫助你在能量場中找到平衡。"
    },
    "捷克隕石": {
        "element": "木",
        "vedic_planet": "Universal",
        "energy_stars": 5,
        "color": "森林綠",
        "energy": "強力開啟心輪、轉運",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "捷克隕石具有強力開啟心輪、轉運的能量特質。",
        "hd_anchor": "診斷：強力開啟心輪、轉運。建議：捷克隕石能幫助你在能量場中找到平衡。"
    },
    "天鐵": {
        "element": "金",
        "vedic_planet": "Universal",
        "energy_stars": 5,
        "color": "銀/鎳色",
        "energy": "極強避邪、屏障、能量放大",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "天鐵具有極強避邪、屏障、能量放大的能量特質。",
        "hd_anchor": "診斷：極強避邪、屏障、能量放大。建議：天鐵能幫助你在能量場中找到平衡。"
    },
    "超七": {
        "element": "五行全",
        "vedic_planet": "Universal",
        "energy_stars": 5,
        "color": "紫紅黑等",
        "energy": "招財、感情、全能開發",
        "suitable_for": ['需要能量平衡'],
        "avoid_if": [],
        "zodiac_match": [],  # 待補充
        "description": "超七具有招財、感情、全能開發的能量特質。",
        "hd_anchor": "診斷：招財、感情、全能開發。建議：超七能幫助你在能量場中找到平衡。"
    },
    "極光23": {
        "element": "五行全",
        "vedic_planet": "Universal",
        "energy_stars": 5,
        "color": "多色具備",
        "energy": "調整頻率、深度淨化",
        "suitable_for": ['需要能量平衡'],
        "avoid_if": [],
        "zodiac_match": [],  # 待補充
        "description": "極光23具有調整頻率、深度淨化的能量特質。",
        "hd_anchor": "診斷：調整頻率、深度淨化。建議：極光23能幫助你在能量場中找到平衡。"
    },
    "斑彩石": {
        "element": "五行全",
        "vedic_planet": "Universal",
        "energy_stars": 5,
        "color": "七彩",
        "energy": "改運王者、聚財、健康",
        "suitable_for": ['需要能量平衡'],
        "avoid_if": [],
        "zodiac_match": [],  # 待補充
        "description": "斑彩石具有改運王者、聚財、健康的能量特質。",
        "hd_anchor": "診斷：改運王者、聚財、健康。建議：斑彩石能幫助你在能量場中找到平衡。"
    },
    "閃靈鑽": {
        "element": "金/火",
        "vedic_planet": "Sun",
        "energy_stars": 4,
        "color": "透明結晶",
        "energy": "淨化、能量倍增、助眠",
        "suitable_for": ['金不足', '火不足'],
        "avoid_if": ['金過多', '火過多'],
        "zodiac_match": [],  # 待補充
        "description": "閃靈鑽具有淨化、能量倍增、助眠的能量特質。",
        "hd_anchor": "診斷：淨化、能量倍增、助眠。建議：閃靈鑽能幫助你在能量場中找到平衡。"
    },
    "硨磲": {
        "element": "金",
        "vedic_planet": "Moon",
        "energy_stars": 3,
        "color": "牙白",
        "energy": "佛教聖物、清心、避邪",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "硨磲具有佛教聖物、清心、避邪的能量特質。",
        "hd_anchor": "診斷：佛教聖物、清心、避邪。建議：硨磲能幫助你在能量場中找到平衡。"
    },
    "藍虎眼": {
        "element": "水",
        "vedic_planet": "土星/Mercury",
        "energy_stars": 3,
        "color": "藍黑絲",
        "energy": "冷靜觀察、加快新陳代謝",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍虎眼具有冷靜觀察、加快新陳代謝的能量特質。",
        "hd_anchor": "診斷：冷靜觀察、加快新陳代謝。建議：藍虎眼能幫助你在能量場中找到平衡。"
    },
    "紅虎眼": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 3,
        "color": "紅黑絲",
        "energy": "克服恐懼、積極生命力",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅虎眼具有克服恐懼、積極生命力的能量特質。",
        "hd_anchor": "診斷：克服恐懼、積極生命力。建議：紅虎眼能幫助你在能量場中找到平衡。"
    },
    "藍線石": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "藍色針狀",
        "energy": "提升自律、獨立思考",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍線石具有提升自律、獨立思考的能量特質。",
        "hd_anchor": "診斷：提升自律、獨立思考。建議：藍線石能幫助你在能量場中找到平衡。"
    },
    "蘇打石": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "深藍/白",
        "energy": "邏輯、消除恐懼、冷靜",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "蘇打石具有邏輯、消除恐懼、冷靜的能量特質。",
        "hd_anchor": "診斷：邏輯、消除恐懼、冷靜。建議：蘇打石能幫助你在能量場中找到平衡。"
    },
    "坦桑石": {
        "element": "水/火",
        "vedic_planet": "土星/Venus",
        "energy_stars": 4,
        "color": "藍紫",
        "energy": "靈性覺醒、社交自信",
        "suitable_for": ['水不足', '火不足'],
        "avoid_if": ['水過多', '火過多'],
        "zodiac_match": [],  # 待補充
        "description": "坦桑石具有靈性覺醒、社交自信的能量特質。",
        "hd_anchor": "診斷：靈性覺醒、社交自信。建議：坦桑石能幫助你在能量場中找到平衡。"
    },
    "紫鋰雲母": {
        "element": "火/水",
        "vedic_planet": "Moon/金星",
        "energy_stars": 3,
        "color": "紫紅鱗片",
        "energy": "舒緩憂鬱、接受改變",
        "suitable_for": ['火不足', '水不足'],
        "avoid_if": ['火過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "紫鋰雲母具有舒緩憂鬱、接受改變的能量特質。",
        "hd_anchor": "診斷：舒緩憂鬱、接受改變。建議：紫鋰雲母能幫助你在能量場中找到平衡。"
    },
    "櫻花瑪瑙": {
        "element": "火/土",
        "vedic_planet": "Venus",
        "energy_stars": 2,
        "color": "粉色花紋",
        "energy": "少女心、平靜、自我價值",
        "suitable_for": ['火不足', '土不足'],
        "avoid_if": ['火過多', '土過多'],
        "zodiac_match": [],  # 待補充
        "description": "櫻花瑪瑙具有少女心、平靜、自我價值的能量特質。",
        "hd_anchor": "診斷：少女心、平靜、自我價值。建議：櫻花瑪瑙能幫助你在能量場中找到平衡。"
    },
    "藍玉髓": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 2,
        "color": "藍",
        "energy": "平穩心境、咽喉保健",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍玉髓具有平穩心境、咽喉保健的能量特質。",
        "hd_anchor": "診斷：平穩心境、咽喉保健。建議：藍玉髓能幫助你在能量場中找到平衡。"
    },
    "綠松石": {
        "element": "木/水",
        "vedic_planet": "木星/Mercury",
        "energy_stars": 4,
        "color": "藍綠",
        "energy": "成功、平安、藥效輔助",
        "suitable_for": ['木不足', '水不足'],
        "avoid_if": ['木過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "綠松石具有成功、平安、藥效輔助的能量特質。",
        "hd_anchor": "診斷：成功、平安、藥效輔助。建議：綠松石能幫助你在能量場中找到平衡。"
    },
    "螢石": {
        "element": "木",
        "vedic_planet": "木星/Mercury",
        "energy_stars": 3,
        "color": "紫綠色",
        "energy": "智慧之石、集中專注",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "螢石具有智慧之石、集中專注的能量特質。",
        "hd_anchor": "診斷：智慧之石、集中專注。建議：螢石能幫助你在能量場中找到平衡。"
    },
    "透石膏": {
        "element": "金",
        "vedic_planet": "Moon",
        "energy_stars": 3,
        "color": "絲緞白",
        "energy": "淨化晶石、平靜、助眠",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "透石膏具有淨化晶石、平靜、助眠的能量特質。",
        "hd_anchor": "診斷：淨化晶石、平靜、助眠。建議：透石膏能幫助你在能量場中找到平衡。"
    },
    "魚眼石": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 4,
        "color": "透明/白",
        "energy": "清晰、靈性指引",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "魚眼石具有清晰、靈性指引的能量特質。",
        "hd_anchor": "診斷：清晰、靈性指引。建議：魚眼石能幫助你在能量場中找到平衡。"
    },
    "磷鐵鋰石": {
        "element": "火",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "玫瑰紅",
        "energy": "療癒心輪、情感平衡",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "磷鐵鋰石具有療癒心輪、情感平衡的能量特質。",
        "hd_anchor": "診斷：療癒心輪、情感平衡。建議：磷鐵鋰石能幫助你在能量場中找到平衡。"
    },
    "紅兔毛": {
        "element": "火",
        "vedic_planet": "Mars",
        "energy_stars": 3,
        "color": "紅細絲",
        "energy": "美容養顏、調節情緒",
        "suitable_for": ['火不足', '需要行動力'],
        "avoid_if": ['火過多'],
        "zodiac_match": [],  # 待補充
        "description": "紅兔毛具有美容養顏、調節情緒的能量特質。",
        "hd_anchor": "診斷：美容養顏、調節情緒。建議：紅兔毛能幫助你在能量場中找到平衡。"
    },
    "黃兔毛": {
        "element": "土/金",
        "vedic_planet": "Jupiter",
        "energy_stars": 3,
        "color": "黃細絲",
        "energy": "招財、保胃部安穩",
        "suitable_for": ['土不足', '金不足'],
        "avoid_if": ['土過多', '金過多'],
        "zodiac_match": [],  # 待補充
        "description": "黃兔毛具有招財、保胃部安穩的能量特質。",
        "hd_anchor": "診斷：招財、保胃部安穩。建議：黃兔毛能幫助你在能量場中找到平衡。"
    },
    "白兔毛": {
        "element": "金",
        "vedic_planet": "Sun",
        "energy_stars": 3,
        "color": "白細絲",
        "energy": "提神、淨化氣場",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "白兔毛具有提神、淨化氣場的能量特質。",
        "hd_anchor": "診斷：提神、淨化氣場。建議：白兔毛能幫助你在能量場中找到平衡。"
    },
    "綠兔毛": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "綠細絲",
        "energy": "助事業、正財、健康",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "綠兔毛具有助事業、正財、健康的能量特質。",
        "hd_anchor": "診斷：助事業、正財、健康。建議：綠兔毛能幫助你在能量場中找到平衡。"
    },
    "黑兔毛": {
        "element": "水",
        "vedic_planet": "Ketu",
        "energy_stars": 3,
        "color": "黑細絲",
        "energy": "避邪、化小人",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑兔毛具有避邪、化小人的能量特質。",
        "hd_anchor": "診斷：避邪、化小人。建議：黑兔毛能幫助你在能量場中找到平衡。"
    },
    "藍晶石": {
        "element": "水",
        "vedic_planet": "Mercury/土星",
        "energy_stars": 4,
        "color": "藍片狀",
        "energy": "加強表達、斷開舊習",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍晶石具有加強表達、斷開舊習的能量特質。",
        "hd_anchor": "診斷：加強表達、斷開舊習。建議：藍晶石能幫助你在能量場中找到平衡。"
    },
    "血石": {
        "element": "木/火",
        "vedic_planet": "Mars/木星",
        "energy_stars": 3,
        "color": "綠帶紅點",
        "energy": "淨化血液、賦予勇氣",
        "suitable_for": ['木不足', '火不足'],
        "avoid_if": ['木過多', '火過多'],
        "zodiac_match": [],  # 待補充
        "description": "血石具有淨化血液、賦予勇氣的能量特質。",
        "hd_anchor": "診斷：淨化血液、賦予勇氣。建議：血石能幫助你在能量場中找到平衡。"
    },
    "托帕石(藍)": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 4,
        "color": "天藍",
        "energy": "創造力、表達、友誼",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "托帕石(藍)具有創造力、表達、友誼的能量特質。",
        "hd_anchor": "診斷：創造力、表達、友誼。建議：托帕石(藍)能幫助你在能量場中找到平衡。"
    },
    "銀髮晶": {
        "element": "金",
        "vedic_planet": "Sun",
        "energy_stars": 4,
        "color": "銀髮絲",
        "energy": "避邪擋災、高階淨化",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "銀髮晶具有避邪擋災、高階淨化的能量特質。",
        "hd_anchor": "診斷：避邪擋災、高階淨化。建議：銀髮晶能幫助你在能量場中找到平衡。"
    },
    "銅髮晶": {
        "element": "金/土",
        "vedic_planet": "土星/Jupiter",
        "energy_stars": 4,
        "color": "銅紅絲",
        "energy": "招財、領導力、果斷",
        "suitable_for": ['金不足', '土不足'],
        "avoid_if": ['金過多', '土過多'],
        "zodiac_match": [],  # 待補充
        "description": "銅髮晶具有招財、領導力、果斷的能量特質。",
        "hd_anchor": "診斷：招財、領導力、果斷。建議：銅髮晶能幫助你在能量場中找到平衡。"
    },
    "龍血石": {
        "element": "木/火",
        "vedic_planet": "Mars",
        "energy_stars": 3,
        "color": "綠紅交織",
        "energy": "恢復元氣、活力、權威",
        "suitable_for": ['木不足', '火不足'],
        "avoid_if": ['木過多', '火過多'],
        "zodiac_match": [],  # 待補充
        "description": "龍血石具有恢復元氣、活力、權威的能量特質。",
        "hd_anchor": "診斷：恢復元氣、活力、權威。建議：龍血石能幫助你在能量場中找到平衡。"
    },
    "藍方石": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 5,
        "color": "極豔藍",
        "energy": "直覺、精神覺醒",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍方石具有直覺、精神覺醒的能量特質。",
        "hd_anchor": "診斷：直覺、精神覺醒。建議：藍方石能幫助你在能量場中找到平衡。"
    },
    "天青石": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 3,
        "color": "淺天藍",
        "energy": "天使頻率、平靜",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "天青石具有天使頻率、平靜的能量特質。",
        "hd_anchor": "診斷：天使頻率、平靜。建議：天青石能幫助你在能量場中找到平衡。"
    },
    "黑銀鈦": {
        "element": "金/水",
        "vedic_planet": "計都/Sun",
        "energy_stars": 4,
        "color": "黑銀絲",
        "energy": "極強避邪、守財化煞",
        "suitable_for": ['金不足', '水不足'],
        "avoid_if": ['金過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "黑銀鈦具有極強避邪、守財化煞的能量特質。",
        "hd_anchor": "診斷：極強避邪、守財化煞。建議：黑銀鈦能幫助你在能量場中找到平衡。"
    },
    "透輝石": {
        "element": "木",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "鉻綠",
        "energy": "療癒創傷、釋放淚水",
        "suitable_for": ['木不足', '需要成長能量'],
        "avoid_if": ['木過多'],
        "zodiac_match": [],  # 待補充
        "description": "透輝石具有療癒創傷、釋放淚水的能量特質。",
        "hd_anchor": "診斷：療癒創傷、釋放淚水。建議：透輝石能幫助你在能量場中找到平衡。"
    },
    "磷鋁石": {
        "element": "木/水",
        "vedic_planet": "Venus",
        "energy_stars": 3,
        "color": "蘋果綠",
        "energy": "舒緩神經、希望",
        "suitable_for": ['木不足', '水不足'],
        "avoid_if": ['木過多', '水過多'],
        "zodiac_match": [],  # 待補充
        "description": "磷鋁石具有舒緩神經、希望的能量特質。",
        "hd_anchor": "診斷：舒緩神經、希望。建議：磷鋁石能幫助你在能量場中找到平衡。"
    },
    "舒香石": {
        "element": "水",
        "vedic_planet": "Moon",
        "energy_stars": 2,
        "color": "紫/灰",
        "energy": "放鬆、安穩、平靜",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "舒香石具有放鬆、安穩、平靜的能量特質。",
        "hd_anchor": "診斷：放鬆、安穩、平靜。建議：舒香石能幫助你在能量場中找到平衡。"
    },
    "藍幽靈": {
        "element": "水",
        "vedic_planet": "Mercury",
        "energy_stars": 3,
        "color": "藍色火山泥",
        "energy": "溝通、冷靜、避水險",
        "suitable_for": ['水不足', '需要冷靜'],
        "avoid_if": ['水過多'],
        "zodiac_match": [],  # 待補充
        "description": "藍幽靈具有溝通、冷靜、避水險的能量特質。",
        "hd_anchor": "診斷：溝通、冷靜、避水險。建議：藍幽靈能幫助你在能量場中找到平衡。"
    },
    "白幽靈": {
        "element": "金",
        "vedic_planet": "Sun",
        "energy_stars": 3,
        "color": "白色火山泥",
        "energy": "清洗潛意識、提神",
        "suitable_for": ['金不足', '需要清晰思維'],
        "avoid_if": ['金過多'],
        "zodiac_match": [],  # 待補充
        "description": "白幽靈具有清洗潛意識、提神的能量特質。",
        "hd_anchor": "診斷：清洗潛意識、提神。建議：白幽靈能幫助你在能量場中找到平衡。"
    },

    # 數字天珠
    "一眼天珠": {
        "element": "水",
        "vedic_planet": "Sun",  # 太陽 - 獨尊、專注
        "energy_stars": 4,
        "color": "黑白",
        "energy": "專注、智慧、光明",
        "suitable_for": ["水不足", "需要專注力", "求智慧"],
        "avoid_if": ["水過多"],
        "zodiac_match": ["Virgo", "Capricorn", "Aquarius"],
        "description": "一眼天珠象徵光明與智慧，能提升專注力和洞察力。在藏傳佛教中代表「一心不亂」，幫助修行者專注於目標，排除雜念。",
        "hd_anchor": "診斷：你需要專注於核心目標，卻常因雜念而分散。拉扯：想要一心不亂卻被外界干擾，這種分散讓你無法深入。建議：一眼天珠能幫你排除雜念，將分散的意識聚焦於核心，讓你在專注中獲得智慧的洞察，不再因外界干擾而失焦。"
    },
    "二眼天珠": {
        "element": "火",
        "vedic_planet": "Moon",  # 月亮 - 陰陽調和
        "energy_stars": 4,
        "color": "黑白",
        "energy": "和諧、平衡、姻緣",
        "suitable_for": ["火不足", "需要和諧", "求姻緣"],
        "avoid_if": ["火過多"],
        "zodiac_match": ["Libra", "Taurus", "Cancer"],
        "description": "二眼天珠象徵陰陽調和、夫妻和睦，能促進人際關係和諧。在藏傳文化中代表「成雙成對」，有助於建立良好的伴侶關係和合作關係。",
        "hd_anchor": "診斷：你渴望和諧的關係，卻常因內在失衡而吸引衝突。拉扯：想要成雙成對卻害怕失去自我，這種矛盾讓你在關係中掙扎。建議：二眼天珠能幫你在關係中找到陰陽平衡，讓你在和諧中依然保持獨立，不再因過度依賴或過度獨立而失衡。"
    },
    "三眼天珠": {
        "element": "木",
        "vedic_planet": "Mars",  # 火星 - 佛之肺腑（三寶加持）
        "energy_stars": 4,
        "color": "黑白",
        "energy": "財富、福祿壽、圓滿",
        "suitable_for": ["木不足", "求財運", "求福報"],
        "avoid_if": ["木過多"],
        "zodiac_match": ["Leo", "Sagittarius", "Taurus"],
        "description": "三眼天珠象徵福祿壽三星，能帶來財富、健康與長壽。在藏傳佛教中代表「三寶加持」（佛法僧），是最受歡迎的天珠之一。",
        "hd_anchor": "診斷：你追求全方位的圓滿，卻常因顧此失彼而無法兼顧。拉扯：想要財富、健康、幸福卻發現難以平衡，這種失衡讓你感到挫敗。建議：三眼天珠能幫你在三個維度中找到平衡，將分散的追求轉化為整合的圓滿，讓你不再因顧此失彼而焦慮。"
    },
    "四眼天珠": {
        "element": "金",
        "vedic_planet": "Mercury",  # 水星 - 四大城門（四大調和）
        "energy_stars": 4,
        "color": "黑白",
        "energy": "消業、淨化、四大調和",
        "suitable_for": ["金不足", "需要淨化"],
        "avoid_if": ["金過多"],
        "zodiac_match": ["Virgo", "Capricorn", "Scorpio"],
        "description": "四眼天珠象徵地水火風四大元素調和，能消除業障、淨化負能量。在藏傳文化中代表「四無量心」（慈悲喜捨），幫助修行者清淨身心。",
        "hd_anchor": "診斷：你承載過多業力，常因負能量而感到沉重。拉扯：想要淨化卻不知如何釋放，這種沉重讓你難以前行。建議：四眼天珠能幫你消除業障，將四大元素調和平衡，讓你在淨化中重獲輕盈，不再因業力而沉重。"
    },
    "五眼天珠": {
        "element": "土",
        "vedic_planet": "Saturn",  # 土星 - 五路財神/根基
        "energy_stars": 4,
        "color": "黑白",
        "energy": "五路財神、圓滿、成就",
        "suitable_for": ["土不足", "求財運", "求事業"],
        "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Virgo", "Capricorn"],
        "description": "五眼天珠象徵五路財神，能招來四面八方的財富與機會。在藏傳文化中代表「五佛智慧」，幫助事業成功、財源廣進。",
        "hd_anchor": "診斷：你追求財富與事業成功，卻常因缺乏根基而不穩。拉扯：想要財源廣進卻發現基礎不穩，這種不安讓你難以累積。建議：五眼天珠能幫你建立穩固根基，將四面八方的財富轉化為實際的累積，讓你的事業不再只是空中樓閣，而是能真正落地的成就。"
    },
    "六眼天珠": {
        "element": "水",
        "vedic_planet": "Jupiter",  # 木星 - 解脫六道
        "energy_stars": 4,
        "color": "黑白",
        "energy": "六度圓滿、消災、解厄",
        "suitable_for": ["水不足", "需要保護"],
        "avoid_if": ["水過多"],
        "zodiac_match": ["Cancer", "Scorpio", "Pisces"],
        "description": "六眼天珠象徵六度波羅蜜（布施、持戒、忍辱、精進、禪定、智慧），能消災解厄、化解煞氣。在藏傳佛教中代表「六字真言」的加持力量。",
        "hd_anchor": "診斷：你面臨困境與災厄，常因無力感而感到絕望。拉扯：想要解脫卻被業力束縛，這種無力讓你在困境中掙扎。建議：六眼天珠能幫你消災解厄，將困境轉化為修煉的機會，讓你在六度波羅蜜中找到解脫的力量，不再因業力而絕望。"
    },
    "七眼天珠": {
        "element": "火",
        "vedic_planet": "Venus",  # 金星 - 圓滿（七珍寶）
        "energy_stars": 4,
        "color": "黑白",
        "energy": "圓滿、成就、七珍寶",
        "suitable_for": ["火不足", "求圓滿"],
        "avoid_if": ["火過多"],
        "zodiac_match": ["Aries", "Leo", "Sagittarius"],
        "description": "七眼天珠象徵七珍寶（金銀琉璃等），能帶來事業圓滿、家庭美滿。在藏傳文化中代表「七覺支」，幫助修行者達到覺悟。",
        "hd_anchor": "診斷：你追求全方位的圓滿，卻常因完美主義而永不滿足。拉扯：想要圓滿卻發現總有缺憾，這種不滿讓你在追求中耗竭。建議：七眼天珠能幫你接納不完美中的圓滿，將完美主義轉化為覺悟的智慧，讓你在追求中依然能感受到當下的美好，不再因永不滿足而痛苦。"
    },
    "八眼天珠": {
        "element": "木",
        "vedic_planet": "Rahu",  # 羅睺 - 八大吉祥
        "energy_stars": 4,
        "color": "黑白",
        "energy": "八吉祥、平安、順遂",
        "suitable_for": ["木不足", "求平安"],
        "avoid_if": ["木過多"],
        "zodiac_match": ["Libra", "Aquarius", "Gemini"],
        "description": "八眼天珠象徵八吉祥（法輪、寶傘、金魚等），能帶來平安順遂、吉祥如意。在藏傳佛教中代表「八正道」，幫助修行者走向正確的人生道路。",
        "hd_anchor": "診斷：你渴望平安順遂，卻常因變動而感到不安。拉扯：想要穩定卻遇到突破與變革，這種衝突讓你在安全與冒險間掙扎。建議：八眼天珠能幫你在變動中找到平安，將突破轉化為吉祥的機會，讓你在八正道中依然能保持順遂，不再因變動而恐懼。"
    },
    "九眼天珠": {
        "element": "金",
        "vedic_planet": "Sun/Ketu",  # 太陽（光芒）+ 計都（靈性）- 跨界最強
        "energy_stars": 5,
        "color": "黑白",
        "energy": "至尊、圓滿、九乘佛法",
        "suitable_for": ["金不足", "求至高成就", "求圓滿"],
        "avoid_if": ["金過多"],
        "zodiac_match": ["Leo", "Scorpio", "Capricorn"],
        "description": "九眼天珠是天珠之王，象徵九乘佛法的圓滿成就，能帶來最高的福報與智慧。在藏傳文化中代表「九宮八卦」的宇宙能量，是最珍貴的天珠。",
        "hd_anchor": "診斷：你追求至高的成就與靈性圓滿，卻常因現實限制而無法企及。拉扯：想要登峰造極卻發現道路艱辛，這種落差讓你在理想與現實間掙扎。建議：九眼天珠能幫你連結宇宙能量，將至高追求轉化為實際的修煉，讓你在九乘佛法中找到圓滿的路徑，不再因遙不可及而放棄。"
    },
    "十眼天珠": {
        "element": "土",
        "vedic_planet": "Saturn",  # 土星 - 十全十美（功德圓滿）
        "energy_stars": 4,
        "color": "黑白",
        "energy": "十全十美、圓滿、成就",
        "suitable_for": ["土不足", "求圓滿", "求成就"],
        "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Leo", "Capricorn"],
        "description": "十眼天珠象徵十全十美、功德圓滿，能幫助達成人生各方面的成就。在藏傳文化中代表「十波羅蜜」的圓滿修行。",
        "hd_anchor": "診斷：你追求十全十美，卻常因完美主義而永不滿足。拉扯：想要圓滿卻發現總有遺憾，這種不完美讓你在追求中痛苦。建議：十眼天珠能幫你接納不完美中的圓滿，將完美主義轉化為功德的累積，讓你在十波羅蜜中找到真正的圓滿，不再因完美主義而自我折磨。"
    },
    
    # 特殊天珠
    "水紋天珠": {
        "element": "水",
        "vedic_planet": "Mercury",  # 水星 - 財富流動
        "energy_stars": 4,
        "color": "黑白",
        "energy": "財富流動、智慧、適應",
        "suitable_for": ["水不足", "求財運", "需要靈活"],
        "avoid_if": ["水過多"],
        "zodiac_match": ["Pisces", "Cancer", "Scorpio"],
        "description": "水紋天珠象徵財富如水般源源不絕，能帶來財運亨通、智慧流動。水紋代表財富的流動性和適應性，幫助財源廣進、生意興隆。",
        "hd_anchor": "診斷：你追求財富流動，卻常因固執而阻礙財源。拉扯：想要靈活卻害怕失控，這種矛盾讓你在流動與固守間掙扎。建議：水紋天珠能幫你在流動中保持智慧，將財富轉化為源源不絕的能量，讓你在適應中依然能掌控方向，不再因固執而阻礙財源。"
    },
    "虎牙天珠": {
        "element": "金",
        "vedic_planet": "Mars",  # 火星 - 勇猛、保護
        "energy_stars": 4,
        "color": "黑白",
        "energy": "勇氣、辟邪、保護",
        "suitable_for": ["金不足", "需要勇氣", "需要保護"],
        "avoid_if": ["金過多"],
        "zodiac_match": ["Aries", "Leo", "Scorpio"],
        "description": "虎牙天珠象徵老虎的勇猛與力量，能增強勇氣、辟邪化煞、保護能量場。虎牙紋路代表強大的守護力量，幫助克服恐懼、戰勝困難。",
        "hd_anchor": "診斷：你面臨挑戰與恐懼，卻常因缺乏勇氣而退縮。拉扯：想要勇敢卻害怕失敗，這種恐懼讓你在挑戰前止步。建議：虎牙天珠能幫你召喚內在的勇猛力量，將恐懼轉化為保護的能量，讓你在面對困難時依然能勇敢前行，不再因恐懼而退縮。"
    },
    "金錢鉤天珠": {
        "element": "金",
        "vedic_planet": "Venus",  # 金星 - 招財、聚財
        "energy_stars": 4,
        "color": "黑白",
        "energy": "招財、聚財、守財",
        "suitable_for": ["金不足", "求財運", "需要聚財"],
        "avoid_if": ["金過多"],
        "zodiac_match": ["Taurus", "Virgo", "Capricorn"],
        "description": "金錢鉤天珠象徵財富的鉤取與聚集，能招財進寶、聚財守財。鉤狀紋路代表將財富鉤進來並牢牢守住，幫助財富累積、生意興隆。",
        "hd_anchor": "診斷：你渴望財富累積，卻常因漏財而無法守住。拉扯：想要聚財卻發現總是留不住，這種挫敗讓你在賺錢與漏財間循環。建議：金錢鉤天珠能幫你將財富牢牢鉤住，將漏財的能量轉化為守財的力量，讓你在累積中依然能穩固根基，不再因漏財而挫敗。"
    },
    "財神天珠": {
        "element": "土",
        "vedic_planet": "Venus",  # 金星 - 財神加持
        "energy_stars": 4,
        "color": "黑白",
        "energy": "財富、豐盛、貴人",
        "suitable_for": ["土不足", "求財運", "求貴人"],
        "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Leo", "Capricorn"],
        "description": "財神天珠象徵財神的加持與庇佑，能帶來財富豐盛、貴人相助。在藏傳文化中代表財神的能量加持，幫助財運亨通、事業成功。",
        "hd_anchor": "診斷：你追求財富與貴人相助，卻常因孤軍奮戰而耗竭。拉扯：想要豐盛卻發現缺乏支持，這種孤獨讓你在追求中疲憊。建議：財神天珠能幫你召喚貴人能量，將孤軍奮戰轉化為財神加持的豐盛，讓你在追求中依然能感受到支持，不再因孤獨而耗竭。"
    },
    "蓮花天珠": {
        "element": "木",
        "vedic_planet": "Jupiter",  # 木星 - 淨化、清淨智慧
        "energy_stars": 4,
        "color": "黑白",
        "energy": "淨化、清淨、智慧",
        "suitable_for": ["木不足", "需要淨化", "求智慧"],
        "avoid_if": ["木過多"],
        "zodiac_match": ["Pisces", "Virgo", "Aquarius"],
        "description": "蓮花天珠象徵出淤泥而不染的清淨智慧，能淨化身心、提升靈性。蓮花在佛教中代表覺悟與清淨，幫助修行者超越世俗煩惱。",
        "hd_anchor": "診斷：你渴望清淨與超越，卻常因世俗煩惱而污染。拉扯：想要出淤泥而不染卻發現難以脫離，這種掙扎讓你在靈性與世俗間拉扯。建議：蓮花天珠能幫你在世俗中保持清淨，將煩惱轉化為智慧的養分，讓你在淤泥中依然能綻放蓮花，不再因世俗而失去靈性。"
    },
    "如意天珠": {
        "element": "中性",
        "vedic_planet": "Moon",  # 月亮 - 心想事成
        "energy_stars": 4,
        "color": "黑白",
        "energy": "心想事成、圓滿、吉祥",
        "suitable_for": ["求願望實現", "求圓滿"],
        "avoid_if": [],
        "zodiac_match": ["Sagittarius", "Leo", "Pisces"],
        "description": "如意天珠象徵心想事成、萬事如意，能幫助願望實現、事事順遂。如意紋路代表吉祥圓滿的能量，幫助心想事成、好運連連。",
        "hd_anchor": "診斷：你渴望願望實現，卻常因現實阻礙而失望。拉扯：想要心想事成卻發現事與願違，這種落差讓你在希望與失望間擺盪。建議：如意天珠能幫你將願望轉化為實際的顯化，讓你在吉祥中依然能保持耐心，不再因事與願違而放棄，而是能真正心想事成。"
    },
    "寶瓶天珠": {
        "element": "水",
        "vedic_planet": "Saturn",  # 土星 - 聚寶盆
        "energy_stars": 4,
        "color": "黑白",
        "energy": "財富聚集、福報、豐盛",
        "suitable_for": ["水不足", "求財運", "求福報"],
        "avoid_if": ["水過多"],
        "zodiac_match": ["Taurus", "Cancer", "Capricorn"],
        "description": "寶瓶天珠象徵聚寶盆，能聚集財富、福報與好運。寶瓶在藏傳文化中代表無盡的寶藏，幫助財富累積、福報增長。",
        "hd_anchor": "診斷：你追求財富聚集與福報累積，卻常因漏洞而無法盛滿。拉扯：想要聚寶卻發現容器有裂縫，這種挫敗讓你在累積與流失間循環。建議：寶瓶天珠能幫你修補能量漏洞，將財富與福報牢牢聚集，讓你的寶瓶不再有裂縫，而是能真正盛滿無盡的寶藏。"
    },
    "長壽天珠": {
        "element": "木",
        "vedic_planet": "Rahu",  # 羅睺 - 生命力、健康
        "energy_stars": 4,
        "color": "黑白",
        "energy": "健康、長壽、生命力",
        "suitable_for": ["木不足", "求健康", "求長壽"],
        "avoid_if": ["木過多"],
        "zodiac_match": ["Taurus", "Cancer", "Virgo"],
        "description": "長壽天珠象徵健康長壽、生命力旺盛，能增強體質、延年益壽。在藏傳文化中代表長壽佛的加持，幫助身體健康、精力充沛。",
        "hd_anchor": "診斷：你渴望健康與長壽，卻常因耗竭而感到虛弱。拉扯：想要生命力旺盛卻發現能量不足，這種虛弱讓你在健康與疾病間掙扎。建議：長壽天珠能幫你補充生命能量，將虛弱轉化為旺盛的生命力，讓你在健康中依然能保持精力，不再因耗竭而虛弱。"
    },
    "菩提天珠": {
        "element": "木",
        "vedic_planet": "Jupiter/Ketu",  # 木星（智慧）+ 計都（覺悟）
        "energy_stars": 4,
        "color": "黑白",
        "energy": "覺悟、智慧、慈悲",
        "suitable_for": ["木不足", "求智慧", "求覺悟"],
        "avoid_if": ["木過多"],
        "zodiac_match": ["Aquarius", "Pisces", "Sagittarius"],
        "description": "菩提天珠象徵覺悟與智慧，能提升靈性覺知、開啟智慧。菩提在佛教中代表覺悟之道，幫助修行者達到心靈的覺醒。",
        "hd_anchor": "診斷：你追求覺悟與智慧，卻常因執著而無法開悟。拉扯：想要覺醒卻發現被無明束縛，這種困惑讓你在追尋中迷失。建議：菩提天珠能幫你切斷執著，將無明轉化為覺悟的智慧，讓你在菩提道上依然能保持慈悲，不再因執著而迷失，而是能真正覺醒。"
    },

    # ========== 新增：天珠圖騰庫（依密宗息增懷誅邏輯）==========

    # --- 火屬性 (誅法/破障) ---
    "法帽天珠": {
        "element": "火", "vedic_planet": "Mars", "energy": "法力加持、消災",
        "energy_stars": 4,
        "color": "黑白", "description": "法帽天珠具有高頻火性能量，能消災解厄，但對火旺者需謹慎。",
        "suitable_for": ["火不足"], "avoid_if": ["火過多"],
        "zodiac_match": ["Aries", "Scorpio"],
        "hd_anchor": "診斷：高頻火性。建議：雖能化解相剋，但仍具熱能，火土過旺期建議優先補水。"
    },
    "金剛杵天珠": {
        "element": "火", "vedic_planet": "Mars", "energy": "破除負能量、無堅不摧",
        "energy_stars": 4,
        "color": "黑白", "description": "金剛杵天珠具有銳利裁斷力，能破除障礙，需配合補水晶石使用。",
        "suitable_for": ["火不足", "需要決斷力"], "avoid_if": ["火過多"],
        "zodiac_match": ["Aries", "Leo"],
        "hd_anchor": "診斷：銳利裁斷力。建議：適合切割厚土淤塞，但需配合白水晶接地，避免燃燒過度。"
    },
    "大鵬鳥天珠": {
        "element": "火", "vedic_planet": "Mars", "energy": "降魔、排除阻礙",
        "energy_stars": 4,
        "color": "黑白", "description": "大鵬鳥天珠具有強勢轉運能量，適合短期突破使用，不宜長期佩戴。",
        "suitable_for": ["防小人", "突破瓶頸"], "avoid_if": ["火過多"],
        "zodiac_match": ["Leo", "Sagittarius"],
        "hd_anchor": "診斷：強勢轉運。建議：對人生洩氣感有短暫衝刺效果，火土過旺者不可長期佩戴。"
    },

    # --- 水屬性 P0優先補丁（旁路協議：不受水星燃燒限制）---
    "寶瓶天珠": {
        "element": "水", "vedic_planet": "Saturn", "energy": "聚財、福報、豐盛",
        "energy_stars": 4,
        "color": "黑白", "description": "寶瓶天珠對應土星，補水同時帶有聚性，土過旺者建議待能量疏通後再佩戴。",
        "suitable_for": ["水不足", "求財"], "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Cancer", "Capricorn"],
        "hd_anchor": "診斷：容器存儲功能。建議：雖然補水，但帶聚性會增加土的黏滯感，建議能量疏通後使用。"
    },

    # --- 木水複合屬性 ---
    "綠度母天珠": {
        "element": "木", "vedic_planet": "Jupiter", "energy": "慈悲、事業滿願、雙補",
        "energy_stars": 4,
        "color": "綠", "description": "綠度母天珠複合木水能量，是對抗土焦的優先選擇，直接修復水不足與木偏低。",
        "suitable_for": ["水不足", "木不足", "需要慈悲能量"], "avoid_if": [],
        "zodiac_match": ["Taurus", "Cancer", "Virgo"],
        "hd_anchor": "診斷：複合式補丁。建議：對抗火土過旺的最優解，同時修復水與木的能量赤字。"
    },

    # --- 木屬性 (懷法/增長) ---
    "藥師珠": {
        "element": "木", "vedic_planet": "Jupiter", "energy": "健康、生機、穩壓",
        "energy_stars": 4,
        "color": "藍綠", "description": "藥師珠具有穩壓功能，適合高壓期佩戴，補充木氣與生命力。",
        "suitable_for": ["木不足", "壓力大", "需要健康能量"], "avoid_if": ["木過多"],
        "zodiac_match": ["Virgo", "Capricorn", "Aquarius"],
        "hd_anchor": "診斷：頻率穩壓器。建議：適合高壓學習期間佩戴左手，穩定心率與思緒。"
    },

    # --- 土屬性（降權組件：土>35%時自動排除）---
    "卍字天珠": {
        "element": "土", "vedic_planet": "Saturn", "energy": "萬德莊嚴、恆久穩定",
        "energy_stars": 4,
        "color": "黑白", "description": "卍字天珠能量極重，土過旺者佩戴會加重沉重感，建議能量平衡後使用。",
        "suitable_for": ["土不足"], "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Leo", "Capricorn"],
        "hd_anchor": "診斷：重量級定錨。建議：土重者會讓你更想躺平，建議能量平衡後再使用。"
    },
    "財神天珠": {
        "element": "土", "vedic_planet": "Venus", "energy": "招財、貴人、豐盛",
        "energy_stars": 4,
        "color": "黑白", "description": "財神天珠招財聚財，土過旺時需先補水引流，再以財神固化成果。",
        "suitable_for": ["土不足", "求財", "求貴人"], "avoid_if": ["土過多"],
        "zodiac_match": ["Taurus", "Leo", "Capricorn"],
        "hd_anchor": "診斷：財富增益。建議：先以藍晶石補水引流，疏通能量後再掛財神固化成果。"
    },

    # --- 數字天珠補全（完整版）---
    "十一眼天珠": {
        "element": "水", "vedic_planet": "Jupiter", "energy": "慈悲、智慧爆發、上師加持",
        "energy_stars": 4,
        "color": "黑白", "description": "十一眼天珠象徵十一面觀音，能帶來智慧爆發與慈悲加持。",
        "suitable_for": ["水不足", "求智慧", "求慈悲"], "avoid_if": ["水過多"],
        "zodiac_match": ["Pisces", "Aquarius", "Sagittarius"],
        "hd_anchor": "診斷：上師智慧加持。建議：補充木性靈性能量，對抗火燥導致的焦慮與急躁。"
    },
    "十二眼天珠": {
        "element": "火", "vedic_planet": "Mercury", "energy": "勇氣、名望、溝通力",
        "energy_stars": 4,
        "color": "黑白", "description": "十二眼天珠象徵十二生肖守護，能帶來勇氣與名望，強化金屬性能量。",
        "suitable_for": ["火不足", "求名望", "求溝通力"], "avoid_if": ["火過多"],
        "zodiac_match": ["Libra", "Gemini", "Aquarius"],
        "hd_anchor": "診斷：名望強化。建議：補充金性能量，強化表達力與決策力，配合白水晶使用效果更佳。"
    },
}
# 五行相生相剋關係
WUXING_RELATIONS = {
    "木": {"生": "火", "剋": "土", "被生": "水", "被剋": "金", "洩": "火"},
    "火": {"生": "土", "剋": "金", "被生": "木", "被剋": "水", "洩": "土"},
    "土": {"生": "金", "剋": "水", "被生": "火", "被剋": "木", "洩": "金"},
    "金": {"生": "水", "剋": "木", "被生": "土", "被剋": "火", "洩": "水"},
    "水": {"生": "木", "剋": "火", "被生": "金", "被剋": "土", "洩": "木"}
}

# 九曜（Navagraha）對應表
NAVAGRAHA_MAPPING = {
    "Sun": ["紅寶石", "紅石榴石", "紅尖晶石", "太陽石", "白兔毛", "閃靈鑽", "銀髮晶", "紅幽靈", "白幽靈", "血石", "一眼天珠"],
    "Moon": ["珍珠", "月光石", "白瑪瑙", "拉利瑪", "硨磲", "白珊瑚", "魚眼石", "天青石", "透石膏", "舒香石", "二眼天珠", "如意天珠"],
    "Mars": ["紅珊瑚", "紅瑪瑙", "紅碧玉", "紅髮晶", "紅兔毛", "紅玉髓", "尖晶石", "龍血石", "南紅瑪瑙", "三眼天珠", "虎牙天珠", "法帽天珠", "金剛杵天珠", "大鵬鳥天珠"],
    "Mercury": ["祖母綠", "橄欖石", "綠幽靈", "綠東陵", "天河石", "葡萄石", "磷灰石", "綠髮晶", "翡翠", "綠松石", "綠玉髓", "綠兔毛", "透輝石", "藍幽靈", "四眼天珠", "水紋天珠", "海藍寶", "青金石", "天河石", "藍玉髓", "藍幽靈", "藍方石"],
    "Jupiter": ["黃寶石", "黃水晶", "黃玉", "琥珀", "蜜蠟", "鈦晶", "金髮晶", "黃兔毛", "紫黃晶", "螢石", "紫幽靈", "六眼天珠", "蓮花天珠", "大鵬鳥天珠", "藥師珠", "綠度母天珠", "十一眼天珠"],
    "Venus": ["鑽石", "白鋯石", "蛋白石", "摩根石", "粉晶", "紅紋石", "草莓晶", "薔薇輝石", "櫻花瑪瑙", "磷鋁石", "磷鐵鋰石", "七眼天珠", "金錢鉤天珠", "財神天珠", "白水晶"],
    "Saturn": ["藍寶石", "青金石", "黑曜石", "紫水晶", "舒俱徠", "堇青石", "黑瑪瑙", "黑尖晶", "藍瑪瑙", "坦桑石", "藍晶石", "五眼天珠", "十眼天珠", "寶瓶天珠", "卍字天珠"],
    "Rahu": ["赫索尼石", "橙色鋯石", "煙晶", "拉長石", "金運石", "黑銀鈦", "黑髮晶", "黑兔毛", "八眼天珠", "長壽天珠"],
    "Ketu": ["貓眼石", "虎眼石", "帶眼瑪瑙", "彼得石", "藍虎眼", "紅虎眼", "藍線石", "蘇打石", "天鐵", "捷克隕石", "超七", "極光23", "斑彩石", "九眼天珠", "菩提天珠"]
}


def get_element_from_bazi(bazi_element: str) -> str:
    """從八字五行字串中提取日主五行"""
    import re
    
    match = re.search(r'[甲乙丙丁戊己庚辛壬癸]([木火土金水])（日主）', bazi_element)
    if match:
        return match.group(1)
    
    match = re.search(r'日主為([木火土金水])', bazi_element)
    if match:
        return match.group(1)
    
    first_line = bazi_element.split('\n')[0] if '\n' in bazi_element else bazi_element
    for element in ["木", "火", "土", "金", "水"]:
        if f"{element}（日主）" in first_line:
            return element
    
    return "土"

def analyze_element_balance(bazi_element: str) -> dict:
    """
    分析五行平衡狀態
    返回：{"main_element": "木", "status": "過多/不足/平衡", "need": "水", "avoid": "木", "excess": "火"}
    """
    main_element = get_element_from_bazi(bazi_element)
    
    result = {
        "main_element": main_element,
        "status": "平衡",
        "need": None,
        "avoid": None,
        "excess": None
    }
    
    for element in ["木", "火", "土", "金", "水"]:
        if f"{element}過旺" in bazi_element or f"{element}過多" in bazi_element:
            result["excess"] = element
            result["status"] = f"{element}過旺"
            relations = WUXING_RELATIONS.get(element, {})
            result["need"] = relations.get("被剋")
            result["avoid"] = element
            break
    
    for element in ["木", "火", "土", "金", "水"]:
        if f"缺{element}" in bazi_element:
            if not result["need"]:
                result["need"] = element
                result["status"] = f"缺{element}"
            break
    
    if result["status"] == "平衡":
        relations = WUXING_RELATIONS.get(main_element, {})
        result["need"] = relations.get("被生")
        result["avoid"] = relations.get("生")
    
    return result