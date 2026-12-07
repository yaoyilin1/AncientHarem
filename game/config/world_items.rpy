# ==============================================================================
# 静态设定模块 ・ 地图地点、19 房间热区、物品/装备/风物/奇物/悬赏/私托文案
# （修改地点描述、房间热区、道具、劳作物资、剧情奇物与每日私托请改此文件）
# ==============================================================================

init -1 python:
    LOCATIONS = [
        {
            "id": "academy",
            "name": _("清风书院"),
            "bg": "#1b3342",
            "hover": "#284d63",
            "thumb": "images/rooms/academy_hall.jpg",
            "rooms": ("academy_hall", "academy_library", "academy_lin_room"),
            "desc": _("讲堂 ・ 藏经阁 ・ 清雪闺房"),
            "map_pos": (0.54, 0.28),
            "map_rect": (691, 65, 691, 464),
            "map_hl": "images/map_pins/hl_academy.png",
            "map_badge": "images/map_pins/badge_academy.png",
        },
        {
            "id": "brothel",
            "name": _("醉红楼"),
            "bg": "#4a1c24",
            "hover": "#732634",
            "thumb": "images/rooms/brothel_hall.jpg",
            "rooms": ("brothel_hall", "brothel_vip", "brothel_liu_room"),
            "desc": _("一楼花厅 ・ 二楼雅间 ・ 如烟闺房"),
            "map_pos": (0.86, 0.71),
            "map_rect": (1421, 540, 480, 475),
            "map_hl": "images/map_pins/hl_brothel.png",
            "map_badge": "images/map_pins/badge_brothel.png",
        },
        {
            "id": "hotspring",
            "name": _("后山温泉"),
            "bg": "#253b2c",
            "hover": "#365941",
            "thumb": "images/rooms/hotspring_pool.jpg",
            "rooms": ("hotspring_pool", "hotspring_herb", "hotspring_villa"),
            "desc": _("灵泉浴池 ・ 后山药坡 ・ 药泉别院"),
            "map_pos": (0.19, 0.30),
            "map_rect": (38, 151, 634, 346),
            "map_hl": "images/map_pins/hl_hotspring.png",
            "map_badge": "images/map_pins/badge_hotspring.png",
        },
        {
            "id": "forest",
            "name": _("烟雨溪林"),
            "bg": "#1f3a2e",
            "hover": "#2f5745",
            "thumb": "images/rooms/forest_stream.jpg",
            "rooms": ("forest_stream", "forest_woods", "forest_hut"),
            "desc": _("烟雨溪畔 ・ 青松林地 ・ 溪林竹舍"),
            "map_pos": (0.86, 0.29),
            "map_rect": (1402, 86, 499, 432),
            "map_hl": "images/map_pins/hl_forest.png",
            "map_badge": "images/map_pins/badge_forest.png",
        },
        {
            "id": "market",
            "name": _("烟雨集市"),
            "bg": "#4a3820",
            "hover": "#6b522f",
            "thumb": "images/rooms/market_street.jpg",
            "rooms": ("market_street", "market_teahouse"),
            "desc": _("集市主街 ・ 茶摊酒肆"),
            "map_pos": (0.52, 0.76),
            "map_rect": (653, 626, 710, 389),
            "map_hl": "images/map_pins/hl_market.png",
            "map_badge": "images/map_pins/badge_market.png",
        },
        {
            "id": "manor",
            "name": _("少侠府邸"),
            "bg": "#362b26",
            "hover": "#52413a",
            "thumb": "images/rooms/manor_hall.jpg",
            "rooms": ("manor_hall", "manor_study", "manor_kitchen", "manor_bedroom", "manor_xiao_room"),
            "desc": _("正厅 ・ 书房 ・ 厨房 ・ 卧室 ・ 小桃闺房"),
            "map_pos": (0.18, 0.67),
            "map_rect": (19, 518, 653, 443),
            "map_hl": "images/map_pins/hl_manor.png",
            "map_badge": "images/map_pins/badge_manor.png",
        },
    ]

    ROOMS = {
        # --- 府邸 5 间 ---
        "manor_hall": {
            "name": _("正厅大厅"),
            "loc_id": "manor",
            "img": "images/rooms/manor_hall.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("open_panel", _("案头卷宗"), _("查看主线进展与人物志"), 0.48, 0.54),
                ("open_bounty", _("悬赏令牌"), _("查看并领取江湖悬赏与今日佳人任务"), 0.24, 0.50),
                ("morning_run", _("庭院晨跑"), _("每日限1次：交替节奏晨跑吐纳（体力-4，锻体+SP）"), 0.74, 0.56),
            ],
        },
        "manor_study": {
            "name": _("书房客房"),
            "loc_id": "manor",
            "img": "images/rooms/manor_study.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("open_skills", _("书案研习"), _("消耗阅历 SP 研习技艺"), 0.28, 0.54),
                ("study_notes", _("案头温书"), _("翻阅笔记（体力-3，专升才情）"), 0.68, 0.56),
            ],
        },
        "manor_kitchen": {
            "name": _("厨房灶间"),
            "loc_id": "manor",
            "img": "images/rooms/manor_kitchen.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("cook_fish", _("灶台烹鱼"), _("用1条4星以上佳鱼熬汤（体力+50、精力+25）"), 0.48, 0.54),
                ("kitchen_tea", _("煮壶热茶"), _("每日限1次：免费喝热茶回体力+12"), 0.72, 0.58),
            ],
        },
        "manor_bedroom": {
            "name": _("少侠卧室"),
            "loc_id": "manor",
            "img": "images/rooms/manor_bedroom.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("rest_bed", _("卧榻安寝"), _("夜晚直接就寝日结SP；白日小憩进下时段"), 0.68, 0.56),
                ("open_inventory", _("随身行囊"), _("整理与服用补给、查看礼物"), 0.28, 0.56),
            ],
        },
        "manor_xiao_room": {
            "name": _("小桃闺房"),
            "loc_id": "manor",
            "img": "images/rooms/manor_xiao_room.jpg",
            "boudoir_owner": "xiao",
            "hotspots": [
                ("xiao_mirror", _("桃木梳妆台"), _("欣赏小桃珍藏的发带与桂花香囊"), 0.28, 0.58),
            ],
        },
        # --- 清风书院 3 间 ---
        "academy_hall": {
            "name": _("讲堂正殿"),
            "loc_id": "academy",
            "img": "images/rooms/academy_hall.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("study", _("古籍书案"), _("研读经史典籍（体力-4，专升才情）"), 0.34, 0.58),
            ],
        },
        "academy_library": {
            "name": _("藏经阁"),
            "loc_id": "academy",
            "img": "images/rooms/academy_library.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("study", _("珍本古卷"), _("查考前朝经史（体力-4，专升才情）"), 0.50, 0.56),
            ],
        },
        "academy_lin_room": {
            "name": _("清雪闺房"),
            "loc_id": "academy",
            "img": "images/rooms/academy_lin_room.jpg",
            "boudoir_owner": "lin",
            "hotspots": [
                ("lin_guzheng", _("桐木古筝"), _("轻抚苏清雪案前古筝，静心凝神"), 0.30, 0.58),
            ],
        },
        # --- 醉红楼 3 间 ---
        "brothel_hall": {
            "name": _("一楼花厅"),
            "loc_id": "brothel",
            "img": "images/rooms/brothel_hall.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("brothel_net", _("商旅信匣"), _("代商贾传信周旋（体力-4，专升声望）"), 0.30, 0.58),
            ],
        },
        "brothel_vip": {
            "name": _("二楼雅间"),
            "loc_id": "brothel",
            "img": "images/rooms/brothel_vip.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("brothel_song", _("玉阶琵琶台"), _("夜晚点曲共饮（高额柳如烟好感）"), 0.64, 0.56),
            ],
        },
        "brothel_liu_room": {
            "name": _("如烟闺房"),
            "loc_id": "brothel",
            "img": "images/rooms/brothel_liu_room.jpg",
            "boudoir_owner": "liu",
            "hotspots": [
                ("liu_mirror", _("描金梳妆镜"), _("端详绣楼胭脂盒与流光翡翠簪"), 0.30, 0.56),
            ],
        },
        # --- 后山温泉 3 间 ---
        "hotspring_pool": {
            "name": _("灵泉浴池"),
            "loc_id": "hotspring",
            "img": "images/rooms/hotspring_pool.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("take_bath", _("温热泉池"), _("每日限1次：入池泡温泉解乏回体力"), 0.48, 0.60),
            ],
        },
        "hotspring_herb": {
            "name": _("后山药坡"),
            "loc_id": "hotspring",
            "img": "images/rooms/hotspring_herb.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("gather_herb", _("山野药丛"), _("采药术：采摘1~5星草药入囊卖银（体力-2）"), 0.44, 0.60),
            ],
        },
        "hotspring_villa": {
            "name": _("药泉别院・野外"),
            "loc_id": "hotspring",
            "img": "images/rooms/hotspring_villa.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("villa_bath", _("室内药泉"), _("每日限1次：灵泉药浴免费回精力+10"), 0.30, 0.58),
            ],
        },
        # --- 烟雨溪林 3 间 ---
        "forest_stream": {
            "name": _("烟雨溪畔"),
            "loc_id": "forest",
            "img": "images/rooms/forest_stream.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("fish", _("临水钓点"), _("垂钓术：耗鱼饵钓1~5星鱼获入囊卖银（体力-2）"), 0.42, 0.62),
            ],
        },
        "forest_woods": {
            "name": _("青松林地"),
            "loc_id": "forest",
            "img": "images/rooms/forest_woods.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("woodcut", _("老松柴堆"), _("伐木术：砍1~5星木料+永久锻体（体力-3）"), 0.30, 0.58),
                ("forage", _("林间药菌"), _("采药术：寻采1~5星林间草药山珍（体力-2）"), 0.68, 0.60),
            ],
        },
        "forest_hut": {
            "name": _("溪林竹舍・野外"),
            "loc_id": "forest",
            "img": "images/rooms/forest_hut.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("hut_wine", _("竹案酒坛"), _("野外竹舍小酌，体悟侠女剑意"), 0.30, 0.58),
                ("catch_bugs", _("林间捕萤"), _("耗捕虫网动态捕萤，青萤与金萤王可入囊卖银（体力-2）"), 0.68, 0.56),
            ],
        },
        # --- 烟雨集市 2 间 ---
        "market_street": {
            "name": _("集市主街"),
            "loc_id": "market",
            "img": "images/rooms/market_street.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("open_market", _("货郎杂货摊"), _("采购补给、礼物、特惠与永久装备"), 0.32, 0.56),
                ("market_help", _("街坊告示牌"), _("维持集市秩序（体力-3，专升声望）"), 0.72, 0.54),
            ],
        },
        "market_teahouse": {
            "name": _("茶摊酒肆"),
            "loc_id": "market",
            "img": "images/rooms/market_teahouse.jpg",
            "boudoir_owner": None,
            "hotspots": [
                ("open_bounty", _("茶肆悬赏榜"), _("查看烟雨悬赏榜与江湖风声"), 0.30, 0.56),
            ],
        },
    }

    ITEM_ORDER = (
        "bait",
        "bug_net",
        "guihua_cake",
        "biluochun",
        "ginseng_soup",
        "ink_scroll",
        "jade_hairpin",
        "sugar_figure",
    )

    ITEMS = {
        "bait": {
            "name": _("垂钓鱼饵"),
            "price": 2,
            "shop": True,
            "kind": "material",
            "stamina": 0,
            "energy": 0,
            "fav_chars": (),
            "fav_trust": 0,
            "fav_aff": 0,
            "base_trust": 0,
            "base_aff": 0,
            "desc": _("烟雨溪畔垂钓必备耗材，每次钓鱼消耗 1 份。"),
        },
        "bug_net": {
            "name": _("竹柄捕虫网"),
            "price": 8,
            "shop": True,
            "kind": "material",
            "stamina": 0,
            "energy": 0,
            "fav_chars": (),
            "fav_trust": 0,
            "fav_aff": 0,
            "base_trust": 0,
            "base_aff": 0,
            "desc": _("竹林捕萤必备耗材，每次捕萤消耗 1 把；捕得青萤与鎏金萤王可至集市卖银。"),
        },
        "guihua_cake": {
            "name": _("桂花糕"),
            "price": 15,
            "shop": True,
            "kind": "both",
            "stamina": 30,
            "energy": 0,
            "fav_chars": ("xiao", "lu"),
            "fav_trust": 7,
            "fav_aff": 4,
            "base_trust": 3,
            "base_aff": 1,
            "desc": _("香甜软糯。自用体力+30；赠予小桃、陆晚晴颇增信任。"),
        },
        "biluochun": {
            "name": _("明前碧螺春"),
            "price": 25,
            "shop": True,
            "kind": "both",
            "stamina": 0,
            "energy": 25,
            "fav_chars": ("lin", "shen"),
            "fav_trust": 7,
            "fav_aff": 4,
            "base_trust": 3,
            "base_aff": 1,
            "desc": _("清香提神。自用精力+25；赠予苏清雪、沈听雨颇合心意。"),
        },
        "ginseng_soup": {
            "name": _("温补参汤"),
            "price": 45,
            "shop": True,
            "kind": "consumable",
            "stamina": 45,
            "energy": 20,
            "fav_chars": (),
            "fav_trust": 0,
            "fav_aff": 0,
            "base_trust": 0,
            "base_aff": 0,
            "desc": _("药膳滋补。自用体力+45、精力+20（仅可自用）。"),
        },
        "ink_scroll": {
            "name": _("名家字帖"),
            "price": 35,
            "shop": True,
            "kind": "gift",
            "stamina": 0,
            "energy": 0,
            "fav_chars": ("lin", "lu"),
            "fav_trust": 11,
            "fav_aff": 6,
            "base_trust": 4,
            "base_aff": 2,
            "desc": _("墨韵风雅的孤本摹帖。苏清雪、陆晚晴最爱（主增信任）。"),
        },
        "jade_hairpin": {
            "name": _("翡翠步摇"),
            "price": 45,
            "shop": True,
            "kind": "gift",
            "stamina": 0,
            "energy": 0,
            "fav_chars": ("liu", "shen"),
            "fav_trust": 11,
            "fav_aff": 6,
            "base_trust": 4,
            "base_aff": 2,
            "desc": _("流光溢彩的玲珑发簪。柳如烟、沈听雨最爱（主增信任）。"),
        },
        "sugar_figure": {
            "name": _("糖人绢花"),
            "price": 22,
            "shop": True,
            "kind": "gift",
            "stamina": 0,
            "energy": 0,
            "fav_chars": ("xiao", "gu"),
            "fav_trust": 10,
            "fav_aff": 5,
            "base_trust": 4,
            "base_aff": 2,
            "desc": _("精致讨喜的集市小玩意。小桃、顾清霜暗喜（主增信任）。"),
        },
    }

    # --- 1~5 星劳作物资表（基础售价：1星=1两，2星=4两，3星=8两，4星=14两，5星=20两） ---
    GOODS_ORDER = (
        "fish_1", "fish_2", "fish_3", "fish_4", "fish_5",
        "wood_1", "wood_2", "wood_3", "wood_4", "wood_5",
        "herb_1", "herb_2", "herb_3", "herb_4", "herb_5",
        "bug_firefly", "bug_gold",
    )

    GOODS = {
        "fish_1": {"name": _("小杂鱼"),     "kind": "fish", "stars": 1, "price": 1,  "desc": _("溪边常见的小鱼苗，聊胜于无。")},
        "fish_2": {"name": _("溪青鱼"),     "kind": "fish", "stars": 2, "price": 4,  "desc": _("肉质紧实的青鱼，镇中酒楼常收。")},
        "fish_3": {"name": _("银鳞草鱼"),   "kind": "fish", "stars": 3, "price": 8,  "desc": _("银鳞闪亮的大草鱼，可用于酒楼收鱼悬赏。")},
        "fish_4": {"name": _("烟雨桂鱼"),   "kind": "fish", "stars": 4, "price": 14, "desc": _("肉嫩味鲜的名品桂鱼，可高价出售或厨房炖汤。")},
        "fish_5": {"name": _("金鳞锦鲤"),   "kind": "fish", "stars": 5, "price": 20, "desc": _("极为罕见的五彩锦鲤，富商争相高价收购！")},

        "wood_1": {"name": _("枯树枝"),     "kind": "wood", "stars": 1, "price": 1,  "desc": _("林间零散枯枝，仅能引火。")},
        "wood_2": {"name": _("松木柴"),     "kind": "wood", "stars": 2, "price": 4,  "desc": _("耐烧干松柴，柴行常规收购。")},
        "wood_3": {"name": _("青冈硬柴"),   "kind": "wood", "stars": 3, "price": 8,  "desc": _("紧实耐燃的上等硬木柴。")},
        "wood_4": {"name": _("沉香老木"),   "kind": "wood", "stars": 4, "price": 14, "desc": _("隐隐散发幽香的百年老木料。")},
        "wood_5": {"name": _("雷击金丝楠"), "kind": "wood", "stars": 5, "price": 20, "desc": _("珍奇绝世的楠木佳材，木坊重金难求！")},

        "herb_1": {"name": _("车前草"),     "kind": "herb", "stars": 1, "price": 1,  "desc": _("山坡随处可见的寻常野草药。")},
        "herb_2": {"name": _("山当归"),     "kind": "herb", "stars": 2, "price": 4,  "desc": _("药铺日常所需的活血山药。")},
        "herb_3": {"name": _("川贝母"),     "kind": "herb", "stars": 3, "price": 8,  "desc": _("润肺止咳的精品草药。")},
        "herb_4": {"name": _("野生何首乌"), "kind": "herb", "stars": 4, "price": 14, "desc": _("年岁颇深的滋补老药，药铺高价收购。")},
        "herb_5": {"name": _("百年雪莲"),   "kind": "herb", "stars": 5, "price": 20, "desc": _("灵气盎然的绝世灵药，价值连城！")},

        "bug_firefly": {"name": _("青尾灵萤"), "kind": "bug", "stars": 1, "price": 2,  "desc": _("竹林夜露孕育的发光灵萤，富户闺阁常购入作夜灯观赏。")},
        "bug_gold":    {"name": _("鎏金萤王"), "kind": "bug", "stars": 3, "price": 6, "desc": _("难得一见的鎏金萤王，流光璀璨，集市货郎常以优价收购！")},
    }

    GEAR_ORDER = (
        "bamboo_rod",
        "steel_axe",
        "duanxi_inkstone",
        "jade_pendant",
    )

    GEARS = {
        "bamboo_rod": {
            "name": _("紫竹钓竿"),
            "price": 150,
            "desc": _("【永久装备】垂钓判定区 +8%，高星鱼爆率提升，鱼获卖价 +25%。"),
        },
        "steel_axe": {
            "name": _("精钢利斧"),
            "price": 160,
            "desc": _("【永久装备】高星木料爆率提升，木料卖价 +25%，每砍 2 次即涨体力上限。"),
        },
        "duanxi_inkstone": {
            "name": _("端溪砚台"),
            "price": 200,
            "desc": _("【永久装备】书院研读才情收益额外 +30%。"),
        },
        "jade_pendant": {
            "name": _("玲珑香佩"),
            "price": 240,
            "desc": _("【永久装备】全员闲聊好感与赠礼信任收益额外 +15%。"),
        },
    }

    BOUNTY_ORDER = (
        "b_fish",
        "b_wood",
        "b_talent",
        "b_rep",
        "b_knights",
        "b_clues",
    )

    BOUNTIES = {
        "b_fish": {
            "name": _("酒楼收鱼令"),
            "desc": _("向镇中酒楼交付 2 条【3 星及以上鱼获】（需先将垂钓术升至 Lv.2 以上）。"),
            "silver": 65,
            "sp": 10,
        },
        "b_wood": {
            "name": _("柴行冬储单"),
            "desc": _("累计在烟雨溪林砍柴达到 6 次。"),
            "silver": 60,
            "sp": 10,
        },
        "b_talent": {
            "name": _("书院文会榜"),
            "desc": _("自身才情达到 90 以上。"),
            "silver": 55,
            "sp": 12,
        },
        "b_rep": {
            "name": _("烟雨侠名录"),
            "desc": _("自身声望达到 90 以上。"),
            "silver": 55,
            "sp": 12,
        },
        "b_knights": {
            "name": _("广结江湖女侠"),
            "desc": _("顾清霜、沈听雨、陆晚晴均完成 20 阶梯突破。"),
            "silver": 80,
            "sp": 15,
        },
        "b_clues": {
            "name": _("旧宅三证悬赏"),
            "desc": _("集齐书院、红楼、旧宅全部 3 份核心实证。"),
            "silver": 100,
            "sp": 20,
        },
    }


    KEY_STORY_ORDER = (
        "seal_doc",
        "half_key",
        "broken_blade",
        "jade_dew",
        "su_scroll",
        "ledger_tag",
        "wax_order",
        "full_key",
    )

    KEY_ADULT_ORDER = (
        "spring_balm",
        "love_knot",
        "orchid_incense",
    )

    KEY_ITEM_ORDER = KEY_STORY_ORDER + KEY_ADULT_ORDER

    KEY_ITEMS = {
        "seal_doc": {
            "kind": "story",
            "name": _("旧宅封条文书"),
            "owner": _("少侠 ・ 小桃"),
            "source": _("第 1 日初入烟雨镇自动持有"),
            "desc": _("府衙盖印的旧宅启封契约，约定第三十日当众开启玄铁遗匣。"),
        },
        "half_key": {
            "kind": "story",
            "name": _("半枚玄铜旧钥"),
            "owner": _("小桃"),
            "source": _("第 3 日夜【旧宅异响】剧情获得"),
            "desc": _("小桃幼时藏起的遗匣上半截钥匙，断口严密，指向后山旧宅密道。"),
        },
        "broken_blade": {
            "kind": "story",
            "name": _("玄衣断刃残片"),
            "owner": _("顾清霜"),
            "source": _("主线第 1 章【溪林寒刃】缴获"),
            "desc": _("刻有京城玄衣卫暗纹的淬毒残刃，串联三年前断刀惨案与现世杀机。"),
        },
        "jade_dew": {
            "kind": "story",
            "name": _("显影碧玉药露"),
            "owner": _("陆晚晴"),
            "source": _("主线第 2 章【后山炼露】交 2 星草药合炼"),
            "desc": _("既可令前朝无色密墨显形，又是解除遗匣药毒锁的唯一解药。"),
        },
        "su_scroll": {
            "kind": "story",
            "name": _("苏氏朱印密卷"),
            "owner": _("苏清雪"),
            "source": _("主线第 3 章【书院密墨】显影破译"),
            "desc": _("公堂核心铁证之一：坐实权臣爪牙七年前构陷苏家的官印落款。"),
        },
        "ledger_tag": {
            "kind": "story",
            "name": _("醉红楼密账玉签"),
            "owner": _("柳如烟"),
            "source": _("主线第 4 章【红楼密账】智退恶商获赠"),
            "desc": _("公堂核心铁证之二：记录权贵洗银流水与柳如烟脱籍真契编号。"),
        },
        "wax_order": {
            "kind": "story",
            "name": _("青衣楼蜡丸密令"),
            "owner": _("沈听雨"),
            "source": _("主线第 5 章【青衣截报】截鸽夺得"),
            "desc": _("截获的投毒封镇密令，可于第 21 日烟雨救疫危机中提前破局！"),
        },
        "full_key": {
            "kind": "story",
            "name": _("完整玄铜遗匣钥"),
            "owner": _("顾清霜 ・ 小桃"),
            "source": _("主线第 6 章【秘道夺钥】双钥合璧"),
            "desc": _("两半玄铜钥严丝合缝嵌合而成，第三十日公堂无损开匣必备奇物！"),
        },
        "spring_balm": {
            "kind": "adult",
            "name": _("灵泉玉髓膏"),
            "owner": _("陆晚晴 ・ 顾清霜"),
            "source": _("主线第 2 章【后山炼露】副产获赠"),
            "desc": _("【风月奇物】深度互动【秘术推拿】兴致暴击 +20%；解锁【灵泉双影】风月双美版！"),
        },
        "love_knot": {
            "kind": "adult",
            "name": _("合欢同心结"),
            "owner": _("小桃 ・ 苏清雪"),
            "source": _("第 15 日夜【烟雨灯会】小桃亲编赠予"),
            "desc": _("【风月奇物】深度互动【合欢同步】阈值降至 75/75；解锁【书院药香】风月双美版与第 29 夜多美温存！"),
        },
        "orchid_incense": {
            "kind": "adult",
            "name": _("兰麝迷情香"),
            "owner": _("柳如烟 ・ 沈听雨"),
            "source": _("主线第 4 章【红楼密账】柳如烟私赠"),
            "desc": _("【风月奇物】深度互动初始心防永久 -15；解锁【红楼夜酌】风月双美版！"),
        },
    }

    CODEX_GROUPS = (
        ("codex_fish", _("烟雨名鱼录"), "fish", _("集齐 5 种星级鱼获：立即 +10 SP，垂钓小游戏判定区永久再 +4%"), 10, 0),
        ("codex_wood", _("青松珍木志"), "wood", _("集齐 5 种星级木料：立即 +10 SP，永久体力上限 +10"), 10, 0),
        ("codex_herb", _("灵山百草谱"), "herb", _("集齐 5 种星级草药：立即 +10 SP，永久精力上限 +10"), 10, 0),
        ("codex_all", _("烟雨博物宗师"), "all", _("集齐全部 15 种风物：立即 +25 SP、赏银 +60 两！"), 25, 60),
    )

    DAILY_COMMISSION_TEMPLATES = (
        {"char_id": "xiao", "kind": "fish", "min_star": 2, "title": _("鲜鱼煨汤"), "desc": _("小桃想在厨房煨一锅鲜鱼汤，急寻任意 2 星以上鲜鱼 ×1。")},
        {"char_id": "lu",   "kind": "herb", "min_star": 2, "title": _("安神清露"), "desc": _("陆晚晴正在配制安神药露，急寻任意 2 星以上灵草 ×1。")},
        {"char_id": "gu",   "kind": "wood", "min_star": 2, "title": _("重修刀鞘"), "desc": _("顾清霜的断刀鞘口微损，急寻任意 2 星以上良木 ×1。")},
        {"char_id": "lin",  "kind": "wood", "min_star": 2, "title": _("青木书镇"), "desc": _("苏清雪案头缺一枚压纸木镇，急寻任意 2 星以上珍木 ×1。")},
        {"char_id": "liu",  "kind": "herb", "min_star": 2, "title": _("闺阁熏香"), "desc": _("柳如烟欲制一味清幽兰香，急寻任意 2 星以上奇药 ×1。")},
        {"char_id": "shen", "kind": "fish", "min_star": 2, "title": _("夜酌佐酒"), "desc": _("沈听雨嘴馋烤溪鱼下酒，急寻任意 2 星以上鲜鱼 ×1。")},
    )

    # --- 六位佳人每日任务池（每人每天随机刷新：专属小游戏 OR 物品筹集） ---
    DAILY_CHAR_TASKS = {
        "lin": {
            "minigame": {
                "mode": "minigame",
                "title": _("书院算筹 ・ 考较问答"),
                "desc": _("陪苏清雪限时核算书院账册算题与诗文考较（4 题快答）。"),
                "label": "daily_mg_lin_math",
                "stamina": 6,
                "aff": 6,
                "trust": 4,
                "sp": 4,
                "silver": 0,
            },
            "item": {
                "mode": "item",
                "title": _("青木书镇 ・ 代寻良木"),
                "desc": _("苏清雪案头缺压纸木镇，需交付任意 2 星以上木料 ×1。"),
                "kind": "wood",
                "min_star": 2,
                "stamina": 4,
                "aff": 5,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
        "liu": {
            "minigame": {
                "mode": "minigame",
                "title": _("红楼拍花牌 ・ 花魁博戏"),
                "desc": _("与柳如烟来一场三局两胜的古风花牌克制与蓄力拍翻对决！"),
                "label": "daily_mg_liu_card",
                "stamina": 6,
                "aff": 6,
                "trust": 4,
                "sp": 4,
                "silver": 10,
            },
            "item": {
                "mode": "item",
                "title": _("闺阁熏香 ・ 代寻奇草"),
                "desc": _("柳如烟欲调一味清幽兰香，需交付任意 2 星以上草药 ×1。"),
                "kind": "herb",
                "min_star": 2,
                "stamina": 4,
                "aff": 5,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
        "xiao": {
            "minigame": {
                "mode": "minigame",
                "title": _("灶间刷碗 ・ 府邸家务"),
                "desc": _("帮小桃切双工具去油漂洗 5 只碗碟，并随时按空格防手滑摔碗！"),
                "label": "daily_mg_xiao_dishes",
                "stamina": 6,
                "aff": 7,
                "trust": 5,
                "sp": 4,
                "silver": 0,
            },
            "item": {
                "mode": "item",
                "title": _("鲜鱼煨汤 ・ 代寻溪鱼"),
                "desc": _("小桃想在厨房煨一锅鲜鱼汤，需交付任意 2 星以上鲜鱼 ×1。"),
                "kind": "fish",
                "min_star": 2,
                "stamina": 4,
                "aff": 6,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
        "gu": {
            "minigame": {
                "mode": "minigame",
                "title": _("溪畔练体 ・ 断刀呼吸"),
                "desc": _("随顾清霜交替节奏步法与吐纳练功，稳住气息直至满格！"),
                "label": "daily_mg_gu_train",
                "stamina": 6,
                "aff": 6,
                "trust": 5,
                "sp": 4,
                "silver": 0,
            },
            "item": {
                "mode": "item",
                "title": _("重修刀鞘 ・ 代寻硬木"),
                "desc": _("顾清霜的断刀鞘口微损，需交付任意 2 星以上木料 ×1。"),
                "kind": "wood",
                "min_star": 2,
                "stamina": 4,
                "aff": 5,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
        "shen": {
            "minigame": {
                "mode": "minigame",
                "title": _("竹林捕萤 ・ 捉虫特训"),
                "desc": _("与沈听雨练眼力手速：盯准林间萤火与金甲虫落稳的一瞬迅速扑网！"),
                "label": "daily_mg_shen_bugs",
                "stamina": 6,
                "aff": 6,
                "trust": 5,
                "sp": 4,
                "silver": 8,
            },
            "item": {
                "mode": "item",
                "title": _("夜酌佐酒 ・ 代寻鲜鱼"),
                "desc": _("沈听雨嘴馋烤溪鱼下酒，需交付任意 2 星以上鲜鱼 ×1。"),
                "kind": "fish",
                "min_star": 2,
                "stamina": 4,
                "aff": 5,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
        "lu": {
            "minigame": {
                "mode": "minigame",
                "title": _("药庐辨草 ・ 翻牌配伍"),
                "desc": _("协助陆晚晴在药匣中凭记忆翻出 6 对成对灵草完成配药！"),
                "label": "daily_mg_lu_herbs",
                "stamina": 6,
                "aff": 6,
                "trust": 5,
                "sp": 4,
                "silver": 0,
            },
            "item": {
                "mode": "item",
                "title": _("安神清露 ・ 代寻灵草"),
                "desc": _("陆晚晴正在配制安神药露，需交付任意 2 星以上草药 ×1。"),
                "kind": "herb",
                "min_star": 2,
                "stamina": 4,
                "aff": 5,
                "trust": 6,
                "sp": 4,
                "silver": 15,
            },
        },
    }

