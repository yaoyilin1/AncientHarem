# ==============================================================================
# 烟雨镇 ・ 核心动态状态变量（default）与数值/交互逻辑引擎
# （静态人物/道具/技能/文案配置已模块化拆分至 game/config/ 目录）
# ==============================================================================

# ==============================================================================
# 可存档动态游戏状态（全部使用 default 确保 Rollback 与存档兼容）
# ==============================================================================

default day = 1
default player_name = "少侠"
default player_name_input = "少侠"
default period_index = 0
default weather = "晴朗"
default daily_discount_item = "guihua_cake"
default stamina = 65
default energy = 40
default ap_left = 3
default ap_known_max = 3
default silver = 50
default talent = 10
default reputation = 0
default sp = 0
default total_sp = 0
default main_quest_stage = 0
default is_ng_plus = False
default inv_tab = "bag"
default skill_tab = "traditional"
default gallery_tab = "memory"
default gallery_char = "lin"
default viewing_cg_char = None
default viewing_cg_pose = None

define SHOW_ADULT_MODE_UI = True
default adult_consent = False
default adult_unlocked = False
default spring_bonus_used = False
default spring_used_this_period = False
default kitchen_tea_used = False
default villa_bath_used = False
default current_loc = "manor"
default current_room = "manor_hall"
default woodcut_count = 0
default woodcut_stamina_bonus = 0
default owned_gears = set()
default claimed_bounties = set()
default completed_heroines = set()

default heroines = {
    "lin": {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
    "liu": {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
    "xiao": {
        "aff": 10,
        "aff_cap": 20,
        "trust": 5,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
    "gu": {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
    "shen": {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
    "lu": {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    },
}

default inventory = {
    "guihua_cake": 1,
    "bait": 5,
    "bug_net": 2,
}

default goods_bag = {}

default skills = {
    "fishing": 1,
    "woodcutting": 1,
    "herbalism": 1,
    "stamina_up": 0,
    "energy_up": 0,
    "spring_master": 0,
    "insight": 0,
    "eloquence": 0,
    "bargain": 0,
    "scholar": 0,
    "network": 0,
    "charm": 0,
    "whisper": 0,
    "touch_art": 0,
    "stealth_art": 0,
    "night_bliss": 0,
    "pose_curtain": 0,
    "pose_screen": 0,
    "pose_spring": 0,
}

default seen_events = set()
default clues = set()
default key_items = set(["seal_doc"])
default plague_state = "none"
default court_strategy = "balanced"
default day3_done = False
default xiao_chat_idx = 0
default liu_chat_idx = 0
default lin_chat_idx = 0
default gu_chat_idx = 0
default shen_chat_idx = 0
default lu_chat_idx = 0
default claimed_codex = set()
default daily_commission = None
default rain_visit_days = set()
default status_acted_today = set()
default daily_char_tasks = {}
default char_talk_counts = {}
default morning_run_used = False
default run_exercise_count = 0

# 每日结算追踪（SP 统一在每日夜晚《今夜札记》时结算入账）
default daily_summary = {
    "silver": 0,
    "talent": 0,
    "reputation": 0,
    "actions_done": 0,
    "pending_sp_items": [],
    "settled_sp_today": 0,
    "events": [],
}

# 深度互动面板运行时状态
default interact_char = None
default interact_mood = 0
default interact_guard = 60
default interact_hero_arousal = 0
default interact_alert = 0
default interact_has_alert = False
default interact_room_name = ""
default interact_busted = False
default interact_turns = 0
default interact_log = ""
default interact_ready_adult = False
default interact_pop_text = ""
default interact_pop_col = "#ffd6e7"
default interact_pop_seq = 0
default gift_target_char = None

# 通用时机条小游戏运行态
default mg_pos = 50.0
default mg_dir = 1
default mg_hits = 0
default mg_great_hits = 0
default mg_tries = 0
default mg_center = 50.0
default mg_feedback = ""

# ==============================================================================
# 核心逻辑、三维被动红利与主线任务状态机
# ==============================================================================

init python:
    # --- 持久化回想室、风月姿态、CG 画廊与二周目继承初始化 ---
    if persistent.unlocked_memories is None:
        persistent.unlocked_memories = set()
    if persistent.unlocked_endings is None:
        persistent.unlocked_endings = set()
    if persistent.unlocked_poses is None:
        persistent.unlocked_poses = set(["pose_basic"])
    if persistent.unlocked_cgs is None:
        persistent.unlocked_cgs = set()
    if persistent.discovered_goods is None:
        persistent.discovered_goods = set()
    if persistent.ng_gears is None:
        persistent.ng_gears = set()
    if persistent.ng_bonus_sp is None:
        persistent.ng_bonus_sp = 0
    if persistent.clear_count is None:
        persistent.clear_count = 0

    # --- 旧存档向后兼容迁移（补齐嵌套字典新增角色与字段，杜绝读档 KeyError） ---
    _HEROINE_DEFAULTS = {
        "aff": 0,
        "aff_cap": 20,
        "trust": 0,
        "intimacy": 0,
        "gifted_today": False,
        "interacted_today": False,
        "period_actions": 0,
        "intimate_count": 0,
    }

    _SKILLS_DEFAULTS = {
        "fishing": 1,
        "woodcutting": 1,
        "herbalism": 1,
        "stamina_up": 0,
        "energy_up": 0,
        "spring_master": 0,
        "insight": 0,
        "eloquence": 0,
        "bargain": 0,
        "scholar": 0,
        "network": 0,
        "charm": 0,
        "whisper": 0,
        "touch_art": 0,
        "stealth_art": 0,
        "night_bliss": 0,
        "pose_curtain": 0,
        "pose_screen": 0,
        "pose_spring": 0,
    }

    _DAILY_SUMMARY_DEFAULTS = {
        "silver": 0,
        "talent": 0,
        "reputation": 0,
        "actions_done": 0,
        "pending_sp_items": [],
        "settled_sp_today": 0,
        "events": [],
    }

    def migrate_save_state():
        """读档后幂等补齐嵌套字典的新增键与角色记录，兼容任意早期版本存档。"""
        global heroines, skills, daily_summary, stamina, energy, ap_left, ap_known_max

        if not isinstance(heroines, dict):
            heroines = {}
        for cid in CHAR_ORDER:
            if cid not in heroines or not isinstance(heroines[cid], dict):
                entry = dict(_HEROINE_DEFAULTS)
                if cid == "xiao":
                    entry["aff"] = 10
                    entry["trust"] = 5
                heroines[cid] = entry
            else:
                h = heroines[cid]
                for k, v in _HEROINE_DEFAULTS.items():
                    if k not in h:
                        h[k] = v

        if not isinstance(skills, dict):
            skills = {}
        for sid, default_lv in _SKILLS_DEFAULTS.items():
            if sid not in skills:
                skills[sid] = default_lv

        if not isinstance(daily_summary, dict):
            daily_summary = {}
        for k, v in _DAILY_SUMMARY_DEFAULTS.items():
            if k not in daily_summary:
                daily_summary[k] = list(v) if isinstance(v, list) else v

        cur_max_ap = get_max_ap()
        if ap_known_max < 3:
            ap_known_max = cur_max_ap
        sync_ap_cap(notify=False)
        stamina = clamp(stamina, 0, get_max_stamina())
        energy = clamp(energy, 0, get_max_energy())

    if migrate_save_state not in config.after_load_callbacks:
        config.after_load_callbacks.append(migrate_save_state)

    # --- 开发者测试台运行期安全开关（避免 init 期提前捕获 config.developer="auto" 导致发行版泄露） ---
    FORCE_DISABLE_DEBUG_PANEL = False

    def is_debug_panel_enabled():
        if FORCE_DISABLE_DEBUG_PANEL:
            return False
        return bool(config.developer) and renpy.has_screen("debug_test_screen")

    def cg_id_for(char_id, pose_id):
        return "cg_{}_{}".format(char_id, pose_id)

    def has_pose(pose_id):
        sid = POSES[pose_id]["skill_id"]
        if sid is None:
            return True
        return skill_lv(sid) > 0

    def can_use_pose_for(char_id, pose_id):
        if not has_pose(pose_id):
            return False, __("需先在【风月秘术】研习对应秘姿")
        need_cap = POSES[pose_id].get("min_cap", 40)
        if heroines[char_id]["aff_cap"] < need_cap:
            return False, trf(_("需先突破 {cap} 好感阶梯锁"), cap=need_cap - 20)
        return True, ""

    def has_key_item(kid):
        return kid in key_items

    def grant_key_item(kid):
        if kid not in key_items:
            key_items.add(kid)
            kmeta = KEY_ITEMS[kid]
            renpy.notify(trf(_("【获得剧情奇物】{name}（可于行囊・剧情奇物查验）"), name=tr(kmeta["name"])))
            return True
        return False

    def key_item_icon(kid):
        return "images/icons/key_{}.png".format(kid)

    def story_key_items_count():
        return sum(1 for k in KEY_STORY_ORDER if k in key_items)

    def adult_key_items_count():
        return sum(1 for k in KEY_ADULT_ORDER if k in key_items)

    def count_high_herbs(min_star=2):
        return sum(goods_bag.get("herb_{}".format(s), 0) for s in range(min_star, 6))

    def consume_high_herbs(count=1, min_star=2):
        left = count
        taken = []
        for s in range(min_star, 6):
            gid = "herb_{}".format(s)
            while goods_bag.get(gid, 0) > 0 and left > 0:
                goods_bag[gid] -= 1
                if goods_bag[gid] <= 0:
                    del goods_bag[gid]
                taken.append(GOODS[gid]["name"])
                left -= 1
            if left <= 0:
                break
        return taken

    def has_pose_persistent(pose_id):
        if has_pose(pose_id):
            return True
        return pose_id in persistent.unlocked_poses

    def unlock_pose_persistent(pose_id):
        if pose_id not in persistent.unlocked_poses:
            persistent.unlocked_poses.add(pose_id)
            renpy.save_persistent()

    def unlock_cg(char_id, pose_id):
        cid = cg_id_for(char_id, pose_id)
        changed = False
        if pose_id not in persistent.unlocked_poses:
            persistent.unlocked_poses.add(pose_id)
            changed = True
        if cid not in persistent.unlocked_cgs:
            persistent.unlocked_cgs.add(cid)
            changed = True
        if changed:
            renpy.save_persistent()
        return cid

    def is_cg_viewable(char_id, pose_id):
        cid = cg_id_for(char_id, pose_id)
        return has_pose_persistent(pose_id) and (cid in persistent.unlocked_cgs)

    def char_sprite(char_id, prefer_adult=False):
        meta = CHAR_META[char_id]
        if prefer_adult and adult_consent:
            ap = meta.get("adult_sprite")
            if ap and renpy.loadable(ap):
                return ap
        return meta["sprite"]

    def char_mood_sprite(char_id, mood="normal"):
        """
        根据角色情感/动作状态动态解析立绘路径：
        - 常规差分：happy / blush / pout
        - 闺房与高阶情绪差分：adult / aroused / climax
          （aroused 与 climax 优先加载用户自行放入 game/images/adult/sprites/ 的高尺度自定义图，
            未放置时自动回退至合规闺房情绪差分立绘！）
        """
        if mood in ("happy", "blush", "pout"):
            ep = "images/sprites/expr/sprite_{}_{}.png".format(char_id, mood)
            if renpy.loadable(ep):
                return ep
        if mood == "aroused" and adult_consent:
            for cand in (
                "images/adult/sprites/sprite_{}_aroused.png".format(char_id),
                "images/adult/sprites/sprite_{}_adult_shy.png".format(char_id),
                "images/adult/sprites/sprite_{}_adult.png".format(char_id),
            ):
                if renpy.loadable(cand):
                    return cand
        if mood == "climax" and adult_consent:
            for cand in (
                "images/adult/sprites/sprite_{}_climax.png".format(char_id),
                "images/adult/sprites/sprite_{}_adult_bliss.png".format(char_id),
                "images/adult/sprites/sprite_{}_adult_shy.png".format(char_id),
                "images/adult/sprites/sprite_{}_adult.png".format(char_id),
            ):
                if renpy.loadable(cand):
                    return cand
        if mood == "adult" and adult_consent:
            return char_sprite(char_id, prefer_adult=True)
        return CHAR_META[char_id]["sprite"]

    def find_cg_image(cg_id):
        # 优先检索成人专属目录 game/images/adult/cg/，兼容旧目录 game/images/cg/
        for folder in ("images/adult/cg", "images/cg"):
            for ext in ("png", "jpg", "jpeg", "webp"):
                path = "{}/{}.{}".format(folder, cg_id, ext)
                if renpy.loadable(path):
                    return path
        return None

    def split_choice_caption(raw):
        """
        从选项文本末尾剥离完整成对括号（兼容全角（...）与半角(...)及内部嵌套括号），
        拆分为 (精炼主标题, 悬停小字说明)，在不改原台词与三语翻译的前提下瘦身选项条。
        """
        if not raw:
            return ("", "")
        s = raw.strip()
        if not s or s[-1] not in ("）", ")"):
            return (raw, "")
        depth = 0
        open_idx = -1
        for idx in range(len(s) - 1, -1, -1):
            ch = s[idx]
            if ch in ("）", ")"):
                depth += 1
            elif ch in ("（", "("):
                depth -= 1
                if depth == 0:
                    open_idx = idx
                    break
        if open_idx > 0:
            title = s[:open_idx].strip()
            hint = s[open_idx + 1:-1].strip()
            if title and hint:
                return (title, hint)
        return (raw, "")

    def ui_call(fn, *args, **kwargs):
        """在弹窗界面按钮中安全执行业务函数并始终返回 None，避免非 None 返回值误触发底层 call screen 提前返回。"""
        fn(*args, **kwargs)
        return None

    def total_cgs_count():
        return len(CHAR_ORDER) * len(POSE_ORDER)

    def unlocked_cgs_count():
        return len(persistent.unlocked_cgs)

    def unlock_memory(mem_id):
        if mem_id not in persistent.unlocked_memories:
            persistent.unlocked_memories.add(mem_id)
            renpy.save_persistent()

    def record_game_clear(ending_id):
        persistent.unlocked_endings.add(ending_id)
        persistent.clear_count += 1
        persistent.ng_gears = set(persistent.ng_gears) | set(owned_gears)
        carry_sp = min(60, int(total_sp * 0.4))
        if carry_sp > persistent.ng_bonus_sp:
            persistent.ng_bonus_sp = carry_sp
        renpy.save_persistent()

    def apply_ng_plus():
        global sp, total_sp, is_ng_plus
        is_ng_plus = True
        for gid in persistent.ng_gears:
            owned_gears.add(gid)
        if persistent.ng_bonus_sp > 0:
            sp += persistent.ng_bonus_sp
            total_sp += persistent.ng_bonus_sp

    def clamp(value, minimum=0, maximum=100):
        return max(minimum, min(maximum, value))

    def current_period():
        return PERIODS[period_index]

    def skill_lv(skill_id):
        return skills.get(skill_id, 0)

    def has_gear(gear_id):
        return gear_id in owned_gears

    def weather_icon():
        if weather == "晴朗":
            return "images/icons/icon_weather_sunny.png"
        if weather == "烟雨":
            return "images/icons/icon_weather_rain.png"
        return "images/icons/icon_weather_storm.png"

    def item_icon(item_id):
        return "images/icons/icon_{}.png".format(item_id)

    def gear_icon(gear_id):
        return "images/icons/icon_{}.png".format(gear_id)

    def goods_icon(gid):
        kind = GOODS[gid]["kind"]
        return "images/icons/icon_good_{}.png".format(kind)

    def consume_bug_net():
        if inventory.get("bug_net", 0) <= 0:
            return False
        inventory["bug_net"] -= 1
        if inventory["bug_net"] <= 0:
            del inventory["bug_net"]
        return True

    def grant_caught_bugs(fireflies, golds):
        est_silver = 0
        if fireflies > 0:
            goods_bag["bug_firefly"] = goods_bag.get("bug_firefly", 0) + fireflies
            est_silver += fireflies * goods_sell_price("bug_firefly")
        if golds > 0:
            goods_bag["bug_gold"] = goods_bag.get("bug_gold", 0) + golds
            est_silver += golds * goods_sell_price("bug_gold")
        return est_silver

    def weather_info():
        if weather == "晴朗":
            return ("#ffe082", __("晴朗：砍柴、采药高星爆率大幅提升"))
        if weather == "烟雨":
            return ("#8be0ff", __("烟雨：垂钓高星爆率提升，书院研读才情 +20%"))
        return ("#c5a3ff", __("骤雨：垂钓极品高星爆率大增，研读才情 +30%（户外体力 +2）"))

    def roll_daily_weather_and_deal():
        global weather, daily_discount_item, daily_commission
        r = renpy.random.randint(1, 100)
        if r <= 50:
            weather = "晴朗"
        elif r <= 85:
            weather = "烟雨"
        else:
            weather = "骤雨"
        shop_items = [iid for iid in ITEM_ORDER if ITEMS[iid].get("shop", True) and iid != "bait"]
        daily_discount_item = renpy.random.choice(shop_items)
        prev_cid = daily_commission["char_id"] if daily_commission else None
        cands = [t for t in DAILY_COMMISSION_TEMPLATES if t["char_id"] != prev_cid]
        tpl = renpy.random.choice(cands)
        daily_commission = {
            "char_id": tpl["char_id"],
            "kind": tpl["kind"],
            "min_star": tpl["min_star"],
            "title": tpl["title"],
            "desc": tpl["desc"],
            "done": False,
        }
        roll_daily_char_tasks()

    def roll_daily_char_tasks():
        """为六位佳人各自刷新当日任务：随机分派专属小游戏或物品筹集，并避免连续多日雷同。"""
        global daily_char_tasks
        new_tasks = {}
        for cid in CHAR_ORDER:
            prev = daily_char_tasks.get(cid) if isinstance(daily_char_tasks, dict) else None
            prev_mode = prev.get("mode") if prev else None
            if prev_mode == "minigame":
                mode = "item" if renpy.random.randint(1, 100) <= 65 else "minigame"
            elif prev_mode == "item":
                mode = "minigame" if renpy.random.randint(1, 100) <= 70 else "item"
            else:
                mode = "minigame" if renpy.random.randint(1, 100) <= 60 else "item"
            tpl = DAILY_CHAR_TASKS[cid][mode]
            entry = dict(tpl)
            entry["char_id"] = cid
            entry["done"] = False
            new_tasks[cid] = entry
        daily_char_tasks = new_tasks

    def get_char_daily_task(char_id):
        if not daily_char_tasks or char_id not in daily_char_tasks:
            roll_daily_char_tasks()
        return daily_char_tasks.get(char_id)

    def char_task_matching_good(char_id):
        t = get_char_daily_task(char_id)
        if not t or t.get("done") or t.get("mode") != "item":
            return None
        need_kind = t["kind"]
        min_star = t["min_star"]
        for star in range(min_star, 6):
            gid = "{}_{}".format(need_kind, star)
            if goods_bag.get(gid, 0) > 0:
                return gid
        return None

    def char_task_stamina_cost(char_id):
        t = get_char_daily_task(char_id)
        if not t:
            return 0
        base = max(2, int(t.get("stamina", 6)) - skill_lv("eloquence"))
        return effective_stamina_cost(base)

    def complete_char_item_task(char_id):
        t = get_char_daily_task(char_id)
        if not t or t.get("done") or t.get("mode") != "item":
            return None
        gid = char_task_matching_good(char_id)
        if gid is None:
            return None
        cost = char_task_stamina_cost(char_id)
        if cost > 0 and not spend_stamina(cost):
            return None
        goods_bag[gid] -= 1
        if goods_bag[gid] <= 0:
            del goods_bag[gid]
        t["done"] = True
        aff_g = change_aff(char_id, chat_aff_gain(t.get("aff", 5)))
        trust_g = t.get("trust", 6)
        silver_g = t.get("silver", 15)
        sp_g = t.get("sp", 4)
        change_trust(char_id, trust_g)
        if silver_g > 0:
            add_silver(silver_g)
        if sp_g > 0:
            grant_sp(sp_g)
        gname = GOODS[gid]["name"]
        cname = CHAR_META[char_id]["name"]
        log_daily_event(trf(_("完成{cname}今日任务【{title}】：好感 +{aff}、信任 +{trust}、+{silver}两、+{sp} SP"), cname=tr(cname), title=tr(t["title"]), aff=aff_g, trust=trust_g, silver=silver_g, sp=sp_g))
        return {"good_name": tr(gname), "aff": aff_g, "trust": trust_g, "silver": silver_g, "sp": sp_g}

    def complete_char_minigame_task(char_id, result):
        """结算每日佳人专属小游戏：result 为 'great' / 'success' / 'fail'。"""
        t = get_char_daily_task(char_id)
        if not t or t.get("done") or t.get("mode") != "minigame":
            return None
        cname = CHAR_META[char_id]["name"]
        if result == "fail":
            return {"result": "fail", "aff": 0, "trust": 0, "silver": 0, "sp": 0}
        t["done"] = True
        bonus = 1 if result == "great" else 0
        aff_g = change_aff(char_id, chat_aff_gain(t.get("aff", 6) + bonus * 2))
        trust_g = t.get("trust", 4) + bonus * 2
        silver_g = t.get("silver", 0) + (bonus * 8 if t.get("silver", 0) > 0 else 0)
        sp_g = t.get("sp", 4) + bonus * 2
        change_trust(char_id, trust_g)
        if silver_g > 0:
            add_silver(silver_g)
        if sp_g > 0:
            grant_sp(sp_g)
        log_daily_event(trf(_("完成{cname}今日小游戏【{title}】：好感 +{aff}、信任 +{trust}、+{sp} SP"), cname=tr(cname), title=tr(t["title"]), aff=aff_g, trust=trust_g, sp=sp_g))
        return {"result": result, "aff": aff_g, "trust": trust_g, "silver": silver_g, "sp": sp_g}

    def next_talk_index(char_id, pool_size):
        """零体力反复闲聊时按轮次循环切换不同台词，避免单调复读。"""
        if pool_size <= 0:
            return 0
        idx = char_talk_counts.get(char_id, 0)
        char_talk_counts[char_id] = idx + 1
        return idx % pool_size

    def record_morning_run(is_great=False):
        global run_exercise_count, woodcut_stamina_bonus
        run_exercise_count += 1
        sp_g = 4 if is_great else 2
        grant_sp(sp_g)
        grew = False
        if (is_great or run_exercise_count % 2 == 0) and woodcut_stamina_bonus < 30:
            woodcut_stamina_bonus = min(30, woodcut_stamina_bonus + 2)
            recover_stamina(2)
            grew = True
            renpy.notify(trf(_("晨跑吐纳强健筋骨！永久体力上限 +2（当前上限 {max_s}）"), max_s=get_max_stamina()))
        log_daily_event(trf(_("府邸庭院晨跑吐纳：立即入账 +{sp} SP"), sp=sp_g))
        return sp_g, grew

    # --- 三维属性（才情 / 声望 / 累计阅历）实时被动红利（才情/声望上限 200 四阶境界） ---
    def talent_rank_info():
        if talent >= 180:
            return (__("文曲降世"), __("每日任务好感 +50%、深度互动初始心防 -20、每夜结算 +3 SP"))
        if talent >= 130:
            return (__("国士无双"), __("每日任务好感 +40%、深度互动初始心防 -15"))
        if talent >= 80:
            return (__("名士风流"), __("每日任务好感 +25%、深度互动初始心防 -10"))
        if talent >= 40:
            return (__("秀才之风"), __("每日任务好感 +20%"))
        return (__("初涉文墨"), __("才情达 40 解锁【每日任务好感 +20%】"))

    def reputation_rank_info():
        if reputation >= 175:
            return (__("名动天下"), __("集市 85 折、红楼点曲免单、物资收购价 +50%、赠礼信任 +40%"))
        if reputation >= 125:
            return (__("威震江湖"), __("集市 9 折、红楼点曲半价（20两）、物资收购价 +35%、赠礼信任 +30%"))
        if reputation >= 75:
            return (__("镇中名侠"), __("集市 9 折、红楼点曲半价（20两）、物资收购价 +20%"))
        if reputation >= 35:
            return (__("小有名气"), __("烟雨集市购物 9 折（可与技艺叠加）"))
        return (__("初出茅庐"), __("声望达 35 解锁【烟雨集市 9 折】"))

    # --- 行动力（AP）系统：初始 3 点/时段 -> 随佳人突破、主线与六美100好感完全攻略永久增至 14 点 ---
    def is_heroine_completed(char_id):
        return char_id in completed_heroines

    def ap_milestones():
        cap40_cnt = sum(1 for cid in CHAR_ORDER if heroines[cid]["aff_cap"] >= 40)
        cap60_cnt = sum(1 for cid in CHAR_ORDER if heroines[cid]["aff_cap"] >= 60)
        items = [
            (__("初涉情缘：任意 1 位佳人突破 20 锁（+1）"), cap40_cnt >= 1),
            (__("渐入佳境：任意 3 位佳人突破 40 锁（+1）"), cap60_cnt >= 3),
            (__("主线里程碑：完成主线第二章【后山炼露】（+1）"), main_quest_stage >= 2),
            (__("主线里程碑：完成主线第四章【红楼密账】（+1）"), main_quest_stage >= 4),
            (__("主线里程碑：完成主线第六章【秘道夺钥】（+1）"), main_quest_stage >= 6),
        ]
        for cid in CHAR_ORDER:
            cname = CHAR_META[cid]["name"]
            items.append((trf(_("完全攻略：{name}满百好感突破（+1）"), name=tr(cname)), is_heroine_completed(cid)))
        return items

    def get_max_ap():
        return 3 + sum(1 for _, ok in ap_milestones() if ok)

    def sync_ap_cap(notify=True):
        global ap_left, ap_known_max
        cur_max = get_max_ap()
        if cur_max > ap_known_max:
            diff = cur_max - ap_known_max
            ap_known_max = cur_max
            ap_left = clamp(ap_left + diff, 0, cur_max)
            if notify:
                renpy.notify(trf(_("行动力上限永久 +{d}（当前每时段 {m} 点）！"), d=diff, m=cur_max))
        elif ap_left > cur_max:
            ap_left = cur_max
        return cur_max

    def has_ap(cost=1):
        sync_ap_cap(notify=False)
        return ap_left >= cost

    def spend_ap(cost=1):
        global ap_left
        sync_ap_cap(notify=False)
        if ap_left < cost:
            renpy.notify(trf(_("本时段行动力不足（需要 {need}，当前 {cur}）！钓鱼/砍柴/采药/捕萤不耗行动力，或可进入下一时段恢复。"), need=cost, cur=ap_left))
            return False
        ap_left -= cost
        return True

    def refill_ap_for_period():
        global ap_left
        ap_left = sync_ap_cap(notify=False)
        return ap_left

    def complete_heroine(char_id):
        h = heroines[char_id]
        h["aff_cap"] = 100
        h["aff"] = 100
        if char_id not in completed_heroines:
            completed_heroines.add(char_id)
            sync_ap_cap(notify=True)
            return True
        return False

    def exp_rank_info():
        if total_sp >= 340:
            return (__("一代大侠"), __("体力消耗 -4、精力上限 +10、小游戏判定区 +10%、深度兴致 +25%"))
        if total_sp >= 180:
            return (__("江湖游侠"), __("体力消耗 -2、精力上限 +10、小游戏判定区 +10%"))
        if total_sp >= 60:
            return (__("初入江湖"), __("所有日常行动体力消耗 -2"))
        return (__("初窥门径"), __("累计阅历达 60 解锁【日常体力消耗 -2】"))

    def stamina_cost_discount():
        if total_sp >= 340:
            return 4
        if total_sp >= 60:
            return 2
        return 0

    def effective_stamina_cost(base_cost, outdoor=False):
        if base_cost <= 4:
            return max(1, base_cost)
        extra = 2 if (outdoor and weather == "骤雨") else 0
        return max(4, base_cost + extra - stamina_cost_discount())

    def minigame_stamina_slow():
        """体力上限越高，小游戏游标越慢（初始65起算，最高减速42%）。"""
        extra = max(0, get_max_stamina() - 65)
        return min(0.42, extra * 0.0075)

    def minigame_energy_zone():
        """精力上限越高，小游戏成功区域越宽（初始40起算，最高+14%总轨宽）。"""
        extra = max(0, get_max_energy() - 40)
        return min(14.0, extra * 0.28)

    def minigame_extra_zone(kind=None):
        """累计阅历、风物图鉴与对应劳作装备提供的额外判定区宽度（总轨宽百分比）。"""
        bonus = 4.0 if total_sp >= 180 else 0.0
        if kind == "fish" and has_gear("bamboo_rod"):
            bonus += 5.0
        elif kind == "wood" and has_gear("steel_axe"):
            bonus += 5.0
        if kind == "fish" and ("codex_fish" in claimed_codex):
            bonus += 4.0
        return bonus

    def minigame_zone_bonus(is_fishing=False):
        """兼容旧调用：返回单侧判定加宽值。"""
        kind = "fish" if is_fishing else None
        return int(round((minigame_energy_zone() + minigame_extra_zone(kind)) * 0.5))

    def max_period_actions():
        return 1

    def brothel_song_price():
        if reputation >= 175:
            return 0
        return 20 if reputation >= 75 else 40

    def get_max_stamina():
        codex_b = 10 if ("codex_wood" in claimed_codex) else 0
        return 65 + skill_lv("stamina_up") * 15 + woodcut_stamina_bonus + codex_b

    def get_max_energy():
        exp_bonus = 10 if total_sp >= 180 else 0
        codex_b = 10 if ("codex_herb" in claimed_codex) else 0
        return 40 + skill_lv("energy_up") * 12 + exp_bonus + codex_b

    def relationship_name(affection):
        if affection >= 80:
            return __("心意相许")
        if affection >= 60:
            return __("情深交心")
        if affection >= 40:
            return __("两情渐近")
        if affection >= 20:
            return __("暗生情愫")
        return __("初识相识")

    def knight_rank_name(aff_cap):
        if aff_cap >= 80:
            return __("生死相托")
        if aff_cap >= 60:
            return __("倾心相许")
        if aff_cap >= 40:
            return __("莫逆之交")
        return __("初识同道")

    def log_daily_event(text):
        if text not in daily_summary["events"]:
            daily_summary["events"].append(text)

    def record_daily_action():
        daily_summary["actions_done"] = daily_summary.get("actions_done", 0) + 1

    # --- SP 每日统一结算机制 ---
    def queue_daily_sp(reason, amount):
        if amount <= 0:
            return
        daily_summary["pending_sp_items"].append((reason, amount))
        renpy.notify(trf(_("【{reason}】记入今日待结算阅历 +{amt} SP（今晚结算入账）"), reason=tr(reason), amt=amount))

    def preview_daily_sp():
        base_sp = min(4, daily_summary.get("actions_done", 0) // 2)
        if talent >= 180:
            base_sp += 3
        bonus_sp = sum(amt for _, amt in daily_summary.get("pending_sp_items", []))
        return base_sp, bonus_sp, base_sp + bonus_sp

    def grant_sp(amount):
        global sp, total_sp
        if amount <= 0:
            return 0
        sp += amount
        total_sp += amount
        return amount

    def settle_daily_sp():
        global sp, total_sp
        base_sp, bonus_sp, total_gain = preview_daily_sp()
        if total_gain > 0:
            sp += total_gain
            total_sp += total_gain
        daily_summary["settled_sp_today"] = total_gain
        return base_sp, bonus_sp, total_gain

    # --- 资源增减 API ---
    def has_stamina(cost):
        return stamina >= cost

    def spend_stamina(base_cost, outdoor=False):
        global stamina
        cost = effective_stamina_cost(base_cost, outdoor=outdoor)
        if stamina < cost:
            renpy.notify(trf(_("体力不足（需要 {need}，当前 {cur}），可先吃点心、泡温泉或进入下一时段。"), need=cost, cur=stamina))
            return False
        stamina = max(0, stamina - cost)
        record_daily_action()
        return True

    def recover_stamina(amount):
        global stamina
        before = stamina
        stamina = min(get_max_stamina(), stamina + amount)
        return stamina - before

    def has_energy(cost):
        return energy >= cost

    def spend_energy(cost):
        global energy
        if energy < cost:
            renpy.notify(trf(_("精力不足（需要 {need}，当前 {cur}），可饮用名茶或回府就寝恢复。"), need=cost, cur=energy))
            return False
        energy = max(0, energy - cost)
        return True

    def recover_energy(amount):
        global energy
        before = energy
        energy = min(get_max_energy(), energy + amount)
        return energy - before

    def add_silver(amount):
        global silver
        silver = max(0, silver + amount)
        if amount > 0:
            daily_summary["silver"] += amount

    def spend_silver(amount):
        global silver
        if silver < amount:
            renpy.notify(trf(_("银两不足（需要 {need} 两，当前 {cur} 两）。"), need=amount, cur=silver))
            return False
        silver -= amount
        return True

    def add_talent(amount):
        global talent
        talent = clamp(talent + amount, 0, 200)
        if amount > 0:
            daily_summary["talent"] += amount

    def add_reputation(amount):
        global reputation
        reputation = clamp(reputation + amount, 0, 200)
        if amount > 0:
            daily_summary["reputation"] += amount

    def record_woodcut():
        global woodcut_count, woodcut_stamina_bonus
        woodcut_count += 1
        step = 2 if has_gear("steel_axe") else 3
        if woodcut_count % step == 0 and woodcut_stamina_bonus < 25:
            woodcut_stamina_bonus = min(25, woodcut_stamina_bonus + 2)
            recover_stamina(2)
            log_daily_event(trf(_("山林砍柴强健筋骨：永久体力上限 +2（当前劳作加成 +{bonus}）"), bonus=woodcut_stamina_bonus))
            renpy.notify(trf(_("挥斧伐木强健筋骨！永久体力上限 +2（当前上限 {max_s}）"), max_s=get_max_stamina()))
            return True
        return False

    def remaining_char_actions(char_id):
        used = heroines[char_id].get("period_actions", 0)
        return max(0, max_period_actions() - used)

    def can_interact_char(char_id):
        return remaining_char_actions(char_id) > 0

    def consume_char_action(char_id):
        if not can_interact_char(char_id):
            renpy.notify(trf(_("{name}此刻想歇息片刻，下个时段再找她吧。"), name=tr(CHAR_META[char_id]["name"])))
            return False
        heroines[char_id]["period_actions"] = heroines[char_id].get("period_actions", 0) + 1
        return True

    def add_inventory_item(item_id, count=1):
        inventory[item_id] = inventory.get(item_id, 0) + count

    # --- 角色属性与好感上限锁 ---
    def change_aff(char_id, amount):
        h = heroines[char_id]
        before = h["aff"]
        cap = h["aff_cap"]
        target = clamp(before + amount, 0, cap)
        h["aff"] = target
        gained = target - before
        if amount > 0 and before >= cap and cap < 100:
            renpy.notify(trf(_("{name}好感已达瓶颈（{cap}），需通过突破试炼解锁！"), name=tr(CHAR_META[char_id]["name"]), cap=cap))
        elif amount > 0 and target >= cap and cap < 100:
            renpy.notify(trf(_("{name}好感 +{gain}，已触及瓶颈（{cap}）！"), name=tr(CHAR_META[char_id]["name"]), gain=gained, cap=cap))
        elif amount > 0 and target >= 100 and not is_heroine_completed(char_id):
            renpy.notify(trf(_("{name}好感已满 100！达成信任条件即可触发【完全攻略终极突破】！"), name=tr(CHAR_META[char_id]["name"])))
        return gained

    def unlock_aff_cap(char_id, new_cap):
        global adult_unlocked
        h = heroines[char_id]
        if new_cap > h["aff_cap"]:
            h["aff_cap"] = new_cap
            renpy.notify(trf(_("{name}好感上限提升至 {cap}！"), name=tr(CHAR_META[char_id]["name"]), cap=new_cap))
        if new_cap >= 80 and adult_consent:
            adult_unlocked = True
        sync_ap_cap(notify=True)

    def change_trust(char_id, amount):
        h = heroines[char_id]
        h["trust"] = clamp(h["trust"] + amount, 0, 100)

    def change_intimacy(char_id, amount):
        h = heroines[char_id]
        h["intimacy"] = clamp(h["intimacy"] + amount, 0, 100)

    def add_clue(clue_id):
        if clue_id not in clues:
            clues.add(clue_id)
            log_daily_event(trf(_("获得线索：{clue}"), clue=tr(CLUE_META[clue_id])))
            renpy.notify(trf(_("获得新线索：{clue}"), clue=tr(CLUE_META[clue_id])))

    def core_clues_count():
        return sum(1 for cid in ("lin_2", "liu_2", "xiao_2") if cid in clues)

    # --- 技能系统 ---
    def skill_next_cost(skill_id):
        lv = skill_lv(skill_id)
        meta = SKILLS[skill_id]
        if lv >= meta["max_lv"]:
            return None
        return meta["costs"][lv]

    def can_upgrade_skill(skill_id):
        cost = skill_next_cost(skill_id)
        return cost is not None and sp >= cost

    def upgrade_skill(skill_id):
        global sp
        cost = skill_next_cost(skill_id)
        if cost is None or sp < cost:
            renpy.notify(__("阅历点不足，无法研习该技艺。"))
            return False
        sp -= cost
        skills[skill_id] = skill_lv(skill_id) + 1
        if skill_id == "stamina_up":
            recover_stamina(15)
        elif skill_id == "energy_up":
            recover_energy(12)
        elif skill_id in POSES:
            unlock_pose_persistent(skill_id)
        name = SKILLS[skill_id]["name"]
        log_daily_event(trf(_("研习技艺：{name} Lv.{lv}"), name=tr(name), lv=skills[skill_id]))
        renpy.notify(trf(_("习得【{name}】Lv.{lv}！"), name=tr(name), lv=skills[skill_id]))
        return True

    def chat_stamina_base():
        return max(6, 15 - skill_lv("eloquence") * 2)

    def chat_stamina_cost():
        return effective_stamina_cost(chat_stamina_base())

    def chat_aff_gain(base=4):
        talent_mult = 0.50 if talent >= 180 else (0.40 if talent >= 130 else (0.25 if talent >= 80 else (0.20 if talent >= 40 else 0.0)))
        gear_mult = 0.15 if has_gear("jade_pendant") else 0.0
        mult = 1.0 + skill_lv("eloquence") * 0.25 + talent_mult + gear_mult
        return max(1, int(round(base * mult)))

    def study_talent_gain(base=3):
        weather_mult = 0.30 if weather == "骤雨" else (0.20 if weather == "烟雨" else 0.0)
        gear_mult = 0.30 if has_gear("duanxi_inkstone") else 0.0
        mult = 1.0 + skill_lv("scholar") * 0.35 + weather_mult + gear_mult
        return max(1, int(round(base * mult)))

    def network_rep_gain(base=3):
        mult = 1.0 + skill_lv("network") * 0.35
        return max(1, int(round(base * mult)))

    # --- 1~5 星劳作物资抽取、行囊与集市收购系统 ---
    def star_label(stars):
        return ("{image=images/icons/ui_star_on.png}" * stars) + ("{image=images/icons/ui_star_off.png}" * (5 - stars))

    def preview_gather_target(kind):
        """
        劳作开局前先行判定本次遭遇的目标星级（1~5星）：
        技能 Lv.1 -> 1~2 星；Lv.2 -> 2~3 星；Lv.3 -> 4~5 星。
        星级越高，后续小游戏难度越大，收获价值也越高。
        """
        if kind == "fish":
            lv = skill_lv("fishing")
        elif kind == "wood":
            lv = skill_lv("woodcutting")
        else:
            lv = skill_lv("herbalism")

        if lv <= 1:
            lo_star, hi_star = 1, 2
        elif lv == 2:
            lo_star, hi_star = 2, 3
        else:
            lo_star, hi_star = 4, 5

        hi_chance = 45
        if kind == "fish":
            if weather == "烟雨":
                hi_chance += 15
            elif weather == "骤雨":
                hi_chance += 25
            if has_gear("bamboo_rod"):
                hi_chance += 15
        elif kind == "wood":
            if weather == "晴朗":
                hi_chance += 15
            if has_gear("steel_axe"):
                hi_chance += 15
        elif kind == "herb":
            if weather == "晴朗":
                hi_chance += 15

        hi_chance = clamp(hi_chance, 15, 85)
        star = hi_star if (renpy.random.randint(1, 100) <= hi_chance) else lo_star
        gid = "{}_{}".format(kind, star)
        return gid, star

    def settle_gather_goods(kind, base_star, mg_result):
        """
        根据小游戏结果结算劳作物资：
        - fail   : 失手空归，返回 None
        - normal : 勉强收获（降1星保底，最低1星），数量 1
        - success: 成功收获目标星级物资，数量 1
        - great  : 大成功！35%概率越级+1星（封顶5星），数量直接双倍(×2)，并额外+2 SP！
        """
        if mg_result == "fail":
            return None

        qty = 1
        bonus_sp = 0
        upgraded = False
        final_star = base_star

        if mg_result == "normal":
            final_star = max(1, base_star - 1)
        elif mg_result == "great":
            qty = 2
            bonus_sp = 2
            if final_star < 5 and renpy.random.randint(1, 100) <= 35:
                final_star += 1
                upgraded = True
            grant_sp(bonus_sp)

        gid = "{}_{}".format(kind, final_star)
        goods_bag[gid] = goods_bag.get(gid, 0) + qty
        new_codex = record_good_codex(gid)
        return {
            "gid": gid,
            "star": final_star,
            "qty": qty,
            "bonus_sp": bonus_sp,
            "upgraded": upgraded,
            "new_codex": new_codex,
            "result": mg_result,
        }

    # --- 烟雨风物图鉴（15 种劳作星级风物收集与全套永久奖励） ---
    def record_good_codex(gid):
        if gid not in persistent.discovered_goods:
            persistent.discovered_goods.add(gid)
            renpy.save_persistent()
            renpy.notify(trf(_("【烟雨风物志】新收录：{name}（{star}星）！"), name=tr(GOODS[gid]["name"]), star=GOODS[gid]["stars"]))
            return True
        return False

    def codex_group_ids(kind):
        if kind == "all":
            return list(GOODS_ORDER)
        return [gid for gid in GOODS_ORDER if GOODS[gid]["kind"] == kind]

    def codex_progress(group_id):
        for cid, name, kind, desc, sp_r, sv_r in CODEX_GROUPS:
            if cid == group_id:
                ids = codex_group_ids(kind)
                got = sum(1 for g in ids if g in persistent.discovered_goods)
                return got, len(ids), (got >= len(ids))
        return 0, 1, False

    def has_claimable_codex():
        for cid, _n, _k, _d, _sp, _sv in CODEX_GROUPS:
            if cid not in claimed_codex:
                _, _, ok = codex_progress(cid)
                if ok:
                    return True
        return False

    def claim_codex_reward(group_id):
        if group_id in claimed_codex:
            return False
        _, _, ok = codex_progress(group_id)
        if not ok:
            return False
        for cid, name, kind, desc, sp_r, sv_r in CODEX_GROUPS:
            if cid == group_id:
                claimed_codex.add(group_id)
                if sp_r > 0:
                    grant_sp(sp_r)
                if sv_r > 0:
                    add_silver(sv_r)
                if group_id == "codex_wood":
                    recover_stamina(10)
                elif group_id == "codex_herb":
                    recover_energy(10)
                log_daily_event(trf(_("风物图鉴大成【{name}】：立即获得 {sp} SP"), name=tr(name), sp=sp_r))
                renpy.notify(trf(_("【风物图鉴领赏】{name} 达成！奖励已生效！"), name=tr(name)))
                return True
        return False

    # --- 每日佳人私托（高信任、高 SP 每日循环小目标） ---
    def commission_matching_good():
        if not daily_commission or daily_commission.get("done"):
            return None
        need_kind = daily_commission["kind"]
        min_star = daily_commission["min_star"]
        # 优先挑选满足星级条件的最低星物资，避免误交 5 星极品
        for star in range(min_star, 6):
            gid = "{}_{}".format(need_kind, star)
            if goods_bag.get(gid, 0) > 0:
                return gid
        return None

    def can_deliver_commission(char_id):
        if not daily_commission or daily_commission.get("done"):
            return False
        return daily_commission["char_id"] == char_id and (commission_matching_good() is not None)

    def deliver_daily_commission():
        if not daily_commission or daily_commission.get("done"):
            return None
        gid = commission_matching_good()
        if gid is None:
            return None
        goods_bag[gid] -= 1
        if goods_bag[gid] <= 0:
            del goods_bag[gid]
        cid = daily_commission["char_id"]
        daily_commission["done"] = True
        aff_g = change_aff(cid, 4)
        change_trust(cid, 6)
        add_silver(15)
        grant_sp(4)
        gname = GOODS[gid]["name"]
        cname = CHAR_META[cid]["name"]
        log_daily_event(trf(_("完成{cname}今日私托【{title}】：信任 +6、好感 +{aff}、+15两、+4 SP"), cname=tr(cname), title=tr(daily_commission["title"]), aff=aff_g))
        return {"char_id": cid, "good_name": tr(gname), "aff": aff_g, "trust": 6, "silver": 15, "sp": 4}

    # --- 场景状态化互动（不同房间与时段赋予角色真实日常状态与专属交互） ---
    def char_room_status(cid, room_id):
        p = current_period()
        if cid == "xiao" and room_id == "hotspring_pool" and p == "上午":
            return {"id": "st_xiao_bath", "state": __("正在灵泉戏水"), "action": __("隔雾递帕 ・ 轻拭肩背"), "desc": __("精力+12、小桃亲密+3、好感+3（每日1次）")}
        if cid == "xiao" and room_id == "manor_xiao_room" and p == "夜晚":
            return {"id": "st_xiao_snack", "state": __("正在煨桂花宵夜"), "action": __("并肩品尝桂花宵夜"), "desc": __("体力+15、小桃信任+3、好感+3（每日1次）")}
        if cid == "lin" and room_id == "academy_library" and p == "下午":
            return {"id": "st_lin_ink", "state": __("正在校勘古卷"), "action": __("红袖添香 ・ 共研残卷"), "desc": __("才情+3、苏清雪好感+3、信任+2（每日1次）")}
        if cid == "liu" and room_id == "brothel_liu_room" and p == "夜晚":
            return {"id": "st_liu_comb", "state": __("正在对镜卸钗"), "action": __("执梳挽发 ・ 闺阁私语"), "desc": __("柳如烟亲密+3、信任+3（每日1次）")}
        if cid == "gu" and room_id == "forest_hut" and p == "夜晚":
            return {"id": "st_gu_blade", "state": __("正在擦刀疗伤"), "action": __("以药敷伤 ・ 论刀对饮"), "desc": __("声望+3、顾清霜信任+4、好感+2（每日1次）")}
        if cid == "shen" and room_id == "market_teahouse" and p == "上午":
            return {"id": "st_shen_tea", "state": __("正在品茶听风"), "action": __("对弈暗语 ・ 共享密报"), "desc": __("银两+12、声望+3、沈听雨信任+3（每日1次）")}
        if cid == "lu" and room_id == "hotspring_herb" and p == "下午":
            return {"id": "st_lu_herb", "state": __("正在采露配药"), "action": __("合辨奇草 ・ 共炼清露"), "desc": __("精力+15、陆晚晴信任+3、好感+3（每日1次）")}
        return None

    # --- 双美同场后宫奇遇检测 ---
    def available_duo_event(room_id):
        p = current_period()
        for did, meta in DUO_EVENTS.items():
            if did in seen_events:
                continue
            if room_id not in meta["rooms"]:
                continue
            if meta["need_night"] and p != "夜晚":
                continue
            c1, c2 = meta["chars"]
            if heroines[c1]["aff"] >= meta["need_aff"] and heroines[c2]["aff"] >= meta["need_aff"]:
                return meta
        return None

    def pick_rain_visit_char():
        if weather != "骤雨" or current_period() != "夜晚":
            return None
        if day in rain_visit_days or day in (15, 25):
            return None
        cands = [cid for cid in CHAR_ORDER if heroines[cid]["aff"] >= 20]
        if not cands:
            return None
        cands.sort(key=lambda c: heroines[c]["aff"], reverse=True)
        top = cands[:min(3, len(cands))]
        return renpy.random.choice(top)

    def roll_gather_goods(kind, mg_result):
        """保留兼容接口。"""
        gid, star = preview_gather_target(kind)
        res = settle_gather_goods(kind, star, "success" if mg_result == "fail" else mg_result)
        return res["gid"] if res else gid

    def goods_sell_price(gid):
        meta = GOODS[gid]
        base = meta["price"]
        mult = 1.0
        if reputation >= 175:
            mult += 0.50
        elif reputation >= 125:
            mult += 0.35
        elif reputation >= 75:
            mult += 0.20
        if meta["kind"] == "fish" and has_gear("bamboo_rod"):
            mult += 0.25
        elif meta["kind"] == "wood" and has_gear("steel_axe"):
            mult += 0.25
        return max(1, int(round(base * mult)))

    def total_goods_count():
        return sum(goods_bag.values())

    def total_goods_value():
        return sum(goods_sell_price(gid) * qty for gid, qty in goods_bag.items() if qty > 0)

    def sell_good(gid, count=1):
        qty = goods_bag.get(gid, 0)
        if qty <= 0:
            return False
        sell_n = min(qty, count)
        earn = goods_sell_price(gid) * sell_n
        goods_bag[gid] = qty - sell_n
        if goods_bag[gid] <= 0:
            del goods_bag[gid]
        add_silver(earn)
        renpy.notify(trf(_("卖出【{name}】×{n}，获得银两 +{earn} 两！"), name=tr(GOODS[gid]["name"]), n=sell_n, earn=earn))
        return True

    def sell_all_goods():
        if total_goods_count() <= 0:
            renpy.notify(__("行囊中暂无可出售的劳作物资。"))
            return False
        total_n = 0
        total_earn = 0
        for gid in list(goods_bag.keys()):
            qty = goods_bag.get(gid, 0)
            if qty > 0:
                total_n += qty
                total_earn += goods_sell_price(gid) * qty
                del goods_bag[gid]
        add_silver(total_earn)
        renpy.notify(trf(_("一键售出 {n} 件物资，共获银两 +{earn} 两！"), n=total_n, earn=total_earn))
        return True

    def count_high_fish(min_star=3):
        total = 0
        for s in range(min_star, 6):
            total += goods_bag.get("fish_{}".format(s), 0)
        return total

    def consume_high_fish(need=1, min_star=4):
        if count_high_fish(min_star) < need:
            return None
        left = need
        used_names = []
        for s in range(min_star, 6):
            gid = "fish_{}".format(s)
            qty = goods_bag.get(gid, 0)
            if qty > 0 and left > 0:
                take = min(qty, left)
                goods_bag[gid] = qty - take
                if goods_bag[gid] <= 0:
                    del goods_bag[gid]
                left -= take
                used_names.append(GOODS[gid]["name"])
        return "、".join(used_names)

    def buy_item_batch(item_id, qty=1):
        price = item_price(item_id) * qty
        if not spend_silver(price):
            return False
        inventory[item_id] = inventory.get(item_id, 0) + qty
        renpy.notify(trf(_("购得【{name}】×{qty}（花费 {price} 两）"), name=tr(ITEMS[item_id]["name"]), qty=qty, price=price))
        return True

    # --- 集市、永久装备、每日特惠与悬赏榜 ---
    def item_price(item_id):
        base = ITEMS[item_id]["price"]
        mult = 1.0
        if reputation >= 175:
            mult -= 0.15
        elif reputation >= 35:
            mult -= 0.10
        if skill_lv("bargain") > 0:
            mult -= 0.20
        normal_price = max(1, int(round(base * mult)))
        if item_id == daily_discount_item:
            deal_price = max(1, int(round(base * 0.6)))
            return min(normal_price, deal_price)
        return normal_price

    def buy_gear(gear_id):
        if has_gear(gear_id):
            renpy.notify(trf(_("你已拥有【{name}】。"), name=tr(GEARS[gear_id]["name"])))
            return False
        price = GEARS[gear_id]["price"]
        if not spend_silver(price):
            return False
        owned_gears.add(gear_id)
        log_daily_event(trf(_("购置永久装备：{name}"), name=tr(GEARS[gear_id]["name"])))
        renpy.notify(trf(_("购得永久装备【{name}】！效果立即生效。"), name=tr(GEARS[gear_id]["name"])))
        return True

    def bounty_progress(bid):
        if bid == "b_fish":
            cnt = count_high_fish(3)
            return cnt >= 2, trf(_("当前持有3星及以上鱼获：{cnt}/2"), cnt=cnt)
        if bid == "b_wood":
            return woodcut_count >= 6, trf(_("累计砍柴：{cnt}/6 次"), cnt=woodcut_count)
        if bid == "b_talent":
            return talent >= 90, trf(_("当前才情：{val}/90"), val=talent)
        if bid == "b_rep":
            return reputation >= 90, trf(_("当前声望：{val}/90"), val=reputation)
        if bid == "b_knights":
            cnt = sum(1 for cid in KNIGHT_CHARS if heroines[cid]["aff_cap"] >= 40)
            return cnt >= 3, trf(_("已突破 20 侠女：{cnt}/3 位"), cnt=cnt)
        if bid == "b_clues":
            cnt = core_clues_count()
            return cnt >= 3, trf(_("已集齐核心实证：{cnt}/3 份"), cnt=cnt)
        return False, ""

    def has_claimable_bounty():
        for bid in BOUNTY_ORDER:
            if bid not in claimed_bounties:
                ok, _prog = bounty_progress(bid)
                if ok:
                    return True
        return False

    def claim_bounty(bid):
        if bid in claimed_bounties:
            return False
        ok, _prog = bounty_progress(bid)
        if not ok:
            renpy.notify(__("尚未达成该悬赏要求。"))
            return False
        if bid == "b_fish":
            consume_high_fish(2, min_star=3)
        claimed_bounties.add(bid)
        meta = BOUNTIES[bid]
        add_silver(meta["silver"])
        queue_daily_sp(trf(_("完成悬赏・{name}"), name=tr(meta["name"])), meta["sp"])
        log_daily_event(trf(_("完成烟雨悬赏【{name}】：银两 +{silver}，今晚 SP +{sp}"), name=tr(meta["name"]), silver=meta["silver"], sp=meta["sp"]))
        renpy.notify(trf(_("领取悬赏【{name}】：银两 +{silver}，今晚结算 +{sp} SP！"), name=tr(meta["name"]), silver=meta["silver"], sp=meta["sp"]))
        return True

    def buy_item(item_id):
        price = item_price(item_id)
        if not spend_silver(price):
            return False
        inventory[item_id] = inventory.get(item_id, 0) + 1
        renpy.notify(trf(_("购得【{name}】×1（花费 {price} 两）"), name=tr(ITEMS[item_id]["name"]), price=price))
        return True

    def use_item(item_id):
        count = inventory.get(item_id, 0)
        if count <= 0:
            return False
        meta = ITEMS[item_id]
        if meta["kind"] not in ("consumable", "both"):
            renpy.notify(__("该物品仅可作为礼物赠予佳人。"))
            return False
        inventory[item_id] = count - 1
        if inventory[item_id] <= 0:
            del inventory[item_id]
        ds = recover_stamina(meta["stamina"]) if meta["stamina"] > 0 else 0
        de = recover_energy(meta["energy"]) if meta["energy"] > 0 else 0
        parts = []
        if ds > 0:
            parts.append(trf(_("体力+{val}"), val=ds))
        if de > 0:
            parts.append(trf(_("精力+{val}"), val=de))
        msg = " / ".join(parts) if parts else __("状态已满")
        renpy.notify(trf(_("使用【{name}】：{msg}"), name=tr(meta["name"]), msg=msg))
        return True

    def giftable_items():
        return [
            iid for iid in ITEM_ORDER
            if inventory.get(iid, 0) > 0 and ITEMS[iid]["kind"] in ("gift", "both")
        ]

    def give_gift(char_id, item_id):
        h = heroines[char_id]
        if h["gifted_today"]:
            renpy.notify(trf(_("今日已向{name}赠过礼了，明日再来吧。"), name=tr(CHAR_META[char_id]["name"])))
            return None
        if inventory.get(item_id, 0) <= 0:
            return None
        if not spend_stamina(5):
            return None

        inventory[item_id] -= 1
        if inventory[item_id] <= 0:
            del inventory[item_id]
        h["gifted_today"] = True

        meta = ITEMS[item_id]
        is_fav = (char_id in meta["fav_chars"])
        raw_trust = meta["fav_trust"] if is_fav else meta["base_trust"]
        trust_mult = 1.0
        if skill_lv("bargain") > 0:
            trust_mult += 0.25
        if reputation >= 175:
            trust_mult += 0.40
        elif reputation >= 125:
            trust_mult += 0.30
        if has_gear("jade_pendant"):
            trust_mult += 0.15
        raw_trust = int(round(raw_trust * trust_mult))
        change_trust(char_id, raw_trust)
        # 仅当是最爱礼物时顺带微增好感，突出赠礼主攻信任
        gained_aff = change_aff(char_id, meta["fav_aff"]) if is_fav else 0
        return {
            "is_fav": is_fav,
            "aff": gained_aff,
            "trust": raw_trust,
            "item_name": tr(meta["name"]),
        }

    # --- 显性主线任务状态机（四幕八章 + 30日公堂大审判） ---
    def main_quest_info():
        """返回当前主线任务标题、目标地点 ID、地点名、事件 label、以及前置条件列表 [(文本, 是否满足)]。"""
        if main_quest_stage == 0:
            conds = [
                (__("小桃突破 20 锁（初识结伴）"), heroines["xiao"]["aff_cap"] >= 40),
                (__("断刀侠女・顾清霜突破 20 锁（初交）"), heroines["gu"]["aff_cap"] >= 40),
            ]
            return {
                "stage": 1,
                "title": __("第一章 ・ 溪林寒刃杀机现"),
                "loc_id": "forest",
                "loc_name": __("烟雨溪林"),
                "need_night": False,
                "event_label": "evt_main_1",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 1:
            conds = [
                (__("云游医仙・陆晚晴突破 20 锁（初交）"), heroines["lu"]["aff_cap"] >= 40),
                (trf(_("行囊备有 2 星以上草药 ×1（当前：{cnt}）"), cnt=count_high_herbs(2)), count_high_herbs(2) >= 1),
            ]
            return {
                "stage": 2,
                "title": __("第二章 ・ 后山炼露药香显"),
                "loc_id": "hotspring",
                "loc_name": __("后山温泉"),
                "need_night": False,
                "event_label": "evt_main_2",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 2:
            conds = [
                (__("持有剧情奇物【显影碧玉药露】"), has_key_item("jade_dew")),
                (__("苏清雪好感 >= 35"), heroines["lin"]["aff"] >= 35),
                (__("自身才情 >= 50"), talent >= 50),
            ]
            return {
                "stage": 3,
                "title": __("第三章 ・ 书院密墨雪冤案"),
                "loc_id": "academy",
                "loc_name": __("清风书院"),
                "need_night": False,
                "event_label": "evt_main_3",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 3:
            conds = [
                (__("柳如烟好感 >= 40"), heroines["liu"]["aff"] >= 40),
                (__("自身声望 >= 50"), reputation >= 50),
            ]
            return {
                "stage": 4,
                "title": __("第四章 ・ 红楼密账花魁托"),
                "loc_id": "brothel",
                "loc_name": __("醉红楼（夜晚）"),
                "need_night": True,
                "event_label": "evt_main_4",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 4:
            conds = [
                (__("青衣女密探・沈听雨突破 40 锁（莫逆之交）"), heroines["shen"]["aff_cap"] >= 60),
                (__("持有剧情奇物【醉红楼密账玉签】"), has_key_item("ledger_tag")),
            ]
            return {
                "stage": 5,
                "title": __("第五章 ・ 青衣截报识毒谋"),
                "loc_id": "market",
                "loc_name": __("烟雨集市"),
                "need_night": False,
                "event_label": "evt_main_5",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 5:
            conds = [
                (__("断刀侠女・顾清霜突破 40 锁（莫逆之交）"), heroines["gu"]["aff_cap"] >= 60),
                (__("小桃好感 >= 50"), heroines["xiao"]["aff"] >= 50),
            ]
            return {
                "stage": 6,
                "title": __("第六章 ・ 秘道夺钥双合璧"),
                "loc_id": "forest",
                "loc_name": __("烟雨溪林"),
                "need_night": False,
                "event_label": "evt_main_6",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 6:
            conds = [
                (__("苏清雪、柳如烟、小桃好感均 >= 55"), heroines["lin"]["aff"] >= 55 and heroines["liu"]["aff"] >= 55 and heroines["xiao"]["aff"] >= 55),
                (__("三位江湖侠女均突破 40 锁（莫逆之交）"), heroines["gu"]["aff_cap"] >= 60 and heroines["shen"]["aff_cap"] >= 60 and heroines["lu"]["aff_cap"] >= 60),
            ]
            return {
                "stage": 7,
                "title": __("第七章 ・ 子夜总攻破伏击"),
                "loc_id": "manor",
                "loc_name": __("少侠府邸（夜晚）"),
                "need_night": True,
                "event_label": "evt_main_7",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        elif main_quest_stage == 7:
            conds = [
                (__("已击退子夜总攻并等待至第 28~29 日夜晚"), day >= 28),
            ]
            return {
                "stage": 8,
                "title": __("第八章 ・ 黎明誓约定公堂"),
                "loc_id": "manor",
                "loc_name": __("少侠府邸（夜晚）"),
                "need_night": True,
                "event_label": "evt_main_8",
                "conds": conds,
                "ready": all(ok for _, ok in conds),
            }
        else:
            return {
                "stage": 9,
                "title": __("终章就绪 ・ 静待第三十日公堂启封"),
                "loc_id": None,
                "loc_name": __("第 30 日自动触发"),
                "need_night": False,
                "event_label": None,
                "conds": [(__("八章主线与终夜誓约皆已圆满！静候第三十日公堂大审判"), True)],
                "ready": False,
            }

    def available_main_quest(loc_id):
        info = main_quest_info()
        if not info["ready"] or info["loc_id"] != loc_id:
            return None
        if info["need_night"] and current_period() != "夜晚":
            return None
        return info["event_label"]

    # --- 19 个子区域房间日程与闺房准入（单一数据源） ---
    def get_location_meta(loc_id):
        for loc in LOCATIONS:
            if loc["id"] == loc_id:
                return loc
        return LOCATIONS[0]

    def default_room_for_location(loc_id):
        return get_location_meta(loc_id)["rooms"][0]

    def can_enter_room(room_id):
        owner = ROOMS[room_id].get("boudoir_owner")
        if owner is None or owner == "xiao":
            return True, ""
        if heroines[owner]["aff_cap"] >= 40:
            return True, ""
        cname = CHAR_META[owner]["name"]
        return False, trf(_("尚与{name}处于初识阶段，突破 20 好感阶梯后方可获准步入她的闺房。"), name=tr(cname))

    def chars_at_room(room_id):
        p = current_period()
        result = []
        # 苏清雪：上午讲堂、下午藏经阁、夜晚（突破20后）清雪闺房
        if room_id == "academy_hall" and p == "上午":
            result.append("lin")
        elif room_id == "academy_library" and p == "下午":
            result.append("lin")
        elif room_id == "academy_lin_room" and p == "夜晚" and heroines["lin"]["aff_cap"] >= 40:
            result.append("lin")

        # 柳如烟：下午（突破20后在闺房，否则一楼花厅）；夜晚（突破60后在闺房，否则二楼雅间）
        if room_id == "brothel_hall" and p == "下午" and heroines["liu"]["aff_cap"] < 40:
            result.append("liu")
        elif room_id == "brothel_liu_room" and p == "下午" and heroines["liu"]["aff_cap"] >= 40:
            result.append("liu")
        elif room_id == "brothel_vip" and p == "夜晚" and heroines["liu"]["aff_cap"] < 80:
            result.append("liu")
        elif room_id == "brothel_liu_room" and p == "夜晚" and heroines["liu"]["aff_cap"] >= 80:
            result.append("liu")

        # 小桃：上午温泉浴池、下午集市主街、夜晚府邸小桃闺房
        if room_id == "hotspring_pool" and p == "上午":
            result.append("xiao")
        elif room_id == "market_street" and p == "下午":
            result.append("xiao")
        elif room_id == "manor_xiao_room" and p == "夜晚":
            result.append("xiao")

        # 顾清霜（断刀侠女）：白日烟雨溪畔、夜晚野外溪林竹舍
        if room_id == "forest_stream" and p in ("上午", "下午"):
            result.append("gu")
        elif room_id == "forest_hut" and p == "夜晚":
            result.append("gu")

        # 沈听雨（青衣女密探）：上午集市茶摊、下午野外青松林地、夜晚醉红楼二楼雅间
        if room_id == "market_teahouse" and p == "上午":
            result.append("shen")
        elif room_id == "forest_woods" and p == "下午":
            result.append("shen")
        elif room_id == "brothel_vip" and p == "夜晚":
            result.append("shen")

        # 陆晚晴（云游医仙）：上午书院藏经阁、下午后山药坡、夜晚野外药泉别院
        if room_id == "academy_library" and p == "上午":
            result.append("lu")
        elif room_id == "hotspring_herb" and p == "下午":
            result.append("lu")
        elif room_id == "hotspring_villa" and p == "夜晚":
            result.append("lu")

        return result

    def chars_at_location(loc_id):
        result = []
        for rid in get_location_meta(loc_id)["rooms"]:
            for cid in chars_at_room(rid):
                if cid not in result:
                    result.append(cid)
        return result

    def room_has_breakthrough(room_id):
        loc_id = ROOMS[room_id]["loc_id"]
        for cid in chars_at_room(room_id):
            if available_breakthrough(cid, loc_id):
                return True
        return False

    def char_current_room(char_id):
        for rid in ROOMS:
            if char_id in chars_at_room(rid):
                return rid
        return None

    def breakthrough_hint(char_id):
        h = heroines[char_id]
        cap = h["aff_cap"]
        if is_heroine_completed(char_id):
            return __("★ 已完全攻略（行动力上限 +1 已生效），静待携手终局！")
        if h["aff"] < cap:
            return trf(_("继续提升好感至 {cap} 即可开启下一阶段突破试炼。"), cap=cap)

        if char_id == "lin":
            if cap == 20:
                return __("突破条件：才情 >= 25，白日前往【清风书院】。")
            if cap == 40:
                return __("突破条件：才情 >= 65，夜晚前往【清风书院】。")
            if cap == 60:
                return __("突破条件：苏清雪信任 >= 25，前往【清风书院】。")
            if cap == 80:
                return __("突破条件：苏清雪信任 >= 40，夜晚前往【清风书院】。")
            if cap == 100:
                return __("完全攻略终极突破：苏清雪信任 >= 55，夜晚前往【清风书院】（行动力上限 +1）。")
        elif char_id == "liu":
            if cap == 20:
                return __("突破条件：声望 >= 20（或携带银两），夜晚前往【醉红楼】。")
            if cap == 40:
                return __("突破条件：声望 >= 65，夜晚前往【醉红楼】。")
            if cap == 60:
                return __("突破条件：柳如烟信任 >= 25，夜晚前往【醉红楼】。")
            if cap == 80:
                return __("突破条件：柳如烟信任 >= 40，夜晚前往【醉红楼】。")
            if cap == 100:
                return __("完全攻略终极突破：柳如烟信任 >= 55，夜晚前往【醉红楼】（行动力上限 +1）。")
        elif char_id == "xiao":
            if cap == 20:
                return __("突破条件：白日前往【后山温泉】。")
            if cap == 40:
                return __("突破条件：白日前往【后山温泉】。")
            if cap == 60:
                return __("突破条件：小桃信任 >= 25，夜晚前往【府邸休整】。")
            if cap == 80:
                return __("突破条件：小桃信任 >= 40，夜晚前往【府邸休整】。")
            if cap == 100:
                return __("完全攻略终极突破：小桃信任 >= 55，夜晚前往【府邸休整】（行动力上限 +1）。")
        elif char_id == "gu":
            if cap == 20:
                return __("突破条件：前往【烟雨溪林】与顾清霜试刀结交。")
            if cap == 40:
                return __("突破条件：顾清霜信任 >= 15，前往【烟雨溪林】共论刀意。")
            if cap == 60:
                return __("突破条件：顾清霜信任 >= 30，夜晚前往【烟雨溪林】月下卸甲。")
            if cap >= 80:
                return __("完全攻略终极突破：好感满 100 且顾清霜信任 >= 50，夜晚前往【烟雨溪林】（行动力上限 +1）。")
        elif char_id == "shen":
            if cap == 20:
                return __("突破条件：前往【烟雨集市】或夜晚【醉红楼】与沈听雨对暗号。")
            if cap == 40:
                return __("突破条件：声望 >= 45 且沈听雨信任 >= 15，前往其驻点。")
            if cap == 60:
                return __("突破条件：沈听雨信任 >= 30，夜晚前往【醉红楼】密阁私语。")
            if cap >= 80:
                return __("完全攻略终极突破：好感满 100 且沈听雨信任 >= 50，夜晚前往【醉红楼】（行动力上限 +1）。")
        elif char_id == "lu":
            if cap == 20:
                return __("突破条件：上午【清风书院】或下午【后山温泉】与陆晚晴辨药。")
            if cap == 40:
                return __("突破条件：才情 >= 45 且陆晚晴信任 >= 15，前往其驻点。")
            if cap == 60:
                return __("突破条件：陆晚晴信任 >= 30，下午或夜晚前往【后山温泉】共试灵泉。")
            if cap >= 80:
                return __("完全攻略终极突破：好感满 100 且陆晚晴信任 >= 50，夜晚前往【后山温泉】（行动力上限 +1）。")
        return ""

    def available_breakthrough(char_id, loc_id=None):
        h = heroines[char_id]
        cap = h["aff_cap"]
        if is_heroine_completed(char_id) or h["aff"] < cap:
            return None
        p = current_period()
        if loc_id is not None and char_id not in chars_at_location(loc_id):
            return None

        if char_id == "lin":
            if cap == 20 and talent >= 25 and p in ("上午", "下午") and (loc_id in (None, "academy")):
                return "evt_lin_20"
            if cap == 40 and talent >= 65 and p == "夜晚" and (loc_id in (None, "academy")):
                return "evt_lin_40"
            if cap == 60 and h["trust"] >= 25 and (loc_id in (None, "academy")):
                return "evt_lin_60"
            if cap == 80 and h["trust"] >= 40 and p == "夜晚" and (loc_id in (None, "academy")):
                return "evt_lin_80"
            if cap == 100 and h["trust"] >= 55 and p == "夜晚" and (loc_id in (None, "academy")):
                return "evt_lin_100"
        elif char_id == "liu":
            if cap == 20 and (reputation >= 20 or silver >= brothel_song_price()) and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_liu_20"
            if cap == 40 and reputation >= 65 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_liu_40"
            if cap == 60 and h["trust"] >= 25 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_liu_60"
            if cap == 80 and h["trust"] >= 40 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_liu_80"
            if cap == 100 and h["trust"] >= 55 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_liu_100"
        elif char_id == "xiao":
            if cap == 20 and p in ("上午", "下午") and (loc_id in (None, "hotspring")):
                return "evt_xiao_20"
            if cap == 40 and p in ("上午", "下午") and (loc_id in (None, "hotspring")):
                return "evt_xiao_40"
            if cap == 60 and h["trust"] >= 25 and p == "夜晚" and (loc_id in (None, "manor")):
                return "evt_xiao_60"
            if cap == 80 and h["trust"] >= 40 and p == "夜晚" and (loc_id in (None, "manor")):
                return "evt_xiao_80"
            if cap == 100 and h["trust"] >= 55 and p == "夜晚" and (loc_id in (None, "manor")):
                return "evt_xiao_100"
        elif char_id == "gu":
            if cap == 20 and (loc_id in (None, "forest")):
                return "evt_gu_20"
            if cap == 40 and h["trust"] >= 15 and (loc_id in (None, "forest")):
                return "evt_gu_40"
            if cap == 60 and h["trust"] >= 30 and p == "夜晚" and (loc_id in (None, "forest")):
                return "evt_gu_60"
            if cap == 100 and h["trust"] >= 50 and p == "夜晚" and (loc_id in (None, "forest")):
                return "evt_gu_100"
        elif char_id == "shen":
            if cap == 20 and (loc_id in (None, "market", "forest", "brothel")):
                return "evt_shen_20"
            if cap == 40 and reputation >= 45 and h["trust"] >= 15 and (loc_id in (None, "market", "forest", "brothel")):
                return "evt_shen_40"
            if cap == 60 and h["trust"] >= 30 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_shen_60"
            if cap == 100 and h["trust"] >= 50 and p == "夜晚" and (loc_id in (None, "brothel")):
                return "evt_shen_100"
        elif char_id == "lu":
            if cap == 20 and (loc_id in (None, "academy", "hotspring")):
                return "evt_lu_20"
            if cap == 40 and talent >= 45 and h["trust"] >= 15 and (loc_id in (None, "academy", "hotspring")):
                return "evt_lu_40"
            if cap == 60 and h["trust"] >= 30 and p in ("下午", "夜晚") and (loc_id in (None, "hotspring")):
                return "evt_lu_60"
            if cap == 100 and h["trust"] >= 50 and p == "夜晚" and (loc_id in (None, "hotspring")):
                return "evt_lu_100"
        return None

    def location_has_event(loc_id):
        for cid in chars_at_location(loc_id):
            if available_breakthrough(cid, loc_id):
                return True
        return False

    # --- 时段推进与跨日重置（免费恢复改为每日限 1 次） ---
    def advance_period():
        global period_index
        for cid in CHAR_ORDER:
            heroines[cid]["period_actions"] = 0
        if period_index < len(PERIODS) - 1:
            period_index += 1
            rec = recover_stamina(10)
            ap_now = refill_ap_for_period()
            renpy.notify(trf(_("进入【{period}】，行动力已补满（{ap}点），小憩恢复体力 +{rec}"), period=tr(current_period()), ap=ap_now, rec=rec))
            return False
        return True

    def start_new_day():
        global day, period_index, stamina, energy, spring_bonus_used, spring_used_this_period, kitchen_tea_used, villa_bath_used, morning_run_used
        day += 1
        period_index = 0
        roll_daily_weather_and_deal()
        stamina = get_max_stamina()
        energy = get_max_energy()
        refill_ap_for_period()
        spring_bonus_used = False
        spring_used_this_period = False
        kitchen_tea_used = False
        villa_bath_used = False
        morning_run_used = False
        status_acted_today.clear()
        for cid in CHAR_ORDER:
            heroines[cid]["gifted_today"] = False
            heroines[cid]["interacted_today"] = False
            heroines[cid]["period_actions"] = 0
        daily_summary["silver"] = 0
        daily_summary["talent"] = 0
        daily_summary["reputation"] = 0
        daily_summary["actions_done"] = 0
        daily_summary["pending_sp_items"] = []
        daily_summary["settled_sp_today"] = 0
        daily_summary["events"] = []

    # --- 深度互动回合引擎（升级：少侠蓄势同步极乐 + 暗处/夜探警戒潜行博弈） ---
    def interact_energy_cost(base_cost):
        if adult_consent:
            return max(4, base_cost - skill_lv("charm") * 2)
        return base_cost

    def interact_mood_mult():
        mult = 1.0
        if adult_consent:
            mult += skill_lv("charm") * 0.25
        if total_sp >= 340:
            mult += 0.25
        return mult

    def interact_alert_mult():
        slv = skill_lv("stealth_art") if adult_consent else 0
        return max(0.25, 1.0 - slv * 0.25)

    def is_interact_synced():
        if has_key_item("love_knot"):
            return (interact_mood >= 75 and interact_hero_arousal >= 75)
        return (interact_mood >= 85 and interact_hero_arousal >= 80)

    def init_interaction(char_id, room_id=None):
        global interact_char, interact_mood, interact_guard, interact_hero_arousal
        global interact_alert, interact_has_alert, interact_room_name, interact_busted
        global interact_turns, interact_log, interact_ready_adult
        global interact_pop_text, interact_pop_seq
        interact_char = char_id
        h = heroines[char_id]
        interact_mood = 15
        interact_hero_arousal = 15
        interact_alert = 0
        interact_busted = False
        interact_room_name = ROOMS[room_id]["name"] if (room_id and room_id in ROOMS) else _("雅室")

        # 非专属闺房或尚未突破 60 锁的夜探闺房均启用【周遭警戒条】增加背德紧张感
        is_private_boudoir = (room_id in ROOMS and ROOMS[room_id].get("boudoir_owner") == char_id and h["aff_cap"] >= 80)
        interact_has_alert = (not is_private_boudoir)

        talent_bonus = 20 if talent >= 180 else (15 if talent >= 130 else (10 if talent >= 80 else 0))
        whisper_bonus = (skill_lv("whisper") * 12) if adult_consent else 0
        incense_bonus = 15 if (adult_consent and has_key_item("orchid_incense")) else 0
        interact_guard = clamp(68 - int(h["aff"] * 0.40) - int(h["intimacy"] * 0.20) - talent_bonus - whisper_bonus - incense_bonus, 6, 75)
        interact_turns = 0
        interact_ready_adult = False
        interact_pop_text = ""
        interact_pop_seq = 0
        if interact_has_alert:
            interact_log = trf(_("你在【{room}】与{name}悄悄贴近！留神周遭警戒条莫要惊动旁人，将双方兴致与蓄势同步推高可获额外厚赏！"), room=tr(interact_room_name), name=tr(CHAR_META[char_id]["name"]))
        else:
            interact_log = trf(_("你与{name}在【{room}】独处相伴。控好双方兴致与蓄势达成【合欢同步】可触发额外 SP 与亲密暴击！"), name=tr(CHAR_META[char_id]["name"]), room=tr(interact_room_name))

    def _add_interact_alert(base_alert):
        global interact_alert, interact_busted
        if not interact_has_alert or base_alert <= 0:
            return 0
        da = max(2, int(round(base_alert * interact_alert_mult())))
        interact_alert = clamp(interact_alert + da, 0, 100)
        if interact_alert >= 100:
            interact_busted = True
        return da

    def do_interact_action(action_type):
        global interact_mood, interact_guard, interact_hero_arousal, interact_alert
        global interact_turns, interact_log, interact_ready_adult, interact_busted
        global interact_pop_text, interact_pop_col, interact_pop_seq
        if interact_busted:
            return
        cid = interact_char
        cname = CHAR_META[cid]["name"]
        mult = interact_mood_mult()
        old_m = interact_mood
        old_a = interact_hero_arousal
        old_g = interact_guard
        old_al = interact_alert

        if action_type == "soothe":
            cost = interact_energy_cost(8)
            if not spend_energy(cost):
                return
            w_mult = (1.0 + skill_lv("whisper") * 0.40) if adult_consent else 1.0
            dg = int(round(20 * w_mult))
            dm = int(round(12 * mult))
            interact_guard = clamp(interact_guard - dg, 0, 100)
            interact_mood = clamp(interact_mood + dm, 0, 100)
            interact_hero_arousal = clamp(interact_hero_arousal + 10, 0, 100)
            da = _add_interact_alert(6)
            interact_turns += 1
            a_txt = trf(_("，警戒 +{da}"), da=da) if da > 0 else ""
            if cid == "xiao":
                interact_log = trf(_("你轻抚小桃柔软发丝，低声说此刻心里「只看着你」，她耳根瞬间红透乖乖靠进怀里（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)
            elif cid == "lin":
                interact_log = trf(_("你替苏清雪拂平案角卷宗、在她耳畔低声轻唤芳名，清冷才女微微一颤耳尖泛红（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)
            elif cid == "liu":
                interact_log = trf(_("你轻执柳如烟纤腕柔声唤她真名，花魁卸下逢场笑意、眼波如水软进你怀中（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)
            elif cid == "gu":
                interact_log = trf(_("你温热掌心覆上顾清霜微凉的手背轻声宽慰，冷艳侠女虽别过脸却并未抽回手（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)
            elif cid == "shen":
                interact_log = trf(_("你笑着戳破沈听雨强装镇定的小破绽并贴近轻哄，俏密探难得羞红了耳垂（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)
            else:
                interact_log = trf(_("你轻嗅陆晚晴袖间兰露药香、柔声谢她日夜操劳，温润医仙双颊飞起动人薄红（心防 -{dg}，兴致 +{dm}，蓄势 +10{atxt}）。"), dg=dg, dm=dm, atxt=a_txt)

        elif action_type == "accompany":
            cost = interact_energy_cost(12)
            if not spend_energy(cost):
                return
            dm = int(round(22 * mult))
            dg = 8
            interact_mood = clamp(interact_mood + dm, 0, 100)
            interact_guard = clamp(interact_guard - dg, 0, 100)
            interact_hero_arousal = clamp(interact_hero_arousal + 18, 0, 100)
            da = _add_interact_alert(14)
            interact_turns += 1
            a_txt = trf(_("，警戒 +{da}"), da=da) if da > 0 else ""
            if cid == "lin":
                interact_log = trf(_("你为{name}研墨展纸、执手相伴，她眸中泛起柔和笑意（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)
            elif cid == "liu":
                interact_log = trf(_("你替{name}轻抚鬓发、和声应曲，她眼波流转愈发缱绻（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)
            elif cid == "xiao":
                interact_log = trf(_("你替{name}揉肩解乏、讲起江湖趣闻，她笑得眉眼弯弯（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)
            elif cid == "gu":
                interact_log = trf(_("你陪{name}擦拭断刀、共饮烈酒，冷峻眉宇染上几分暖意（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)
            elif cid == "shen":
                interact_log = trf(_("你与{name}对坐品茗、拆解江湖奇案，她眼中闪过赞赏与亲近（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)
            else:
                interact_log = trf(_("你陪{name}研磨药草、轻嗅兰香，她笑意温婉动人（兴致 +{dm}，心防 -{dg}，蓄势 +18{atxt}）。"), name=tr(cname), dm=dm, dg=dg, atxt=a_txt)

        elif action_type == "bold":
            cost = interact_energy_cost(15)
            if not spend_energy(cost):
                return
            interact_turns += 1
            if interact_guard <= 40:
                dm = int(round(34 * mult))
                interact_mood = clamp(interact_mood + dm, 0, 100)
                interact_hero_arousal = clamp(interact_hero_arousal + 28, 0, 100)
                da = _add_interact_alert(26)
                a_txt = trf(_("，警戒 +{da}"), da=da) if da > 0 else ""
                if cid == "xiao":
                    interact_log = trf(_("你把小桃拥入怀中贴近耳垂轻唤她的小名，她呼吸微乱软绵绵攥住你的衣襟（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
                elif cid == "lin":
                    interact_log = trf(_("你从背后轻环苏清雪纤腰贴近耳廓低语，端庄才女羞得咬紧红唇浑身轻颤（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
                elif cid == "liu":
                    interact_log = trf(_("你反客为主扣住柳如烟皓腕揽入怀中轻吻颈侧，花魁娇喘着彻底失了从容（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
                elif cid == "gu":
                    interact_log = trf(_("你一把将顾清霜拉进滚烫胸膛紧拥不放，冷艳侠女耳根通红气息骤乱（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
                elif cid == "shen":
                    interact_log = trf(_("你贴着沈听雨耳垂故意提起门外声息反撩，密探心跳狂飙软靠在你臂弯（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
                else:
                    interact_log = trf(_("你俯身轻吻陆晚晴散发草木清香的锁骨，温润医仙眼波迷离轻揪你衣袖（兴致 +{dm}，蓄势 +28{atxt}）！"), dm=dm, atxt=a_txt)
            else:
                interact_guard = clamp(interact_guard + 10, 0, 100)
                interact_mood = clamp(interact_mood - 6, 0, 100)
                da = _add_interact_alert(22)
                a_txt = trf(_("，警戒 +{da}"), da=da) if da > 0 else ""
                interact_log = trf(_("气氛尚未水到渠成，{name}略显羞怯地轻推开半步（心防 +10，兴致 -6{atxt}）。建议先温言安抚。"), name=tr(cname), atxt=a_txt)

        elif action_type == "touch_art":
            cost = interact_energy_cost(16)
            if not spend_energy(cost):
                return
            interact_turns += 1
            t_lv = skill_lv("touch_art")
            if interact_guard <= 50:
                base_dm = 42 if t_lv == 1 else 55
                balm_mult = 1.20 if has_key_item("spring_balm") else 1.0
                dm = int(round(base_dm * mult * balm_mult))
                bonus_int = 3 if t_lv == 1 else 5
                interact_mood = clamp(interact_mood + dm, 0, 100)
                interact_guard = clamp(interact_guard - 12, 0, 100)
                interact_hero_arousal = clamp(interact_hero_arousal + 30, 0, 100)
                da = _add_interact_alert(24)
                a_txt = trf(_("，警戒 +{da}"), da=da) if da > 0 else ""
                change_intimacy(cid, bonus_int)
                if cid == "xiao":
                    interact_log = trf(_("【秘术推拿】你指尖轻柔摩挲小桃敏感的耳后与肩颈，她娇喘着整个人软进你怀中（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
                elif cid == "lin":
                    interact_log = trf(_("【秘术推拿】你温热指腹顺着苏清雪雪白颈侧与肩线慢揉，清冷才女强忍娇吟双颊潮红（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
                elif cid == "liu":
                    interact_log = trf(_("【秘术推拿】你指尖沿着柳如烟玲珑腰线与肩胛徐徐游走，花魁软若无骨轻呼讨饶（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
                elif cid == "gu":
                    interact_log = trf(_("【秘术推拿】你滚烫掌心替顾清霜揉散肩背筋骨暗结，冷面侠女喉间溢出哑声轻叹（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
                elif cid == "shen":
                    interact_log = trf(_("【秘术推拿】你精准点按沈听雨最敏感的耳后与腰窝，俏密探浑身发麻彻底缴械（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
                else:
                    interact_log = trf(_("【秘术推拿】你学着陆晚晴的手法沾香露循经慢揉，医仙眉眼醉软反过来紧紧挽住你（兴致 +{dm}，心防 -12，蓄势 +30，额外亲密 +{bint}{atxt}）！"), dm=dm, bint=bonus_int, atxt=a_txt)
            else:
                interact_guard = clamp(interact_guard + 6, 0, 100)
                da = _add_interact_alert(18)
                interact_log = trf(_("{name}尚有几分戒备，未能让你贴近推拿（心防 +6）。需先将心防降至 50 以下。"), name=tr(cname))

        elif action_type == "calm_breath":
            # 控气缓急：恢复少量精力、微降蓄势防溢出、顺带稳住警戒
            rec_e = recover_energy(5)
            interact_hero_arousal = clamp(interact_hero_arousal - 18, 0, 100)
            if interact_has_alert:
                interact_alert = clamp(interact_alert - 10, 0, 100)
            interact_turns += 1
            interact_log = trf(_("你暗运吐纳平复心神（精力 +{rec_e}，蓄势 -18{atxt}），从容等待与{name}合欢同步的最佳时机！"), rec_e=rec_e, atxt=__("，警戒 -10") if interact_has_alert else "", name=tr(cname))

        elif action_type == "stealth_hush":
            cost = interact_energy_cost(5)
            if not spend_energy(cost):
                return
            slv = skill_lv("stealth_art") if adult_consent else 0
            drop = 24 + slv * 10
            interact_alert = clamp(interact_alert - drop, 0, 100)
            interact_turns += 1
            interact_log = trf(_("【屏息听风】你拉着{name}轻伏暗处屏住呼吸，待门外脚步声渐远方才舒了口气（周遭警戒 -{drop}）！"), name=tr(cname), drop=drop)

        # 生成真实差值飘字与轻柔心动反馈音
        dm_net = interact_mood - old_m
        da_net = interact_hero_arousal - old_a
        dg_net = interact_guard - old_g
        dal_net = interact_alert - old_al
        parts = []
        if dm_net != 0:
            parts.append(trf(_("兴致 {v:+d}"), v=dm_net))
        if da_net != 0:
            parts.append(trf(_("蓄势 {v:+d}"), v=da_net))
        if dg_net != 0:
            parts.append(trf(_("心防 {v:+d}"), v=dg_net))
        if dal_net != 0:
            parts.append(trf(_("警戒 {v:+d}"), v=dal_net))
        interact_pop_text = " ・ ".join(parts) if parts else tr(_("轻柔相伴"))
        interact_pop_col = "#ff8585" if (interact_busted or dm_net < 0) else ("#ffe680" if is_interact_synced() else "#ffb8d8")
        interact_pop_seq += 1

        if interact_busted:
            renpy.sound.play("audio/sfx/sfx_fish_miss.wav")
            interact_log = trf(_("【糟糕！惊动旁人！】门外忽然传来巡夜与行人的脚步声，{name}脸颊绯红连忙抽身整理衣襟，本次互动被迫收场！"), name=tr(cname))
            return

        renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
        h = heroines[cid]
        if interact_mood >= 100 and h["aff_cap"] >= 40:
            interact_ready_adult = True

    def finish_interaction():
        cid = interact_char
        h = heroines[cid]
        h["interacted_today"] = True
        record_daily_action()
        if interact_busted:
            change_intimacy(cid, 1)
            return {
                "perfect": False,
                "synced": False,
                "thrill": False,
                "busted": True,
                "bonus_sp": 0,
                "intimacy": 1,
            }

        perfect = (interact_mood >= 100)
        synced = is_interact_synced()
        thrill = (interact_has_alert and interact_alert >= 50 and interact_mood >= 80)

        if perfect:
            int_gain = 11
        elif interact_mood >= 60:
            int_gain = 7
        else:
            int_gain = 3

        bonus_sp = 0
        if synced:
            int_gain += 6
            bonus_sp += 5
        if thrill:
            int_gain += 4
            bonus_sp += 4
        if bonus_sp > 0:
            grant_sp(bonus_sp)

        change_intimacy(cid, int_gain)
        return {
            "perfect": perfect,
            "synced": synced,
            "thrill": thrill,
            "busted": False,
            "bonus_sp": bonus_sp,
            "intimacy": int_gain,
        }

    def fetish_unlock_stage(char_id):
        """
        返回该佳人私密癖好解锁阶段：
        0: 未解锁；1: 已窥见心动软肋（突破20锁）；2: 完整解锁私密癖好与最心动姿态（突破60锁或亲密>=25）。
        """
        h = heroines[char_id]
        if h["aff_cap"] >= 80 or h["intimacy"] >= 25:
            return 2
        if h["aff_cap"] >= 40:
            return 1
        return 0

    def adult_scene_rewards(char_id, pose_id="pose_basic"):
        nlv = skill_lv("night_bliss")
        pmeta = POSES[pose_id]
        is_fav_pose = (CHAR_META[char_id].get("fav_pose") == pose_id)
        aff_g = change_aff(char_id, 4)
        change_trust(char_id, 4)
        base_int = 12 + pmeta["int_bonus"] + (5 if is_fav_pose else 0)
        int_g = int(round(base_int * (1.0 + nlv * 0.40)))
        change_intimacy(char_id, int_g)
        sp_g = 8 + pmeta["sp_bonus"] + nlv * 5 + (3 if is_fav_pose else 0)
        rec_s = recover_stamina(nlv * 15) if nlv > 0 else 0
        return aff_g, int_g, sp_g, rec_s

