# ==============================================================================
# 烟雨镇 ・ 六位佳人（3主线红颜 + 3江湖侠女）亲密 / 风月姿态与 CG 收录模块
# ------------------------------------------------------------------------------
# 触发条件：
#   1. adult_consent == True（玩家已主动开启风月/亲密扩展模式）
#   2. 对应红颜或侠女已突破 60 好感上限锁（aff_cap >= 80）
#   3. 在【深度互动】中将兴致推满至 100 并选择【步入闺房 ・ 共度良宵】
# 自定义 CG 接入说明：
#   将图片以 `cg_<角色id>_<姿态id>.png`（或 .jpg/.webp）放入 `game/images/cg/` 即可自动展示：
#   示例：`cg_lin_pose_basic.png`、`cg_lin_pose_curtain.png`、`cg_gu_pose_spring.jpg`
# ==============================================================================

label run_intimate_pose_flow(char_id):
    call screen pose_select_screen(char_id)
    $ _pose_id = _return
    $ _pmeta = POSES[_pose_id]
    $ _cname = tr(CHAR_META[char_id]["name"])
    $ _cg_id = cg_id_for(char_id, _pose_id)
    $ _cg_img = find_cg_image(_cg_id)

    if _cg_img:
        show expression Transform(_cg_img, xysize=(1920, 1080)) as cg_art with dissolve

    "【[_cname] ・ [_pmeta['name']!t]】"
    if char_id == "xiao":
        call xiao_intimate_pose_dialogue(_pose_id)
    elif char_id == "liu":
        call liu_intimate_pose_dialogue(_pose_id)
    elif char_id == "lin":
        call lin_intimate_pose_dialogue(_pose_id)
    elif char_id == "gu":
        call gu_intimate_pose_dialogue(_pose_id)
    elif char_id == "shen":
        call shen_intimate_pose_dialogue(_pose_id)
    elif char_id == "lu":
        call lu_intimate_pose_dialogue(_pose_id)
    else:
        "[_pmeta['mood_text']!t]"
        "暖灯轻摇、软语缠绵，你与[_cname]在这良宵佳景中共度了一段难以忘怀的深情时光。"

    if _cg_img:
        hide cg_art with dissolve

    if not _in_replay:
        $ heroines[char_id]["intimate_count"] += 1
        $ adult_unlocked = True
        $ _a, _i, _sp_g, _rs = adult_scene_rewards(char_id, _pose_id)
        $ _is_fav_pose = (CHAR_META[char_id].get("fav_pose") == _pose_id)
        $ seen_events.add("adult_" + char_id)
        $ unlock_memory("adult_" + char_id)
        $ unlock_cg(char_id, _pose_id)
        $ queue_daily_sp(trf(_("{cname}・{pose}夜话"), cname=tr(_cname), pose=tr(_pmeta["name"])), _sp_g)
        $ log_daily_event(trf(_("与{cname}共度良宵【{pose}】（已收录 CG 至回想室）"), cname=tr(_cname), pose=tr(_pmeta["name"])))
        if _is_fav_pose:
            "【正中芳心 ・ 契合私密癖好！】此番姿态正合[_cname]心底最隐秘的期许，额外收获亲密与阅历加成！"
        if _rs > 0:
            "【亲密完成 ・ 已收录 CG】[_cname]好感 +[_a]，信任 +4，亲密 +[_i]，体力回复 +[_rs]，今晚结算 +[_sp_g] SP！"
        else:
            "【亲密完成 ・ 已收录 CG】[_cname]好感 +[_a]，信任 +4，亲密 +[_i]，今晚结算 +[_sp_g] SP！"
    return

