# ==============================================================================
# 烟雨镇 ・ 主入口、日程循环、每日 SP 结算与事件分发
# ==============================================================================

label start:
    scene bg town_bg with dissolve
    show hero at sprite_center with dissolve
    $ roll_daily_weather_and_deal()
    $ player_name = tr(_("少侠"))
    $ player_name_input = player_name

    call screen player_naming_screen(can_cancel=False)

    "晨雾未散，细雨如丝。背负旧剑、腰缠五十两盘缠的[player_name]，终于踏上了烟雨镇青石湿润的长街。"
    "坊间茶客正交头接耳：一月之后（第三十日），府衙将当众启封镇后先人旧宅尘封多年的【玄铁遗匣】——传闻匣中封存着护镇令符与七年前轰动江南的惊天秘案，引得京城权贵眼线暗流涌动。"
    show expression char_mood_sprite("xiao", "happy") as xiao at sprite_right with dissolve
    "刚步入牌坊，一道桃粉身影便提着食盒欢快地扑到身前，杏眼亮晶晶地挽住你的衣袖。"
    xiao "少爷！您可算回到烟雨镇啦！旧宅正堂小桃已经收拾得干干净净，还替您温好了刚出笼的桂花糕！"
    player "辛苦你一路照应了，小桃。看来这一月之间，烟雨镇注定风波不断啊。"
    "抬眸望向长街远方：清风书院白梅映雪下立着清冷执卷的【苏清雪】，醉红楼雕花栏边轻摇团扇的头牌【柳如烟】眼波流转；山林溪畔与集市茶摊间，更有断刀侠女【顾清霜】、青衣密探【沈听雨】与云游医仙【陆晚晴】各怀心事而来。"
    hide xiao with dissolve
    "【初入烟雨指南】每时段拥有专属【行动力】（修炼、委托、深度互动与泡汤耗 1 点；钓鱼、砍柴、采药、捕萤赚钱 0 耗！）；推进主线、佳人突破与满百完全攻略皆可永久提升行动力上限，阅历 SP 于每夜《今夜札记》统一结算。"

    if persistent.clear_count > 0:
        menu:
            "检测到你已通关 [persistent.clear_count] 次，是否开启【二周目继承】？（可继承 [len(persistent.ng_gears)] 件永久装备与 [persistent.ng_bonus_sp] 初始 SP）"

            "开启二周目继承（直接获得上轮永久装备与初始阅历 SP）":
                $ apply_ng_plus()
                "二周目继承已生效！你可以随时点击右上角【技艺】消耗初始阅历点。"

            "纯白板重新开始一周目":
                "已选择纯白板开局，祝你谱写全新篇章。"

    if SHOW_ADULT_MODE_UI:
        menu:
            "开局偏好确认：是否开启【风月/亲密扩展模式】？（随时可在顶栏【人物与主线】中切换）"

            "开启风月/亲密扩展模式（突破 20 锁即按四阶风月同步推进，解锁轻纱换装、秘姿与双美风月版）":
                $ adult_consent = True
                "已开启【风月/亲密扩展模式】。伴随 30 日主线推进，将逐阶解锁闺房轻纱立绘、秘姿 CG、风月奇物与双美同场演出。"

            "保持古风纯爱模式（全年龄浪漫体验，同样可达成全部主线与后宫结局）":
                $ adult_consent = False
                "已选择【古风纯爱模式】。你仍可随时在【人物与主线】中切换该开关。"
    else:
        $ adult_consent = False

    "行囊里已备好桂花糕、五份垂钓鱼饵与两把竹柄捕虫网；劳作收获的 1~5 星鱼、木、药材与灵萤皆可至【烟雨集市】卖银。烟雨江湖三十日，就此风流启幕！"

    hide hero with dissolve
    show screen status_hud
    jump map_loop

# ------------------------------------------------------------------------------
# 主地图循环
# ------------------------------------------------------------------------------
label map_loop:
    # 第 3 日夜固定引导：旧宅异响获【半枚玄铜旧钥】
    if day == 3 and period_index == 2 and not day3_done:
        call evt_day3_key
        jump map_loop

    # 第 21 日清晨限时危机触发：烟雨救疫
    if day == 21 and period_index == 0 and plague_state == "none":
        call evt_plague_start
        jump map_loop

    # 固定古风节庆日夜晚自动触发
    if day == 15 and period_index == 2 and "fest_lantern" not in seen_events:
        call evt_fest_lantern
        call end_of_day_flow
        jump map_loop

    if day == 25 and period_index == 2 and "fest_moon" not in seen_events:
        call evt_fest_moon
        call end_of_day_flow
        jump map_loop

    # 骤雨夜晚随机突发事件：高好感佳人冒雨叩门避雨留宿
    $ _rain_cid = pick_rain_visit_char()
    if _rain_cid:
        call evt_rain_night_visit(_rain_cid)
        if _return:
            call end_of_day_flow
            jump map_loop

    scene bg town_bg
    show screen status_hud
    call screen town_map
    if not isinstance(_return, tuple) or len(_return) != 2:
        jump map_loop
    $ _act_kind, _act_target = _return

    if _act_kind == "loc":
        call explore_location(_act_target)
    elif _act_kind == "advance":
        $ _day_ended = advance_period()
        if _day_ended:
            call end_of_day_flow

    jump map_loop

# ------------------------------------------------------------------------------
# 每日夜晚结算（统一结算 SP 阅历）与跨日节奏提示
# ------------------------------------------------------------------------------
label end_of_day_flow:
    scene bg manor_bg with dissolve
    $ _base_sp, _bonus_sp, _total_sp_gain = settle_daily_sp()
    call screen day_summary_screen(_base_sp, _bonus_sp, _total_sp_gain)

    if day >= MAX_DAYS:
        jump ending_finale

    $ start_new_day()

    # 若第 22 日夜结束仍未化解【烟雨救疫】危机，触发逾期声望受损
    if day == 23 and plague_state == "active":
        $ plague_state = "failed"
        $ add_reputation(-8)
        "【救疫逾期 ・ 镇中恐慌】未能及时化解西街寒毒风波，谣言四起令侠名受损。（声望 -8）"

    if day == 7:
        "【第七日 ・ 第一幕尾声】已入烟雨镇七日！记得在【行囊 → 剧情奇物】查验已获奇物，推进主线与佳人突破不仅能解锁专属闺房，还能永久提升每时段行动力上限。"
    elif day == 15:
        "【第十五日 ・ 烟雨灯会之日】今晚镇中将举行盛大的【烟雨灯会】！白日不妨抓紧拉近心仪佳人好感（≥35 即可单约共游灯会）。"
    elif day == 22:
        if plague_state == "active":
            "【第二十二日 ・ 救疫最后一日】西街寒毒尚未平息！务必在今日夜晚结束前前往【后山温泉】或【烟雨集市】施药破局！"
        else:
            "【第二十二日 ・ 秘道在望】距第三十日公堂启封仅剩八日！抓紧合成【完整玄铜遗匣钥】、冲刺才情声望并解锁各位佳人的满百完全攻略！"
    elif day == 25:
        "【第二十五日 ・ 府邸赏月宴】今晚府邸将设【赏月宴】与六位红颜侠女同聚，为子夜决战与公堂对质鼓舞士气。"
    elif day == 29:
        "【第二十九日 ・ 终局前夕】今晚可在府邸触发主线第八章【黎明誓约】，定下公堂策略并与佳人共度终夜！"

    return

# ------------------------------------------------------------------------------
# 通用流程：赠予礼物（主增信任，六位佳人通用）
# ------------------------------------------------------------------------------
label do_gift_flow(char_id):
    if heroines[char_id]["gifted_today"]:
        "今日已经向[CHAR_META[char_id]['name']!t]赠过礼了，明日再来吧。"
        return

    if not giftable_items():
        "随身行囊里还没有可赠送的礼物，先去【烟雨集市】采购或去【烟雨溪林】垂钓吧。"
        return

    call screen gift_select_screen(char_id)
    $ _chosen_item = _return
    if _chosen_item is None:
        return

    $ _gift_res = give_gift(char_id, _chosen_item)
    if _gift_res is None:
        return

    if char_id == "lin":
        if _gift_res["is_fav"]:
            lin "这件[_gift_res['item_name']]极合我意……多谢你如此费心。"
        else:
            lin "有劳挂怀，这份[_gift_res['item_name']]我便收下了。"
    elif char_id == "liu":
        if _gift_res["is_fav"]:
            liu "哟，公子竟寻得这般精巧的[_gift_res['item_name']]？奴家可记在心里了。"
        else:
            liu "公子的一番心意，奴家怎好推辞。"
    elif char_id == "xiao":
        if _gift_res["is_fav"]:
            xiao "哇！是[_gift_res['item_name']]！少爷果然最懂小桃喜欢什么啦！"
        else:
            xiao "嘿嘿，谢谢少爷送我的[_gift_res['item_name']]！"
    elif char_id == "gu":
        if _gift_res["is_fav"]:
            gu "……竟带了[_gift_res['item_name']]来？你这人倒比寻常江湖客细心几分。"
        else:
            gu "既是你的一片心意，我便收下了。"
    elif char_id == "shen":
        if _gift_res["is_fav"]:
            shen "少侠这眼光真是毒辣，连我心头所好[_gift_res['item_name']]都打听得一清二楚？"
        else:
            shen "多谢少侠相赠，这份人情我记在账上了。"
    else:
        if _gift_res["is_fav"]:
            lu "好雅致的[_gift_res['item_name']]，正合我平日心境，多谢少侠。"
        else:
            lu "承蒙少侠惦记，这份[_gift_res['item_name']]我心领了。"

    if _gift_res["aff"] > 0:
        "赠礼投其所好！（信任 +[_gift_res['trust']]，好感 +[_gift_res['aff']]）"
    else:
        "赠礼完成。（信任 +[_gift_res['trust']]）"
    return

# ------------------------------------------------------------------------------
# 通用流程：深度互动（消耗精力槽，专注增进亲密，六位佳人通用）
# ------------------------------------------------------------------------------
label do_deep_interact(char_id, room_id=None):
    if heroines[char_id]["aff_cap"] < 40:
        "你与[CHAR_META[char_id]['name']!t]尚在初识阶段，通过 20 阶段突破试炼后方可开启深度互动。"
        return False

    if not can_interact_char(char_id):
        "[CHAR_META[char_id]['name']!t]本时段已经互动够多了，让她歇息片刻，下个时段再找她吧。"
        return False

    if heroines[char_id]["interacted_today"]:
        "今日已与[CHAR_META[char_id]['name']!t]深度相伴过，留些余韵待明日再叙吧。"
        return False

    if not has_ap(1):
        $ spend_ap(1)
        return False

    if energy < interact_energy_cost(8):
        "当前精力不足，无法开启深度互动。可饮用【明前碧螺春】或回府就寝恢复精力。"
        return False

    $ spend_ap(1)
    $ consume_char_action(char_id)
    $ init_interaction(char_id, room_id)
    call screen intimate_interact_screen
    $ _interact_mode = _return
    $ _ires = finish_interaction()

    if _ires["busted"]:
        "门外脚步声惊散了满室暧昧，你与[CHAR_META[char_id]['name']!t]相视苦笑只得各自整衣离去。（亲密 +1）"
        return False

    if _interact_mode == "enter_adult" and adult_consent and heroines[char_id]["aff_cap"] >= 40:
        if _ires["synced"]:
            "【合欢同步达成！】二人心潮齐鸣，额外收获亲密加成与 +5 SP！"
        if _ires["thrill"]:
            "【险中求欢！】在暗处压抑心跳的背德刺激下，额外获得 +4 SP！"
        if char_id == "lin":
            call adult_scene_lin
        elif char_id == "liu":
            call adult_scene_liu
        elif char_id == "xiao":
            call adult_scene_xiao
        elif char_id == "gu":
            call adult_scene_gu
        elif char_id == "shen":
            call adult_scene_shen
        elif char_id == "lu":
            call adult_scene_lu
        call skip_current_period
        return True

    if _ires["synced"] and _ires["thrill"]:
        "【合欢同步 ・ 险中求欢！】在令人心跳加速的暗处默契齐鸣！（亲密 +[_ires['intimacy']]，立即额外入账 +[_ires['bonus_sp']] SP！）"
    elif _ires["synced"]:
        "【合欢同步！】你与[CHAR_META[char_id]['name']!t]心意与气息完美契合！（亲密 +[_ires['intimacy']]，立即额外入账 +[_ires['bonus_sp']] SP！）"
    elif _ires["thrill"]:
        "【险中求欢！】暗处私会令两人耳根通红、心跳如鼓！（亲密 +[_ires['intimacy']]，立即额外入账 +[_ires['bonus_sp']] SP！）"
    elif _ires["perfect"]:
        "这一番相伴水乳交融、气氛圆满！（亲密 +[_ires['intimacy']]）"
    else:
        "你们度过了一段颇为惬意的时光。（亲密 +[_ires['intimacy']]）"
    return False

# ------------------------------------------------------------------------------
# 双美同场后宫奇遇统一分发
# ------------------------------------------------------------------------------
label dispatch_duo_event(duo_id):
    if duo_id == "duo_lin_lu":
        call evt_duo_lin_lu
    elif duo_id == "duo_liu_shen":
        call evt_duo_liu_shen
    elif duo_id == "duo_xiao_gu":
        call evt_duo_xiao_gu
    call skip_current_period
    return True

# ------------------------------------------------------------------------------
# 特殊事件统一收口：自动跳过当前时间段（若为夜晚则直接结算次日）
# ------------------------------------------------------------------------------
label skip_current_period:
    "不知不觉间，时光流转，当前时段已然过去……"
    $ _day_ended = advance_period()
    if _day_ended:
        call end_of_day_flow
    return

# ------------------------------------------------------------------------------
# 主线任务统一分发（演完自动跳过当前时段）
# ------------------------------------------------------------------------------
label dispatch_main_quest(evt_label):
    if evt_label == "evt_main_1":
        call evt_main_1
    elif evt_label == "evt_main_2":
        call evt_main_2
    elif evt_label == "evt_main_3":
        call evt_main_3
    elif evt_label == "evt_main_4":
        call evt_main_4
    elif evt_label == "evt_main_5":
        call evt_main_5
    elif evt_label == "evt_main_6":
        call evt_main_6
    elif evt_label == "evt_main_7":
        call evt_main_7
        if not _return:
            return False
    elif evt_label == "evt_main_8":
        call evt_main_8
        if not _return:
            return False

    $ sync_ap_cap(notify=True)
    call skip_current_period
    return True

# ------------------------------------------------------------------------------
# 好感突破统一分发（先通过试炼小游戏 -> 突破剧情 + 记入今晚高额 SP -> 跳过本时段）
# （100 满好感终极完全攻略突破跳过常规试炼，直入满百誓约剧情并令行动力上限永久 +1）
# ------------------------------------------------------------------------------
label dispatch_breakthrough(evt_label):
    $ _parts = evt_label.split("_")
    $ _b_char = _parts[1]
    $ _b_cap = int(_parts[2])

    if _b_cap < 100:
        call minigame_breakthrough(_b_char, _b_cap)
        if not _return:
            "本次好感突破试炼未能通过，好感上限暂未解锁。调整状态后可随时再次尝试！"
            return False

    if evt_label == "evt_lin_20":
        call evt_lin_20
    elif evt_label == "evt_lin_40":
        call evt_lin_40
    elif evt_label == "evt_lin_60":
        call evt_lin_60
    elif evt_label == "evt_lin_80":
        call evt_lin_80
    elif evt_label == "evt_lin_100":
        call evt_lin_100
    elif evt_label == "evt_liu_20":
        call evt_liu_20
    elif evt_label == "evt_liu_40":
        call evt_liu_40
    elif evt_label == "evt_liu_60":
        call evt_liu_60
    elif evt_label == "evt_liu_80":
        call evt_liu_80
    elif evt_label == "evt_liu_100":
        call evt_liu_100
    elif evt_label == "evt_xiao_20":
        call evt_xiao_20
    elif evt_label == "evt_xiao_40":
        call evt_xiao_40
    elif evt_label == "evt_xiao_60":
        call evt_xiao_60
    elif evt_label == "evt_xiao_80":
        call evt_xiao_80
    elif evt_label == "evt_xiao_100":
        call evt_xiao_100
    elif evt_label == "evt_gu_20":
        call evt_gu_20
    elif evt_label == "evt_gu_40":
        call evt_gu_40
    elif evt_label == "evt_gu_60":
        call evt_gu_60
    elif evt_label == "evt_gu_100":
        call evt_gu_100
    elif evt_label == "evt_shen_20":
        call evt_shen_20
    elif evt_label == "evt_shen_40":
        call evt_shen_40
    elif evt_label == "evt_shen_60":
        call evt_shen_60
    elif evt_label == "evt_shen_100":
        call evt_shen_100
    elif evt_label == "evt_lu_20":
        call evt_lu_20
    elif evt_label == "evt_lu_40":
        call evt_lu_40
    elif evt_label == "evt_lu_60":
        call evt_lu_60
    elif evt_label == "evt_lu_100":
        call evt_lu_100

    $ sync_ap_cap(notify=True)
    call skip_current_period
    return True
