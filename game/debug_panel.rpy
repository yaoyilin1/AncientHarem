# ==============================================================================
# 开发者测试调试台（Debug Test Panel）
# ------------------------------------------------------------------------------
# 正式版本自动隐藏机制：
#   - 统一通过 data.rpy 中的 is_debug_panel_enabled() 在运行期实时判定
#     `bool(config.developer) and renpy.has_screen("debug_test_screen")`，
#     避免 init 阶段提前捕获 config.developer="auto" 导致正式版暴露测试台。
#   - 正式构建时 options.rpy 亦会将本文件排除在发行包外，实现双重保险。
#   - 开发期若需手动模拟正式版隐藏，在 data.rpy 中将 FORCE_DISABLE_DEBUG_PANEL 设为 True 即可。
# ==============================================================================

default debug_tab = "xiao"

init python:
    # 角色测试配置：每个角色关联的场景、突破档位、状态互动、双美奇遇与专属小游戏
    DEBUG_CHAR_SPEC = {
        "lin": {
            "rooms": ("academy_hall", "academy_library", "academy_lin_room"),
            "caps": (20, 40, 60, 80),
            "mg_label": "daily_mg_lin_math",
            "mg_name": _("书院算筹 ・ 考较问答"),
            "statuses": (("st_lin_ink", _("校勘古卷 ・ 红袖添香")),),
            "duos": (("evt_duo_lin_lu", _("双美奇遇 ・ 书院药香（清雪 × 晚晴）")),),
            "bg": "academy_day",
        },
        "liu": {
            "rooms": ("brothel_hall", "brothel_vip", "brothel_liu_room"),
            "caps": (20, 40, 60, 80),
            "mg_label": "daily_mg_liu_card",
            "mg_name": _("红楼拍花牌 ・ 花魁博戏"),
            "statuses": (("st_liu_comb", _("对镜卸钗 ・ 执梳挽发")),),
            "duos": (("evt_duo_liu_shen", _("双美奇遇 ・ 红楼夜酌（如烟 × 听雨）")),),
            "bg": "brothel_night",
        },
        "xiao": {
            "rooms": ("hotspring_pool", "market_street", "manor_xiao_room"),
            "caps": (20, 40, 60, 80),
            "mg_label": "daily_mg_xiao_dishes",
            "mg_name": _("灶间刷碗 ・ 府邸家务"),
            "statuses": (
                ("st_xiao_bath", _("灵泉戏水 ・ 隔雾递帕")),
                ("st_xiao_snack", _("煨桂花宵夜 ・ 并肩品尝")),
            ),
            "duos": (("evt_duo_xiao_gu", _("双美奇遇 ・ 灵泉双影（小桃 × 清霜）")),),
            "bg": "manor_xiao_room",
        },
        "gu": {
            "rooms": ("forest_stream", "forest_hut"),
            "caps": (20, 40, 60),
            "mg_label": "daily_mg_gu_train",
            "mg_name": _("溪畔练体 ・ 断刀呼吸"),
            "statuses": (("st_gu_blade", _("擦刀疗伤 ・ 论刀对饮")),),
            "duos": (("evt_duo_xiao_gu", _("双美奇遇 ・ 灵泉双影（小桃 × 清霜）")),),
            "bg": "forest_day",
        },
        "shen": {
            "rooms": ("market_teahouse", "forest_woods", "brothel_vip"),
            "caps": (20, 40, 60),
            "mg_label": "daily_mg_shen_bugs",
            "mg_name": _("竹林捕萤 ・ 捉虫特训"),
            "statuses": (("st_shen_tea", _("品茶听风 ・ 对弈暗语")),),
            "duos": (("evt_duo_liu_shen", _("双美奇遇 ・ 红楼夜酌（如烟 × 听雨）")),),
            "bg": "market_bg",
        },
        "lu": {
            "rooms": ("academy_library", "hotspring_herb", "hotspring_villa"),
            "caps": (20, 40, 60),
            "mg_label": "daily_mg_lu_herbs",
            "mg_name": _("药庐辨草 ・ 翻牌配伍"),
            "statuses": (("st_lu_herb", _("采露配药 ・ 合辨奇草")),),
            "duos": (("evt_duo_lin_lu", _("双美奇遇 ・ 书院药香（清雪 × 晚晴）")),),
            "bg": "hotspring_day",
        },
    }

    # --- 安全独立上下文调度：测完自动回到测试台，绝不破坏主循环调用栈 ---
    def debug_run_label(target_label, args=(), prepare_adult=False, bg_room=None, show_char=None, notify_ret=False):
        global adult_consent, stamina, energy
        if prepare_adult:
            adult_consent = True
            for pid in ("pose_curtain", "pose_screen", "pose_spring"):
                if skills.get(pid, 0) < 1:
                    skills[pid] = 1
        stamina = max(stamina, get_max_stamina())
        energy = max(energy, get_max_energy())
        ret = renpy.call_in_new_context(
            "debug_context_runner",
            target_label,
            args,
            bg_room,
            show_char,
        )
        if notify_ret:
            renpy.notify(trf(_("【测试完成】{lbl} 返回值：{res}"), lbl=target_label, res=ret))

    def debug_run_deep_interact(char_id, force_alert=False):
        global adult_consent, stamina, energy
        adult_consent = True
        if heroines[char_id]["aff_cap"] < 100:
            heroines[char_id]["aff_cap"] = 100
        energy = max(energy, get_max_energy())
        room_id = "brothel_vip" if force_alert else DEBUG_CHAR_SPEC[char_id]["rooms"][-1]
        renpy.call_in_new_context("debug_deep_interact_runner", char_id, room_id, force_alert)

    def debug_run_pose_direct(char_id, pose_id):
        global adult_consent
        adult_consent = True
        if heroines[char_id]["aff_cap"] < 100:
            heroines[char_id]["aff_cap"] = 100
        for pid in ("pose_curtain", "pose_screen", "pose_spring"):
            skills[pid] = 1
        renpy.call_in_new_context("debug_pose_direct_runner", char_id, pose_id)

    # --- 快捷状态/数值调试函数 ---
    def debug_boost_char(char_id, delta=20, max_all=False):
        h = heroines[char_id]
        if max_all:
            h["aff_cap"] = 100
            h["aff"] = 100
            h["trust"] = 100
            h["intimacy"] = max(h["intimacy"], 80)
            renpy.notify(trf(_("【测试】{name} 已满好感/满锁/满信任！"), name=tr(CHAR_META[char_id]["name"])))
        else:
            h["aff_cap"] = min(100, max(h["aff_cap"], h["aff"] + delta))
            h["aff"] = clamp(h["aff"] + delta, 0, 100)
            h["trust"] = clamp(h["trust"] + 15, 0, 100)
            renpy.notify(trf(_("【测试】{name} 好感 +{d}、信任 +15（当前 {aff}/{cap}）"), name=tr(CHAR_META[char_id]["name"]), d=delta, aff=h["aff"], cap=h["aff_cap"]))

    def debug_toggle_char_task(char_id):
        t = get_char_daily_task(char_id)
        new_mode = "item" if (t and t.get("mode") == "minigame") else "minigame"
        entry = dict(DAILY_CHAR_TASKS[char_id][new_mode])
        entry["char_id"] = char_id
        entry["done"] = False
        daily_char_tasks[char_id] = entry
        renpy.notify(trf(_("【测试】{name} 今日任务切换为：{title}"), name=tr(CHAR_META[char_id]["name"]), title=tr(entry["title"])))

    def debug_reset_char_today(char_id):
        h = heroines[char_id]
        h["gifted_today"] = False
        h["interacted_today"] = False
        h["period_actions"] = 0
        t = get_char_daily_task(char_id)
        if t:
            t["done"] = False
        for sid, _st_label in DEBUG_CHAR_SPEC[char_id]["statuses"]:
            status_acted_today.discard(sid)
        renpy.notify(trf(_("【测试】已重置 {name} 今日全部互动、赠礼与任务次数。"), name=tr(CHAR_META[char_id]["name"])))

    def debug_cheat_resources():
        global stamina, energy, silver, talent, reputation, sp, total_sp
        stamina = get_max_stamina()
        energy = get_max_energy()
        refill_ap_for_period()
        silver += 1000
        talent = min(200, talent + 50)
        reputation = min(200, reputation + 50)
        sp += 100
        total_sp += 100
        # 补充全星级物资各 2 件 + 鱼饵 20 + 捕虫网 15 + 全道具各 3 件，方便测试交付与赠礼
        for iid in ITEM_ORDER:
            inventory[iid] = inventory.get(iid, 0) + (20 if iid == "bait" else (15 if iid == "bug_net" else 3))
        for gid in GOODS_ORDER:
            goods_bag[gid] = goods_bag.get(gid, 0) + 2
        renpy.notify(__("【测试】体精与行动力已回满，+1000银、+50才/声、+100SP、全道具物资已入囊！"))

    def debug_unlock_everything():
        global adult_consent, adult_unlocked, main_quest_stage
        adult_consent = True
        adult_unlocked = True
        for cid in CHAR_ORDER:
            heroines[cid]["aff_cap"] = 100
            heroines[cid]["aff"] = 100
            heroines[cid]["trust"] = 100
            heroines[cid]["intimacy"] = 100
            completed_heroines.add(cid)
        for sid, sk in SKILLS.items():
            skills[sid] = sk["max_lv"]
        for gid in GEAR_ORDER:
            owned_gears.add(gid)
        for kid in KEY_ITEM_ORDER:
            key_items.add(kid)
        for clid in CLUE_META:
            clues.add(clid)
        refill_ap_for_period()
        renpy.notify(__("【测试】全员满好感完全攻略、满行动力、全技艺、全装备、全奇物、全线索已解锁！"))

    def debug_set_weather(w):
        global weather
        weather = w
        renpy.notify(trf(_("【测试】天气已切换为：{w}"), w=tr(w)))

    def debug_set_period(idx):
        global period_index
        period_index = clamp(idx, 0, len(PERIODS) - 1)
        renpy.notify(trf(_("【测试】时段已切换为：{p}"), p=tr(PERIODS[period_index])))

    def debug_jump_day(target_day):
        global day, period_index, stamina, energy
        day = clamp(int(target_day), 1, MAX_DAYS)
        period_index = 0
        stamina = get_max_stamina()
        energy = get_max_energy()
        roll_daily_char_tasks()
        renpy.notify(trf(_("【测试】已跳转至第 {d} 天上午，并刷新今日任务！"), d=day))


# ==============================================================================
# 独立上下文执行器（供测试台安全运行任意剧本/小游戏/深度互动/姿态）
# ==============================================================================
label debug_context_runner(target_label, args=(), bg_room=None, show_char=None):
    window auto
    if bg_room and bg_room in ROOMS:
        show expression Transform(ROOMS[bg_room]["img"], xysize=(1920, 1080)) as dbg_bg
    if show_char and show_char in CHAR_META:
        show expression CHAR_META[show_char]["sprite"] at sprite_right as active_char
    if len(args) == 0:
        call expression target_label
    elif len(args) == 1:
        call expression target_label pass (args[0])
    elif len(args) == 2:
        call expression target_label pass (args[0], args[1])
    return _return

label debug_deep_interact_runner(char_id, room_id, force_alert=False):
    window auto
    if room_id in ROOMS:
        show expression Transform(ROOMS[room_id]["img"], xysize=(1920, 1080)) as dbg_bg
    $ init_interaction(char_id, room_id)
    if force_alert:
        $ interact_has_alert = True
        $ interact_alert = 15
    call screen intimate_interact_screen
    $ _dbg_imode = _return
    $ _dbg_ires = finish_interaction()
    if _dbg_imode == "enter_adult":
        call expression ("adult_scene_" + char_id)
    else:
        $ renpy.notify(trf(_("【深度互动测试完成】亲密 +{i}，同步={s}，惊动={b}"), i=_dbg_ires["intimacy"], s=_dbg_ires["synced"], b=_dbg_ires["busted"]))
    return

label debug_pose_direct_runner(char_id, pose_id):
    window auto
    $ _pmeta = POSES[pose_id]
    $ _cname = tr(CHAR_META[char_id]["name"])
    $ _cg_id = cg_id_for(char_id, pose_id)
    $ _cg_img = find_cg_image(_cg_id)
    scene bg manor_xiao_room
    if _cg_img:
        show expression Transform(_cg_img, xysize=(1920, 1080)) as cg_art with dissolve
    else:
        show expression char_sprite(char_id, prefer_adult=True) at sprite_center as active_char with dissolve
    "【测试直达 ・ [_cname] ・ [_pmeta['name']!t]】"
    if char_id == "xiao":
        call xiao_intimate_pose_dialogue(pose_id)
    else:
        "[_pmeta['mood_text']!t]"
        "（当前角色该姿态使用通用槽位，CG ID：[_cg_id]）"
    return

# 从主菜单直达测试沙盒（仅开发期可见）
label debug_sandbox_entry:
    $ roll_daily_weather_and_deal()
    scene bg town_bg
    show screen status_hud
    call screen debug_test_screen
    jump map_loop


# ==============================================================================
# 开发者测试台主界面（按角色 / 小游戏 / 主线结局 / 全局数值分栏）
# ==============================================================================
screen debug_test_screen():
    modal True
    zorder 95

    key "K_F9" action Hide("debug_test_screen")
    key "K_ESCAPE" action Hide("debug_test_screen")

    add "#000000c8"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1760, 960)
        padding (28, 22)
        background "#14121cf8"

        vbox:
            xfill True
            yfill True
            spacing 14

            # 顶栏标题与关闭
            hbox:
                xfill True
                yalign 0.5
                vbox:
                    spacing 2
                    text _("【开发者测试基面 ・ 正式版自动隐藏】全角色事件 / 小游戏 / 机制直达调试台") size 30 bold True color "#e2b8ff"
                    text _("当前：第 [day]/[MAX_DAYS] 天 ・ [PERIODS[period_index]!t] ・ [weather!t]  |  银两 [silver]  |  才情 [talent]  |  声望 [reputation]  |  SP [sp]  |  主线 [main_quest_stage]/8  （F9 随时开关）") size 18 color "#cfc3db"
                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 12
                    textbutton _("自定义主角名讳"):
                        padding (18, 10)
                        background "#6e4e20"
                        hover_background "#946a2c"
                        text_size 19
                        text_color "#fff4d2"
                        action [SetVariable("player_name_input", player_display_name()), Show("player_naming_screen", can_cancel=True)]
                    textbutton _("关闭测试台 (F9)"):
                        padding (22, 10)
                        background "#542230"
                        hover_background "#7d3247"
                        text_size 20
                        text_color "#ffffff"
                        action Hide("debug_test_screen")

            # 主体：左栏导航 + 右栏测试面板
            hbox:
                xfill True
                yfill True
                spacing 18

                # 左侧角色与模块切换栏
                vbox:
                    xsize 260
                    spacing 8
                    text _("按角色测试") size 18 bold True color "#b9a8cc"
                    for _cid in CHAR_ORDER:
                        $ _cm = CHAR_META[_cid]
                        $ _ch = heroines[_cid]
                        $ _is_sel = (debug_tab == _cid)
                        button:
                            xfill True
                            padding (12, 10)
                            background ("#482f66" if _is_sel else "#221d2e")
                            hover_background "#5d3d85"
                            action SetVariable("debug_tab", _cid)
                            hbox:
                                spacing 10
                                yalign 0.5
                                add Transform(_cm["avatar"], xysize=(36, 36)) yalign 0.5
                                vbox:
                                    text "[_cm['name']!t]" size 20 bold True color _cm["color"]
                                    text _("好感 [_ch['aff']]/[_ch['aff_cap']] ・ 亲密 [_ch['intimacy']]") size 14 color "#d6cce0"

                    null height 6
                    text _("全局模块测试") size 18 bold True color "#b9a8cc"

                    textbutton _("少侠 & 劳作小游戏"):
                        xfill True
                        padding (14, 12)
                        background ("#482f66" if debug_tab == "hero_mg" else "#221d2e")
                        hover_background "#5d3d85"
                        text_size 19
                        text_color "#ffe085"
                        action SetVariable("debug_tab", "hero_mg")

                    textbutton _("主线 ・ 节庆 ・ 结局"):
                        xfill True
                        padding (14, 12)
                        background ("#482f66" if debug_tab == "story_all" else "#221d2e")
                        hover_background "#5d3d85"
                        text_size 19
                        text_color "#9be8b0"
                        action SetVariable("debug_tab", "story_all")

                    textbutton _("数值 / 天气 / 跳天"):
                        xfill True
                        padding (14, 12)
                        background ("#482f66" if debug_tab == "cheats" else "#221d2e")
                        hover_background "#5d3d85"
                        text_size 19
                        text_color "#99d6ff"
                        action SetVariable("debug_tab", "cheats")

                # 右侧滚动测试区
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    xsize 1420
                    yfill True

                    vbox:
                        xfill True
                        spacing 16

                        # ======================================================
                        # A. 单个佳人全量测试页签（跳过一切前置条件）
                        # ======================================================
                        if debug_tab in CHAR_ORDER:
                            $ _cid = debug_tab
                            $ _cm = CHAR_META[_cid]
                            $ _ch = heroines[_cid]
                            $ _spec = DEBUG_CHAR_SPEC[_cid]
                            $ _dt = get_char_daily_task(_cid)

                            # 1. 角色状态概览与速调栏
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#211b2ef0"
                                vbox:
                                    spacing 10
                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        hbox:
                                            spacing 14
                                            yalign 0.5
                                            add Transform(_cm["avatar"], xysize=(56, 56)) yalign 0.5
                                            vbox:
                                                text "[_cm['name']!t] ・ [_cm['title']!t]" size 26 bold True color _cm["color"]
                                                text _("好感：[_ch['aff']]/[_ch['aff_cap']]  |  信任：[_ch['trust']]  |  亲密：[_ch['intimacy']]  |  今日任务：[_dt['title']!t]（[_dt['mode']]）") size 18 color "#e0d6eb"
                                        textbutton _("详览档案"):
                                            xalign 1.0
                                            padding (16, 8)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 17
                                            text_color "#fff2cc"
                                            action Show("character_profile_screen", target_id=_cid)

                                    hbox:
                                        spacing 10
                                        textbutton _("好感 +20 / 信任 +15"):
                                            padding (16, 8)
                                            background "#2b523b"
                                            hover_background "#3c7352"
                                            text_size 17
                                            text_color "#e8fff0"
                                            action Function(debug_boost_char, _cid, 20, False)
                                        textbutton _("一键满好感/满锁/满信任"):
                                            padding (16, 8)
                                            background "#5c421a"
                                            hover_background "#825d24"
                                            text_size 17
                                            text_color "#fff2b8"
                                            action Function(debug_boost_char, _cid, 0, True)
                                        textbutton _("切换今日任务(小游戏/寻物)"):
                                            padding (16, 8)
                                            background "#2b425c"
                                            hover_background "#3c5e82"
                                            text_size 17
                                            text_color "#e0f2ff"
                                            action Function(debug_toggle_char_task, _cid)
                                        textbutton _("重置今日互动与任务"):
                                            padding (16, 8)
                                            background "#422d52"
                                            hover_background "#604278"
                                            text_size 17
                                            text_color "#f2e0ff"
                                            action Function(debug_reset_char_today, _cid)

                            # 2. 日常闲聊（按场景直达）
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("一、日常自由闲聊（按场景直达，跳过日程限制）") size 21 bold True color "#ffe085"
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        for _rid in _spec["rooms"]:
                                            textbutton _("闲聊：[ROOMS[_rid]['name']!t]"):
                                                padding (18, 10)
                                                background "#2c334a"
                                                hover_background "#404b6e"
                                                text_size 18
                                                text_color "#eef5ff"
                                                action Function(debug_run_label, _cid + "_daily_talk", (_rid,), False, _rid, _cid, False)

                            # 3. 专属每日小游戏 & 突破试炼（跳过所有前置）
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("二、专属每日小游戏 & 阶梯突破试炼（跳过体力与好感锁）") size 21 bold True color "#9be8b0"
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        textbutton _("【每日小游戏】[_spec['mg_name']!t]"):
                                            padding (20, 10)
                                            background "#265942"
                                            hover_background "#36805f"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Function(debug_run_label, _spec["mg_label"], (), False, _spec["rooms"][0], _cid, True)
                                        for _cap in _spec["caps"]:
                                            textbutton _("突破试炼：[_cap] 阶"):
                                                padding (18, 10)
                                                background "#3d4a26"
                                                hover_background "#596e36"
                                                text_size 18
                                                text_color "#f5ffd9"
                                                action Function(debug_run_label, "trial_" + _cid, (_cap,), False, _spec["rooms"][0], _cid, True)

                            # 4. 突破剧情 / 场景状态互动 / 双美奇遇 / 骤雨夜留宿
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("三、突破剧情 ・ 场景状态互动 ・ 双美奇遇 ・ 骤雨夜留宿（跳过条件）") size 21 bold True color "#99d6ff"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        for _cap in _spec["caps"]:
                                            textbutton _("突破剧情：[_cap] 阶"):
                                                padding (16, 10)
                                                background "#243f59"
                                                hover_background "#345c82"
                                                text_size 18
                                                text_color "#e6f5ff"
                                                action Function(debug_run_label, "evt_{}_{}".format(_cid, _cap), (), False, None, None, False)
                                        for _st_id, _st_name in _spec["statuses"]:
                                            textbutton _("状态互动：[_st_name!t]"):
                                                padding (16, 10)
                                                background "#2b4d52"
                                                hover_background "#3d6e75"
                                                text_size 18
                                                text_color "#e0fcff"
                                                action Function(debug_run_label, "handle_char_status_action", (_cid, _st_id), False, _spec["rooms"][0], _cid, False)
                                        for _duo_lbl, _duo_name in _spec["duos"]:
                                            textbutton "[_duo_name!t]":
                                                padding (16, 10)
                                                background "#4d2b4d"
                                                hover_background "#703d70"
                                                text_size 18
                                                text_color "#ffe6ff"
                                                action Function(debug_run_label, _duo_lbl, (), True, None, None, False)
                                        textbutton _("骤雨夜敲门留宿"):
                                            padding (16, 10)
                                            background "#363059"
                                            hover_background "#504785"
                                            text_size 18
                                            text_color "#e8e6ff"
                                            action Function(debug_run_label, "evt_rain_night_visit", (_cid,), True, None, None, False)
                                        if _cid == "xiao":
                                            textbutton _("彩蛋：小桃吃醋撒娇小剧场"):
                                                padding (16, 10)
                                                background "#5c2e46"
                                                hover_background "#854265"
                                                text_size 18
                                                text_color "#ffe6f2"
                                                action Function(debug_run_label, "evt_xiao_jealous", (), False, "manor_xiao_room", "xiao", False)

                            # 5. 深度互动 & 风月亲密直达（跳过风月开关/阶梯锁/秘姿）
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#291824f0"
                                vbox:
                                    spacing 10
                                    text _("四、深度互动 & 闺房风月亲密（自动跳过好感锁、风月门槛与秘姿解锁）") size 21 bold True color "#ff9ec4"
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        textbutton _("深度互动（普通私密房）"):
                                            padding (18, 10)
                                            background "#662945"
                                            hover_background "#943b64"
                                            text_size 18
                                            text_color "#fff0f6"
                                            action Function(debug_run_deep_interact, _cid, False)
                                        textbutton _("深度互动（暗处警戒模式）"):
                                            padding (18, 10)
                                            background "#73263d"
                                            hover_background "#a33656"
                                            text_size 18
                                            text_color "#ffe6ee"
                                            action Function(debug_run_deep_interact, _cid, True)
                                        textbutton _("完整闺房夜话（选姿态流程）"):
                                            padding (18, 10)
                                            background "#7d2e56"
                                            hover_background "#ad4077"
                                            text_size 18
                                            text_color "#fff5fa"
                                            action Function(debug_run_label, "adult_scene_" + _cid, (), True, None, None, False)

                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        for _pid in POSE_ORDER:
                                            $ _pm = POSES[_pid]
                                            textbutton _("姿态直达：[_pm['name']!t]"):
                                                padding (16, 9)
                                                background "#4d2038"
                                                hover_background "#753055"
                                                text_size 17
                                                text_color "#ffd6eb"
                                                action Function(debug_run_pose_direct, _cid, _pid)

                        # ======================================================
                        # B. 少侠 & 全套劳作/战斗/晨跑小游戏测试页签
                        # ======================================================
                        elif debug_tab == "hero_mg":
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("少侠专属锻炼 & 主线战斗小游戏") size 22 bold True color "#ffe085"
                                    hbox:
                                        spacing 12
                                        textbutton _("府邸庭院 ・ 晨跑吐纳"):
                                            padding (20, 12)
                                            background "#594420"
                                            hover_background "#85652f"
                                            text_size 19
                                            text_color "#fff8e0"
                                            action Function(debug_run_label, "daily_mg_hero_run", (), False, "manor_hall", None, True)
                                        textbutton _("月夜伏击 ・ 江湖对决"):
                                            padding (20, 12)
                                            background "#592424"
                                            hover_background "#853636"
                                            text_size 19
                                            text_color "#ffe8e8"
                                            action Function(debug_run_label, "minigame_ambush", (), False, "manor_hall", None, True)
                                        textbutton _("少侠详览档案"):
                                            padding (20, 12)
                                            background "#2b3e54"
                                            hover_background "#3e5978"
                                            text_size 19
                                            text_color "#e6f4ff"
                                            action Show("character_profile_screen", target_id="player")

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("三大劳作双层成功条测试（1~5 星目标星级直选）") size 22 bold True color "#9be8b0"
                                    hbox:
                                        spacing 10
                                        text _("溪畔垂钓：") size 19 color "#cfe6ff" yalign 0.5
                                        for _st in range(1, 6):
                                            $ _gn = GOODS["fish_{}".format(_st)]["name"]
                                            textbutton _("垂钓 [_st]星"):
                                                padding (16, 10)
                                                background "#21465c"
                                                hover_background "#31688a"
                                                text_size 17
                                                text_color "#ffffff"
                                                action Function(debug_run_label, "minigame_fishing", (_st, _gn), False, "forest_stream", None, True)
                                    hbox:
                                        spacing 10
                                        text _("山林砍柴：") size 19 color "#e8d6bd" yalign 0.5
                                        for _st in range(1, 6):
                                            $ _gn = GOODS["wood_{}".format(_st)]["name"]
                                            textbutton _("砍柴 [_st]星"):
                                                padding (16, 10)
                                                background "#4f3a20"
                                                hover_background "#755630"
                                                text_size 17
                                                text_color "#ffffff"
                                                action Function(debug_run_label, "minigame_woodcut", (_st, _gn), False, "forest_woods", None, True)
                                    hbox:
                                        spacing 10
                                        text _("后山采药：") size 19 color "#c8f0c8" yalign 0.5
                                        for _st in range(1, 6):
                                            $ _gn = GOODS["herb_{}".format(_st)]["name"]
                                            textbutton _("采药 [_st]星"):
                                                padding (16, 10)
                                                background "#244f34"
                                                hover_background "#35754d"
                                                text_size 17
                                                text_color "#ffffff"
                                                action Function(debug_run_label, "minigame_forage", (_st, _gn), False, "hotspring_herb", None, True)

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("六位佳人每日小游戏一键直达合集") size 22 bold True color "#ffd6eb"
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        for _cid in CHAR_ORDER:
                                            $ _sp = DEBUG_CHAR_SPEC[_cid]
                                            textbutton _("[CHAR_META[_cid]['name']!t]：[_sp['mg_name']!t]"):
                                                padding (18, 10)
                                                background "#3b2c4d"
                                                hover_background "#574173"
                                                text_size 18
                                                text_color "#fff2ff"
                                                action Function(debug_run_label, _sp["mg_label"], (), False, _sp["rooms"][0], _cid, True)

                        # ======================================================
                        # C. 主线八章 / 节庆危机 / 双美奇遇 / 六大结局直达
                        # ======================================================
                        elif debug_tab == "story_all":
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("主线四幕八章（跳过天数、奇物与好感门槛）") size 22 bold True color "#ffe085"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        textbutton _("第3日夜・旧宅异响"):
                                            padding (16, 10)
                                            background "#3d3320"
                                            hover_background "#5e4e30"
                                            text_size 18
                                            text_color "#fff5d6"
                                            action Function(debug_run_label, "evt_day3_key", (), True, None, None, False)
                                        for _m_lbl, _m_txt in (
                                            ("evt_main_1", _("第1章・溪林寒刃")),
                                            ("evt_main_2", _("第2章・后山炼露")),
                                            ("evt_main_3", _("第3章・书院密墨")),
                                            ("evt_main_4", _("第4章・红楼密账")),
                                            ("evt_main_5", _("第5章・青衣截报")),
                                            ("evt_main_6", _("第6章・秘道夺钥")),
                                            ("evt_main_7", _("第7章・子夜总攻")),
                                            ("evt_main_8", _("第8章・黎明誓约")),
                                            ("evt_main_8_multi_night", _("第29夜・多美温存")),
                                        ):
                                            textbutton "[_m_txt!t]":
                                                padding (16, 10)
                                                background "#2b3b52"
                                                hover_background "#3e5678"
                                                text_size 18
                                                text_color "#eef6ff"
                                                action Function(debug_run_label, _m_lbl, (), True, None, None, False)

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("节庆盛会 ・ 限时危机 ・ 双美奇遇") size 22 bold True color "#9be8b0"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        for _f_lbl, _f_txt in (
                                            ("evt_fest_lantern", _("第15日・烟雨灯会")),
                                            ("evt_plague_start", _("第21日・烟雨救疫爆发")),
                                            ("evt_plague_resolve", _("第21日・施药破疫分支")),
                                            ("evt_fest_moon", _("第25日・府邸赏月宴")),
                                            ("evt_duo_lin_lu", _("双美・书院药香")),
                                            ("evt_duo_liu_shen", _("双美・红楼夜酌")),
                                            ("evt_duo_xiao_gu", _("双美・灵泉双影")),
                                        ):
                                            textbutton "[_f_txt!t]":
                                                padding (16, 10)
                                                background "#24473b"
                                                hover_background "#346957"
                                                text_size 18
                                                text_color "#e8fff5"
                                                action Function(debug_run_label, _f_lbl, (), True, None, None, False)

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 10
                                    text _("第 30 日公堂终审 & 全 6 种结局直达") size 22 bold True color "#ff9ec4"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        for _e_lbl, _e_txt in (
                                            ("ending_finale", _("公堂三轮大审判（完整流程）")),
                                            ("ending_harem_true", _("大圆满真结局・齐人之福")),
                                            ("ending_lin_true", _("苏清雪真结局")),
                                            ("ending_liu_true", _("柳如烟真结局")),
                                            ("ending_xiao_true", _("小桃真结局")),
                                            ("ending_knights_true", _("江湖侠女特别结局")),
                                            ("ending_normal", _("普通结局・烟雨归客")),
                                        ):
                                            textbutton "[_e_txt!t]":
                                                padding (16, 10)
                                                background "#4d233a"
                                                hover_background "#753558"
                                                text_size 18
                                                text_color "#ffe8f3"
                                                action Function(debug_run_label, _e_lbl, (), True, None, None, False)

                        # ======================================================
                        # D. 全局数值 / 天气 / 时段 / 天数 / 系统状态速调
                        # ======================================================
                        else:
                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("一、一键资源与全解锁") size 22 bold True color "#ffe085"
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        textbutton _("回满体精 +1000银 +100SP +全道具物资"):
                                            padding (20, 12)
                                            background "#28593c"
                                            hover_background "#398056"
                                            text_size 19
                                            text_color "#ffffff"
                                            action Function(debug_cheat_resources)
                                        textbutton _("全员满好感满锁 + 风月全技能全装备全奇物"):
                                            padding (20, 12)
                                            background "#6e471b"
                                            hover_background "#9e6627"
                                            text_size 19
                                            text_color "#fff8dc"
                                            action Function(debug_unlock_everything)
                                        textbutton _("刷新全员今日随机任务"):
                                            padding (20, 12)
                                            background "#2b425c"
                                            hover_background "#3e6087"
                                            text_size 19
                                            text_color "#e8f5ff"
                                            action [Function(roll_daily_char_tasks), Notify(_("【测试】已重新随机刷新六位佳人今日任务！"))]
                                        textbutton _("切换风月模式（当前：[adult_consent]）"):
                                            padding (20, 12)
                                            background "#592442"
                                            hover_background "#853663"
                                            text_size 19
                                            text_color "#ffe6f2"
                                            action ToggleVariable("adult_consent")

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("二、即时切换天气与时段") size 22 bold True color "#99d6ff"
                                    hbox:
                                        spacing 12
                                        text _("天气：") size 19 color "#dcd3e6" yalign 0.5
                                        for _w in WEATHERS:
                                            textbutton "[_w!t]":
                                                padding (20, 10)
                                                background ("#3b5978" if weather == _w else "#262b3b")
                                                hover_background "#4d749e"
                                                text_size 18
                                                text_color "#ffffff"
                                                action Function(debug_set_weather, _w)
                                    hbox:
                                        spacing 12
                                        text _("时段：") size 19 color "#dcd3e6" yalign 0.5
                                        for _pi, _pname in enumerate(PERIODS):
                                            textbutton "[_pname!t]":
                                                padding (20, 10)
                                                background ("#5e4926" if period_index == _pi else "#262b3b")
                                                hover_background "#856736"
                                                text_size 18
                                                text_color "#ffffff"
                                                action Function(debug_set_period, _pi)

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("三、关键日期一键跳转") size 22 bold True color "#9be8b0"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        for _d_lbl, _d_num in (
                                            (_("第 1 日（开局）"), 1),
                                            (_("第 3 日（旧宅异响）"), 3),
                                            (_("第 15 日（烟雨灯会）"), 15),
                                            (_("第 21 日（烟雨救疫）"), 21),
                                            (_("第 25 日（府邸赏月宴）"), 25),
                                            (_("第 29 日（黎明誓约）"), 29),
                                            (_("第 30 日（公堂终审）"), 30),
                                        ):
                                            textbutton "[_d_lbl!t]":
                                                padding (16, 10)
                                                background "#24473b"
                                                hover_background "#356957"
                                                text_size 18
                                                text_color "#e8fff5"
                                                action Function(debug_jump_day, _d_num)
                                        textbutton _("推进 +1 天"):
                                            padding (16, 10)
                                            background "#4a3c20"
                                            hover_background "#6e5930"
                                            text_size 18
                                            text_color "#fff2cc"
                                            action Function(debug_jump_day, min(MAX_DAYS, day + 1))

                            frame:
                                xfill True
                                padding (18, 14)
                                background "#1d1a29f0"
                                vbox:
                                    spacing 12
                                    text _("四、一键直达任意 SLG 界面") size 22 bold True color "#ffd6eb"
                                    hbox:
                                        box_wrap True
                                        spacing 10
                                        textbutton _("悬赏榜 & 六美任务"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("bounty_screen")
                                        textbutton _("行囊 / 风物 / 奇物"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("inventory_screen")
                                        textbutton _("货郎集市"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("market_screen")
                                        textbutton _("技艺与风月秘术"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("skills_screen")
                                        textbutton _("人物志与主线"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("character_panel")
                                        textbutton _("回想室与CG画廊"):
                                            padding (16, 10)
                                            background "#362b4d"
                                            hover_background "#4f3f70"
                                            text_size 18
                                            text_color "#ffffff"
                                            action Show("gallery_screen")
