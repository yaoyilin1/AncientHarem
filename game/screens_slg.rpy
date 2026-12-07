# ==============================================================================
# 烟雨镇 ・ SLG 自定义界面（1920x1080 适配，不占用 tag menu）
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. 常驻顶栏 HUD
# ------------------------------------------------------------------------------
screen status_hud():
    zorder 50

    if is_debug_panel_enabled():
        key "K_F9" action Show("debug_test_screen")

    $ _w_color, _w_desc = weather_info()
    $ _has_bounty = has_claimable_bounty()
    $ _has_codex = has_claimable_codex()

    frame:
        xalign 0.5
        yalign 0.010
        xsize 1864
        padding (22, 10)
        background UI_PANEL_HUD

        hbox:
            xfill True
            yalign 0.5
            spacing 14

            hbox:
                spacing 16
                yalign 0.5

                text _("第 [day]/[MAX_DAYS] 天 ・ [PERIODS[period_index]!t]"):
                    size 21
                    bold True
                    color "#ffdf85"
                    yalign 0.5

                hbox:
                    spacing 4
                    yalign 0.5
                    add Transform(weather_icon(), xysize=(26, 26)) yalign 0.5
                    text "[weather!t]" size 20 bold True color _w_color yalign 0.5

                # 体力条（圆角光泽）
                hbox:
                    spacing 5
                    yalign 0.5
                    add Transform("images/icons/icon_stamina.png", xysize=(24, 24)) yalign 0.5
                    bar:
                        value stamina
                        range get_max_stamina()
                        xsize 98
                        ysize 18
                        yalign 0.5
                        left_bar UI_BAR_STAMINA
                        right_bar UI_BAR_TRACK
                    text "[stamina]/[get_max_stamina()]" size 18 color "#d7f5df" yalign 0.5

                # 精力条（圆角光泽）
                hbox:
                    spacing 5
                    yalign 0.5
                    add Transform("images/icons/icon_energy.png", xysize=(24, 24)) yalign 0.5
                    bar:
                        value energy
                        range get_max_energy()
                        xsize 82
                        ysize 18
                        yalign 0.5
                        left_bar UI_BAR_ENERGY
                        right_bar UI_BAR_TRACK
                    text "[energy]/[get_max_energy()]" size 18 color "#d8ebff" yalign 0.5

                # 本时段行动力（钓鱼/砍柴/采药/捕萤0耗；攻略与主线永久涨上限 3->14）
                frame:
                    padding (9, 3)
                    background ("#3d2e18cc" if ap_left > 0 else "#2a2424cc")
                    yalign 0.5
                    text _("行[ap_left]/[get_max_ap()]") size 18 bold True color ("#ffe68a" if ap_left > 0 else "#8f8580") yalign 0.5

                hbox:
                    spacing 4
                    yalign 0.5
                    add Transform("images/icons/icon_silver.png", xysize=(24, 24)) yalign 0.5
                    text "[silver]" size 19 color "#f5d782" yalign 0.5

                hbox:
                    spacing 4
                    yalign 0.5
                    add Transform("images/icons/icon_talent.png", xysize=(24, 24)) yalign 0.5
                    text _("才[talent]") size 19 color "#8be0ff" yalign 0.5

                hbox:
                    spacing 4
                    yalign 0.5
                    add Transform("images/icons/icon_rep.png", xysize=(24, 24)) yalign 0.5
                    text _("声[reputation]") size 19 color "#c6eb9b" yalign 0.5

                hbox:
                    spacing 4
                    yalign 0.5
                    add Transform("images/icons/icon_sp.png", xysize=(24, 24)) yalign 0.5
                    text "[sp]SP" size 19 color "#f2a6ff" yalign 0.5

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 8

                textbutton (_("悬赏{image=images/icons/ui_star_on.png}") if _has_bounty else _("悬赏")) at ui_hover_lift:
                    text_size 19
                    padding (14, 7)
                    background (UI_BTN_GOLD_IDLE if _has_bounty else UI_BTN_WOOD_IDLE)
                    hover_background (UI_BTN_GOLD_HOVER if _has_bounty else UI_BTN_WOOD_HOVER)
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_color ("#fff4b8" if _has_bounty else "#f5e6cc")
                    action Show("bounty_screen")

                textbutton (_("行囊{image=images/icons/ui_star_on.png}") if _has_codex else _("行囊")) at ui_hover_lift:
                    text_size 19
                    padding (14, 7)
                    background (UI_BTN_GOLD_IDLE if _has_codex else UI_BTN_WOOD_IDLE)
                    hover_background (UI_BTN_GOLD_HOVER if _has_codex else UI_BTN_WOOD_HOVER)
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_color ("#fff4b8" if _has_codex else "#f5e6cc")
                    action Show("inventory_screen")

                textbutton _("技艺") at ui_hover_lift:
                    text_size 19
                    padding (14, 7)
                    background UI_BTN_PLUM_IDLE
                    hover_background UI_BTN_PLUM_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_color "#f5dcff"
                    action Show("skills_screen")

                textbutton _("人物与主线") at ui_hover_lift:
                    text_size 19
                    padding (14, 7)
                    background UI_BTN_JADE_IDLE
                    hover_background UI_BTN_JADE_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_color "#dff6ff"
                    action Show("character_panel")

                textbutton _("回想") at ui_hover_lift:
                    text_size 19
                    padding (14, 7)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_color "#ffe0ef"
                    action Show("gallery_screen")

                if is_debug_panel_enabled():
                    textbutton _("测试台") at ui_hover_lift:
                        text_size 19
                        padding (14, 7)
                        background UI_BTN_PLUM_IDLE
                        hover_background UI_BTN_PLUM_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        text_color "#f3d6ff"
                        action Show("debug_test_screen")

# ------------------------------------------------------------------------------
# 2. 烟雨镇 3D 全景交互地图（常态通透露建筑，悬停 3D 建筑暖金高亮并浮现图标与详情）
# ------------------------------------------------------------------------------
screen town_map():
    default hovered_loc = None
    default hovered_action_hint = None
    $ _mq = main_quest_info()
    $ _max_act = max_period_actions()
    $ _unmet = [txt for txt, ok in _mq["conds"] if not ok]
    $ _w_color, _w_desc = weather_info()

    # 全屏烟雨镇 3D 全景鸟瞰大图 + 时段氛围滤镜
    add Transform("images/town_map.jpg", xysize=(1920, 1080))
    if period_index == 1:
        add Solid("#ff9b421c") xysize (1920, 1080)
    elif period_index == 2:
        add Solid("#09112660") xysize (1920, 1080)

    # 第一交互层：6 座 3D 建筑本体热区（常态完全透明露原画，鼠标移上即点亮 3D 建筑暖金高亮层！）
    for loc in LOCATIONS:
        $ _lid = loc["id"]
        $ _rx, _ry, _rw, _rh = loc["map_rect"]
        button:
            xpos _rx
            ypos _ry
            xysize (_rw, _rh)
            padding (0, 0)
            background None
            hover_background loc["map_hl"]
            hovered SetScreenVariable("hovered_loc", _lid)
            unhovered SetScreenVariable("hovered_loc", None)
            action Return(("loc", _lid))

    # 第二视觉层：常态无黑块极简浮标 + 悬停建筑时浮现专属图标与详情玉简（不拦截鼠标防闪烁）
    for loc in LOCATIONS:
        use map_location_overlay(loc, hovered_loc == loc["id"])

    # 顶部紧凑主线追踪横幅（紧贴 HUD 下方，圆润古风描金）
    button:
        xalign 0.5
        ypos 68
        xsize 1830
        padding (22, 9)
        background (UI_BTN_CRIMSON_IDLE if _mq["ready"] else UI_PANEL_HUD)
        hover_background (UI_BTN_CRIMSON_HOVER if _mq["ready"] else UI_BTN_WOOD_HOVER)
        hover_sound "audio/sfx/sfx_menu_hover.wav"
        action Show("character_panel")

        hbox:
            xfill True
            yalign 0.5
            spacing 16
            hbox:
                spacing 14
                yalign 0.5
                text _("烟雨镇全景") size 21 bold True color "#ffdf85"
                text "｜" size 18 color "#7d6d5a"
                text _("今日天气・[_w_desc]") size 18 color _w_color
                text "｜" size 18 color "#7d6d5a"
                if plague_state == "active":
                    text _("{image=images/icons/ui_quest.png} 【限时危机 ・ 烟雨救疫】请于第 22 日夜前速往【后山温泉】或【烟雨集市】施药破局！"):
                        size 20
                        bold True
                        color "#ff9494"
                elif _mq["ready"]:
                    text _("{image=images/icons/ui_quest.png} 【主线已就绪】[_mq['title']] — 移至【[_mq['loc_name']]】点击建筑触发剧情！"):
                        size 20
                        bold True
                        color "#ffe885"
                elif _mq["stage"] <= 8:
                    $ _todo_str = "；".join(_unmet)
                    text _("【主线 [main_quest_stage]/8】[_mq['title']] ・ 待满足：[_todo_str]"):
                        size 18
                        color "#f0dec2"
                else:
                    text _("【主线 8/8】全部主线筹备就绪！静待第三十日公堂启封。"):
                        size 19
                        bold True
                        color "#b2f2bb"

            text _("人物与主线 ▶") size 18 color "#ffd685" xalign 1.0 yalign 0.5

    # 底部栏：六佳人速览 + 推进时段按钮（预留最底快捷微胶囊空间）
    frame:
        xalign 0.5
        yalign 0.954
        xsize 1844
        padding (24, 12)
        background UI_PANEL_HUD

        hbox:
            xfill True
            yalign 0.5

            vbox:
                spacing 5
                # 主线三位红颜速览
                hbox:
                    spacing 26
                    for cid in MAIN_CHARS:
                        $ h = heroines[cid]
                        $ meta = CHAR_META[cid]
                        $ is_capped = (h["aff"] >= h["aff_cap"] and h["aff_cap"] < 100)
                        hbox:
                            spacing 6
                            text "[meta['name']!t]" size 20 bold True color meta["color"]
                            text "[h['aff']]/[h['aff_cap']]" size 19 color "#efe4d0" yalign 0.5
                            if is_capped:
                                text _("【瓶颈】") size 16 bold True color "#ff7373" yalign 0.5
                            text _("(剩[remaining_char_actions(cid)]/[_max_act])") size 16 color "#a89d8e" yalign 0.5

                # 江湖三位侠女速览
                hbox:
                    spacing 26
                    for cid in KNIGHT_CHARS:
                        $ h = heroines[cid]
                        $ meta = CHAR_META[cid]
                        $ is_capped = (h["aff"] >= h["aff_cap"] and h["aff_cap"] < 80)
                        hbox:
                            spacing 6
                            text "[meta['name']!t]" size 20 bold True color meta["color"]
                            text "[h['aff']]/[h['aff_cap']]" size 18 color "#dce6e0" yalign 0.5
                            if is_capped:
                                text _("【瓶颈】") size 16 bold True color "#ff9b73" yalign 0.5
                            text _("(剩[remaining_char_actions(cid)]/[_max_act])") size 16 color "#9aa8a0" yalign 0.5

            # 推进时段 / 结束当日
            hbox:
                xalign 1.0
                yalign 0.5
                if period_index < len(PERIODS) - 1:
                    textbutton _("小憩 ・ 进入【[PERIODS[period_index + 1]!t]】") at ui_hover_lift:
                        padding (22, 12)
                        background UI_BTN_GOLD_IDLE
                        hover_background UI_BTN_GOLD_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        text_size 20
                        text_color "#fff4d6"
                        hovered SetScreenVariable("hovered_action_hint", _("小憩片刻，推进至下一时段并恢复体力 +15"))
                        unhovered SetScreenVariable("hovered_action_hint", None)
                        action Return(("advance", None))
                else:
                    textbutton _("夜深回府 ・ 结束今日") at ui_hover_lift:
                        padding (22, 12)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        text_size 20
                        text_color "#ffe8f0"
                        hovered SetScreenVariable("hovered_action_hint", _("返回府邸安寝，进入《今夜札记》并结算今日阅历 SP"))
                        unhovered SetScreenVariable("hovered_action_hint", None)
                        action Return(("advance", None))

    if hovered_action_hint:
        frame at ui_hint_fade:
            xalign 0.975
            yalign 0.878
            padding (20, 8)
            background UI_PANEL_HUD
            text "[hovered_action_hint!t]" size 18 color "#f7e6b5" outlines [ (1, "#1a0c12e0", 1, 1) ]

screen map_location_overlay(loc, is_hovered):
    $ loc_id = loc["id"]
    $ present_chars = chars_at_location(loc_id)
    $ has_evt = location_has_event(loc_id)
    $ has_main = (available_main_quest(loc_id) is not None)
    $ show_insight = (skill_lv("insight") > 0)
    $ _max_act = max_period_actions()
    $ _mx, _my = loc["map_pos"]

    if is_hovered:
        # 鼠标移上 3D 建筑时：柔和浮现古风描金详情玉简 + Q 版在场头像
        frame:
            xpos _mx
            ypos _my
            anchor (0.5, 0.5)
            padding (22, 16)
            background UI_PANEL_DARK

            vbox:
                xalign 0.5
                spacing 8

                hbox:
                    xalign 0.5
                    spacing 12
                    yalign 0.5
                    add Transform(loc["map_badge"], xysize=(52, 52)) yalign 0.5
                    vbox:
                        spacing 3
                        yalign 0.5
                        hbox:
                            spacing 8
                            yalign 0.5
                            text "[loc['name']!t]" size 27 bold True color "#fff4d6" outlines [ (2, "#241408dd", 0, 0) ]
                            if has_main:
                                text _("{image=images/icons/ui_quest.png} 主线") size 17 bold True color "#ffe066" yalign 0.5
                            elif show_insight and has_evt:
                                text _("{image=images/icons/ui_star_on.png} 可突破") size 17 bold True color "#ffe066" yalign 0.5
                            text _("点击进入 ▶") size 17 bold True color "#ffd980" yalign 0.5
                        text "[loc['desc']!t]" size 15 color "#f0e2c8"

                if present_chars:
                    hbox:
                        xalign 0.5
                        spacing 10
                        for cid in present_chars:
                            $ meta = CHAR_META[cid]
                            $ _cth = get_dialogue_theme(cid)
                            $ _c_evt = (available_breakthrough(cid, loc_id) is not None)
                            frame:
                                padding (10, 6)
                                background UI_PANEL_CARD
                                hbox:
                                    spacing 8
                                    yalign 0.5
                                    fixed:
                                        xysize (46, 46)
                                        add Transform(_cth["frame"], xysize=(46, 46))
                                        if _cth["chibi"] and renpy.loadable(_cth["chibi"]):
                                            add Transform(_cth["chibi"], xysize=(42, 42), fit="contain") xalign 0.5 yalign 0.35
                                    vbox:
                                        yalign 0.5
                                        spacing 1
                                        hbox:
                                            spacing 3
                                            text "[meta['name']!t]" size 16 bold True color meta["color"]
                                            if _c_evt and show_insight:
                                                add Transform("images/icons/ui_star_on.png", xysize=(15, 15)) yalign 0.5
                                        if show_insight:
                                            $ _rid = char_current_room(cid)
                                            $ _rname = ROOMS[_rid]["name"] if _rid else ""
                                            text "[_rname!t] ([remaining_char_actions(cid)]/[_max_act])" size 13 color "#f0e2c8"
                                        else:
                                            text _("互动 [remaining_char_actions(cid)]/[_max_act]") size 13 color "#e8d9be"
                else:
                    text _("点击建筑即可入内探索或劳作") size 15 color "#e6d4b5" xalign 0.5
    else:
        # 常态：零黑底遮挡，保留通透描边地名 + 轻跳的 Q 版可爱佳人徽章
        vbox:
            xpos _mx
            ypos (_my + 0.08)
            anchor (0.5, 0.5)
            spacing 4

            hbox:
                xalign 0.5
                spacing 5
                yalign 0.5
                if has_main:
                    add Transform("images/icons/ui_quest.png", xysize=(20, 20)) yalign 0.5
                elif show_insight and has_evt:
                    add Transform("images/icons/ui_star_on.png", xysize=(20, 20)) yalign 0.5
                text "[loc['name']!t]" size 22 bold True color "#fff8e6" outlines [ (2, "#1c120ce8", 0, 0), (4, "#00000066", 0, 1) ]

            if present_chars:
                hbox:
                    xalign 0.5
                    spacing 6
                    for cid in present_chars:
                        $ _cth = get_dialogue_theme(cid)
                        fixed at ui_chibi_bob:
                            xysize (52, 52)
                            add Transform(_cth["frame"], xysize=(50, 50)) xalign 0.5 yalign 0.55
                            if _cth["chibi"] and renpy.loadable(_cth["chibi"]):
                                add Transform(_cth["chibi"], xysize=(48, 48), fit="contain") xalign 0.5 yalign 0.35

# ------------------------------------------------------------------------------
# 2.5 3D 场景可视化探索界面（可点物品热区 + 场景内角色头像立牌 + 底部房间小地图）
# ------------------------------------------------------------------------------
screen room_explore(loc_id, room_id):
    default hovered_room_hint = None
    $ loc = get_location_meta(loc_id)
    $ room = ROOMS[room_id]
    $ present_here = chars_at_room(room_id)
    $ main_evt = available_main_quest(loc_id)
    $ duo_evt = available_duo_event(room_id)
    $ mq = main_quest_info()
    $ is_night_outdoor = (current_period() == "夜晚" and loc_id in ("hotspring", "forest", "market"))
    $ _max_act = max_period_actions()

    # 全屏 3D 风格古风场景底图
    add Transform(room["img"], xysize=(1920, 1080))
    if is_night_outdoor:
        add Solid("#09102448")

    # 顶栏下方：限时救疫危机 / 当前地点主线事件 / 双美同场奇遇横幅
    vbox:
        xalign 0.5
        ypos 88
        spacing 8
        if plague_state == "active" and loc_id in ("hotspring", "market"):
            button:
                xalign 0.5
                padding (28, 10)
                background "#991f1ff5"
                hover_background "#c42929ff"
                action Return(("plague_resolve", None))
                text _("{image=images/icons/ui_quest.png} 【限时危机 ・ 烟雨救疫】点击联手陆晚晴施药破除寒毒阴谋！") size 23 bold True color "#fff2a8"
        if main_evt:
            button:
                xalign 0.5
                padding (26, 10)
                background "#7a2618f0"
                hover_background "#a63420f5"
                hovered SetScreenVariable("hovered_room_hint", _("点击触发当前主线剧情（将消耗本时段）"))
                unhovered SetScreenVariable("hovered_room_hint", None)
                action Return(("main_quest", main_evt))
                text _("{image=images/icons/ui_quest.png} 【主线剧情就绪】[mq['title']]") size 23 bold True color "#ffea85"
        if duo_evt:
            button:
                xalign 0.5
                padding (26, 10)
                background "#7a244ef0"
                hover_background "#a8326bf5"
                hovered SetScreenVariable("hovered_room_hint", _("点击触发两位佳人同场专属奇遇（高额双人好感 +8 SP）"))
                unhovered SetScreenVariable("hovered_room_hint", None)
                action Return(("duo_event", duo_evt["id"]))
                text _("{image=images/icons/ui_star_on.png} 【双美同场奇遇】[duo_evt['title']!t]") size 23 bold True color "#ffe6f5"

    # 场景内可点击物品热区（精炼单行描金标签，悬停时在底部栏上方淡入小字说明）
    for act_id, h_label, h_desc, hx, hy in room["hotspots"]:
        button at ui_hotspot_bob:
            xpos hx
            ypos hy
            xanchor 0.5
            yanchor 0.5
            padding (20, 11)
            background UI_HOTSPOT_IDLE
            hover_background UI_HOTSPOT_HOVER
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            activate_sound "audio/sfx/sfx_choice_click.wav"
            hovered SetScreenVariable("hovered_room_hint", h_desc)
            unhovered SetScreenVariable("hovered_room_hint", None)
            action Return(("hotspot", act_id))
            text "{image=images/icons/ui_hotspot.png} [h_label!t]" size 22 bold True color "#ffe699" xalign 0.5 outlines [ (2, "#24120ee0", 1, 1) ]

    # 房间热区与横幅专属悬停小字条（固定位于底部栏正上方，零抖动不遮画面）
    if hovered_room_hint:
        frame at ui_hint_fade:
            xalign 0.5
            yalign 0.868
            padding (24, 9)
            background UI_PANEL_HUD
            text "[hovered_room_hint!t]" size 19 color "#f7e6b5" text_align 0.5 outlines [ (1, "#1a0c12e0", 1, 1) ]

    # 场景内在场角色全身透明立绘（无白框，悬停灵动微放大！）
    if present_here:
        hbox:
            xalign 0.86
            yalign 0.85
            spacing 28
            for cid in present_here:
                $ meta = CHAR_META[cid]
                $ h = heroines[cid]
                $ c_evt = available_breakthrough(cid, loc_id)
                $ c_st = char_room_status(cid, room_id)
                $ c_comm = (daily_commission is not None and (not daily_commission.get("done")) and daily_commission["char_id"] == cid)
                button at ui_sprite_hover:
                    padding (6, 6)
                    background None
                    hover_background None
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    action Return(("char", cid))
                    vbox:
                        spacing 6
                        xalign 0.5
                        frame:
                            xalign 0.5
                            padding (16, 8)
                            background UI_PANEL_HUD
                            vbox:
                                spacing 2
                                xalign 0.5
                                hbox:
                                    xalign 0.5
                                    spacing 6
                                    if c_evt:
                                        add Transform("images/icons/ui_star_on.png", xysize=(20, 20)) yalign 0.5
                                    text "[meta['name']!t]" size 23 bold True color meta["color"]
                                    text "([remaining_char_actions(cid)]/[_max_act])" size 17 color "#e6dac6" yalign 0.5
                                if c_st and (c_st["id"] not in status_acted_today):
                                    text _("【[c_st['state']!t]】点击专属互动") size 15 bold True color "#9be8ff" xalign 0.5
                                elif c_comm:
                                    text _("{image=images/icons/ui_quest.png} 今日有私托相求") size 15 bold True color "#ffe085" xalign 0.5
                                elif c_evt:
                                    text _("{image=images/icons/ui_star_on.png} 可触发突破试炼") size 15 color "#ffe066" xalign 0.5
                                else:
                                    text _("好感 [h['aff']]/[h['aff_cap']] ・ 点击互动") size 15 color "#d6cbb8" xalign 0.5
                        add Transform(meta["sprite"], zoom=0.66) xalign 0.5

    # 底部栏：当前位置 + 子区域/房间小地图切换栏（带 Q 版角色头像） + 返回大地图
    frame:
        xalign 0.5
        yalign 0.952
        xsize 1844
        padding (24, 12)
        background UI_PANEL_HUD

        hbox:
            xfill True
            yalign 0.5
            spacing 16

            # 左侧当前区域名
            vbox:
                yalign 0.5
                spacing 2
                text "[loc['name']!t]" size 19 color "#cbbba0"
                text "[room['name']!t]" size 27 bold True color "#ffdf85"

            # 中间：子区域房间切换按钮（带缩略图与房间内 Q 版角色头像）
            hbox:
                yalign 0.5
                spacing 12
                for rid in loc["rooms"]:
                    $ rmeta = ROOMS[rid]
                    $ rchars = chars_at_room(rid)
                    $ is_cur = (rid == room_id)
                    $ can_go, _lock_msg = can_enter_room(rid)
                    $ r_has_evt = room_has_breakthrough(rid)

                    button at ui_hover_lift:
                        padding (14, 8)
                        background (UI_BTN_GOLD_IDLE if is_cur else (UI_BTN_WOOD_IDLE if can_go else UI_PANEL_CARD))
                        hover_background (UI_BTN_GOLD_HOVER if is_cur else UI_BTN_WOOD_HOVER)
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        action Return(("room", rid))

                        hbox:
                            spacing 8
                            yalign 0.5
                            add Transform(rmeta["img"], xysize=(62, 38))
                            vbox:
                                spacing 2
                                hbox:
                                    spacing 4
                                    if not can_go:
                                        add Transform("images/icons/ui_lock.png", xysize=(18, 18)) yalign 0.5
                                    text "[rmeta['name']!t]" size 19 bold is_cur color ("#fff6d6" if is_cur else ("#e6dac6" if can_go else "#998f87"))
                                    if r_has_evt:
                                        add Transform("images/icons/ui_star_on.png", xysize=(18, 18)) yalign 0.5
                                if rchars:
                                    hbox:
                                        spacing 4
                                        for rcid in rchars:
                                            $ _rcth = get_dialogue_theme(rcid)
                                            if _rcth["chibi"] and renpy.loadable(_rcth["chibi"]):
                                                add Transform(_rcth["chibi"], xysize=(28, 28), fit="contain")
                                            else:
                                                add Transform(CHAR_META[rcid]["avatar"], xysize=(24, 24))
                                            text "[CHAR_META[rcid]['name']!t]" size 14 color CHAR_META[rcid]["color"] yalign 0.5
                                else:
                                    text (_("当前所在") if is_cur else (_("未解锁闺房") if not can_go else _("点击前往"))) size 14 color "#a89d8e"

            # 右侧：返回大地图按钮
            textbutton _("返回烟雨镇地图") at ui_hover_lift:
                xalign 1.0
                yalign 0.5
                padding (24, 14)
                background UI_BTN_CRIMSON_IDLE
                hover_background UI_BTN_CRIMSON_HOVER
                hover_sound "audio/sfx/sfx_menu_hover.wav"
                text_size 21
                text_color "#fff2f6"
                action Return(("back", None))

# ------------------------------------------------------------------------------
# 3. 行囊与烟雨风物图鉴界面（双页签）
# ------------------------------------------------------------------------------
screen inventory_screen():
    modal True
    zorder 80

    $ _codex_ready = has_claimable_codex()

    add "#00000099"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1160, 780)
        padding (36, 28)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            hbox:
                xfill True
                yalign 0.5
                hbox:
                    spacing 16
                    yalign 0.5
                    textbutton _("随身行囊"):
                        padding (24, 10)
                        background ("#6e4d24" if inv_tab == "bag" else "#2e241d")
                        hover_background "#8a612e"
                        text_size 24
                        text_color "#fff4dc"
                        action SetVariable("inv_tab", "bag")

                    textbutton (_("烟雨风物志{image=images/icons/ui_star_on.png}（[len(persistent.discovered_goods)]/[len(GOODS_ORDER)]）") if _codex_ready else _("烟雨风物志（[len(persistent.discovered_goods)]/[len(GOODS_ORDER)]）")):
                        padding (24, 10)
                        background ("#2d5940" if inv_tab == "codex" else ("#5c4318" if _codex_ready else "#2e241d"))
                        hover_background "#3d7a58"
                        text_size 24
                        text_color "#e8ffef"
                        action SetVariable("inv_tab", "codex")

                    textbutton _("剧情奇物（[len(key_items)]/11）"):
                        padding (24, 10)
                        background ("#692c4e" if inv_tab == "key_items" else "#2e241d")
                        hover_background "#8c3b68"
                        text_size 24
                        text_color "#ffe6f5"
                        action SetVariable("inv_tab", "key_items")

                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    padding (20, 8)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 24
                    text_color "#ffffff"
                    action Hide("inventory_screen")

            if inv_tab == "bag":
                text _("补给可随时服用；鱼饵用于溪畔垂钓；劳作所得 1~5 星物资可在【烟雨集市】高价出售，4~5 星鱼还可在府邸厨房炖汤。") size 19 color "#cbbba0"

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    ysize 560

                    vbox:
                        xfill True
                        spacing 14
                        $ has_any = False

                        text _("—— 补给、耗材与佳人礼物 ——") size 22 bold True color "#ffdf85"
                        for iid in ITEM_ORDER:
                            $ qty = inventory.get(iid, 0)
                            if qty > 0:
                                $ has_any = True
                                $ item = ITEMS[iid]
                                frame:
                                    xfill True
                                    padding (20, 14)
                                    background "#2d231e"
                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        hbox:
                                            spacing 14
                                            yalign 0.5
                                            add Transform(item_icon(iid), xysize=(48, 48)) yalign 0.5
                                            vbox:
                                                spacing 4
                                                text "[item['name']!t]  × [qty]" size 25 bold True color "#fff2d6"
                                                text "[item['desc']!t]" size 19 color "#cfc2b0"
                                        hbox:
                                            xalign 1.0
                                            yalign 0.5
                                            if item["kind"] in ("consumable", "both"):
                                                textbutton _("服用"):
                                                    padding (22, 10)
                                                    background "#2c5439"
                                                    hover_background "#3e7851"
                                                    text_size 21
                                                    text_color "#e6ffed"
                                                    action Function(ui_call, use_item, iid)
                                            elif item["kind"] == "material":
                                                text _("垂钓耗材") size 19 color "#a8d8c8" yalign 0.5
                                            else:
                                                text _("赠礼专用") size 19 color "#a89c8e" yalign 0.5

                        text _("—— 劳作星级物资（总计 [total_goods_count()] 件，估价 [total_goods_value()] 两，请至烟雨集市出售） ——") size 22 bold True color "#9be8b0"
                        $ has_goods = False
                        for gid in GOODS_ORDER:
                            $ gqty = goods_bag.get(gid, 0)
                            if gqty > 0:
                                $ has_goods = True
                                $ has_any = True
                                $ gm = GOODS[gid]
                                $ sprice = goods_sell_price(gid)
                                frame:
                                    xfill True
                                    padding (20, 14)
                                    background "#202b24"
                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        hbox:
                                            spacing 14
                                            yalign 0.5
                                            add Transform(goods_icon(gid), xysize=(44, 44)) yalign 0.5
                                            vbox:
                                                spacing 4
                                                hbox:
                                                    spacing 12
                                                    hbox:
                                                        spacing 2
                                                        yalign 0.5
                                                        for _si in range(5):
                                                            add Transform("images/icons/ui_star_on.png" if _si < gm["stars"] else "images/icons/ui_star_off.png", xysize=(20, 20))
                                                    text "[gm['name']!t]  × [gqty]" size 24 bold True color "#e6ffed"
                                                text "[gm['desc']!t]" size 19 color "#bfd6c6"
                                        text _("收购价 [sprice] 两/件") size 20 bold True color "#f5d782" xalign 1.0 yalign 0.5

                        if not has_goods:
                            text _("暂无劳作物资。去烟雨溪林钓鱼/砍柴或后山采药即可收获 1~5 星物资。") size 19 color "#8f9e93"

                        if not has_any:
                            text _("行囊空空如也，先去【烟雨集市】置办鱼饵与补给吧。") size 23 color "#a89c8e" xalign 0.5 ypos 40
            elif inv_tab == "codex":
                text _("通过垂钓、伐木与采药点亮 1~5 星风物图鉴（跨周目永久留存），集齐整套可领取永久属性增益与丰厚 SP！") size 19 color "#c8e6d2"

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    ysize 560

                    vbox:
                        xfill True
                        spacing 14

                        text _("—— 全套图鉴大成奖励 ——") size 22 bold True color "#ffdf85"
                        for cg_id, cg_name, cg_kind, cg_desc, cg_sp, cg_sv in CODEX_GROUPS:
                            $ _got, _tot, _ok = codex_progress(cg_id)
                            $ _claimed = (cg_id in claimed_codex)
                            frame:
                                xfill True
                                padding (18, 12)
                                background ("#203326" if _claimed else ("#3d2e19" if _ok else "#29221d"))
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    vbox:
                                        spacing 4
                                        text _("[cg_name!t]（进度：[_got]/[_tot]）") size 22 bold True color "#fff2d6"
                                        text "[cg_desc!t]" size 18 color "#d2c9bc"
                                    if _claimed:
                                        text _("{image=images/icons/ui_check.png} 已领赏") size 20 bold True color "#8ce99a" xalign 1.0 yalign 0.5
                                    elif _ok:
                                        textbutton _("领取奖励"):
                                            xalign 1.0
                                            yalign 0.5
                                            padding (20, 10)
                                            background "#78531e"
                                            hover_background "#a67329"
                                            text_size 20
                                            text_color "#fff7d6"
                                            action Function(ui_call, claim_codex_reward, cg_id)
                                    else:
                                        text _("收集中") size 19 color "#998f84" xalign 1.0 yalign 0.5

                        text _("—— 烟雨风物收录名册 ——") size 22 bold True color "#9be8b0"
                        $ _codex_rows = (len(GOODS_ORDER) + 2) // 3
                        grid 3 _codex_rows:
                            xfill True
                            spacing 10
                            for gid in GOODS_ORDER:
                                $ gm = GOODS[gid]
                                $ _disc = (gid in persistent.discovered_goods)
                                frame:
                                    xfill True
                                    padding (12, 10)
                                    background ("#223328" if _disc else "#1f1b19")
                                    hbox:
                                        spacing 10
                                        yalign 0.5
                                        if _disc:
                                            add Transform(goods_icon(gid), xysize=(36, 36)) yalign 0.5
                                        else:
                                            add Transform("images/icons/ui_lock.png", xysize=(28, 28)) yalign 0.5
                                        vbox:
                                            spacing 2
                                            hbox:
                                                spacing 2
                                                for _si in range(5):
                                                    add Transform("images/icons/ui_star_on.png" if _si < gm["stars"] else "images/icons/ui_star_off.png", xysize=(15, 15))
                                            if _disc:
                                                text _("[gm['name']!t]（[gm['price']]两）") size 18 bold True color "#e8ffef"
                                            else:
                                                text _("？？？ 未收录") size 18 color "#7d746d"
                            for _pad in range(_codex_rows * 3 - len(GOODS_ORDER)):
                                null
            else:
                text (_("主线探案奇物（[story_key_items_count()]/8）用于破译机关与公堂翻盘；风月奇物（[adult_key_items_count()]/3）提供永久风月加成并解锁双美风月版！") if SHOW_ADULT_MODE_UI else _("主线探案奇物（[story_key_items_count()]/8）用于破译机关与公堂翻盘；情缘信物（[adult_key_items_count()]/3）记录佳人羁绊并提供深度互动加成！")) size 19 color "#f2d6e6"

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    ysize 560

                    vbox:
                        xfill True
                        spacing 12

                        text _("—— 探案主线奇物（[story_key_items_count()]/8 ・ 推进 30 日悬案与公堂铁证） ——") size 22 bold True color "#ffdf85"
                        for kid in KEY_STORY_ORDER:
                            $ km = KEY_ITEMS[kid]
                            $ _owned = has_key_item(kid)
                            frame:
                                xfill True
                                padding (18, 12)
                                background ("#2e251d" if _owned else "#1f1b19")
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    spacing 16
                                    if _owned:
                                        add Transform(key_item_icon(kid), xysize=(52, 52)) yalign 0.5
                                    else:
                                        add Transform("images/icons/ui_lock.png", xysize=(36, 36)) yalign 0.5
                                    vbox:
                                        xfill True
                                        spacing 3
                                        hbox:
                                            xfill True
                                            text ("[km['name']!t]" if _owned else _("？？？ ・ 未获得探案奇物")) size 22 bold True color ("#fff2d6" if _owned else "#8a8078")
                                            text (_("关联：[km['owner']!t]") if _owned else "[km['source']!t]") size 17 color ("#ffd685" if _owned else "#998d82") xalign 1.0 yalign 0.5
                                        text ("[km['desc']!t]" if _owned else _("推进主线章节即可获得此关键奇物。")) size 18 color ("#d9cebe" if _owned else "#736b64")

                        text (_("—— 风月专属奇物（[adult_key_items_count()]/3 ・ 永久强化深度互动与双美风月版） ——") if SHOW_ADULT_MODE_UI else _("—— 佳人情缘信物（[adult_key_items_count()]/3 ・ 深化羁绊与互动加成） ——")) size 22 bold True color "#ff9ec4"
                        for kid in KEY_ADULT_ORDER:
                            $ km = KEY_ITEMS[kid]
                            $ _owned = has_key_item(kid)
                            frame:
                                xfill True
                                padding (18, 12)
                                background ("#361f2d" if _owned else "#211a20")
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    spacing 16
                                    if _owned:
                                        add Transform(key_item_icon(kid), xysize=(52, 52)) yalign 0.5
                                    else:
                                        add Transform("images/icons/ui_lock.png", xysize=(36, 36)) yalign 0.5
                                    vbox:
                                        xfill True
                                        spacing 3
                                        hbox:
                                            xfill True
                                            text ("[km['name']!t]" if _owned else (_("？？？ ・ 未获得风月奇物") if SHOW_ADULT_MODE_UI else _("？？？ ・ 未获得情缘信物"))) size 22 bold True color ("#ffe6f2" if _owned else "#8a7882")
                                            text (_("关联：[km['owner']!t]") if _owned else "[km['source']!t]") size 17 color ("#ff9ec4" if _owned else "#99828f") xalign 1.0 yalign 0.5
                                        text ("[km['desc']!t]" if _owned else (_("伴随主线与烟雨灯会推进即可获赠此风月奇物。") if SHOW_ADULT_MODE_UI else _("伴随主线与烟雨灯会推进即可获赠此情缘信物。"))) size 18 color ("#edd2e0" if _owned else "#73646d")

# ------------------------------------------------------------------------------
# 4. 送礼选择弹窗
# ------------------------------------------------------------------------------
screen gift_select_screen(char_id):
    modal True
    zorder 85

    add "#00000099"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (980, 660)
        padding (34, 28)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            hbox:
                xfill True
                text _("赠予 [CHAR_META[char_id]['name']!t] 礼物（主增信任 ・ 每人每日限 1 次）") size 28 bold True color "#ffdf85"
                textbutton _("取消"):
                    xalign 1.0
                    padding (18, 8)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 22
                    text_color "#ffffff"
                    action Return(None)

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 500

                vbox:
                    xfill True
                    spacing 12
                    $ gifts = giftable_items()
                    if gifts:
                        for iid in gifts:
                            $ item = ITEMS[iid]
                            $ qty = inventory.get(iid, 0)
                            frame:
                                xfill True
                                padding (20, 14)
                                background "#2d231e"
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    hbox:
                                        spacing 14
                                        yalign 0.5
                                        add Transform(item_icon(iid), xysize=(46, 46)) yalign 0.5
                                        vbox:
                                            spacing 4
                                            text "[item['name']!t]  × [qty]" size 25 bold True color "#fff2d6"
                                            text "[item['desc']!t]" size 20 color "#cfc2b0"
                                    textbutton _("赠送"):
                                        xalign 1.0
                                        yalign 0.5
                                        padding (22, 10)
                                        background "#6b3848"
                                        hover_background "#944d63"
                                        text_size 22
                                        text_color "#ffeef3"
                                        action Return(iid)
                    else:
                        text _("身上暂无可赠送的礼物，请先去【烟雨集市】采购。") size 24 color "#cbbba0" xalign 0.5 ypos 120

# ------------------------------------------------------------------------------
# 5. 烟雨集市购买界面
# ------------------------------------------------------------------------------
screen market_screen():
    modal True
    zorder 80

    add "#00000099"

    $ _disc_notes = []
    if reputation >= 175:
        $ _disc_notes.append(__("名动天下 85 折"))
    elif reputation >= 35:
        $ _disc_notes.append(__("声望 9 折"))
    if skill_lv("bargain") > 0:
        $ _disc_notes.append(__("礼尚往来再减 2 折"))
    $ _disc_str = " + ".join(_disc_notes) if _disc_notes else __("原价（声望 >= 35 或习得【礼尚往来】可享折扣）")

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 820)
        padding (36, 28)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text _("烟雨集市 ・ 货郎老周的摊位") size 38 bold True color "#ffdf85"
                    text _("当前银两：[silver] 两  |  当前优惠：[_disc_str]") size 21 color "#a8f0b8"
                textbutton _("离开摊位"):
                    xalign 1.0
                    yalign 0.5
                    padding (22, 10)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 24
                    text_color "#ffffff"
                    action Return()

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 620

                vbox:
                    xfill True
                    spacing 14

                    # 货郎收购区（卖出 1~5 星物资换银两）
                    frame:
                        xfill True
                        padding (22, 16)
                        background "#1e2e24"
                        vbox:
                            spacing 10
                            hbox:
                                xfill True
                                yalign 0.5
                                vbox:
                                    spacing 2
                                    text _("—— 货郎收购物资（卖出 1~5 星鱼获、木料、草药换银） ——") size 23 bold True color "#9be8b0"
                                    text _("当前背包共有 [total_goods_count()] 件劳作物资，合计可售 [total_goods_value()] 两（声望与装备可抬高收购价）") size 19 color "#c8e6d2"
                                textbutton _("一键全部卖出（+[total_goods_value()] 两）"):
                                    xalign 1.0
                                    yalign 0.5
                                    padding (22, 10)
                                    background ("#2d6b41" if total_goods_count() > 0 else "#2a332d")
                                    hover_background ("#3e945a" if total_goods_count() > 0 else "#2a332d")
                                    text_size 21
                                    text_color ("#e8ffef" if total_goods_count() > 0 else "#708075")
                                    sensitive (total_goods_count() > 0)
                                    action Function(ui_call, sell_all_goods)

                            if total_goods_count() > 0:
                                for gid in GOODS_ORDER:
                                    $ gqty = goods_bag.get(gid, 0)
                                    if gqty > 0:
                                        $ gm = GOODS[gid]
                                        $ sprice = goods_sell_price(gid)
                                        hbox:
                                            xfill True
                                            yalign 0.5
                                            hbox:
                                                spacing 10
                                                add Transform(goods_icon(gid), xysize=(34, 34)) yalign 0.5
                                                hbox:
                                                    spacing 2
                                                    yalign 0.5
                                                    for _si in range(5):
                                                        add Transform("images/icons/ui_star_on.png" if _si < gm["stars"] else "images/icons/ui_star_off.png", xysize=(18, 18))
                                                text "[gm['name']!t] ×[gqty]" size 21 bold True color "#ebfff0" yalign 0.5
                                                text _("（单价 [sprice] 两）") size 19 color "#b8d6c2" yalign 0.5
                                            hbox:
                                                xalign 1.0
                                                spacing 10
                                                textbutton _("卖 1 件"):
                                                    padding (16, 6)
                                                    background "#335940"
                                                    hover_background "#467a58"
                                                    text_size 18
                                                    text_color "#e8ffef"
                                                    action Function(ui_call, sell_good, gid, 1)
                                                if gqty > 1:
                                                    textbutton _("全卖 (+[sprice * gqty]两)"):
                                                        padding (16, 6)
                                                        background "#4a5c28"
                                                        hover_background "#688238"
                                                        text_size 18
                                                        text_color "#f5ffd6"
                                                        action Function(ui_call, sell_good, gid, gqty)

                    text _("—— 日常补给、鱼饵、捕虫网与佳人礼物（今日特惠：【[ITEMS[daily_discount_item]['name']!t]】6 折） ——") size 23 bold True color "#ffdf85"
                    for iid in ITEM_ORDER:
                        $ item = ITEMS[iid]
                        if item.get("shop", True):
                            $ price = item_price(iid)
                            $ owned = inventory.get(iid, 0)
                            $ is_deal = (iid == daily_discount_item)
                            frame:
                                xfill True
                                padding (22, 16)
                                background ("#3d291ae8" if is_deal else "#30241a")
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    hbox:
                                        spacing 14
                                        yalign 0.5
                                        add Transform(item_icon(iid), xysize=(48, 48)) yalign 0.5
                                        vbox:
                                            spacing 6
                                            hbox:
                                                spacing 14
                                                text "[item['name']!t]" size 26 bold True color "#fff4dc"
                                                if is_deal:
                                                    text _("【今日 6 折特惠】") size 20 bold True color "#ff8787" yalign 0.5
                                                text _("已有：[owned]") size 20 color "#bfb19b" yalign 0.5
                                            text "[item['desc']!t]" size 20 color "#d4c5b0"
                                    hbox:
                                        xalign 1.0
                                        yalign 0.5
                                        spacing 12
                                        if iid in ("bait", "bug_net"):
                                            $ p5 = price * 5
                                            textbutton _("买 5 份（[p5] 两）"):
                                                padding (18, 12)
                                                background ("#4c5c26" if silver >= p5 else "#332c26")
                                                hover_background ("#6c8236" if silver >= p5 else "#332c26")
                                                text_size 21
                                                text_color ("#f2ffd4" if silver >= p5 else "#7a7066")
                                                sensitive (silver >= p5)
                                                action Function(ui_call, buy_item_batch, iid, 5)
                                        textbutton _("购买（[price] 两）"):
                                            padding (22, 12)
                                            background ("#594222" if silver >= price else "#332c26")
                                            hover_background ("#826132" if silver >= price else "#332c26")
                                            text_size 22
                                            text_color ("#ffebc2" if silver >= price else "#7a7066")
                                            sensitive (silver >= price)
                                            action Function(ui_call, buy_item, iid)

                    text _("—— 镇店永久装备（买一次整局生效，二周目可继承） ——") size 23 bold True color "#a5d8ff"
                    for gid in GEAR_ORDER:
                        $ g = GEARS[gid]
                        $ g_owned = has_gear(gid)
                        $ g_price = g["price"]
                        frame:
                            xfill True
                            padding (22, 16)
                            background "#202b33"
                            hbox:
                                xfill True
                                yalign 0.5
                                hbox:
                                    spacing 14
                                    yalign 0.5
                                    add Transform(gear_icon(gid), xysize=(52, 52)) yalign 0.5
                                    vbox:
                                        spacing 6
                                        text "[g['name']!t]" size 26 bold True color "#d0ebff"
                                        text "[g['desc']!t]" size 20 color "#b8d0e0"
                                if g_owned:
                                    text _("已拥有") size 22 bold True color "#8ce99a" xalign 1.0 yalign 0.5
                                else:
                                    textbutton _("购置（[g_price] 两）"):
                                        xalign 1.0
                                        yalign 0.5
                                        padding (24, 12)
                                        background ("#2b5570" if silver >= g_price else "#2a3036")
                                        hover_background ("#3d789e" if silver >= g_price else "#2a3036")
                                        text_size 22
                                        text_color ("#e0f4ff" if silver >= g_price else "#707a82")
                                        sensitive (silver >= g_price)
                                        action Function(ui_call, buy_gear, gid)

# ------------------------------------------------------------------------------
# 6. 研习技艺（技能树）界面
# ------------------------------------------------------------------------------
screen skills_screen():
    modal True
    zorder 85

    add "#00000099"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1380, 860)
        padding (36, 26)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 14

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text (_("研习技艺 ・ 传统江湖技艺 & 风月秘术") if SHOW_ADULT_MODE_UI else _("研习技艺 ・ 传统江湖技艺")) size 36 bold True color "#f0c2ff"
                    text _("可用阅历点：[sp] SP  |  累计江湖阅历：[total_sp]（SP 每日夜晚统一结算，突破各佳人好感阶梯可获丰厚 SP）") size 20 color "#d8c8e8"
                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    padding (22, 10)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 24
                    text_color "#ffffff"
                    action Hide("skills_screen")

            # 双页签切换栏（传统技能 vs 成人风月秘术）
            hbox:
                spacing 18
                textbutton _("【传统江湖技艺】（劳作 / 养生 / 交际 / 谋生）"):
                    padding (26, 12)
                    background ("#4e3569" if skill_tab == "traditional" else "#2a2233")
                    hover_background "#69478c"
                    text_size 23
                    text_color ("#fff4ff" if skill_tab == "traditional" else "#b5a6c4")
                    action SetVariable("skill_tab", "traditional")

                if SHOW_ADULT_MODE_UI:
                    textbutton (_("【风月秘术 ・ 成人专属】（秘术 & 秘姿解锁）") if adult_consent else _("【风月秘术 ・ 未开启】（需在人物志开启风月模式）")):
                        padding (26, 12)
                        background ("#78294c" if (skill_tab == "adult" and adult_consent) else "#2d2028")
                        hover_background ("#9e3664" if adult_consent else "#2d2028")
                        text_size 23
                        text_color ("#ffe3f0" if (skill_tab == "adult" and adult_consent) else ("#d9a6bf" if adult_consent else "#7d6873"))
                        action SetVariable("skill_tab", "adult")

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 610

                vbox:
                    xfill True
                    spacing 13
                    if SHOW_ADULT_MODE_UI and skill_tab == "adult" and not adult_consent:
                        frame:
                            xfill True
                            padding (36, 48)
                            background "#2b1d26"
                            vbox:
                                xalign 0.5
                                spacing 14
                                text _("当前处于【古风纯爱模式】，风月秘术暂未开放。") size 26 bold True color "#ffb8d2" xalign 0.5
                                text _("如需研习【兰心蕙质】【枕畔软语】【点穴推拿】【鱼水合欢】，请前往【人物与主线】底部开启风月/亲密扩展模式。") size 20 color "#d9becb" xalign 0.5
                    else:
                        $ _show_list = TRADITIONAL_SKILL_ORDER if (not SHOW_ADULT_MODE_UI or skill_tab == "traditional") else ADULT_SKILL_ORDER
                        for sid in _show_list:
                            $ meta = SKILLS[sid]
                            $ lv = skill_lv(sid)
                            $ max_lv = meta["max_lv"]
                            $ cost = skill_next_cost(sid)
                            frame:
                                xfill True
                                padding (22, 15)
                                background ("#33202e" if meta["adult_only"] else "#292133")
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    vbox:
                                        spacing 6
                                        hbox:
                                            spacing 14
                                            text "【[meta['category']!t]】" size 21 color ("#ff9ec4" if meta["adult_only"] else "#cfa8ff") yalign 0.5
                                            text "[meta['name']!t]" size 26 bold True color "#fff5ff"
                                            text "Lv.[lv]/[max_lv]" size 22 bold True color "#ffe066" yalign 0.5
                                        text "[meta['desc']!t]" size 20 color "#d4c8de"

                                    if cost is None:
                                        text _("已圆满") size 22 bold True color "#8ce6a0" xalign 1.0 yalign 0.5
                                    else:
                                        textbutton _("研习（[cost] SP）"):
                                            xalign 1.0
                                            yalign 0.5
                                            padding (22, 12)
                                            background (("#802b50" if meta["adult_only"] else "#593473") if sp >= cost else "#332c38")
                                            hover_background (("#a8396a" if meta["adult_only"] else "#7c48a1") if sp >= cost else "#332c38")
                                            text_size 22
                                            text_color ("#f8e6ff" if sp >= cost else "#7a7080")
                                            sensitive (sp >= cost)
                                            action Function(ui_call, upgrade_skill, sid)

# ------------------------------------------------------------------------------
# 7. 人物志、主线进度、三维境界红利与风月开关
# ------------------------------------------------------------------------------
screen character_panel():
    modal True
    zorder 80

    add "#00000099"

    $ _mq = main_quest_info()
    $ _t_rank, _t_desc = talent_rank_info()
    $ _r_rank, _r_desc = reputation_rank_info()
    $ _e_rank, _e_desc = exp_rank_info()

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1480, 900)
        padding (34, 26)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 14

            hbox:
                xfill True
                text _("烟雨镇 ・ 主线任务、三维境界与人物志") size 36 bold True color "#ffdf85"
                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 14
                    textbutton _("[player_display_name()]小传与全员档案 ▶") at ui_hover_lift:
                        padding (20, 10)
                        background UI_BTN_GOLD_IDLE
                        hover_background UI_BTN_GOLD_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        text_size 21
                        text_color "#ffebc2"
                        action Show("character_profile_screen", target_id="player")
                    textbutton _("关闭"):
                        padding (22, 10)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        text_size 24
                        text_color "#ffffff"
                        action Hide("character_panel")

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 680

                vbox:
                    xfill True
                    spacing 16

                    # 模块一：显性主线任务追踪与逐项条件勾选
                    frame:
                        xfill True
                        padding (22, 16)
                        background "#2b1f18"
                        vbox:
                            spacing 8
                            hbox:
                                xfill True
                                text _("{image=images/icons/ui_quest.png} 主线进展（[main_quest_stage]/8）：[_mq['title']]") size 26 bold True color "#ffe066"
                                text _("触发地点：[_mq['loc_name']]") size 21 color "#ffd8a8" xalign 1.0 yalign 0.5
                            for cond_txt, cond_ok in _mq["conds"]:
                                if cond_ok:
                                    text "  {image=images/icons/ui_check.png} [cond_txt]" size 20 color "#8ce99a"
                                else:
                                    text "  ○ [cond_txt]" size 20 color "#d4c3b0"

                    # 模块二：才情、声望、累计阅历实时被动红利、行动力成长与永久装备
                    frame:
                        xfill True
                        padding (22, 16)
                        background "#1c262e"
                        vbox:
                            spacing 8
                            text _("少侠三维境界红利与永久装备（才情/声望上限 200 ・ 自动生效）") size 25 bold True color "#a5d8ff"
                            text _("• 才情 [talent]/200 【[_t_rank]】：[_t_desc]") size 20 color "#d0ebff"
                            text _("• 声望 [reputation]/200 【[_r_rank]】：[_r_desc]") size 20 color "#d8f5a2"
                            text _("• 累计阅历 [total_sp] 【[_e_rank]】：[_e_desc]") size 20 color "#eebefa"
                            if owned_gears:
                                $ _gear_names = "、".join([tr(GEARS[g]["name"]) for g in GEAR_ORDER if has_gear(g)])
                                text _("• 已持有永久装备：[_gear_names]") size 20 color "#ffe082"
                            else:
                                text _("• 已持有永久装备：暂无（可前往【烟雨集市】购置）") size 19 color "#9ab0c0"

                    # 模块二点五：行动力上限成长追踪（初始3 -> 封顶14）
                    $ _ap_ms = ap_milestones()
                    $ _ap_done = sum(1 for _, _ok in _ap_ms if _ok)
                    frame:
                        xfill True
                        padding (22, 14)
                        background "#242019"
                        vbox:
                            spacing 6
                            hbox:
                                xfill True
                                text _("本时段行动力上限：[get_max_ap()]/14 点（当前剩余 [ap_left] ・ 已解锁 [_ap_done]/11 项成长）") size 23 bold True color "#ffe082"
                                text _("钓鱼/砍柴/采药/捕萤 0 耗") size 18 color "#9ee6b8" xalign 1.0 yalign 0.5
                            grid 2 6:
                                xfill True
                                spacing 6
                                for _m_txt, _m_ok in _ap_ms:
                                    if _m_ok:
                                        text "{image=images/icons/ui_check.png} [_m_txt]" size 18 color "#9ee6b8"
                                    else:
                                        text "○ [_m_txt]" size 18 color "#bfb3a2"
                                null

                    # 模块三：三位主线红颜
                    text _("—— 烟雨三红颜（主线女主 ・ 各有专属闺房） ——") size 24 bold True color "#ffdf85"
                    for cid in MAIN_CHARS:
                        $ h = heroines[cid]
                        $ meta = CHAR_META[cid]
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#212933"
                            hbox:
                                spacing 18
                                yalign 0.5
                                add Transform(meta["avatar"], xysize=(84, 84))
                                vbox:
                                    xfill True
                                    spacing 6
                                    hbox:
                                        xfill True
                                        hbox:
                                            spacing 12
                                            text "[meta['name']!t]" size 26 bold True color meta["color"]
                                            text "[meta['title']!t] ・ [relationship_name(h['aff'])]" size 20 color "#dbe4ed" yalign 0.5
                                            if is_heroine_completed(cid):
                                                text _("★完全攻略") size 19 bold True color "#ffe066" yalign 0.5
                                        text _("好感 [h['aff']]/[h['aff_cap']]   信任 [h['trust']]   亲密 [h['intimacy']]") size 21 color "#ffebc2" xalign 1.0 yalign 0.5
                                    text _("[meta['desc']!t]（出没：[meta['schedule']!t]）") size 19 color "#b8c4d0"
                                    hbox:
                                        xfill True
                                        text "▶ [breakthrough_hint(cid)]" size 20 color "#ffe082" yalign 0.5
                                        textbutton _("详览小传与癖好 ▶"):
                                            xalign 1.0
                                            yalign 0.5
                                            padding (16, 6)
                                            background "#384659"
                                            hover_background "#506580"
                                            text_size 18
                                            text_color "#e8f4ff"
                                            action Show("character_profile_screen", target_id=cid)

                    # 模块四：三位江湖侠女（配角可攻略 + 野外据点 + 预留成人向入口）
                    text _("—— 江湖三侠女（可攻略同道 ・ 野外/据点互动） ——") size 24 bold True color "#8ef0d0"
                    for cid in KNIGHT_CHARS:
                        $ h = heroines[cid]
                        $ meta = CHAR_META[cid]
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#1d2926"
                            hbox:
                                spacing 18
                                yalign 0.5
                                add Transform(meta["avatar"], xysize=(84, 84))
                                vbox:
                                    xfill True
                                    spacing 6
                                    hbox:
                                        xfill True
                                        hbox:
                                            spacing 12
                                            text "[meta['name']!t]" size 26 bold True color meta["color"]
                                            text "[meta['title']!t] ・ [knight_rank_name(h['aff_cap'])]" size 20 color "#d8f0e8" yalign 0.5
                                            if is_heroine_completed(cid):
                                                text _("★完全攻略") size 19 bold True color "#ffe066" yalign 0.5
                                        text _("好感 [h['aff']]/[h['aff_cap']]   信任 [h['trust']]   亲密 [h['intimacy']]") size 21 color "#d8ffea" xalign 1.0 yalign 0.5
                                    text _("[meta['desc']!t]（出没：[meta['schedule']!t]）") size 19 color "#b2ccc4"
                                    hbox:
                                        xfill True
                                        text "▶ [breakthrough_hint(cid)]" size 20 color "#a8f0c8" yalign 0.5
                                        textbutton _("详览小传与癖好 ▶"):
                                            xalign 1.0
                                            yalign 0.5
                                            padding (16, 6)
                                            background "#2b4d42"
                                            hover_background "#3d6e5e"
                                            text_size 18
                                            text_color "#e8fff5"
                                            action Show("character_profile_screen", target_id=cid)

                    # 模块五：旧宅卷宗与锻体进度
                    frame:
                        xfill True
                        padding (20, 14)
                        background "#26211c"
                        vbox:
                            spacing 6
                            text _("旧宅遗匣卷宗（核心实证：[core_clues_count()]/3） ・ 砍柴锻体：+[woodcut_stamina_bonus]/25 体力上限") size 23 bold True color "#ffdf85"
                            if clues:
                                for cid in ("xiao_1", "lin_1", "liu_1", "xiao_2", "lin_2", "liu_2", "main_1", "main_2", "main_3", "main_4"):
                                    if cid in clues:
                                        text "• [CLUE_META[cid]!t]" size 19 color "#e6d8c3"
                            else:
                                text _("尚未查获任何线索。") size 19 color "#a89c8e"

            # 底部：成人/风月扩展入口开关（受 SHOW_ADULT_MODE_UI 总控）
            if SHOW_ADULT_MODE_UI:
                frame:
                    xfill True
                    padding (18, 10)
                    background "#2a1e26"
                    hbox:
                        xfill True
                        yalign 0.5
                        vbox:
                            spacing 2
                            text _("风月/亲密扩展模式（六位红颜与侠女成人向入口总开关）") size 21 bold True color "#ffb8d2"
                            text _("开启后：四阶风月同步推进——突破 20 锁即解锁闺房与 CG-1，40 锁开轻纱换装与 CG-2，60 锁开高阶秘姿、私密癖好与双美风月版！") size 18 color "#d6b8c4"
                        textbutton (_("当前：已开启（点击切换）") if adult_consent else _("当前：纯爱模式（点击开启）")):
                            xalign 1.0
                            yalign 0.5
                            padding (18, 10)
                            background ("#732d4a" if adult_consent else "#3b3538")
                            hover_background ("#993d63" if adult_consent else "#544c50")
                            text_size 20
                            text_color "#ffffff"
                            action ToggleVariable("adult_consent")

# ------------------------------------------------------------------------------
# 8. 深度互动回合面板（升级：少侠蓄势合欢同步 + 暗处/夜探警戒潜行博弈）
# ------------------------------------------------------------------------------
screen intimate_interact_screen():
    modal True
    zorder 82
    default hovered_interact_hint = None

    $ cid = interact_char
    $ meta = CHAR_META[cid]
    $ h = heroines[cid]
    $ c_soothe = interact_energy_cost(8)
    $ c_accompany = interact_energy_cost(12)
    $ c_bold = interact_energy_cost(15)
    $ c_touch = interact_energy_cost(16)
    $ c_hush = interact_energy_cost(5)
    $ has_touch = (adult_consent and skill_lv("touch_art") > 0)
    $ _synced = is_interact_synced()
    $ _di_mood = "pout" if (interact_busted or (interact_has_alert and interact_alert >= 75)) else ("climax" if interact_mood >= 100 else ("aroused" if interact_mood >= 75 else ("adult" if (interact_mood >= 48 and adult_consent) else ("blush" if interact_mood >= 28 else "normal"))))

    # 极轻柔的氛围暗角，保留身后闺房/温泉完整场景不遮挡
    add "#0d080c38"

    # 视觉绝对主角：佳人无框高清全身立绘（居于中右舒展展示，六态情绪实时切换）
    add Transform(char_mood_sprite(cid, _di_mood), zoom=0.96) xalign 0.74 yalign 1.0

    # 佳人肩畔轻柔浮动数值反馈
    if interact_pop_text and interact_pop_seq > 0:
        text interact_pop_text id ("interact_pop_%d" % interact_pop_seq) at fish_pop_float:
            xalign 0.74
            ypos 180
            size 22
            bold True
            color interact_pop_col
            outlines [ (2, "#1c0e14e0", 0, 0) ]
            substitute False

    # 左侧朴实素雅的精简操作栏（半透明素底，字大清晰，不抢佳人风头）
    frame:
        xpos 40
        yalign 0.52
        xsize 588
        padding (22, 18)
        background "#171215cf"

        vbox:
            xfill True
            spacing 12

            # 顶行：角色名、场景与剩余精力
            hbox:
                xfill True
                yalign 0.5
                vbox:
                    spacing 2
                    text "[meta['name']!t] ・ [interact_room_name!t]" size 25 bold True color meta["color"]
                    if _synced and not interact_busted:
                        text _("合欢同步就绪（结算 +5 SP）") size 15 bold True color "#ffe085"
                text _("精力 [energy]/[get_max_energy()]") size 18 color "#b8d9f5" xalign 1.0 yalign 0.5

            add Solid("#ffffff22") xsize 500 ysize 1

            # 精巧细进度条（高 12px，清爽一眼看清）
            vbox:
                spacing 7
                hbox:
                    spacing 10
                    yalign 0.5
                    text _("兴致") size 17 color "#f2b8cc" xsize 44
                    bar:
                        value interact_mood
                        range 100
                        xsize 366
                        ysize 12
                        yalign 0.5
                        left_bar Solid("#d96b94")
                        right_bar Solid("#ffffff1c")
                    text "[interact_mood]" size 17 color "#f7dce6" xsize 38 xalign 1.0

                hbox:
                    spacing 10
                    yalign 0.5
                    text _("蓄势") size 17 color "#f0d48b" xsize 44
                    bar:
                        value interact_hero_arousal
                        range 100
                        xsize 366
                        ysize 12
                        yalign 0.5
                        left_bar Solid("#cfa54a")
                        right_bar Solid("#ffffff1c")
                    text "[interact_hero_arousal]" size 17 color "#f5e6c4" xsize 38 xalign 1.0

                hbox:
                    spacing 10
                    yalign 0.5
                    text _("心防") size 17 color "#a8cee0" xsize 44
                    bar:
                        value interact_guard
                        range 100
                        xsize 366
                        ysize 12
                        yalign 0.5
                        left_bar Solid("#6499b5")
                        right_bar Solid("#ffffff1c")
                    text "[interact_guard]" size 17 color "#d8edf7" xsize 38 xalign 1.0

                if interact_has_alert:
                    hbox:
                        spacing 10
                        yalign 0.5
                        text _("警戒") size 17 color "#f09090" xsize 44
                        bar:
                            value interact_alert
                            range 100
                            xsize 366
                            ysize 12
                            yalign 0.5
                            left_bar Solid("#cc5454")
                            right_bar Solid("#ffffff1c")
                        text "[interact_alert]" size 17 color ("#ff8c8c" if interact_alert >= 65 else "#f0c8c8") xsize 38 xalign 1.0

            # 简短素雅状态语
            frame:
                xfill True
                yminimum 76
                padding (14, 10)
                background "#0e0a0ca8"
                text "[interact_log]" size 17 color "#ebe1e5" yalign 0.5

            # 朴实简洁的动作区
            if interact_busted:
                vbox:
                    xfill True
                    spacing 10
                    text _("门外人声渐近，只得先收场……（习得【踏雪无痕】可降警戒）") size 16 color "#f09999"
                    textbutton _("整衣退下 ・ 结束互动"):
                        xfill True
                        padding (16, 11)
                        background "#472529d9"
                        hover_background "#633238eb"
                        text_size 18
                        text_color "#f7e4e6"
                        text_xalign 0.5
                        action Return("finish")
            elif interact_mood < 100:
                vbox:
                    xfill True
                    spacing 8
                    grid 2 3:
                        xfill True
                        spacing 8

                        button:
                            xfill True
                            ysize 54
                            padding (12, 8)
                            background "#242c33d9"
                            hover_background "#33414ceb"
                            sensitive (energy >= c_soothe)
                            hovered SetScreenVariable("hovered_interact_hint", _("大幅降低心防，轻柔提升佳人兴致"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Function(do_interact_action, "soothe")
                            text _("温言安抚  -[c_soothe]精") size 19 bold True color "#ebf6fc" xalign 0.5 yalign 0.5

                        button:
                            xfill True
                            ysize 54
                            padding (12, 8)
                            background "#2f242ed9"
                            hover_background "#453343eb"
                            sensitive (energy >= c_accompany)
                            hovered SetScreenVariable("hovered_interact_hint", _("稳步提升佳人兴致与少侠蓄势"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Function(do_interact_action, "accompany")
                            text _("雅致相伴  -[c_accompany]精") size 19 bold True color "#fceef8" xalign 0.5 yalign 0.5

                        button:
                            xfill True
                            ysize 54
                            padding (12, 8)
                            background "#3b232bd9"
                            hover_background "#57323feb"
                            sensitive (energy >= c_bold)
                            hovered SetScreenVariable("hovered_interact_hint", _("心防 <= 40 时大幅暴涨兴致，心防过高易引反感"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Function(do_interact_action, "bold")
                            text _("亲近试探  -[c_bold]精") size 19 bold True color "#ffebf2" xalign 0.5 yalign 0.5

                        button:
                            xfill True
                            ysize 54
                            padding (12, 8)
                            background "#232e27d9"
                            hover_background "#314237eb"
                            hovered SetScreenVariable("hovered_interact_hint", _("恢复精力 +5 并降蓄势 -18，便于精准把控【合欢同步】"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Function(do_interact_action, "calm_breath")
                            text _("调息控气  +5精") size 19 bold True color "#e8faee" xalign 0.5 yalign 0.5

                        if interact_has_alert:
                            button:
                                xfill True
                                ysize 54
                                padding (12, 8)
                                background "#332922d9"
                                hover_background "#4a3b30eb"
                                sensitive (energy >= c_hush and interact_alert > 0)
                                hovered SetScreenVariable("hovered_interact_hint", _("隐匿身形与动静，大幅降低周围警戒值"))
                                unhovered SetScreenVariable("hovered_interact_hint", None)
                                action Function(do_interact_action, "stealth_hush")
                                text _("屏息听风  -[c_hush]精") size 19 bold True color "#fcf0e3" xalign 0.5 yalign 0.5
                        else:
                            button:
                                xfill True
                                ysize 54
                                padding (12, 8)
                                background "#1f1c21a8"
                                hover_background "#29252cc0"
                                hovered SetScreenVariable("hovered_interact_hint", _("私密独处无警戒；兴致 >= 85 且蓄势 >= 80 达成【合欢同步】"))
                                unhovered SetScreenVariable("hovered_interact_hint", None)
                                action NullAction()
                                text _("私密独处 ・ 无警戒") size 17 bold True color "#a69ea8" xalign 0.5 yalign 0.5

                        button:
                            xfill True
                            ysize 54
                            padding (12, 8)
                            background "#2b2623d9"
                            hover_background "#403833eb"
                            hovered SetScreenVariable("hovered_interact_hint", _("结束互动并结算收益；达成合欢同步或高警戒可享厚赏"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Return("finish")
                            text _("见好就收 ・ 结算") size 19 bold True color "#f5eee6" xalign 0.5 yalign 0.5

                    if has_touch:
                        textbutton _("【秘术推拿 Lv.[skill_lv('touch_art')]】  -[c_touch]精"):
                            xfill True
                            padding (14, 10)
                            background "#4a2435e0"
                            hover_background "#69314aef"
                            text_size 18
                            text_bold True
                            text_color "#fff0f7"
                            text_xalign 0.5
                            sensitive (energy >= c_touch)
                            hovered SetScreenVariable("hovered_interact_hint", _("心防 <= 50 时暴涨佳人兴致并额外增加亲密"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Function(do_interact_action, "touch_art")

                    # 动作区正下方固定悬停小字条（不跳动、鼠标移入招式即显说明）
                    fixed:
                        xfill True
                        ysize 40
                        if hovered_interact_hint:
                            frame at ui_hint_fade:
                                xfill True
                                yalign 0.5
                                padding (12, 6)
                                background "#120c10cc"
                                text "[hovered_interact_hint!t]" size 15 color "#f5e2b0" xalign 0.5 text_align 0.5
            else:
                vbox:
                    xfill True
                    spacing 9
                    if _synced:
                        text _("兴致与蓄势达成【合欢同步】（结算额外亲密 +6 ・ +5 SP）") size 16 bold True color "#ffe085"
                    else:
                        text _("佳人兴致已达圆满，气氛水到渠成。") size 17 bold True color "#ffe085"
                    if adult_consent and h["aff_cap"] >= 40:
                        textbutton _("步入闺房 ・ 共度良宵"):
                            xfill True
                            padding (16, 11)
                            background "#592538e6"
                            hover_background "#7a324cf2"
                            text_size 18
                            text_color "#fff0f5"
                            text_xalign 0.5
                            hovered SetScreenVariable("hovered_interact_hint", _("自选专属姿态解锁 CG 与长篇夜话（将消耗本时段）"))
                            unhovered SetScreenVariable("hovered_interact_hint", None)
                            action Return("enter_adult")
                    textbutton _("温柔道别 ・ 结算圆满收益"):
                        xfill True
                        padding (16, 10)
                        background "#2b3b2cd9"
                        hover_background "#3b523deb"
                        text_size 18
                        text_color "#e6f5e6"
                        text_xalign 0.5
                        hovered SetScreenVariable("hovered_interact_hint", _("温柔收尾并领取本轮圆满兴致与合欢同步奖励"))
                        unhovered SetScreenVariable("hovered_interact_hint", None)
                        action Return("finish")
                    fixed:
                        xfill True
                        ysize 40
                        if hovered_interact_hint:
                            frame at ui_hint_fade:
                                xfill True
                                yalign 0.5
                                padding (12, 6)
                                background "#120c10cc"
                                text "[hovered_interact_hint!t]" size 15 color "#f5e2b0" xalign 0.5 text_align 0.5

# ------------------------------------------------------------------------------
# 9. 每日结算界面（今夜札记 ・ SP 每日统一结算）
# ------------------------------------------------------------------------------
screen day_summary_screen(base_sp=0, bonus_sp=0, total_gain=0):
    modal True
    zorder 80

    add "#120d0be6"
    $ _e_rank, _e_desc = exp_rank_info()

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1200, 820)
        padding (40, 30)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            text _("今夜札记 ・ 第 [day] 天日结") size 40 bold True color "#ffdf85" xalign 0.5
            text _("距离第三十日遗匣启封尚余 [MAX_DAYS - day] 日  |  当前主线进度：[main_quest_stage]/8") size 22 color "#d4c3a8" xalign 0.5

            # 今日三维数值收获
            frame:
                xfill True
                padding (24, 14)
                background "#2e231d"
                hbox:
                    xalign 0.5
                    spacing 52
                    text _("今日银两 +[daily_summary['silver']]") size 23 color "#f5d782"
                    text _("才情 +[daily_summary['talent']]") size 23 color "#8be0ff"
                    text _("声望 +[daily_summary['reputation']]") size 23 color "#c6eb9b"

            # 今日 SP 阅历统一结算明细
            frame:
                xfill True
                ysize 240
                padding (24, 16)
                background "#24192b"
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vbox:
                        spacing 8
                        hbox:
                            xfill True
                            text _("{image=images/icons/ui_star_on.png} 今日阅历（SP）统一结算：共入账 +[total_gain] SP") size 25 bold True color "#f0c2ff"
                            text _("累计阅历 [total_sp] 【[_e_rank]】") size 21 color "#e5dbff" xalign 1.0 yalign 0.5
                        text _("• 今日奔走历练基础日结（完成 [daily_summary['actions_done']] 次行动）：+[base_sp] SP") size 20 color "#d8c8e8"
                        if daily_summary["pending_sp_items"]:
                            for sp_reason, sp_amt in daily_summary["pending_sp_items"]:
                                text _("• 【高额突破/主线奖励】[sp_reason]：+[sp_amt] SP") size 21 bold True color "#ffe066"
                        else:
                            text _("• 今日暂无阶梯突破奖励（突破红颜或侠女好感上限、推进主线可获大量 SP）") size 19 color "#a898b8"

            # 今日要事记录
            frame:
                xfill True
                ysize 160
                padding (22, 14)
                background "#1a1310"
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vbox:
                        spacing 6
                        text _("今日要事：") size 21 bold True color "#e8d5b5"
                        if daily_summary["events"]:
                            for ev in daily_summary["events"]:
                                text "• [ev]" size 19 color "#d6cab8"
                        else:
                            text _("• 今日在镇中安稳历练，养精蓄锐以待明日。") size 19 color "#9c9082"

            hbox:
                xalign 0.5
                yalign 1.0
                spacing 32
                textbutton _("趁夜研习技艺（当前可用 [sp] SP）"):
                    padding (28, 16)
                    background "#54346e"
                    hover_background "#754999"
                    text_size 24
                    text_color "#f5e3ff"
                    action Show("skills_screen")

                textbutton (_("安寝，迎接第 [day + 1] 天清晨") if day < MAX_DAYS else _("迎接第三十日终局 ・ 遗匣启封")):
                    padding (32, 16)
                    background "#6b4c24"
                    hover_background "#946a33"
                    text_size 24
                    text_color "#fff4dc"
                    action Return()

# ------------------------------------------------------------------------------
# 10. 烟雨悬赏榜（贯通 30 天的阶段小委托）
# ------------------------------------------------------------------------------
screen bounty_screen():
    modal True
    zorder 82

    add "#00000099"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 800)
        padding (36, 28)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text _("烟雨镇 ・ 江湖悬赏榜") size 38 bold True color "#ffdf85"
                    text _("达成阶段委托即可领取银两赏格，并记入当晚高额 SP 结算！（已完成 [len(claimed_bounties)]/[len(BOUNTY_ORDER)]）") size 21 color "#d8c9b4"
                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    padding (22, 10)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 24
                    text_color "#ffffff"
                    action Hide("bounty_screen")

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 610

                vbox:
                    xfill True
                    spacing 14

                    # 今日六美之约 ・ 六位佳人每日任务一览（每日随机刷新：专属小游戏 / 物资筹集）
                    frame:
                        xfill True
                        padding (18, 14)
                        background "#332419f0"
                        vbox:
                            xfill True
                            spacing 10
                            hbox:
                                xfill True
                                text _("{image=images/icons/ui_quest.png} 今日六美之约 ・ 每日任务一览（每日随机刷新小游戏或寻物）") size 24 bold True color "#ffe685"
                                $ _done_dt = sum(1 for _cid in CHAR_ORDER if get_char_daily_task(_cid) and get_char_daily_task(_cid).get("done"))
                                text _("今日已完成：[_done_dt]/6") size 20 bold True color "#9be8b0" xalign 1.0 yalign 0.5

                            grid 2 3:
                                xfill True
                                spacing 10
                                for _cid in CHAR_ORDER:
                                    $ _dt = get_char_daily_task(_cid)
                                    $ _dm = CHAR_META[_cid]
                                    $ _dt_done = _dt.get("done", False) if _dt else False
                                    $ _dt_mg = (_dt.get("mode") == "minigame") if _dt else False
                                    $ _dt_ready = (char_task_matching_good(_cid) is not None) if (not _dt_mg and not _dt_done) else False
                                    frame:
                                        xfill True
                                        padding (12, 10)
                                        background ("#233326" if _dt_done else ("#3a2b1d" if (_dt_mg or _dt_ready) else "#29201a"))
                                        hbox:
                                            xfill True
                                            yalign 0.5
                                            spacing 10
                                            add Transform(_dm["avatar"], xysize=(44, 44)) yalign 0.5
                                            vbox:
                                                spacing 2
                                                hbox:
                                                    spacing 8
                                                    text "[_dm['name']!t]" size 20 bold True color _dm["color"]
                                                    text ("【[_dt['title']!t]】" if _dt else "") size 18 bold True color "#fff2d6"
                                                if _dt_done:
                                                    text _("{image=images/icons/ui_check.png} 今日任务已完成") size 16 color "#8ce99a"
                                                elif _dt_mg:
                                                    text _("专属小游戏 ・ 找到她即可开玩") size 16 color "#ffe082"
                                                elif _dt_ready:
                                                    text _("物资已备齐 ・ 找到她即可交付") size 16 color "#9be8b0"
                                                else:
                                                    text "[_dt['desc']!t]" size 15 color "#d4c3ad"

                    for bid in BOUNTY_ORDER:
                        $ b = BOUNTIES[bid]
                        $ is_claimed = (bid in claimed_bounties)
                        $ is_ready, prog_txt = bounty_progress(bid)
                        frame:
                            xfill True
                            padding (22, 16)
                            background ("#232e24" if is_claimed else ("#382c1d" if is_ready else "#2b221c"))
                            hbox:
                                xfill True
                                yalign 0.5
                                vbox:
                                    spacing 6
                                    hbox:
                                        spacing 14
                                        text "[b['name']!t]" size 26 bold True color "#fff2d6"
                                        text _("赏银 +[b['silver']] 两 ・ 今晚 SP +[b['sp']]") size 20 bold True color "#ffe066" yalign 0.5
                                    text "[b['desc']!t]（[prog_txt]）" size 20 color "#cfc2b0"

                                if is_claimed:
                                    text _("已领赏") size 22 bold True color "#8ce99a" xalign 1.0 yalign 0.5
                                elif is_ready:
                                    textbutton _("领取赏格"):
                                        xalign 1.0
                                        yalign 0.5
                                        padding (24, 12)
                                        background "#78531e"
                                        hover_background "#a67329"
                                        text_size 22
                                        text_color "#fff7d6"
                                        action Function(ui_call, claim_bounty, bid)
                                else:
                                    text _("未达成") size 21 color "#8f857a" xalign 1.0 yalign 0.5

# ------------------------------------------------------------------------------
# 11. 烟雨回想室（剧情回想 + 按姿态门控的 24 张专属 CG 画廊，标题与游戏内通用）
# ------------------------------------------------------------------------------
screen gallery_screen():
    modal True
    zorder 86

    add "#000000b8"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1460, 880)
        padding (36, 26)
        background UI_PANEL_ALLURE

        vbox:
            xfill True
            yfill True
            spacing 14

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text _("烟雨回想室 ・ 佳人画廊与周目成就") size 36 bold True color "#ffd6eb"
                    text (_("通关：[persistent.clear_count] 次  |  结局：[len(persistent.unlocked_endings)]/[len(ENDING_META)]  |  CG 收集：[unlocked_cgs_count()]/[total_cgs_count()]  |  二周目继承：[len(persistent.ng_gears)] 件装备 + [persistent.ng_bonus_sp] SP") if SHOW_ADULT_MODE_UI else _("通关：[persistent.clear_count] 次  |  结局：[len(persistent.unlocked_endings)]/[len(ENDING_META)]  |  二周目继承：[len(persistent.ng_gears)] 件装备 + [persistent.ng_bonus_sp] SP")) size 19 color "#decce6"
                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    padding (22, 10)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 24
                    text_color "#ffffff"
                    action Hide("gallery_screen")

            # 回想室双页签
            hbox:
                spacing 16
                textbutton _("【结局图鉴与剧情回想】"):
                    padding (24, 10)
                    background ("#593473" if gallery_tab == "memory" else "#2a2233")
                    hover_background "#754696"
                    text_size 22
                    text_color ("#fff4ff" if gallery_tab == "memory" else "#b5a6c4")
                    action SetVariable("gallery_tab", "memory")

                if SHOW_ADULT_MODE_UI:
                    textbutton _("【专属 CG 画廊（[unlocked_cgs_count()]/[total_cgs_count()]）・ 需解锁风月姿态】"):
                        padding (24, 10)
                        background ("#802b50" if gallery_tab == "cg" else "#2e1f29")
                        hover_background "#a63868"
                        text_size 22
                        text_color ("#ffe8f2" if gallery_tab == "cg" else "#cfa6ba")
                        action SetVariable("gallery_tab", "cg")

            if (not SHOW_ADULT_MODE_UI) or gallery_tab == "memory":
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    ysize 640

                    vbox:
                        xfill True
                        spacing 18

                        frame:
                            xfill True
                            padding (22, 16)
                            background "#251e2e"
                            vbox:
                                spacing 8
                                text _("烟雨镇结局图鉴（通关任意结局即可开启二周目继承）") size 24 bold True color "#ffdf85"
                                for eid, etitle in ENDING_META:
                                    if eid in persistent.unlocked_endings:
                                        text _("  【{image=images/icons/ui_star_on.png} 已达成】 [etitle!t]") size 20 color "#9be8b0"
                                    else:
                                        text _("  【○ 未解锁】 [etitle!t]") size 20 color "#8d8299"

                        text _("—— 珍藏剧情与专属亲密回想（点击已解锁条目可直接重温） ——") size 24 bold True color "#ffb8d2"
                        $ _mem_rows = max(1, (len(MEMORY_ORDER) + 2) // 3)
                        grid 3 _mem_rows:
                            xfill True
                            spacing 18
                            for mid, mtitle, mlabel, is_adult in MEMORY_ORDER:
                                $ unlocked = (mid in persistent.unlocked_memories)
                                frame:
                                    xfill True
                                    ysize 138
                                    padding (18, 14)
                                    background ("#382133" if unlocked else "#221d26")
                                    vbox:
                                        xfill True
                                        yfill True
                                        spacing 8
                                        text "[mtitle!t]" size 22 bold True color ("#ffe6f2" if unlocked else "#7d7485")
                                        if unlocked:
                                            text (_("专属亲密珍藏") if is_adult else _("节庆 / 主线高光")) size 18 color "#d8b4c8"
                                            textbutton _("重温回想 ▶"):
                                                yalign 1.0
                                                padding (16, 6)
                                                background "#7a2c50"
                                                hover_background "#a63c6d"
                                                text_size 19
                                                text_color "#ffffff"
                                                action Replay(mlabel, locked=False)
                                        else:
                                            text (_("未解锁（开启风月模式并突破 60 锁解锁）") if is_adult else _("未解锁（推进主线或节庆日解锁）")) size 18 color "#6e6675"
                            for _pad_i in range(_mem_rows * 3 - len(MEMORY_ORDER)):
                                null

            else:
                # 专属 CG 画廊（按 6 位佳人筛选 + 4 种风月姿态门控）
                vbox:
                    xfill True
                    spacing 14

                    # 角色切换条
                    hbox:
                        spacing 12
                        for cid in CHAR_ORDER:
                            $ cmeta = CHAR_META[cid]
                            $ is_sel = (gallery_char == cid)
                            $ c_got = sum(1 for pid in POSE_ORDER if is_cg_viewable(cid, pid))
                            button:
                                padding (12, 8)
                                background ("#6b2d4a" if is_sel else "#26202e")
                                hover_background "#87395d"
                                action SetVariable("gallery_char", cid)
                                hbox:
                                    spacing 8
                                    yalign 0.5
                                    add Transform(cmeta["avatar"], xysize=(38, 38))
                                    vbox:
                                        spacing 1
                                        text "[cmeta['name']!t]" size 20 bold True color cmeta["color"]
                                        text "CG [c_got]/[len(POSE_ORDER)]" size 15 color "#dfd0e6"

                    text _("提示：进阶 CG 需先在【技艺 → 风月秘术】研习对应秘姿，并在亲密夜话中选用该姿态方可收录查看。") size 19 color "#d6bfd0"

                    grid 2 2:
                        xfill True
                        spacing 20
                        for pid in POSE_ORDER:
                            $ pmeta = POSES[pid]
                            $ pose_ok = has_pose_persistent(pid)
                            $ cg_id = cg_id_for(gallery_char, pid)
                            $ cg_ok = is_cg_viewable(gallery_char, pid)
                            $ cg_img = find_cg_image(cg_id) if cg_ok else None

                            frame:
                                xfill True
                                ysize 238
                                padding (20, 16)
                                background ("#382133" if cg_ok else ("#292230" if pose_ok else "#1e1a24"))
                                hbox:
                                    xfill True
                                    yfill True
                                    spacing 18

                                    # 左侧缩略预览框
                                    frame:
                                        xysize (220, 198)
                                        padding (0, 0)
                                        background "#141018"
                                        if cg_ok and cg_img:
                                            add Transform(cg_img, xysize=(220, 198))
                                        elif cg_ok:
                                            add Transform(CHAR_META[gallery_char]["avatar"], xysize=(220, 198))
                                        else:
                                            vbox:
                                                xalign 0.5
                                                yalign 0.5
                                                spacing 6
                                                add "images/icons/ui_lock_lg.png" xalign 0.5
                                                text (_("待解锁姿态") if not pose_ok else _("待收录 CG")) size 18 xalign 0.5 color "#8a7b94"

                                    # 右侧详情与查看按钮
                                    vbox:
                                        xfill True
                                        yfill True
                                        spacing 8
                                        text "[CHAR_META[gallery_char]['name']!t] ・ [pmeta['name']!t]" size 25 bold True color ("#ffe6f2" if cg_ok else "#a89bb0")
                                        text "[pmeta['desc']!t]" size 18 color ("#dec8d8" if cg_ok else "#80758a")

                                        if cg_ok:
                                            text _("状态：{image=images/icons/ui_check.png} 已收录（文件槽位：[cg_id]）") size 17 color "#9be8b0"
                                            textbutton _("全屏鉴赏 CG ▶"):
                                                yalign 1.0
                                                padding (22, 10)
                                                background "#8a2b56"
                                                hover_background "#b53a72"
                                                text_size 20
                                                text_color "#ffffff"
                                                action Show("cg_viewer_screen", char_id=gallery_char, pose_id=pid)
                                        elif not pose_ok:
                                            text _("{image=images/icons/ui_lock.png} 未解锁姿态：请先在【技艺 → 风月秘术】研习【秘姿 ・ [pmeta['name']!t]】。") size 18 color "#ff9eb8" yalign 1.0
                                        else:
                                            text _("○ 姿态已掌握：请与[CHAR_META[gallery_char]['name']!t]在亲密夜话中选用此姿态以收录 CG。") size 18 color "#ffd98a" yalign 1.0

# ------------------------------------------------------------------------------
# 12. 亲密夜话 ・ 姿态选择弹窗（由 events_intimate.rpy 调用）
# ------------------------------------------------------------------------------
screen pose_select_screen(char_id):
    modal True
    zorder 88

    add "#000000b5"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1120, 720)
        padding (36, 28)
        background UI_PANEL_ALLURE

        vbox:
            xfill True
            yfill True
            spacing 16

            text _("良宵共度 ・ 选择与 [CHAR_META[char_id]['name']!t] 的亲密姿态") size 34 bold True color "#ffd6eb" xalign 0.5
            text _("选用不同姿态可解锁该佳人对应的专属 CG 槽位；未解锁姿态需前往【技艺 → 风月秘术】研习。") size 20 color "#dec4d4" xalign 0.5

            vbox:
                xfill True
                spacing 14
                for pid in POSE_ORDER:
                    $ pmeta = POSES[pid]
                    if _in_replay:
                        $ unlocked = has_pose_persistent(pid)
                        $ lock_tip = __("需在风月秘术解锁")
                    else:
                        $ unlocked, lock_tip = can_use_pose_for(char_id, pid)
                    $ collected = is_cg_viewable(char_id, pid)
                    $ is_fav = (CHAR_META[char_id].get("fav_pose") == pid)
                    $ know_fav = (_in_replay or fetish_unlock_stage(char_id) >= 2)

                    frame:
                        xfill True
                        padding (22, 16)
                        background ("#3b2236" if unlocked else "#211a21")
                        hbox:
                            xfill True
                            yalign 0.5
                            vbox:
                                spacing 5
                                hbox:
                                    spacing 12
                                    text "[pmeta['name']!t]" size 26 bold True color ("#ffe6f2" if unlocked else "#7d6f7a")
                                    if is_fav and know_fav:
                                        text _("{image=images/icons/ui_star_on.png} 契合私密癖好（亲密+5 ・ SP+3）") size 18 bold True color "#ffd966" yalign 0.5
                                    if collected:
                                        text _("【CG 已收录】") size 18 bold True color "#9be8b0" yalign 0.5
                                    elif unlocked:
                                        text _("【新 CG 待收录】") size 18 bold True color "#ffe066" yalign 0.5
                                    else:
                                        text "{image=images/icons/ui_lock.png} [lock_tip]" size 18 color "#ff8fa8" yalign 0.5
                                text "[pmeta['desc']!t]" size 19 color ("#dec8d8" if unlocked else "#6e616b")

                            if unlocked:
                                textbutton _("选用此姿态"):
                                    xalign 1.0
                                    yalign 0.5
                                    padding (24, 12)
                                    background "#8c2752"
                                    hover_background "#b8356d"
                                    text_size 22
                                    text_color "#ffffff"
                                    action Return(pid)
                            else:
                                text "[lock_tip]" size 18 color "#8a7582" xalign 1.0 yalign 0.5

# ------------------------------------------------------------------------------
# 13. 全屏 CG 鉴赏界面（自动检测 game/images/cg/<cg_id>.png/.jpg）
# ------------------------------------------------------------------------------
screen cg_viewer_screen(char_id, pose_id):
    modal True
    zorder 95

    $ cmeta = CHAR_META[char_id]
    $ pmeta = POSES[pose_id]
    $ cg_id = cg_id_for(char_id, pose_id)
    $ cg_img = find_cg_image(cg_id)

    add "#0d090df5"

    if cg_img:
        add Transform(cg_img, xysize=(1920, 1080))
    else:
        frame:
            xalign 0.5
            yalign 0.46
            xysize (1240, 760)
            padding (38, 30)
            background "#261824f5"
            hbox:
                xfill True
                yfill True
                spacing 34
                add Transform(char_sprite(char_id, prefer_adult=True), zoom=0.74) yalign 1.0
                vbox:
                    yalign 0.5
                    spacing 20
                    text "[cmeta['name']!t] ・ [pmeta['name']!t]" size 40 bold True color cmeta["color"]
                    text "[pmeta['mood_text']!t]" size 24 color "#f5e3ee"
                    text _("自定义 CG 槽位已解锁：将 1920×1080 图片命名为 [cg_id].png（或 .jpg）放入 game/images/adult/cg/ 即可在此全屏显示。") size 19 color "#cfb2c6"

    # 底部悬浮信息与关闭按钮
    frame:
        xalign 0.5
        yalign 0.96
        padding (28, 12)
        background "#140d14cc"
        hbox:
            spacing 36
            yalign 0.5
            text _("珍藏 CG ・ [cmeta['name']!t] ・ [pmeta['name']!t]（[cg_id]）") size 22 color "#ffe6f2" yalign 0.5
            textbutton _("退出鉴赏"):
                padding (22, 8)
                background "#6b263b"
                hover_background "#943552"
                text_size 21
                text_color "#ffffff"
                action Hide("cg_viewer_screen")

# ------------------------------------------------------------------------------
# 14. 人物详览档案弹窗（小传 / 性格 / 行为习惯 / 私密癖好与最心动姿态）
# ------------------------------------------------------------------------------
screen character_profile_screen(target_id="player", show_adult_outfit=False):
    modal True
    zorder 88

    $ _is_player = (target_id == "player")
    $ _p = PLAYER_PROFILE if _is_player else CHAR_META[target_id]
    $ _stage = 2 if _is_player else fetish_unlock_stage(target_id)
    $ _fav_pose_name = POSES[_p["fav_pose"]]["name"] if (not _is_player and _p.get("fav_pose")) else ""
    $ _can_adult_outfit = (not _is_player and adult_consent and _stage >= 2)
    $ _disp_sprite = char_sprite(target_id, prefer_adult=(show_adult_outfit and _can_adult_outfit)) if (not _is_player) else _p["sprite"]

    add "#000000b5"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1540, 880)
        padding (32, 24)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            # 顶栏：7 位人物一键切换
            hbox:
                xfill True
                yalign 0.5
                hbox:
                    spacing 10
                    yalign 0.5
                    textbutton "[player_display_name()]":
                        padding (18, 8)
                        background ("#6e5024" if target_id == "player" else "#2a2430")
                        hover_background "#8a642e"
                        text_size 20
                        text_color "#fff2cc"
                        action Show("character_profile_screen", target_id="player")
                    for cid in CHAR_ORDER:
                        $ _cm = CHAR_META[cid]
                        textbutton "[_cm['name']!t]":
                            padding (18, 8)
                            background ("#69294b" if target_id == cid else "#2a2430")
                            hover_background "#8c3764"
                            text_size 20
                            text_color _cm["color"]
                            action Show("character_profile_screen", target_id=cid)

                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    padding (22, 8)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 22
                    text_color "#ffffff"
                    action Hide("character_profile_screen")

            # 主体：左侧高清全身立绘 + 右侧四大档案玉简
            hbox:
                xfill True
                yfill True
                spacing 28

                frame:
                    xysize (360, 750)
                    padding (10, 10)
                    background "#120f17"
                    vbox:
                        xfill True
                        yfill True
                        spacing 8
                        add Transform(_disp_sprite, zoom=0.68) xalign 0.5 yalign 1.0
                        if _can_adult_outfit:
                            textbutton (_("切换：日常盛装") if show_adult_outfit else _("{image=images/icons/ui_star_on.png} 预览：闺房轻纱")):
                                xalign 0.5
                                padding (18, 6)
                                background ("#384459" if show_adult_outfit else "#7d2952")
                                hover_background ("#4e5f7a" if show_adult_outfit else "#a8386e")
                                text_size 18
                                text_color "#fff2f8"
                                action Show("character_profile_screen", target_id=target_id, show_adult_outfit=(not show_adult_outfit))

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    ysize 750

                    vbox:
                        xfill True
                        spacing 14

                        hbox:
                            xfill True
                            yalign 0.5
                            if _is_player:
                                text "[player_display_name()]" size 38 bold True color _p["color"]
                            else:
                                text "[_p['name']!t]" size 38 bold True color _p["color"]
                            text "  ・  [_p['title']!t]" size 22 color "#d8cfe0" yalign 0.65
                            if _is_player:
                                textbutton _("修改名讳"):
                                    xalign 1.0
                                    yalign 0.5
                                    padding (18, 6)
                                    background "#6e5024"
                                    hover_background "#946c32"
                                    text_size 18
                                    text_color "#fff4d2"
                                    action [SetVariable("player_name_input", player_display_name()), Show("player_naming_screen", can_cancel=True)]
                            else:
                                $ _h = heroines[target_id]
                                text _("好感 [_h['aff']]/[_h['aff_cap']]   信任 [_h['trust']]   亲密 [_h['intimacy']]") size 20 color "#ffebc2" xalign 1.0 yalign 0.6

                        # 一、人物小传
                        frame:
                            xfill True
                            padding (22, 16)
                            background "#241f2c"
                            vbox:
                                spacing 6
                                text _("【人物小传】") size 23 bold True color "#ffdf85"
                                text "[_p['bio']!t]" size 20 color "#ebe4f0"

                        # 二、人物性格
                        frame:
                            xfill True
                            padding (22, 16)
                            background "#1f262e"
                            vbox:
                                spacing 6
                                text _("【人物性格】") size 23 bold True color "#99e2ff"
                                text "[_p['personality']!t]" size 20 color "#e0eef5"

                        # 三、行为习惯
                        frame:
                            xfill True
                            padding (22, 16)
                            background "#1e2924"
                            vbox:
                                spacing 6
                                text _("【行为习惯】") size 23 bold True color "#9be8b0"
                                text "[_p['habits']!t]" size 20 color "#e0f5e6"

                        # 四、私密癖好 / 风月隐秘
                        frame:
                            xfill True
                            padding (22, 16)
                            background "#2e1c28"
                            vbox:
                                spacing 8
                                if not adult_consent:
                                    text _("【心动软肋 ・ 纯爱志】") size 23 bold True color "#ffb8d2"
                                    text "[_p['fetish_hint']!t]" size 20 color "#f5dce6"
                                    if SHOW_ADULT_MODE_UI:
                                        text _("（提示：在【人物与主线】底部开启风月扩展模式，随羁绊深入可解锁完整私密癖好与最心动姿态加成。）") size 17 color "#c7a3b3"
                                elif _stage >= 2:
                                    hbox:
                                        xfill True
                                        text _("{image=images/icons/ui_star_on.png} 【私密癖好 ・ 风月隐秘（已完整解锁）】") size 23 bold True color "#ff9ec4"
                                        if _fav_pose_name:
                                            text _("最心动姿态：【[_fav_pose_name!t]】（亲密+5 ・ SP+3）") size 19 bold True color "#ffe066" xalign 1.0 yalign 0.5
                                    text "[_p['fetish']!t]" size 20 color "#fae1eb"
                                elif _stage == 1:
                                    text _("【私密癖好 ・ 初窥端倪（突破 60 锁或亲密 >= 25 解锁全本）】") size 23 bold True color "#ffb8d2"
                                    text _("心动软肋：[_p['fetish_hint']!t]") size 20 color "#f5dce6"
                                    text _("{image=images/icons/ui_lock.png} 完整私密癖好与最心动姿态尚未揭晓，继续加深羁绊以探知她最隐秘的心意。") size 18 color "#cfa6b8"
                                else:
                                    text _("{image=images/icons/ui_lock.png} 【私密癖好 ・ 尚未揭晓】") size 23 bold True color "#c494aa"
                                    text _("初识乍见，她仍将最隐秘的心事藏于心底。突破 20 好感阶梯可初窥心动软肋，突破 60 好感阶梯或亲密 >= 25 即可解锁完整私密癖好与专属姿态加成！") size 19 color "#bfa3b0"


# ------------------------------------------------------------------------------
# 15. 主角开局 / 随时自定义取名界面（古风手账 Q 版风，类似夏日狂想曲命名）
# ------------------------------------------------------------------------------
screen player_naming_screen(can_cancel=False):
    modal True
    zorder 96

    $ _name_input_val = VariableInputValue("player_name_input", default=True, returnable=False)

    key "K_RETURN" action [Function(ui_call, apply_player_name), Hide("player_naming_screen") if can_cancel else Return(True)]
    key "K_KP_ENTER" action [Function(ui_call, apply_player_name), Hide("player_naming_screen") if can_cancel else Return(True)]
    if can_cancel:
        key "K_ESCAPE" action Hide("player_naming_screen")

    add "#000000ba"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (860, 520)
        padding (42, 34)
        background UI_PANEL_ALLURE

        vbox:
            xfill True
            yfill True
            spacing 18

            hbox:
                xalign 0.5
                spacing 20
                yalign 0.5
                fixed:
                    xysize (112, 112)
                    add Transform("gui/dialogue_themes/frame_player.png", xysize=(112, 112))
                    if renpy.loadable("images/chibi/chibi_player.png"):
                        add Transform("images/chibi/chibi_player.png", xysize=(92, 92)) xalign 0.5 yalign 0.5
                vbox:
                    yalign 0.5
                    spacing 6
                    text _("烟雨入镇 ・ 请留尊名") size 34 bold True color "#ffdf85"
                    text _("为少侠取一个顺心雅号（最多 8 字，随时可在【人物档案】中修改）") size 18 color "#dfd1bc"

            # 输入框区域
            frame:
                xalign 0.5
                xsize 680
                ysize 84
                padding (26, 16)
                background "#15100cf5"

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 16
                    text _("少侠名讳：") size 24 bold True color "#f5d061" yalign 0.5
                    input:
                        value _name_input_val
                        length 8
                        size 30
                        color "#fff8e6"
                        yalign 0.5
                        copypaste True

            # 快捷推荐古风雅名
            vbox:
                xalign 0.5
                spacing 10
                text _("或者一键选用古风雅号：") size 18 color "#cbbba4" xalign 0.5
                hbox:
                    xalign 0.5
                    spacing 14
                    for _preset in PLAYER_NAME_PRESETS:
                        $ _ptxt = tr(_preset)
                        textbutton _ptxt:
                            padding (22, 9)
                            background ("#785323" if player_name_input == _ptxt else "#33261d")
                            hover_background "#96692e"
                            text_size 20
                            text_color "#fff2d1"
                            substitute False
                            action Function(set_player_name_input, _ptxt)

            # 确认 / 取消按钮
            hbox:
                xalign 0.5
                yalign 1.0
                spacing 26
                textbutton _("就用此名踏入烟雨镇（回车）" if not can_cancel else "确认修改名讳（回车）"):
                    padding (40, 14)
                    background "#80541e"
                    hover_background "#ab722b"
                    text_size 24
                    text_color "#fff8e8"
                    action [Function(ui_call, apply_player_name), Hide("player_naming_screen") if can_cancel else Return(True)]

                if can_cancel:
                    textbutton _("取消"):
                        padding (26, 14)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        text_size 21
                        text_color "#ffe0e0"
                        action Hide("player_naming_screen")
