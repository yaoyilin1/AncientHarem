# ==============================================================================
# 烟雨镇 ・ 日常劳作小游戏、六位佳人突破试炼与江湖对决模块
# ------------------------------------------------------------------------------
# 双层成功条 & 属性联动规范：
#   - 轨道中央分为【成功区（翡翠绿）】与【大成功核心区（鎏金）】
#   - 体力上限越高 -> 游标移动越慢（最高减速 42%）
#   - 精力上限越高 -> 成功区与大成功核心区越宽（最高 +14%，叠加装备与阅历）
#   - 目标星级（1~5星）越高 -> 游标越快、判定区越窄、连击要求越高
#   - 劳作小游戏返回："great"（大成功） / "success"（成功） / "normal"（勉强） / "fail"（失手）
#   - 突破试炼与江湖对决返回：True（通关） / False（失败）
# ==============================================================================

default mg_fish_state = "idle"
default mg_fish_state_cd = 0.0
default mg_fish_fx_seq = 0
default mg_fish_pop_text = ""
default mg_fish_pop_col = "#fff2b2"
default mg_fish_pending_end = ""
default mg_fish_end_cd = 0.0

init python:
    MG_STAR_PROFILE = {
        1: {"label": _("普通"), "base_width": 26.0, "great_ratio": 0.34, "base_speed": 2.4, "hits": 1, "tries": 2},
        2: {"label": _("优良"), "base_width": 22.0, "great_ratio": 0.33, "base_speed": 3.1, "hits": 1, "tries": 2},
        3: {"label": _("稀有"), "base_width": 18.0, "great_ratio": 0.32, "base_speed": 3.8, "hits": 2, "tries": 3},
        4: {"label": _("珍品"), "base_width": 15.0, "great_ratio": 0.31, "base_speed": 4.5, "hits": 2, "tries": 3},
        5: {"label": _("绝品"), "base_width": 12.5, "great_ratio": 0.30, "base_speed": 5.2, "hits": 3, "tries": 4},
    }

    def mg_star_profile(star):
        return MG_STAR_PROFILE.get(clamp(int(star), 1, 5), MG_STAR_PROFILE[2])

    def mg_reset(hint_text=""):
        global mg_pos, mg_dir, mg_hits, mg_great_hits, mg_tries, mg_center, mg_feedback
        mg_pos = float(renpy.random.randint(8, 22) if renpy.random.randint(0, 1) == 0 else renpy.random.randint(78, 92))
        mg_dir = 1 if mg_pos < 50 else -1
        mg_hits = 0
        mg_great_hits = 0
        mg_tries = 0
        mg_center = float(renpy.random.randint(36, 64))
        mg_feedback = hint_text

    def mg_calc_speed(base_speed):
        slow = minigame_stamina_slow()
        return max(1.1, round(base_speed * (1.0 - slow), 2))

    def mg_calc_zones(base_width, great_ratio=0.32, kind=None):
        extra_w = minigame_energy_zone() + minigame_extra_zone(kind)
        total_w = min(56.0, base_width + extra_w)
        great_w = max(3.6, min(total_w * 0.46, total_w * great_ratio))
        half_s = total_w * 0.5
        half_g = great_w * 0.5
        center = clamp(mg_center, 6.0 + half_s, 94.0 - half_s)
        s_min = center - half_s
        s_max = center + half_s
        g_min = center - half_g
        g_max = center + half_g
        return s_min, s_max, g_min, g_max, total_w, great_w

    def mg_shift_center(total_w):
        global mg_center
        half_s = total_w * 0.5
        lo = int(round(max(20.0, 8.0 + half_s)))
        hi = int(round(min(80.0, 92.0 - half_s)))
        if hi <= lo:
            mg_center = 50.0
            return
        old_c = mg_center
        for _try_i in range(6):
            cand = float(renpy.random.randint(lo, hi))
            if abs(cand - old_c) >= 10.0:
                mg_center = cand
                return
        mg_center = float(renpy.random.randint(lo, hi))

    def mg_tick(base_speed):
        global mg_pos, mg_dir
        eff_speed = mg_calc_speed(base_speed)
        mg_pos += mg_dir * eff_speed
        if mg_pos >= 100.0:
            mg_pos = 100.0
            mg_dir = -1
        elif mg_pos <= 0.0:
            mg_pos = 0.0
            mg_dir = 1

    def mg_strike(base_width, great_ratio, needed_hits, max_tries, kind=None):
        global mg_hits, mg_great_hits, mg_tries, mg_feedback
        s_min, s_max, g_min, g_max, total_w, _gw = mg_calc_zones(base_width, great_ratio, kind=kind)
        mg_tries += 1

        if g_min <= mg_pos <= g_max:
            mg_hits += 1
            mg_great_hits += 1
            renpy.sound.play("audio/sfx/sfx_fish_great.wav")
            mg_feedback = trf(_("【大成功命中！】正中鎏金核心！（完成 {hits}/{need}）"), hits=mg_hits, need=needed_hits)
        elif s_min <= mg_pos <= s_max:
            mg_hits += 1
            renpy.sound.play("audio/sfx/sfx_fish_hit.wav")
            mg_feedback = trf(_("【成功命中！】稳稳落在绿区！（完成 {hits}/{need}）"), hits=mg_hits, need=needed_hits)
        else:
            renpy.sound.play("audio/sfx/sfx_fish_miss.wav")
            mg_feedback = trf(_("【失手偏离！】差之毫厘，剩余机会：{left}/{total}"), left=max_tries - mg_tries, total=max_tries)

        if mg_hits >= needed_hits:
            if mg_great_hits >= 1:
                renpy.end_interaction("great")
            else:
                renpy.end_interaction("success")
            return

        if mg_tries >= max_tries:
            if mg_hits > 0:
                renpy.end_interaction("normal")
            else:
                renpy.end_interaction("fail")
            return

        # 剩余击数时动态移动目标区域，增加挑战手感
        mg_shift_center(total_w)

    # --- 溪畔垂钓 Q 版专属交互状态引擎（带拉竿/水花/漂浮字/0.55s 收尾展示缓冲） ---
    def mg_fish_reset(hint_text=""):
        global mg_fish_state, mg_fish_state_cd, mg_fish_fx_seq, mg_fish_pop_text, mg_fish_pop_col, mg_fish_pending_end, mg_fish_end_cd
        mg_reset(hint_text)
        mg_fish_state = "idle"
        mg_fish_state_cd = 0.0
        mg_fish_fx_seq = 0
        mg_fish_pop_text = ""
        mg_fish_pop_col = "#fff2b2"
        mg_fish_pending_end = ""
        mg_fish_end_cd = 0.0

    def mg_fish_tick(base_speed):
        global mg_fish_state, mg_fish_state_cd, mg_fish_pending_end, mg_fish_end_cd
        dt = 0.025
        if mg_fish_pending_end:
            mg_fish_end_cd = max(0.0, mg_fish_end_cd - dt)
            if mg_fish_end_cd <= 0.0:
                res = mg_fish_pending_end
                mg_fish_pending_end = ""
                renpy.end_interaction(res)
            return
        if mg_fish_state_cd > 0.0:
            mg_fish_state_cd = max(0.0, mg_fish_state_cd - dt)
            if mg_fish_state_cd <= 0.0:
                mg_fish_state = "idle"
        mg_tick(base_speed)

    def mg_fish_strike(base_width, great_ratio, needed_hits, max_tries, kind="fish"):
        global mg_hits, mg_great_hits, mg_tries, mg_feedback
        global mg_fish_state, mg_fish_state_cd, mg_fish_fx_seq, mg_fish_pop_text, mg_fish_pop_col, mg_fish_pending_end, mg_fish_end_cd
        if mg_fish_pending_end:
            return
        s_min, s_max, g_min, g_max, total_w, _gw = mg_calc_zones(base_width, great_ratio, kind=kind)
        mg_tries += 1
        mg_fish_fx_seq += 1

        if g_min <= mg_pos <= g_max:
            mg_hits += 1
            mg_great_hits += 1
            mg_fish_state = "pull"
            mg_fish_state_cd = 0.65
            mg_fish_pop_col = "#ffe666"
            if kind == "wood":
                mg_fish_pop_text = tr(_("正中木心！双倍良材！"))
                mg_feedback = trf(_("【大成功劈中！】斧锋精准劈开鎏金木心，木屑纷飞！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_wood_chop.wav")
            elif kind == "herb":
                mg_fish_pop_text = tr(_("灵根完整！双株仙草！"))
                mg_feedback = trf(_("【大成功采撷！】精准连根起株，灵香四溢！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_fish_great.wav")
            else:
                mg_fish_pop_text = tr(_("金心大成功！双倍渔获！"))
                mg_feedback = trf(_("【大成功提竿！】正中鎏金核心，大鱼腾空跃起！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_fish_great.wav")
        elif s_min <= mg_pos <= s_max:
            mg_hits += 1
            mg_fish_state = "pull"
            mg_fish_state_cd = 0.55
            mg_fish_pop_col = "#8ef6b8"
            if kind == "wood":
                mg_fish_pop_text = tr(_("利落一斧！木桩裂开！"))
                mg_feedback = trf(_("【成功劈伐！】力道扎实落入绿区！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_wood_chop.wav")
            elif kind == "herb":
                mg_fish_pop_text = tr(_("巧手采下！叶脉完好！"))
                mg_feedback = trf(_("【成功采撷！】稳稳采得鲜嫩灵草！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_herb_pick.wav")
            else:
                mg_fish_pop_text = tr(_("稳稳咬钩！拉近一截！"))
                mg_feedback = trf(_("【成功提竿！】稳稳落在绿区，鱼线绷紧！（{hits}/{need}）"), hits=mg_hits, need=needed_hits)
                renpy.sound.play("audio/sfx/sfx_fish_hit.wav")
        else:
            mg_fish_state = "miss"
            mg_fish_state_cd = 0.65
            mg_fish_pop_col = "#ff9688"
            if kind == "wood":
                mg_fish_pop_text = tr(_("斧锋打滑！差点磕手！"))
                mg_feedback = trf(_("【下斧偏离！】擦着树皮掠过，剩余机会：{left}/{total}"), left=max_tries - mg_tries, total=max_tries)
            elif kind == "herb":
                mg_fish_pop_text = tr(_("下锄太偏！差点伤根！"))
                mg_feedback = trf(_("【采撷失手！】泥土四溅差了半寸，剩余机会：{left}/{total}"), left=max_tries - mg_tries, total=max_tries)
            else:
                mg_fish_pop_text = tr(_("哎呀脱钩！鱼儿溜远了！"))
                mg_feedback = trf(_("【提竿偏离！】水花四溅差之毫厘，剩余机会：{left}/{total}"), left=max_tries - mg_tries, total=max_tries)
            renpy.sound.play("audio/sfx/sfx_fish_miss.wav")

        if mg_hits >= needed_hits:
            mg_fish_pending_end = "great" if mg_great_hits >= 1 else "success"
            mg_fish_end_cd = 0.58
            return

        if mg_tries >= max_tries:
            mg_fish_pending_end = "normal" if mg_hits > 0 else "fail"
            mg_fish_end_cd = 0.58
            return

        mg_shift_center(total_w)

transform fish_hero_bob:
    yoffset 0
    block:
        easein_quad 0.8 yoffset -4
        easeout_quad 0.8 yoffset 0
        repeat

transform fish_hero_pull_fx:
    xoffset 0
    yoffset 0
    easeout_back 0.14 xoffset -10 yoffset -8
    easein_quad 0.16 xoffset 0 yoffset 0

transform fish_hero_miss_fx:
    xoffset 0
    linear 0.06 xoffset -8
    linear 0.06 xoffset 8
    linear 0.06 xoffset -5
    linear 0.06 xoffset 0

transform fish_carp_swim:
    yoffset 0
    rotate 0
    block:
        easein_quad 0.55 yoffset -8 rotate -5
        easeout_quad 0.55 yoffset 4 rotate 4
        repeat

transform fish_carp_jump:
    yoffset 10
    rotate 10
    zoom 0.92
    easeout_back 0.22 yoffset -36 rotate -14 zoom 1.12
    easein_quad 0.26 yoffset 0 rotate 0 zoom 1.0

transform fish_splash_fx:
    zoom 0.45
    alpha 0.0
    parallel:
        easeout_back 0.20 zoom 1.08
    parallel:
        linear 0.10 alpha 1.0
        pause 0.22
        linear 0.22 alpha 0.0

transform fish_pop_float:
    yoffset 10
    alpha 0.0
    parallel:
        easeout_quad 0.58 yoffset -48
    parallel:
        linear 0.10 alpha 1.0
        pause 0.30
        linear 0.18 alpha 0.0

# ------------------------------------------------------------------------------
# 三大日常劳作通用 Q 版空格小游戏界面（垂钓 / 砍柴 / 采药 各自拥有专属 Q 版舞台与游标）
# ------------------------------------------------------------------------------
screen fishing_q_minigame(title, subtitle, action_label, base_width, great_ratio, base_speed, needed_hits, max_tries, difficulty_stars=1, target_name="溪鱼", kind="fish"):
    modal True
    zorder 88

    $ _s_min, _s_max, _g_min, _g_max, _total_w, _great_w = mg_calc_zones(base_width, great_ratio, kind=kind)
    $ _slow_pct = int(round(minigame_stamina_slow() * 100))
    $ _e_bonus = minigame_energy_zone()
    $ _ex_bonus = minigame_extra_zone(kind)
    $ _zone_add = int(round(_e_bonus + _ex_bonus))
    $ _eff_speed = mg_calc_speed(base_speed)
    $ _diff_label = mg_star_profile(difficulty_stars)["label"]
    $ _prog_ratio = min(1.0, float(mg_hits) / max(1, needed_hits))

    $ _stage_bg = "images/minigames/wood_stage_bg.jpg" if kind == "wood" else ("images/minigames/herb_stage_bg.jpg" if kind == "herb" else "images/minigames/fish_stage_bg.jpg")
    $ _cursor_img = "images/minigames/cursor_axe.png" if kind == "wood" else ("images/minigames/cursor_hoe.png" if kind == "herb" else "images/minigames/fish_bobber.png")
    $ _fish_x = int(round(755 - _prog_ratio * 245)) if kind == "fish" else (615 if kind == "wood" else 635)
    $ _hero_x = 118 if kind == "fish" else (320 if kind == "wood" else 310)
    $ _hit_label = _("劈中") if kind == "wood" else (_("采获") if kind == "herb" else _("拉竿"))
    $ _leave_label = _("收斧离开") if kind == "wood" else (_("收篓离开") if kind == "herb" else _("收竿离开"))
    if kind == "fish":
        $ _hero_img = "images/minigames/fish_chibi_pull.png" if mg_fish_state == "pull" else ("images/minigames/fish_chibi_miss.png" if mg_fish_state == "miss" else "images/minigames/fish_chibi_idle.png")
    elif kind == "wood":
        $ _hero_img = "images/minigames/fish_chibi_miss.png" if mg_fish_state == "miss" else "images/minigames/wood_chibi_hero.png"
    else:
        $ _hero_img = "images/minigames/fish_chibi_miss.png" if mg_fish_state == "miss" else "images/minigames/herb_chibi_hero.png"

    timer 0.025 repeat True action Function(mg_fish_tick, base_speed)
    key "K_SPACE" action Function(mg_fish_strike, base_width, great_ratio, needed_hits, max_tries, kind)

    add "#000000b5"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1140, 790)
        padding (38, 26)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 12

            # 顶栏：标题 + 目标难度 + 体精减难加成
            hbox:
                xfill True
                yalign 0.5
                vbox:
                    spacing 2
                    text tr(title) size 32 bold True color "#ffe485"
                    text tr(subtitle) size 17 color "#dfd2be"
                vbox:
                    xalign 1.0
                    spacing 4
                    hbox:
                        xalign 1.0
                        spacing 6
                        yalign 0.5
                        text _("目标：") size 17 color "#e8dac2"
                        for _si in range(5):
                            add Transform("images/icons/ui_star_on.png" if _si < difficulty_stars else "images/icons/ui_star_off.png", xysize=(17, 17))
                        text "([_diff_label!t])" size 17 bold True color ("#ff9478" if difficulty_stars >= 4 else "#ffe085")
                    hbox:
                        xalign 1.0
                        spacing 14
                        text _("体力减速 -[_slow_pct]%") size 16 color ("#9be8b0" if _slow_pct > 0 else "#a89d92")
                        text _("精力/装备区 +[_zone_add]%") size 16 color ("#99d6ff" if _zone_add > 0 else "#a89d92")

            # 中部：Q 版专属动态场景舞台
            fixed:
                xalign 0.5
                xysize (1040, 290)

                add _stage_bg

                # 右上角实时战况角标
                frame:
                    xpos 710
                    ypos 14
                    xsize 312
                    padding (14, 8)
                    background "#161210cc"
                    hbox:
                        xfill True
                        text "[_hit_label!t]：[mg_hits]/[needed_hits]" size 18 bold True color "#9be8b0"
                        text _("金心：[mg_great_hits]") size 18 bold True color "#ffd966"
                        text _("机会：[max_tries - mg_tries]") size 18 bold True color "#ffb885"

                # 左侧：Q 版少侠（随命中/失手播放 Q 弹交互动效）
                if mg_fish_state == "pull":
                    add Transform(_hero_img, xysize=(230, 230), fit="contain") at fish_hero_pull_fx xpos _hero_x ypos 38
                elif mg_fish_state == "miss":
                    add Transform(_hero_img, xysize=(230, 230), fit="contain") at fish_hero_miss_fx xpos _hero_x ypos 38
                else:
                    add Transform(_hero_img, xysize=(230, 230), fit="contain") at fish_hero_bob xpos _hero_x ypos 38

                # 右侧：专属目标物（锦鲤 / 圆木桩 / 发光灵草）+ 命中特效
                if kind == "fish":
                    if mg_fish_state == "pull":
                        add Transform("images/minigames/fish_chibi_carp.png", xysize=(148, 148), fit="contain") at fish_carp_jump xpos _fish_x ypos 116
                        add "images/minigames/fish_splash.png" at fish_splash_fx xpos (_fish_x + 4) ypos 178
                    else:
                        add Transform("images/minigames/fish_chibi_carp.png", xysize=(136, 136), fit="contain") at fish_carp_swim xpos _fish_x ypos 132
                elif kind == "wood":
                    if mg_fish_state == "pull":
                        add Transform("images/minigames/wood_log.png", xysize=(158, 146), fit="contain") at fish_hero_miss_fx xpos _fish_x ypos 112
                        add "images/minigames/wood_chips.png" at fish_splash_fx xpos (_fish_x + 6) ypos 88
                    else:
                        add Transform("images/minigames/wood_log.png", xysize=(158, 146), fit="contain") xpos _fish_x ypos 112
                else:
                    if mg_fish_state == "pull":
                        add Transform("images/minigames/herb_chibi_plant.png", xysize=(156, 156), fit="contain") at fish_carp_jump xpos _fish_x ypos 92
                        add "images/minigames/wood_chips.png" at fish_splash_fx xpos (_fish_x + 6) ypos 136
                    else:
                        add Transform("images/minigames/herb_chibi_plant.png", xysize=(148, 148), fit="contain") at fish_hero_bob xpos _fish_x ypos 102

                # 命中 / 失手时的舞台 Q 版大号漂浮字
                if mg_fish_pop_text and mg_fish_fx_seq > 0:
                    text mg_fish_pop_text id ("fish_pop_%d" % mg_fish_fx_seq) at fish_pop_float:
                        xpos (_fish_x - 36)
                        ypos 68
                        size 26
                        bold True
                        color mg_fish_pop_col
                        outlines [ (3, "#14100ee8", 0, 0) ]
                        substitute False

            # 下部：800px Q 版竹木双层判定轨道 + 专属游标（浮漂 / 手斧 / 药锄）
            fixed:
                xalign 0.5
                xysize (836, 86)

                add "images/minigames/fish_track_bg.png" xalign 0.5 yalign 0.5

                # 翡翠绿 ・ 成功区（内嵌 800px 有效槽，左偏 18px）
                $ _sx = 18 + int(round(_s_min * 8))
                $ _sw = max(20, int(round((_s_max - _s_min) * 8)))
                add Solid("#2fb36c") xpos _sx xysize (_sw, 36) yalign 0.5
                add Solid("#94f7be") xpos _sx ypos 25 xysize (_sw, 4)

                # 璀璨金 ・ 大成功核心区
                $ _gx = 18 + int(round(_g_min * 8))
                $ _gw = max(12, int(round((_g_max - _g_min) * 8)))
                add Solid("#f7c93e") xpos _gx xysize (_gw, 42) yalign 0.5
                add Solid("#fff7cc") xpos _gx ypos 22 xysize (_gw, 4)
                add Solid("#fff7cc") xpos _gx ypos 60 xysize (_gw, 4)

                # Q 版专属游标
                $ _bobber_x = 18 + max(0, min(800, int(round(mg_pos * 8)))) - 26
                add _cursor_img xpos _bobber_x yalign 0.42

            # 图例与动态提示
            hbox:
                xalign 0.5
                spacing 28
                hbox:
                    spacing 6
                    yalign 0.5
                    add Solid("#2fb36c") xysize (18, 14) yalign 0.5
                    text _("绿区：稳稳命中（[int(round(_total_w))]%）") size 16 color "#b8f0d0"
                hbox:
                    spacing 6
                    yalign 0.5
                    add Solid("#f7c93e") xysize (18, 14) yalign 0.5
                    text _("金心：双倍大成功（[int(round(_great_w))]%）") size 16 bold True color "#ffe680"
                text _("游标速度：[_eff_speed]") size 16 color "#cbbba4" yalign 0.5

            text tr(mg_feedback) size 20 bold True color "#fff2d1" xalign 0.5

            # 底部：带 Q 版空格键帽的动作按钮 + 收手离开
            hbox:
                xalign 0.5
                yalign 1.0
                spacing 26

                button at ui_hover_lift:
                    padding (26, 10)
                    background (UI_BTN_GOLD_IDLE if kind == "wood" else UI_BTN_JADE_IDLE)
                    hover_background (UI_BTN_GOLD_HOVER if kind == "wood" else UI_BTN_JADE_HOVER)
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    action Function(mg_fish_strike, base_width, great_ratio, needed_hits, max_tries, kind)
                    hbox:
                        spacing 14
                        yalign 0.5
                        add "images/minigames/key_space_q.png" yalign 0.5
                        text trf(_("按【空格】{act}"), act=tr(action_label)) size 25 bold True color "#fffbe8" yalign 0.5

                textbutton "[_leave_label!t]" at ui_hover_lift:
                    padding (24, 14)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_size 20
                    text_color "#ffe0e0"
                    action Return("fail")

# ------------------------------------------------------------------------------
# 通用双层时机条小游戏界面（绿区成功 + 金心大成功，体力减速 + 精力加宽）
# ------------------------------------------------------------------------------
screen timing_bar_minigame(title, subtitle, action_label, base_width, great_ratio, base_speed, needed_hits, max_tries, difficulty_stars=1, kind=None):
    modal True
    zorder 88

    $ _s_min, _s_max, _g_min, _g_max, _total_w, _great_w = mg_calc_zones(base_width, great_ratio, kind=kind)
    $ _slow_pct = int(round(minigame_stamina_slow() * 100))
    $ _e_bonus = minigame_energy_zone()
    $ _ex_bonus = minigame_extra_zone(kind)
    $ _zone_add = int(round(_e_bonus + _ex_bonus))
    $ _eff_speed = mg_calc_speed(base_speed)
    $ _diff_label = mg_star_profile(difficulty_stars)["label"]

    timer 0.025 repeat True action Function(mg_tick, base_speed)
    key "K_SPACE" action Function(mg_strike, base_width, great_ratio, needed_hits, max_tries, kind)

    add "#000000b5"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1120, 620)
        padding (42, 30)
        background UI_PANEL_DARK

        vbox:
            xfill True
            yfill True
            spacing 16

            text tr(title) size 36 bold True color "#ffdf85" xalign 0.5
            text tr(subtitle) size 20 color "#dfd2be" xalign 0.5

            # 目标难度与角色属性减难面板
            frame:
                xalign 0.5
                xsize 980
                padding (20, 10)
                background "#29201be8"
                hbox:
                    xfill True
                    yalign 0.5
                    hbox:
                        spacing 8
                        yalign 0.5
                        text _("目标难度：") size 19 color "#e8dac2"
                        hbox:
                            spacing 2
                            yalign 0.5
                            for _si in range(5):
                                add Transform("images/icons/ui_star_on.png" if _si < difficulty_stars else "images/icons/ui_star_off.png", xysize=(18, 18))
                        text "([_diff_label!t])" size 18 bold True color ("#ff9478" if difficulty_stars >= 4 else "#ffe085")
                    hbox:
                        xalign 1.0
                        spacing 22
                        yalign 0.5
                        hbox:
                            spacing 6
                            yalign 0.5
                            add Transform("images/icons/icon_stamina.png", xysize=(20, 20))
                            text _("体力上限 [get_max_stamina()]：减速 -[_slow_pct]%") size 18 color ("#9be8b0" if _slow_pct > 0 else "#b8ad9e")
                        hbox:
                            spacing 6
                            yalign 0.5
                            add Transform("images/icons/icon_energy.png", xysize=(20, 20))
                            text _("精力/装备：区域 +[_zone_add]%") size 18 color ("#99d6ff" if _zone_add > 0 else "#b8ad9e")

            # 命中进度与剩余机会
            hbox:
                xalign 0.5
                spacing 44
                text _("成功命中：[mg_hits]/[needed_hits]") size 23 bold True color "#9be8b0"
                text _("大成功命中：[mg_great_hits]") size 23 bold True color "#ffd966"
                text _("剩余机会：[max_tries - mg_tries]/[max_tries]") size 23 bold True color "#ffb885"

            # 800px 双层精准判定轨道（古风雕花底轨 + 翡翠绿成功区 + 璀璨金核心区）
            fixed:
                xalign 0.5
                xysize (800, 76)

                # 古风雕花底轨槽
                add Transform("images/minigames/fish_track_bg.png", xysize=(800, 56)) yalign 0.5

                # 翡翠绿 ・ 成功区
                $ _sx = int(round(_s_min * 8))
                $ _sw = max(18, int(round((_s_max - _s_min) * 8)))
                add Solid("#2d945ed8") xpos _sx xysize (_sw, 40) yalign 0.5

                # 璀璨金 ・ 大成功核心区
                $ _gx = int(round(_g_min * 8))
                $ _gw = max(10, int(round((_g_max - _g_min) * 8)))
                add Solid("#f5c742") xpos _gx xysize (_gw, 46) yalign 0.5
                add Solid("#fff8cf") xpos _gx ypos 13 xysize (_gw, 3)
                add Solid("#fff8cf") xpos _gx ypos 60 xysize (_gw, 3)

                # 高亮鎏金游标指针
                $ _cursor_x = max(0, min(792, int(round(mg_pos * 8)) - 4))
                add Solid("#fff9e6") xpos _cursor_x xysize (8, 68) yalign 0.5
                add Solid("#ffd54f") xpos (_cursor_x + 2) xysize (4, 68) yalign 0.5

            # 轨道图例与当前流速说明
            hbox:
                xalign 0.5
                spacing 32
                hbox:
                    spacing 6
                    yalign 0.5
                    add Solid("#2d945e") xysize (18, 14) yalign 0.5
                    text _("绿区：成功（[int(round(_total_w))]%）") size 17 color "#b8e6c8"
                hbox:
                    spacing 6
                    yalign 0.5
                    add Solid("#f5c742") xysize (18, 14) yalign 0.5
                    text _("金心：大成功（[int(round(_great_w))]%，额外奖励！）") size 17 bold True color "#ffe485"
                text _("当前游标速度：[_eff_speed]") size 17 color "#cbbba4" yalign 0.5

            text tr(mg_feedback) size 22 bold True color "#fff0cc" xalign 0.5

            hbox:
                xalign 0.5
                yalign 1.0
                spacing 28

                button at ui_hover_lift:
                    padding (36, 14)
                    background UI_BTN_GOLD_IDLE
                    hover_background UI_BTN_GOLD_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    action Function(mg_strike, base_width, great_ratio, needed_hits, max_tries, kind)
                    hbox:
                        spacing 12
                        yalign 0.5
                        add Transform("images/minigames/key_space_q.png", ysize=30, fit="contain") yalign 0.5
                        text trf(_("{act}（空格 / 点击）"), act=tr(action_label)) size 24 bold True color "#fff8e6" yalign 0.5

                textbutton _("放弃收手") at ui_hover_lift:
                    padding (24, 14)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_size 21
                    text_color "#ffe0e0"
                    action Return("fail")

# ==============================================================================
# 日常劳作小游戏入口（根据本次预判的目标星级 1~5 动态调整难度）
# ==============================================================================

label minigame_fishing(target_star=1, target_name="溪鱼"):
    $ _p = mg_star_profile(target_star)
    $ mg_fish_reset(trf(_("浮漂轻点！目标【{name}】（{star}星・{tier}），瞄准鎏金核心区按空格可触发大成功双倍渔获！"), name=tr(target_name), star=target_star, tier=tr(_p["label"])))
    call screen fishing_q_minigame(
        trf(_("溪畔垂钓（垂钓术 Lv.{lv}）"), lv=skill_lv("fishing")),
        trf(_("咬钩目标：{name}（{star} 星）— 绿波成功拉近，金心大成功双倍渔获 + 额外 SP！"), name=tr(target_name), star=target_star),
        _("立刻提竿！"),
        _p["base_width"], _p["great_ratio"], _p["base_speed"], _p["hits"], _p["tries"],
        difficulty_stars=target_star, target_name=target_name
    )
    $ _r = _return
    $ record_mg_summary(_("溪畔垂钓"), "player", _r, [(_("咬钩目标"), trf(_("{name}（{star}星）"), name=tr(target_name), star=target_star)), (_("成功命中"), "{}/{}".format(mg_hits, _p["hits"])), (_("金心大成功"), trf(_("{n} 次"), n=mg_great_hits))], __("收竿稳健，渔获满篓！") if _r in ("great", "success") else __("鱼儿狡猾挣脱，提升体精上限可显著降低难度！"))
    if not mg_result_defer:
        call show_last_mg_result
    return _r

label minigame_woodcut(target_star=1, target_name="山木"):
    $ _p = mg_star_profile(target_star)
    $ mg_fish_reset(trf(_("选定良材【{name}】（{star}星・{tier}），劈中鎏金木心按空格可触发大成功双倍木料！"), name=tr(target_name), star=target_star, tier=tr(_p["label"])))
    call screen fishing_q_minigame(
        trf(_("山林砍柴（伐木术 Lv.{lv}）"), lv=skill_lv("woodcutting")),
        trf(_("砍伐目标：{name}（{star} 星）— 绿区成功出材，金心大成功双倍珍木 + 额外 SP！"), name=tr(target_name), star=target_star),
        _("挥斧劈下！"),
        _p["base_width"], _p["great_ratio"], _p["base_speed"], _p["hits"], _p["tries"],
        difficulty_stars=target_star, target_name=target_name, kind="wood"
    )
    $ _r = _return
    $ record_mg_summary(_("山林砍柴"), "player", _r, [(_("目标木料"), trf(_("{name}（{star}星）"), name=tr(target_name), star=target_star)), (_("成功命中"), "{}/{}".format(mg_hits, _p["hits"])), (_("金心大成功"), trf(_("{n} 次"), n=mg_great_hits))], __("斧落木开，良材入袋！") if _r in ("great", "success") else __("下斧略偏，再接再厉！"))
    if not mg_result_defer:
        call show_last_mg_result
    return _r

label minigame_forage(target_star=1, target_name="山药"):
    $ _p = mg_star_profile(target_star)
    $ mg_fish_reset(trf(_("发现灵株【{name}】（{star}星・{tier}），对准鎏金核心按空格下锄可得大成功双株！"), name=tr(target_name), star=target_star, tier=tr(_p["label"])))
    call screen fishing_q_minigame(
        trf(_("采药寻珍（采药术 Lv.{lv}）"), lv=skill_lv("herbalism")),
        trf(_("采集目标：{name}（{star} 星）— 绿区完整采获，金心大成功双株奇药 + 额外 SP！"), name=tr(target_name), star=target_star),
        _("敏捷采撷！"),
        _p["base_width"], _p["great_ratio"], _p["base_speed"], _p["hits"], _p["tries"],
        difficulty_stars=target_star, target_name=target_name, kind="herb"
    )
    $ _r = _return
    $ record_mg_summary(_("采药寻珍"), "player", _r, [(_("目标灵草"), trf(_("{name}（{star}星）"), name=tr(target_name), star=target_star)), (_("成功命中"), "{}/{}".format(mg_hits, _p["hits"])), (_("金心大成功"), trf(_("{n} 次"), n=mg_great_hits))], __("根茎完好，灵药入囊！") if _r in ("great", "success") else __("下锄偏了半寸，颇为可惜。"))
    if not mg_result_defer:
        call show_last_mg_result
    return _r

# ==============================================================================
# 主线第四章 ・ 月夜江湖对决小游戏
# ==============================================================================

label minigame_ambush:
    $ _p = mg_star_profile(4)
    $ mg_reset(_("黑衣刺客刀光袭来！连挡三招破敌，命中鎏金核心大成功更有额外阅历赏赐！"))
    call screen timing_bar_minigame(
        _("月夜伏击 ・ 江湖对决"),
        _("在刺客出刀瞬间精准格挡，连续命中 3 次击退来敌！（金心大成功额外 +3 SP）"),
        _("横剑格挡！"),
        _p["base_width"] + 2.0, _p["great_ratio"], _p["base_speed"], 3, 5,
        difficulty_stars=4, kind=None
    )
    $ _r = _return
    $ _amb_rwds = None
    if _r == "great":
        $ grant_sp(3)
        $ _amb_rwds = [__("大成功破敌赏赐：额外阅历 +3 SP")]
    $ record_mg_summary(_("月夜伏击 ・ 江湖对决"), "gu", _r, [(_("格挡命中"), "{}/3".format(mg_hits)), (_("金心反制"), trf(_("{n} 次"), n=mg_great_hits))], __("剑势行云流水，与顾清霜联手击退来敌！") if _r in ("great", "success") else __("刀风凌厉，需更沉稳应对！"))
    call show_last_mg_result(_amb_rwds)
    if _r == "great":
        "【大成功破敌！】你剑势行云流水，与顾清霜配合天衣无缝！（额外阅历 +3 SP）"
        return True
    return (_r == "success")

# ==============================================================================
# 好感突破试炼（主线 3 位女主 + 江湖 3 位侠女，通关才允许突破好感上限）
# ==============================================================================

label minigame_breakthrough(char_id, cap):
    if char_id == "lin":
        call trial_lin(cap)
        return _return
    elif char_id == "liu":
        call trial_liu(cap)
        return _return
    elif char_id == "xiao":
        call trial_xiao(cap)
        return _return
    elif char_id == "gu":
        call trial_gu(cap)
        return _return
    elif char_id == "shen":
        call trial_shen(cap)
        return _return
    elif char_id == "lu":
        call trial_lu(cap)
        return _return
    return True

# --- 苏清雪突破试炼：书院雅试 ---
label trial_lin(cap):
    if cap == 20:
        lin "论学之前，先考你一句旧诗——「烟雨莽苍苍」的下文意境，重在何字？"
        menu:
            "清风书院 ・ 20 阶段突破试炼"
            "重在「孤寂沉静，守心不移」":
                lin "不错，你能体会其中风骨，便算过了这一关。"
                return True
            "重在「市井喧嚣，及时行乐」":
                lin "曲解诗意了。先回去多翻几卷书，再来与我试论吧。"
                return False

    elif cap == 40:
        lin "藏经阁旧志真伪难辨。若要查证多年旧案，最先当核对哪一项？"
        menu:
            "清风书院 ・ 40 阶段突破试炼"
            "核对官印落款与县志纪年是否严丝合缝":
                lin "一针见血。你既有这份细心，今晚便随我细查夹页篆文吧。"
                return True
            "只听坊间茶客口耳相传的传闻":
                lin "道听途说难成铁证。再静心想想，改日再试吧。"
                return False

    elif cap == 60:
        lin "相交日久，我想问你：你眼中君子待人，当以何为先？"
        menu:
            "清风书院 ・ 60 阶段突破试炼"
            "以诚相待、有事共担，不以虚言相欺":
                lin "……嗯，你平日所行，确实对得起这十二个字。"
                return True
            "投其所好、多说甜言蜜语哄人开心":
                lin "浮词巧语岂能长久？你再想想我的性子吧。"
                return False

    else:
        lin "半月之期将近，若遗匣真相触动权贵，你可会退缩？"
        menu:
            "清风书院 ・ 80 阶段突破试炼"
            "纵有千山风雪，亦与你并肩直前，绝不退半步":
                lin "有你这句话，我便再无半分迟疑。"
                return True
            "若风险太大，便先保全自身从长计议":
                lin "……看来你仍心存顾虑，此事便暂且搁下吧。"
                return False

# --- 柳如烟突破试炼：醉红楼音律应和 ---
label trial_liu(cap):
    if cap == 20:
        liu "想听奴家说实话？先替我和上一拍《烟雨词》，莫要走音哟。"
        $ _p = mg_star_profile(2)
        $ mg_reset(_("在绿色节拍区按下应和，命中 1 次通关，打中金心大成功获额外奖赏！"))
        call screen timing_bar_minigame(_("醉红楼 ・ 音律试炼（20 阶段）"), _("随柳如烟的琴音节拍轻击应和！（大成功额外 +3 SP、信任 +3）"), _("应和弦音！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 1, 3, difficulty_stars=2)
    elif cap == 40:
        liu "密室对账容不得半点分神，先试试公子的眼力与定力如何？"
        $ _p = mg_star_profile(3)
        $ mg_reset(_("精准命中 2 次赢得信赖，命中金心触发大成功！"))
        call screen timing_bar_minigame(_("醉红楼 ・ 察心试炼（40 阶段）"), _("把握节拍，两次精准应和柳如烟的暗语！（大成功额外奖赏）"), _("精准应和！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=3)
    elif cap == 60:
        liu "卸下心防可不容易……公子可得跟上奴家今夜的心跳节奏。"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("节奏加快！命中 2 次令柳如烟彻底敞开心扉！"))
        call screen timing_bar_minigame(_("醉红楼 ・ 交心试炼（60 阶段）"), _("节奏渐急，命中 2 次通关！（提升体力/精力上限可显著降低难度）"), _("合拍共鸣！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=4)
    else:
        liu "想替我赎身定情？最后这一曲《同心调》，可不许漏拍半分！"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("三拍连中，以完美琴瑟和鸣定情！"))
        call screen timing_bar_minigame(_("醉红楼 ・ 定情试炼（80 阶段）"), _("三拍连中，证明你与柳如烟心意相通！（大成功额外奖赏）"), _("琴瑟和鸣！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 3, 5, difficulty_stars=4)

    if _return == "great":
        $ grant_sp(3)
        $ change_trust("liu", 3)
        "【大成功通关！】弦音丝丝入扣，柳如烟眸中异彩连连！（额外阅历 +3 SP、柳如烟信任 +3）"
        return True
    elif _return == "success":
        return True
    liu "咯咯，公子方才差了半拍呢。歇口气或练强体魄精力，下回再来和奴家合奏吧。"
    return False

# --- 小桃突破试炼：灵巧默契挑战（含情绪差分立绘与统一结算界面） ---
label trial_xiao(cap):
    show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
    if cap == 20:
        $ _t_title = _("后山 ・ 默契试炼（20 阶段）")
        $ _t_need = 1
        xiao "少爷！山坡上那株灵芝草快被风吹跑啦，帮小桃一起接住它！"
        $ _p = mg_star_profile(1)
        $ mg_reset(_("游标进入绿色区迅速出手，命中金心触发大成功！"))
        call screen timing_bar_minigame(_t_title, _("与小桃齐心协力，接住随风滑落的山草！（大成功额外 +3 SP、信任 +3）"), _("稳稳接住！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 1, 3, difficulty_stars=1)
    elif cap == 40:
        $ _t_title = _("旧宅 ・ 潜行试炼（40 阶段）")
        $ _t_need = 2
        xiao "嘘——旧宅后墙有巡逻官差，少爷跟我一起看准空隙溜过去！"
        $ _p = mg_star_profile(3)
        $ mg_reset(_("看准巡逻空隙，连续命中 2 次潜入成功！"))
        call screen timing_bar_minigame(_t_title, _("避开官差视线，两次精准把握空隙！（大成功额外奖赏）"), _("趁隙潜行！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=3)
    elif cap == 60:
        $ _t_title = _("府邸 ・ 控火试炼（60 阶段）")
        $ _t_need = 2
        xiao "少爷帮我掌火熬这锅桂花莲子羹吧，火候一定要刚刚好哦！"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("两次精准控火，熬出最香甜的桂花莲子羹！"))
        call screen timing_bar_minigame(_t_title, _("掌握火候，两次精准命中！（提升体力/精力上限可显著降低难度）"), _("把握火候！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=4)
    else:
        $ _t_title = _("府邸 ・ 定情试炼（80 阶段）")
        $ _t_need = 3
        xiao "少爷，接住小桃亲手编的同心结，这回可不许失手啦！"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("连续命中 3 次，稳稳接下小桃的心意！"))
        call screen timing_bar_minigame(_t_title, _("心意相通，稳稳完成最后一次默契考验！（大成功额外奖赏）"), _("稳稳接住！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 3, 5, difficulty_stars=4)

    $ _tr = _return
    $ _tr_rwds = None
    if _tr == "great":
        show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
        $ grant_sp(3)
        $ change_trust("xiao", 3)
        $ _tr_rwds = [__("试炼大成功通关！"), __("额外阅历 +3 SP"), __("小桃信任 +3")]
        $ _tr_cmt = __("配合天衣无缝！小桃欢呼雀跃地扑进你怀里！")
    elif _tr == "success":
        show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
        $ _tr_rwds = [__("试炼通关！即将进入阶梯突破剧情")]
        $ _tr_cmt = __("太好啦少爷，咱们配合得越来越默契啦！")
    else:
        show expression char_mood_sprite("xiao", "pout") at sprite_right as active_char with dissolve
        $ _tr_cmt = __("哎呀差一点点！没关系少爷，咱们休息一下待会儿再试一次吧！")
    $ record_mg_summary(_t_title, "xiao", _tr, [(_("成功命中"), "{}/{}".format(mg_hits, _t_need)), (_("金心大成功"), trf(_("{n} 次"), n=mg_great_hits))], _tr_cmt)
    call show_last_mg_result(_tr_rwds)
    if _tr in ("great", "success"):
        return True
    xiao "哎呀差一点点！没关系少爷，咱们休息一下待会儿再试一次吧！"
    return False

# --- 顾清霜（断刀侠女）突破试炼：刀剑拆招 ---
label trial_gu(cap):
    if cap == 20:
        gu "想结交我顾清霜，先接下我这记断刀平斩再说话！"
        $ _p = mg_star_profile(2)
        $ mg_reset(_("看准刀风破绽，招架 1 次赢得认可，金心大成功有额外奖励！"))
        call screen timing_bar_minigame(_("烟雨溪林 ・ 试刀结交（20 阶段）"), _("正面接住断刀侠女顾清霜的一记试探斩击！（大成功额外 +3 SP、信任 +3）"), _("横剑拆招！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 1, 3, difficulty_stars=2)
    elif cap == 40:
        gu "身手长进了些……接我连环二式，若能稳住下盘，旧宅的江湖内幕我便全数相告！"
        $ _p = mg_star_profile(3)
        $ mg_reset(_("连续格挡 2 次，与顾清霜结为莫逆！"))
        call screen timing_bar_minigame(_("烟雨溪林 ・ 论刀莫逆（40 阶段）"), _("连破顾清霜两记快刀，赢得侠女交付后背的信任！"), _("连环格挡！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=3)
    else:
        gu "月色正好，陪我合演最后一式双剑回风——若能与我步调一致，今夜我便卸下断刀。"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("精准合招 2 次，令冷面侠女彻底敞开心扉！"))
        call screen timing_bar_minigame(_("烟雨溪林 ・ 月下合剑（60 阶段）"), _("与顾清霜合演双剑，两次精准契合！（体力强游标更慢，精力强判定更宽）"), _("双剑合璧！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=4)

    if _return == "great":
        $ grant_sp(3)
        $ change_trust("gu", 3)
        "【大成功通关！】剑锋稳若磐石，顾清霜眼中流露出难得的赞许！（额外阅历 +3 SP、顾清霜信任 +3）"
        return True
    elif _return == "success":
        return True
    gu "力道尚欠火候。稳住呼吸、多炼体魄，改日再来与我切磋。"
    return False

# --- 沈听雨（青衣女密探）突破试炼：江湖暗语辨识 ---
label trial_shen(cap):
    if cap == 20:
        shen "少侠既想跟青衣楼搭上线，先答一句江湖切口——「夜雨不渡无名客」该如何接？"
        menu:
            "青衣密探 ・ 20 阶段突破试炼"
            "「灯下只逢有心人」":
                shen "哟，竟真懂行规！少侠这朋友，我沈听雨交定了。"
                return True
            "「客官里面请喝茶」":
                shen "噗嗤，少侠真会说笑，去多打听打听江湖规矩再来吧。"
                return False
    elif cap == 40:
        shen "考考你的眼力：权贵私吞旧宅遗匣，最怕我们把账目交到谁手中？"
        menu:
            "青衣密探 ・ 40 阶段突破试炼"
            "当着全镇商贾与府衙公堂公开互证，令其无从私下遮掩":
                shen "透彻！暗中递状容易被压下，唯有借势公堂方能一击必杀。"
                return True
            "悄悄写信威胁权贵，换些封口银子":
                shen "与虎谋皮可是大忌，少侠再深思一番吧。"
                return False
    else:
        shen "平日我戴惯了面具，今夜只问一句真心话：你看上的，是我的情报，还是我这个人？"
        menu:
            "青衣密探 ・ 60 阶段突破试炼"
            "情报能救一时之急，可我更想护住卸下伪装后的沈听雨":
                shen "……少侠这张嘴，倒比我的折扇还会破人心防呢。"
                return True
            "自然是江湖情报最为值钱":
                shen "哈，真是个无趣的木头，下回再聊吧。"
                return False

# --- 陆晚晴（云游医仙）突破试炼：悬壶控火 ---
label trial_lu(cap):
    if cap == 20:
        lu "少侠来得正好，我正要提炼显影秘药，帮我稳住这味草药的文火！"
        $ _p = mg_star_profile(2)
        $ mg_reset(_("在绿色火候区按下控火，命中金心触发大成功！"))
        call screen timing_bar_minigame(_("云游医仙 ・ 辨药试炼（20 阶段）"), _("助陆晚晴稳住药炉火候，提炼奇门药露！（大成功额外 +3 SP、信任 +3）"), _("精准控火！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 1, 3, difficulty_stars=2)
    elif cap == 40:
        lu "这副解毒奇方需两味药引先后精准投入，少侠可愿与我联手？"
        $ _p = mg_star_profile(3)
        $ mg_reset(_("精准投药 2 次，与陆晚晴结成莫逆医缘！"))
        call screen timing_bar_minigame(_("云游医仙 ・ 合炼奇方（40 阶段）"), _("两次精准把握投药时机！（大成功额外奖赏）"), _("投入药引！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=3)
    else:
        lu "温泉泉眼处药气最盛，少侠随我调息合脉，若能心神合一，这瓶秘酿便只与你共饮。"
        $ _p = mg_star_profile(4)
        $ mg_reset(_("调息合脉，连续精准命中 2 次！"))
        call screen timing_bar_minigame(_("云游医仙 ・ 灵泉合脉（60 阶段）"), _("与陆晚晴静心调息，两次精准合拍！（提升体力/精力上限可显著降低难度）"), _("凝神合脉！"), _p["base_width"], _p["great_ratio"], _p["base_speed"], 2, 4, difficulty_stars=4)

    if _return == "great":
        $ grant_sp(3)
        $ change_trust("lu", 3)
        "【大成功通关！】药气澄澈无瑕，陆晚晴含笑致谢！（额外阅历 +3 SP、陆晚晴信任 +3）"
        return True
    elif _return == "success":
        return True
    lu "火候差了一瞬，药性散了些。无妨，少侠静心调息片刻咱们再试。"
    return False
