# ==============================================================================
# 烟雨镇 ・ 3D 可视化场景探索引擎、物品热区交互与场景内角色对话
# ==============================================================================

label explore_location(loc_id):
    $ current_loc = loc_id
    $ current_room = default_room_for_location(loc_id)

label explore_room_loop:
    # 同步当前 3D 房间背景，确保触发对话/菜单时背后始终展示真实 3D 场景图
    scene black
    show expression Transform(ROOMS[current_room]["img"], xysize=(1920, 1080)) as room_bg
    show screen status_hud

    call screen room_explore(current_loc, current_room)
    if not isinstance(_return, tuple) or len(_return) != 2:
        jump explore_room_loop
    $ _evt_type, _evt_val = _return

    if _evt_type == "back":
        return

    elif _evt_type == "room":
        $ _can_go, _lock_reason = can_enter_room(_evt_val)
        if _can_go:
            $ current_room = _evt_val
        else:
            "[_lock_reason]"
        jump explore_room_loop

    elif _evt_type == "main_quest":
        call dispatch_main_quest(_evt_val)
        if _return:
            return
        jump explore_room_loop

    elif _evt_type == "plague_resolve":
        call evt_plague_resolve
        if _return:
            return
        jump explore_room_loop

    elif _evt_type == "duo_event":
        call dispatch_duo_event(_evt_val)
        if _return:
            return
        jump explore_room_loop

    elif _evt_type == "char":
        call interact_character_in_room(_evt_val, current_loc)
        if _return:
            return
        jump explore_room_loop

    elif _evt_type == "hotspot":
        call handle_room_hotspot(_evt_val)
        if _return:
            return
        jump explore_room_loop

    jump explore_room_loop

# ==============================================================================
# 点击场景内角色头像立牌后的专属互动菜单
# ==============================================================================
label interact_character_in_room(char_id, loc_id):
    $ _c_meta = CHAR_META[char_id]
    $ _c_name = tr(_c_meta["name"])
    $ _c_evt = available_breakthrough(char_id, loc_id)
    $ _c_left = remaining_char_actions(char_id)
    $ _max_act = max_period_actions()
    $ _gift_cost = effective_stamina_cost(5)
    $ _is_boudoir = (ROOMS[current_room].get("boudoir_owner") == char_id)
    $ _c_st = char_room_status(char_id, current_room)
    $ _has_st = (_c_st is not None and (_c_st["id"] not in status_acted_today))
    $ _ctask = get_char_daily_task(char_id)
    $ _ctask_title = tr(_ctask["title"]) if _ctask else ""
    $ _ctask_desc = tr(_ctask["desc"]) if _ctask else ""
    $ _ctask_cost = char_task_stamina_cost(char_id)
    $ _ctask_done = (not _ctask) or _ctask.get("done", False)
    $ _ctask_is_mg = (not _ctask_done) and (_ctask.get("mode") == "minigame")
    $ _ctask_is_item = (not _ctask_done) and (_ctask.get("mode") == "item")
    $ _ctask_has_good = (char_task_matching_good(char_id) is not None) if _ctask_is_item else False

    show expression _c_meta["sprite"] at sprite_right as active_char with dissolve

    menu:
        "你走向正在【[ROOMS[current_room]['name']!t]】的[_c_name]（好感 [heroines[char_id]['aff']]/[heroines[char_id]['aff_cap']] ・ 行动力 [ap_left]/[get_max_ap()]）"

        "{image=images/icons/ui_quest.png} 【今日任务 ・ 小游戏】[_ctask_title]（[_ctask_desc] ｜ 行动力 -1 ・ 体力 -[_ctask_cost]，通关得丰厚好感/信任/SP）" if _ctask_is_mg:
            if char_id == "shen" and inventory.get("bug_net", 0) <= 0:
                "竹林捕萤需要【竹柄捕虫网】！请先前往【烟雨集市 ・ 货郎老周】购买捕虫网（8 两/把）再来赴约。"
                return False
            if not has_ap(1):
                $ spend_ap(1)
                return False
            if spend_stamina(_ctask_cost):
                $ spend_ap(1)
                $ mg_result_defer = True
                call dispatch_daily_minigame(char_id)
                $ mg_result_defer = False
                $ _mg_res = _return
                $ _tres = complete_char_minigame_task(char_id, _mg_res)
                $ _rwds = []
                if char_id == "shen":
                    if dmg_bug_fireflies > 0:
                        $ _rwds.append(trf(_("入囊【青尾灵萤】×{n}（可卖银）"), n=dmg_bug_fireflies))
                    if dmg_bug_gold_got > 0:
                        $ _rwds.append(trf(_("入囊【鎏金萤王】×{n}（高价卖银）"), n=dmg_bug_gold_got))
                    if dmg_bug_est_silver > 0:
                        $ _rwds.append(trf(_("本局虫获估值约 {v} 两"), v=dmg_bug_est_silver))
                if _tres and _tres["result"] != "fail":
                    $ _extra_aff = 0
                    $ _extra_sp = 0
                    if char_id == "xiao":
                        $ _extra_aff = change_aff("xiao", dmg_dish_aff) if dmg_dish_aff > 0 else 0
                        $ _extra_sp = dmg_dish_sp if dmg_dish_sp > 0 else 0
                    elif char_id == "shen":
                        $ _extra_aff = change_aff("shen", dmg_bug_aff) if dmg_bug_aff > 0 else 0
                        $ _extra_sp = dmg_bug_sp if dmg_bug_sp > 0 else 0
                    elif char_id == "lin" and dmg_math_bonus_lit > 0:
                        $ _rwds.append(trf(_("速答/全对额外才情 +{v}"), v=dmg_math_bonus_lit))
                    elif char_id == "liu" and dmg_card_silver_net > 0:
                        $ _rwds.append(trf(_("博戏加注与金心彩头净赚 +{v} 两"), v=dmg_card_silver_net))
                    elif char_id == "lu" and dmg_herb_gift_name:
                        $ _rwds.append(trf(_("陆晚晴额外赠药：【{g}】×1（已入行囊）"), g=dmg_herb_gift_name))
                    if _extra_sp > 0:
                        $ grant_sp(_extra_sp)
                    $ _rwds.append(trf(_("{name}好感 +{v}"), name=_c_name, v=_tres["aff"] + _extra_aff))
                    $ _rwds.append(trf(_("信任 +{v}"), v=_tres["trust"]))
                    if _tres["silver"] > 0:
                        $ _rwds.append(trf(_("银两 +{v} 两"), v=_tres["silver"]))
                    $ _rwds.append(trf(_("立即入账 +{v} SP"), v=_tres["sp"] + _extra_sp))
                call show_last_mg_result(_rwds if _rwds else None)
                if not (_tres and _tres["result"] != "fail"):
                    "本次小游戏未能达标，不计完成——稍作调整后今日随时可再来挑战[_c_name]的【[_ctask_title]】！"
            return False

        "{image=images/icons/ui_quest.png} 【今日任务 ・ 交付物资】[_ctask_title]（[_ctask_desc] ｜ 体力 -[_ctask_cost]，好感/信任/+15两/+4 SP）" if (_ctask_is_item and _ctask_has_good):
            $ _dres = complete_char_item_task(char_id)
            if _dres:
                if char_id == "lin":
                    lin "多谢你特意寻来这件[_dres['good_name']]，正合我案头之用，这份心意我记下了。"
                elif char_id == "liu":
                    liu "哟，公子手脚真快！拿这[_dres['good_name']]制成的熏香，改日定邀公子来闺房细品。"
                elif char_id == "xiao":
                    xiao "哇！少爷真的把[_dres['good_name']]带回来啦！今晚小桃一定煨一锅最鲜的汤给少爷喝！"
                elif char_id == "gu":
                    gu "不错，这[_dres['good_name']]质地极佳，正好修缮鞘口。这份人情我记在心里。"
                elif char_id == "shen":
                    shen "少侠这办事效率，比青衣楼的探子还利落呢！这[_dres['good_name']]我就不客气收下啦。"
                else:
                    lu "太好了，正缺这味[_dres['good_name']]入药！多亏少侠费心相助。"
                "【今日任务完成！】交付【[_dres['good_name']]】×1：[_c_name]好感 +[_dres['aff']]、信任 +[_dres['trust']]，银两 +[_dres['silver']] 两，立即入账 +[_dres['sp']] SP！"
            return False

        "{image=images/icons/ui_quest.png} 【今日任务 ・ 待寻物资】[_ctask_title]（[_ctask_desc] ｜ 行囊暂无满足星级的物资，请先垂钓/伐木/采药）" if (_ctask_is_item and not _ctask_has_good):
            "【[_c_name]今日任务 ・ [_ctask_title]】[_ctask_desc]\n（行囊中暂无满足星级要求的物资，先去溪林垂钓、伐木或后山采药吧！）"
            return False

        "{image=images/icons/ui_hotspot.png} 【[_c_st['state']]】[_c_st['action']]（[_c_st['desc']]）" if _has_st:
            call handle_char_status_action(char_id, _c_st["id"])
            return False

        "{image=images/icons/ui_star_on.png} 【完全攻略 ・ 终极突破】与[_c_name]定下满百终生之约（行动力上限 +1 ・ 消耗本时段）" if (_c_evt and _c_evt.endswith("_100")):
            call dispatch_breakthrough(_c_evt)
            return _return

        "{image=images/icons/ui_star_on.png} 【突破试炼】与[_c_name]开启阶梯突破（通关解锁上限 ・ 消耗本时段）" if (_c_evt and not _c_evt.endswith("_100")):
            call dispatch_breakthrough(_c_evt)
            return _return

        "与[_c_name]闲聊叙旧（0 体力 ・ 可反复对话 ・ 了解背景与日常俏皮话）":
            if char_id == "lin":
                call lin_daily_talk(current_room)
            elif char_id == "liu":
                call liu_daily_talk(current_room)
            elif char_id == "xiao":
                call xiao_daily_talk(current_room)
            elif char_id == "gu":
                call gu_daily_talk(current_room)
            elif char_id == "shen":
                call shen_daily_talk(current_room)
            else:
                call lu_daily_talk(current_room)
            return False

        "向[_c_name]赠予礼物（体力 -[_gift_cost]，主增信任 ・ 不占本时段互动次数）":
            call do_gift_flow(char_id)
            return False

        "与[_c_name]深度互动（行动力 -1 ・ 消耗精力，专增亲密 ・ 剩 [_c_left]/[_max_act] 次）" if heroines[char_id]["aff_cap"] >= 40:
            call do_deep_interact(char_id, current_room)
            return _return

        "暂且告辞，继续探索场景":
            return False

# ==============================================================================
# 点击 3D 场景内物品热区的统一分发处理
# 返回 True 表示触发了跳过时段（需退回大地图），False 表示留在当前 3D 房间
# ==============================================================================
label handle_room_hotspot(act_id):
    # --- 通用面板类物品 ---
    if act_id == "open_panel":
        $ renpy.show_screen("character_panel")
        return False

    elif act_id == "open_bounty":
        $ renpy.show_screen("bounty_screen")
        return False

    elif act_id == "open_skills":
        $ renpy.show_screen("skills_screen")
        return False

    elif act_id == "open_inventory":
        $ renpy.show_screen("inventory_screen")
        return False

    elif act_id == "open_market":
        merchant "少侠请看！上好的桂花糕、碧螺春，还有镇店永久装备与今日 6 折特惠，应有尽有！"
        call screen market_screen
        return False

    # --- 府邸专属物品 ---
    elif act_id == "morning_run":
        if morning_run_used:
            "今日已在府邸庭院晨跑吐纳过一番了，明日再来锻炼体魄吧。"
            return False
        if spend_stamina(4):
            $ mg_result_defer = True
            call daily_mg_hero_run
            $ mg_result_defer = False
            $ _run_res = _return
            $ _rwds = []
            if _run_res in ("great", "success"):
                $ morning_run_used = True
                $ _rsp, _rgrew = record_morning_run(_run_res == "great")
                $ _rwds.append(trf(_("立即入账 +{v} SP"), v=_rsp))
                if _rgrew:
                    $ _rwds.append(trf(_("永久体力上限提升至 {v}"), v=get_max_stamina()))
            call show_last_mg_result(_rwds if _rwds else None)
            if _run_res not in ("great", "success"):
                "方才脚步略显凌乱未入佳境，歇口气随时可再来晨跑一番。"
        return False

    elif act_id == "study_notes":
        if not has_ap(1):
            $ spend_ap(1)
            return False
        if spend_stamina(4):
            $ spend_ap(1)
            $ _t_gain = study_talent_gain(3)
            $ add_talent(_t_gain)
            "你在府邸书房案头细细温习近日所读经史笔记。（行动力 -1，才情 +[_t_gain]）"
        return False

    elif act_id == "cook_fish":
        if count_high_fish(4) <= 0:
            "灶台火候正好，但行囊里目前没有 4 星以上佳鱼（烟雨桂鱼 / 金鳞锦鲤）。提升【垂钓术】至 Lv.3 去溪畔钓一条吧！"
            return False
        $ _fish_name = consume_high_fish(1, min_star=4)
        $ _ds = recover_stamina(50)
        $ _de = recover_energy(25)
        "你亲手在厨房灶台将【[_fish_name]】慢火煨成浓白鲜汤，热乎乎喝下一大碗！（体力 +[_ds]，精力 +[_de]）"
        return False

    elif act_id == "kitchen_tea":
        if kitchen_tea_used:
            "今日已在厨房喝过免费热茶了，明日再来吧。"
            return False
        $ kitchen_tea_used = True
        $ _ds = recover_stamina(12)
        "你在厨房烧了一壶温热的粗茶解乏，周身暖洋洋的。（体力 +[_ds]）"
        return False

    elif act_id == "rest_bed":
        if current_period() == "夜晚":
            menu:
                "夜色已深，是否在卧室卧榻上安寝并结算今日 SP？"
                "安寝就寝（进入《今夜札记》并开启次日）":
                    call end_of_day_flow
                    return True
                "暂且不睡":
                    return False
        else:
            menu:
                "现在是【[current_period()]】，是否在卧榻小憩片刻直接进入下一时段（恢复体力 +10）？"
                "小憩至【[PERIODS[period_index + 1]]】":
                    $ advance_period()
                    return True
                "暂且不歇":
                    return False

    # --- 闺房与野外据点氛围物品 ---
    elif act_id == "xiao_mirror":
        "桃木梳妆台上整齐摆着小桃珍藏的桃花发带与你曾送她的小玩意，镜旁插着一枝刚摘的鲜花，温馨极了。"
        return False

    elif act_id == "lin_guzheng":
        "你轻拨苏清雪闺房案前的桐木古筝，余韵清越悠长，室中沉香阵阵，令你心境平复不少。"
        $ _de = recover_energy(5)
        if _de > 0:
            "（静心凝神，精力 +[_de]）"
        return False

    elif act_id == "liu_mirror":
        "描金铜镜映着红烛微光，妆匣里整齐收着玉钗与螺子黛，空气中飘散着柳如烟独有的淡淡兰麝香气。"
        return False

    elif act_id == "hut_wine":
        "竹案上的粗瓷酒坛还带着山泉清冽，墙边刀架上擦拭得雪亮的刀锋折射着寒光——尽显断刀侠女顾清霜的凛然风骨。"
        return False

    # --- 清风书院：研读专升才情（耗 1 行动力 + 6 体力） ---
    elif act_id == "study":
        if not has_ap(1):
            $ spend_ap(1)
            return False
        if spend_stamina(6):
            $ spend_ap(1)
            $ _base_t = study_talent_gain(5)
            $ _crit = (renpy.random.randint(1, 5) == 1)
            $ _t_gain = int(round(_base_t * 1.6)) if _crit else _base_t
            $ add_talent(_t_gain)
            if _crit:
                "你忽有所悟，一篇晦涩经义豁然贯通！【大成功】（行动力 -1，才情 +[_t_gain]）"
            else:
                "你在窗畔静心翻阅古籍，文思澄明了不少。（行动力 -1，才情 +[_t_gain]）"
        return False

    # --- 醉红楼：传信专升声望（耗 1 行动力 + 6 体力） / 夜晚点曲 ---
    elif act_id == "brothel_net":
        if not has_ap(1):
            $ spend_ap(1)
            return False
        if spend_stamina(6):
            $ spend_ap(1)
            $ _base_r = network_rep_gain(5)
            $ _crit = (renpy.random.randint(1, 5) == 1)
            $ _r_gain = int(round(_base_r * 1.6)) if _crit else _base_r
            $ add_reputation(_r_gain)
            if _crit:
                "你替南来北往的商客稳妥递上急信，商号掌柜赞誉满镇！【大成功】（行动力 -1，声望 +[_r_gain]）"
            else:
                "你在醉红楼与商栈之间稳妥传信，镇中人渐渐记住了你的侠名。（行动力 -1，声望 +[_r_gain]）"
        return False

    elif act_id == "brothel_song":
        if current_period() != "夜晚":
            "白日里玉阶琵琶台尚未开宴，待夜幕降临华灯初上再来点曲吧。"
            return False
        $ _song_price = brothel_song_price()
        if not can_interact_char("liu"):
            liu "咯咯，今时曲已尽兴，奴家先去补个妆，下个时段再陪公子饮酒。"
            return False
        menu:
            "玉阶琵琶台灯火璀璨，是否花 [_song_price] 两点曲邀柳如烟共饮？（体力 -[effective_stamina_cost(12)]，高额好感）"
            "点曲共饮（银两 -[_song_price]）":
                if has_stamina(effective_stamina_cost(12)) and spend_silver(_song_price):
                    $ spend_stamina(12)
                    $ consume_char_action("liu")
                    $ _gain = change_aff("liu", chat_aff_gain(9))
                    liu "公子如此捧场，今夜这首《烟雨词》，奴家便只为你一人拨弦。"
                    "月色伴琴声，意境醉人。（柳如烟好感 +[_gain]）"
                elif not has_stamina(effective_stamina_cost(12)):
                    $ spend_stamina(12)
            "暂且不点":
                pass
        return False

    # --- 后山温泉：每日1次泡汤回体（耗 1 行动力） / 采药术产1~5星草药（0行动力） / 每日1次药泉回精力 ---
    elif act_id == "take_bath":
        if spring_used_this_period:
            "今日已经泡过温泉了，莫要贪泡晕池，明日再来吧。"
            return False
        if not spend_ap(1):
            return False
        $ spring_used_this_period = True
        $ _rec_s = 20
        if skill_lv("spring_master") > 0 and not spring_bonus_used:
            $ spring_bonus_used = True
            $ _actual_s = recover_stamina(_rec_s + 20)
            $ _actual_e = recover_energy(10)
            "你运起【温汤借力】调息吐纳，周身疲惫一扫而空！（体力 +[_actual_s]，精力 +[_actual_e]）"
        else:
            $ _actual_s = recover_stamina(_rec_s)
            "温热泉水驱散了肩背酸乏，你顿觉神清气爽。（体力 +[_actual_s]）"
        return False

    elif act_id == "gather_herb":
        if spend_stamina(2):
            $ _tgid, _tstar = preview_gather_target("herb")
            $ _tname = tr(GOODS[_tgid]["name"])
            $ mg_result_defer = True
            call minigame_forage(_tstar, _tname)
            $ mg_result_defer = False
            $ _res = settle_gather_goods("herb", _tstar, _return)
            $ _rwds = []
            if _res is not None:
                $ _gm = GOODS[_res["gid"]]
                $ _sp = goods_sell_price(_res["gid"])
                $ _rwds.append(trf(_("获得【{name}】×{qty}（{star}星 ・ 单价 {sp} 两）"), name=tr(_gm["name"]), qty=_res["qty"], star=_gm["stars"], sp=_sp))
                if _res.get("upgraded"):
                    $ _rwds.append(__("越级跃品触发！"))
                if _res.get("bonus_sp", 0) > 0:
                    $ _rwds.append(trf(_("大成功额外阅历 +{sp} SP"), sp=_res["bonus_sp"]))
            call show_last_mg_result(_rwds if _rwds else None)
        return False

    elif act_id == "villa_bath":
        if villa_bath_used:
            "今日已享用过药泉别院的灵泉药浴了，明日再来调息吧。"
            return False
        $ villa_bath_used = True
        $ _de = recover_energy(10)
        "你在野外药泉别院汲取温润药雾静心调息，顿觉灵台清明。（精力 +[_de]）"
        return False

    # --- 烟雨溪林：垂钓术（需鱼饵） / 伐木术（锻体） / 林间采药 ---
    elif act_id == "fish":
        if inventory.get("bait", 0) <= 0:
            "钓鱼需要【垂钓鱼饵】！请先前往【烟雨集市 ・ 货郎老周】购买鱼饵（2 两/份）。"
            return False
        if spend_stamina(2):
            $ inventory["bait"] -= 1
            if inventory["bait"] <= 0:
                $ del inventory["bait"]
            $ _tgid, _tstar = preview_gather_target("fish")
            $ _tname = tr(GOODS[_tgid]["name"])
            $ mg_result_defer = True
            call minigame_fishing(_tstar, _tname)
            $ mg_result_defer = False
            $ _res = settle_gather_goods("fish", _tstar, _return)
            $ _rwds = []
            if _res is not None:
                $ _gm = GOODS[_res["gid"]]
                $ _sp = goods_sell_price(_res["gid"])
                $ _rwds.append(trf(_("获得【{name}】×{qty}（{star}星 ・ 单价 {sp} 两）"), name=tr(_gm["name"]), qty=_res["qty"], star=_gm["stars"], sp=_sp))
                if _res.get("upgraded"):
                    $ _rwds.append(__("越级跃品触发！"))
                if _res.get("bonus_sp", 0) > 0:
                    $ _rwds.append(trf(_("大成功额外阅历 +{sp} SP"), sp=_res["bonus_sp"]))
            call show_last_mg_result(_rwds if _rwds else None)
        return False

    elif act_id == "woodcut":
        if spend_stamina(3):
            $ _tgid, _tstar = preview_gather_target("wood")
            $ _tname = tr(GOODS[_tgid]["name"])
            $ mg_result_defer = True
            call minigame_woodcut(_tstar, _tname)
            $ mg_result_defer = False
            $ _res = settle_gather_goods("wood", _tstar, _return)
            $ _grew = record_woodcut()
            $ _rwds = []
            if _res is not None:
                $ _gm = GOODS[_res["gid"]]
                $ _sp = goods_sell_price(_res["gid"])
                $ _rwds.append(trf(_("获得【{name}】×{qty}（{star}星 ・ 单价 {sp} 两）"), name=tr(_gm["name"]), qty=_res["qty"], star=_gm["stars"], sp=_sp))
                if _res.get("upgraded"):
                    $ _rwds.append(__("越级跃品触发！"))
                if _res.get("bonus_sp", 0) > 0:
                    $ _rwds.append(trf(_("大成功额外阅历 +{sp} SP"), sp=_res["bonus_sp"]))
            if _grew:
                $ _rwds.append(trf(_("伐木锻体！永久体力上限提升至 {v}"), v=get_max_stamina()))
            call show_last_mg_result(_rwds if _rwds else None)
        return False

    elif act_id == "forage":
        if spend_stamina(2):
            $ _tgid, _tstar = preview_gather_target("herb")
            $ _tname = tr(GOODS[_tgid]["name"])
            $ mg_result_defer = True
            call minigame_forage(_tstar, _tname)
            $ mg_result_defer = False
            $ _res = settle_gather_goods("herb", _tstar, _return)
            $ _rwds = []
            if _res is not None:
                $ _gm = GOODS[_res["gid"]]
                $ _sp = goods_sell_price(_res["gid"])
                $ _rwds.append(trf(_("获得【{name}】×{qty}（{star}星 ・ 单价 {sp} 两）"), name=tr(_gm["name"]), qty=_res["qty"], star=_gm["stars"], sp=_sp))
                if _res.get("upgraded"):
                    $ _rwds.append(__("越级跃品触发！"))
                if _res.get("bonus_sp", 0) > 0:
                    $ _rwds.append(trf(_("大成功额外阅历 +{sp} SP"), sp=_res["bonus_sp"]))
            call show_last_mg_result(_rwds if _rwds else None)
        return False

    elif act_id == "catch_bugs":
        if inventory.get("bug_net", 0) <= 0:
            "竹林捕萤需要【竹柄捕虫网】！请先前往【烟雨集市 ・ 货郎老周】购买捕虫网（8 两/把）。"
            return False
        if spend_stamina(2):
            call daily_mg_shen_bugs(free_mode=True)
        return False

    # --- 烟雨集市：街坊维序专升声望（耗 1 行动力 + 4 体力） ---
    elif act_id == "market_help":
        if not has_ap(1):
            $ spend_ap(1)
            return False
        if spend_stamina(4):
            $ spend_ap(1)
            $ _r_gain = network_rep_gain(3)
            $ add_reputation(_r_gain)
            "你出面替摊主调解纠纷、扶老携幼，街坊们纷纷称赞你侠义心肠。（行动力 -1，声望 +[_r_gain]）"
        return False

    return False
