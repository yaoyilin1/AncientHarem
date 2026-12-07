# ==============================================================================
# 静态设定模块 ・ 技艺技能树、四阶亲密姿态、双美奇遇、线索、回想室与结局名录
# （修改传统技艺、风月秘术、姿态描述、线索文案与结局标题请改此文件）
# ==============================================================================

init -1 python:
    MEMORY_ORDER = (
        ("adult_lin", _("苏清雪 ・ 书院沉香夜话"), "adult_scene_lin", True),
        ("adult_liu", _("柳如烟 ・ 红烛罗帐春宵"), "adult_scene_liu", True),
        ("adult_xiao", _("小桃 ・ 细雨暖灯相依"), "adult_scene_xiao", True),
        ("adult_gu", _("顾清霜 ・ 竹舍寒刃破冰"), "adult_scene_gu", True),
        ("adult_shen", _("沈听雨 ・ 青衣密阁夜语"), "adult_scene_shen", True),
        ("adult_lu", _("陆晚晴 ・ 灵泉暖雾诊心"), "adult_scene_lu", True),
        ("fest_lantern", _("第十五日夜 ・ 烟雨灯会"), "evt_fest_lantern_replay", False),
        ("fest_moon", _("第二十五日夜 ・ 府邸赏月宴"), "evt_fest_moon", False),
        ("main_4", _("主线第四章 ・ 月夜府邸破伏击"), "evt_main_4_replay", False),
        ("duo_lin_lu", _("双美同场 ・ 书院药香（苏清雪 × 陆晚晴）"), "evt_duo_lin_lu", False),
        ("duo_liu_shen", _("双美同场 ・ 红楼夜酌（柳如烟 × 沈听雨）"), "evt_duo_liu_shen", False),
        ("duo_xiao_gu", _("双美同场 ・ 灵泉双影（小桃 × 顾清霜）"), "evt_duo_xiao_gu", False),
        ("main_8_night", _("第二十九日夜 ・ 黎明誓约终夜温存"), "evt_main_8_replay", True),
    )


    DUO_EVENTS = {
        "duo_lin_lu": {
            "id": "duo_lin_lu",
            "title": _("书院药香 ・ 清雪与晚晴"),
            "chars": ("lin", "lu"),
            "loc_id": "academy",
            "rooms": ("academy_library", "academy_lin_room"),
            "need_aff": 60,
            "need_night": False,
            "label": "evt_duo_lin_lu",
            "desc": _("苏清雪与陆晚晴好感均 >= 60，在【清风书院】藏经阁或闺房触发双美同场夜话！"),
        },
        "duo_liu_shen": {
            "id": "duo_liu_shen",
            "title": _("红楼夜酌 ・ 如烟与听雨"),
            "chars": ("liu", "shen"),
            "loc_id": "brothel",
            "rooms": ("brothel_vip", "brothel_liu_room"),
            "need_aff": 60,
            "need_night": True,
            "label": "evt_duo_liu_shen",
            "desc": _("柳如烟与沈听雨好感均 >= 60，夜晚在【醉红楼】雅间或闺房触发双美合谋对酌！"),
        },
        "duo_xiao_gu": {
            "id": "duo_xiao_gu",
            "title": _("灵泉双影 ・ 小桃与清霜"),
            "chars": ("xiao", "gu"),
            "loc_id": "hotspring",
            "rooms": ("hotspring_pool", "hotspring_villa"),
            "need_aff": 60,
            "need_night": False,
            "label": "evt_duo_xiao_gu",
            "desc": _("小桃与顾清霜好感均 >= 60，在【后山温泉】灵泉浴池或别院触发双美共浴奇遇！"),
        },
    }

    ENDING_META = (
        ("harem", _("大圆满真结局 ・ 齐人之福 ・ 红颜侠影共烟雨")),
        ("lin", _("苏清雪真结局 ・ 清风明月伴君行")),
        ("liu", _("柳如烟真结局 ・ 烟雨画舫共白头")),
        ("xiao", _("小桃真结局 ・ 桃夭岁岁长相依")),
        ("knights", _("特别结局 ・ 快意江湖 ・ 侠影同行")),
        ("normal", _("普通结局 ・ 烟雨归客")),
    )

    TRADITIONAL_SKILL_ORDER = (
        "fishing",
        "woodcutting",
        "herbalism",
        "stamina_up",
        "energy_up",
        "spring_master",
        "insight",
        "eloquence",
        "bargain",
        "scholar",
        "network",
    )

    POSE_ORDER = (
        "pose_basic",
        "pose_curtain",
        "pose_screen",
        "pose_spring",
    )

    POSES = {
        "pose_basic": {
            "name": _("灯下相偎"),
            "skill_id": None,
            "min_cap": 40,
            "int_bonus": 0,
            "sp_bonus": 0,
            "desc": _("【第一阶 ・ 初萌春心】突破 20 锁即可选用！暖灯轻摇、相拥低语，解锁 CG-1 槽位。"),
            "mood_text": _("暖灯摇曳，二人并肩相偎，轻声细语间心意悄然交融。"),
        },
        "pose_curtain": {
            "name": _("罗帐缠绵"),
            "skill_id": "pose_curtain",
            "min_cap": 60,
            "int_bonus": 4,
            "sp_bonus": 0,
            "desc": _("【第二阶 ・ 暗室生香】需突破 40 锁并习得秘姿【罗帐缠绵】，解锁 CG-2 槽位（亲密 +4）。"),
            "mood_text": _("罗帐轻垂、暗香浮动，衣袂交叠间尽是难舍难分的温柔缠绵。"),
        },
        "pose_screen": {
            "name": _("屏风映月"),
            "skill_id": "pose_screen",
            "min_cap": 80,
            "int_bonus": 7,
            "sp_bonus": 2,
            "desc": _("【第三阶 ・ 情难自禁】需突破 60 锁并习得秘姿【屏风映月】，解锁 CG-3 槽位（亲密 +7，SP +2）。"),
            "mood_text": _("银辉透窗映落屏风，两道倩影相依相融，如诗如画、余韵绵长。"),
        },
        "pose_spring": {
            "name": _("鸳鸯灵泉"),
            "skill_id": "pose_spring",
            "min_cap": 80,
            "int_bonus": 10,
            "sp_bonus": 4,
            "desc": _("【第三阶 ・ 秘传极境】需突破 60 锁并习得秘姿【鸳鸯灵泉】，解锁 CG-4 槽位（亲密 +10，SP +4）。"),
            "mood_text": _("温润水雾氤氲缭绕，十指紧扣、灵犀相通，共度此生难忘的绝美良宵。"),
        },
    }

    ADULT_SKILL_ORDER = (
        "charm",
        "whisper",
        "touch_art",
        "stealth_art",
        "night_bliss",
        "pose_curtain",
        "pose_screen",
        "pose_spring",
    )

    SKILL_ORDER = TRADITIONAL_SKILL_ORDER + ADULT_SKILL_ORDER

    SKILLS = {
        # --- 传统技艺：三大武侠劳作技（初始 Lv.1，决定 1-2 / 2-3 / 4-5 星产出） ---
        "fishing": {
            "category": _("劳作"),
            "name": _("垂钓术"),
            "max_lv": 3,
            "costs": (0, 16, 34),
            "desc": _("Lv.1 钓 1~2 星鱼；Lv.2 钓 2~3 星鱼；Lv.3 钓 4~5 星极品鱼（20两锦鲤）！"),
            "adult_only": False,
        },
        "woodcutting": {
            "category": _("劳作"),
            "name": _("伐木术"),
            "max_lv": 3,
            "costs": (0, 16, 34),
            "desc": _("Lv.1 砍 1~2 星木；Lv.2 砍 2~3 星木；Lv.3 砍 4~5 星珍稀老木（20两金丝楠）！"),
            "adult_only": False,
        },
        "herbalism": {
            "category": _("劳作"),
            "name": _("采药术"),
            "max_lv": 3,
            "costs": (0, 16, 34),
            "desc": _("Lv.1 采 1~2 星药；Lv.2 采 2~3 星药；Lv.3 采 4~5 星绝世灵药（20两百年雪莲）！"),
            "adult_only": False,
        },
        # --- 传统技艺：养生 / 交际 / 谋生 ---
        "stamina_up": {
            "category": _("养生"),
            "name": _("吐纳功"),
            "max_lv": 4,
            "costs": (12, 22, 36, 52),
            "desc": _("每级提升体力上限 +15（并立即恢复 15 体力）；体力上限越高，小游戏游标越慢。"),
            "adult_only": False,
        },
        "energy_up": {
            "category": _("养生"),
            "name": _("养神诀"),
            "max_lv": 4,
            "costs": (12, 22, 36, 52),
            "desc": _("每级提升精力上限 +12（并立即恢复 12 精力）；精力上限越高，小游戏成功与大成功区域越宽。"),
            "adult_only": False,
        },
        "spring_master": {
            "category": _("养生"),
            "name": _("温汤借力"),
            "max_lv": 1,
            "costs": (18,),
            "desc": _("每日后山泡温泉额外恢复体力 +20、精力 +10。"),
            "adult_only": False,
        },
        "insight": {
            "category": _("交际"),
            "name": _("察言观色"),
            "max_lv": 1,
            "costs": (12,),
            "desc": _("大地图卡片直接透视各佳人所在具体房间与可突破角标（{image=images/icons/ui_star_on.png}）。"),
            "adult_only": False,
        },
        "eloquence": {
            "category": _("交际"),
            "name": _("妙语连珠"),
            "max_lv": 3,
            "costs": (14, 26, 42),
            "desc": _("佳人每日任务好感收益 +25%/级，且每日任务体力消耗 -1/级。"),
            "adult_only": False,
        },
        "bargain": {
            "category": _("交际"),
            "name": _("礼尚往来"),
            "max_lv": 1,
            "costs": (20,),
            "desc": _("烟雨集市全品 8 折（可与声望折扣叠加），赠礼信任收益 +25%。"),
            "adult_only": False,
        },
        "scholar": {
            "category": _("谋生"),
            "name": _("一目十行"),
            "max_lv": 3,
            "costs": (14, 26, 42),
            "desc": _("书院与书房研读才情收益 +35%/级。"),
            "adult_only": False,
        },
        "network": {
            "category": _("谋生"),
            "name": _("八面玲珑"),
            "max_lv": 3,
            "costs": (14, 26, 42),
            "desc": _("醉红楼传信与集市助人声望收益 +35%/级。"),
            "adult_only": False,
        },
        # --- 风月秘术：成人向专属技能 ---
        "charm": {
            "category": _("风月"),
            "name": _("兰心蕙质"),
            "max_lv": 3,
            "costs": (14, 26, 42),
            "desc": _("深度互动兴致提升 +25%/级，且行动精力消耗 -2/级。"),
            "adult_only": True,
        },
        "whisper": {
            "category": _("风月"),
            "name": _("枕畔软语"),
            "max_lv": 2,
            "costs": (16, 30),
            "desc": _("深度互动初始心防 -12/级，【温言安抚】降心防效果 +40%/级。"),
            "adult_only": True,
        },
        "touch_art": {
            "category": _("风月"),
            "name": _("点穴推拿"),
            "max_lv": 2,
            "costs": (18, 34),
            "desc": _("深度互动解锁专属招式【秘术推拿】（心防<=50 时兴致暴涨并额外增亲密）。"),
            "adult_only": True,
        },
        "stealth_art": {
            "category": _("风月"),
            "name": _("踏雪无痕"),
            "max_lv": 3,
            "costs": (14, 24, 38),
            "desc": _("暗处/夜探深度互动时周遭警戒增长 -25%/级，并强化【屏息听风】隐匿降温效果。"),
            "adult_only": True,
        },
        "night_bliss": {
            "category": _("风月"),
            "name": _("鱼水合欢"),
            "max_lv": 2,
            "costs": (22, 40),
            "desc": _("专属亲密事件亲密收益 +40%/级，当晚结算 SP +5/级，且事后恢复体力 +15/级。"),
            "adult_only": True,
        },
        "pose_curtain": {
            "category": _("秘姿"),
            "name": _("秘姿 ・ 罗帐缠绵"),
            "max_lv": 1,
            "costs": (20,),
            "desc": _("解锁进阶亲密姿态【罗帐缠绵】，开放全员 CG-2 槽位查看与互动权限（额外亲密 +4）。"),
            "adult_only": True,
        },
        "pose_screen": {
            "category": _("秘姿"),
            "name": _("秘姿 ・ 屏风映月"),
            "max_lv": 1,
            "costs": (30,),
            "desc": _("解锁高阶亲密姿态【屏风映月】，开放全员 CG-3 槽位查看与互动权限（额外亲密 +7，SP +2）。"),
            "adult_only": True,
        },
        "pose_spring": {
            "category": _("秘姿"),
            "name": _("秘姿 ・ 鸳鸯灵泉"),
            "max_lv": 1,
            "costs": (40,),
            "desc": _("解锁秘传亲密姿态【鸳鸯灵泉】，开放全员 CG-4 槽位查看与互动权限（额外亲密 +10，SP +4）。"),
            "adult_only": True,
        },
    }

    CLUE_META = {
        "lin_1": _("【书院初探】苏清雪提及苏家蒙冤与旧宅印信有关"),
        "lin_2": _("【书院实证】古籍夹页中查出旧宅遗匣的封印落款"),
        "liu_1": _("【红楼风声】柳如烟打听到商旅近日暗中打探旧宅"),
        "liu_2": _("【红楼实证】商旅密账核实了旧宅遗匣内的契书原件"),
        "xiao_1": _("【旧宅传闻】小桃回忆起府中账房曾暗访旧宅遗匣"),
        "xiao_2": _("【旧宅实证】后山密道发现神秘马车印与旧宅钥匙线索"),
        "main_1": _("【江湖预警】断刀侠女顾清霜示警：黑道杀手已潜入烟雨镇"),
        "main_2": _("【奇门破译】苏清雪与医仙陆晚晴联手显影密墨，解开遗匣暗锁"),
        "main_3": _("【反谋定计】柳如烟与女密探沈听雨截获权贵截匣密报"),
        "main_4": _("【破袭定局】月夜击退黑衣刺客，三位侠女誓于公堂助阵"),
    }

