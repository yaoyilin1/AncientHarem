################################################################################
## 初始化
################################################################################

init offset = -1


################################################################################
## 样式
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## 游戏内屏幕
################################################################################


## 对话屏幕 ########################################################################
##
## 对话屏幕用于向用户显示对话。它需要两个参数，who 和 what，分别是叙述角色的名字
## 和所叙述的文本。（如果没有名字，参数 who 可以是 None。）
##
## 此屏幕必须创建一个 id 为 what 的文本可视控件，因为 Ren'Py 使用它来管理文本显
## 示。它还可以创建 id 为 who 和 id 为 window 的可视控件来应用样式属性。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#say

# 全项目通用古风 9-Slice UI 组件与微动效（KISS 复用，确保全游戏视觉统一）
define UI_PANEL_DARK = Frame("gui/ui_kit/panel_dark.png", 28, 28)
define UI_PANEL_ALLURE = Frame("gui/ui_kit/panel_allure.png", 28, 28)
define UI_PANEL_HUD = Frame("gui/ui_kit/panel_hud.png", 24, 20)
define UI_PANEL_CARD = Frame("gui/ui_kit/panel_card.png", 20, 20)
define UI_QUICK_PILL = Frame("gui/ui_kit/quick_pill.png", 20, 12)

define UI_BTN_GOLD_IDLE = Frame("gui/ui_kit/btn_gold_idle.png", 18, 14)
define UI_BTN_GOLD_HOVER = Frame("gui/ui_kit/btn_gold_hover.png", 18, 14)
define UI_BTN_CRIMSON_IDLE = Frame("gui/ui_kit/btn_crimson_idle.png", 18, 14)
define UI_BTN_CRIMSON_HOVER = Frame("gui/ui_kit/btn_crimson_hover.png", 18, 14)
define UI_BTN_PLUM_IDLE = Frame("gui/ui_kit/btn_plum_idle.png", 18, 14)
define UI_BTN_PLUM_HOVER = Frame("gui/ui_kit/btn_plum_hover.png", 18, 14)
define UI_BTN_JADE_IDLE = Frame("gui/ui_kit/btn_jade_idle.png", 18, 14)
define UI_BTN_JADE_HOVER = Frame("gui/ui_kit/btn_jade_hover.png", 18, 14)
define UI_BTN_WOOD_IDLE = Frame("gui/ui_kit/btn_wood_idle.png", 18, 14)
define UI_BTN_WOOD_HOVER = Frame("gui/ui_kit/btn_wood_hover.png", 18, 14)
define UI_HOTSPOT_IDLE = Frame("gui/ui_kit/hotspot_idle.png", 22, 16)
define UI_HOTSPOT_HOVER = Frame("gui/ui_kit/hotspot_hover.png", 22, 16)

define UI_BAR_TRACK = Frame("gui/ui_kit/bar_track.png", 10, 6)
define UI_BAR_STAMINA = Frame("gui/ui_kit/bar_stamina.png", 10, 6)
define UI_BAR_ENERGY = Frame("gui/ui_kit/bar_energy.png", 10, 6)
define UI_BAR_MOOD = Frame("gui/ui_kit/bar_mood.png", 10, 6)
define UI_BAR_AROUSAL = Frame("gui/ui_kit/bar_arousal.png", 10, 6)
define UI_BAR_GUARD = Frame("gui/ui_kit/bar_guard.png", 10, 6)
define UI_BAR_ALERT = Frame("gui/ui_kit/bar_alert.png", 10, 6)

transform ui_choice_pop:
    zoom 1.0
    yoffset 0
    on hover:
        easeout_back 0.16 zoom 1.025 yoffset -3
    on idle:
        easein_quad 0.12 zoom 1.0 yoffset 0

transform ui_hint_fade:
    alpha 0.0
    yoffset 5
    easeout_quad 0.14 alpha 1.0 yoffset 0

transform ui_hover_lift:
    yoffset 0
    on hover:
        easeout_quad 0.12 yoffset -3
    on idle:
        easein_quad 0.12 yoffset 0

transform ui_sprite_hover:
    zoom 1.0
    yoffset 0
    on hover:
        easeout_back 0.18 zoom 1.045 yoffset -8
    on idle:
        easein_quad 0.14 zoom 1.0 yoffset 0

transform ui_chibi_bob:
    yoffset 0
    block:
        easein_quad 1.4 yoffset -5
        easeout_quad 1.4 yoffset 0
        repeat

transform ui_hotspot_bob:
    yoffset 0
    on idle:
        block:
            easein_quad 1.5 yoffset -4
            easeout_quad 1.5 yoffset 0
            repeat
    on hover:
        easeout_back 0.15 yoffset -7

transform ui_sync_pulse:
    alpha 0.85
    zoom 1.0
    block:
        easein_quad 0.65 alpha 1.0 zoom 1.05
        easeout_quad 0.65 alpha 0.82 zoom 1.0
        repeat

transform chibi_say_pop:
    yoffset 14
    zoom 0.92
    alpha 0.0
    parallel:
        easeout_back 0.24 yoffset 0 zoom 1.0
    parallel:
        linear 0.16 alpha 1.0
    block:
        easein_quad 1.5 yoffset -4
        easeout_quad 1.5 yoffset 0
        repeat

transform ctc_blossom_bob:
    yoffset 0
    alpha 0.86
    block:
        easein_quad 0.55 yoffset -7 alpha 1.0
        easeout_quad 0.55 yoffset 0 alpha 0.78
        repeat

screen say(who, what, speaker_id=None):
    $ _theme = get_dialogue_theme(speaker_id)
    $ _has_chibi = (who is not None and _theme["chibi"] is not None and renpy.loadable(_theme["chibi"]))

    # 外层容器保持标准 id "window" 以完整兼容 Ren'Py 隐藏/过渡行为（预留底缘 38px 给快捷微胶囊）
    window:
        id "window"
        xalign 0.5
        yalign 0.954
        xysize (1660, 244)
        padding (0, 0)
        background _theme["box"]

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                xpos (224 if _has_chibi else 68)
                ypos -32
                xanchor 0.0
                xysize (340, 66)
                padding (46, 8)
                background _theme["name"]
                text who id "who":
                    xalign 0.5
                    yalign 0.5
                    size 30
                    bold True
                    color _theme["name_color"]
                    outlines [ (2, _theme["outline"], 0, 0), (1, "#00000099", 1, 1) ]

        text what id "what":
            xpos (236 if _has_chibi else 78)
            ypos (48 if who is not None else 44)
            xsize (1340 if _has_chibi else 1496)
            color _theme["text_color"]
            outlines [ (2, _theme["outline"], 1, 1), (1, "#00000077", 0, 0) ]

        # 右下角 Q 版小桃花继续提示印记
        if renpy.loadable("gui/dialogue_themes/ctc_blossom.png"):
            add "gui/dialogue_themes/ctc_blossom.png" at ctc_blossom_bob xalign 0.976 yalign 0.87

    # 紧贴对话框左缘的专属色系 Q 版可爱头像徽章
    if _has_chibi:
        fixed at chibi_say_pop:
            xpos 92
            yalign 0.935
            xysize (236, 236)
            add Transform(_theme["frame"], xysize=(224, 224)) xalign 0.5 yalign 0.55
            add Transform(_theme["chibi"], xysize=(206, 206), fit="contain") xalign 0.5 yalign 0.42

    ## 如果有对话框头像，会将其显示在文本之上。请不要在手机界面下显示这个，因为
    ## 没有空间。
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## 通过 Character 对象使名称框可用于样式化。
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    outlines [ (2, "#241318cc", 0, 0), (1, "#00000088", 1, 1) ]

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False
    outlines [ (2, "#090b10cc", 1, 1), (1, "#00000066", 0, 0) ]

## 输入屏幕 ########################################################################
##
## 此屏幕用于显示 renpy.input。prompt 参数用于传递文本提示。
##
## 此屏幕必须创建一个 id 为 input 的输入可视控件来接受各种输入参数。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## 选择屏幕 ########################################################################
##
## 此屏幕用于显示由 menu 语句生成的游戏内选项。参数 items 是一个对象列表，每个对
## 象都有字幕和动作字段。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#choice

screen choice(items):
    style_prefix "choice"
    default hovered_hint = None
    $ _compact = (len(items) >= 6)

    vbox:
        xalign 0.5
        yalign (0.39 if _compact else 0.42)
        spacing (11 if _compact else 15)

        for i in items:
            $ _cap_title, _cap_hint = split_choice_caption(i.caption)
            button at ui_choice_pop:
                xalign 0.5
                xsize 980
                yminimum (58 if _compact else 68)
                padding ((28, 11) if _compact else (32, 15))
                background Frame("gui/ui_kit/choice_idle.png", 24, 18)
                hover_background Frame("gui/ui_kit/choice_hover.png", 24, 18)
                hover_sound "audio/sfx/sfx_menu_hover.wav"
                activate_sound "audio/sfx/sfx_choice_click.wav"
                hovered SetScreenVariable("hovered_hint", _cap_hint if _cap_hint else None)
                unhovered SetScreenVariable("hovered_hint", None)
                action i.action

                text _cap_title:
                    xalign 0.5
                    yalign 0.5
                    text_align 0.5
                    size (27 if _compact else 30)
                    bold True
                    color "#fff8fa"
                    hover_color "#fff2a8"
                    outlines [ (2, "#1f0814e8", 1, 1) ]

        # 选项区正下方固定高度悬停小字条（零抖动、不遮挡其他选项）
        fixed:
            xalign 0.5
            xsize 1280
            ysize 66
            if hovered_hint:
                frame at ui_hint_fade:
                    xalign 0.5
                    yalign 0.5
                    xmaximum 1240
                    padding (22, 8)
                    background UI_PANEL_HUD
                    text hovered_hint:
                        xalign 0.5
                        yalign 0.5
                        text_align 0.5
                        size 19
                        color "#f7e6b5"
                        outlines [ (1, "#1a0c12e0", 1, 1) ]


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## 快捷菜单屏幕 ######################################################################
##
## 快捷菜单显示于游戏内，以便于访问游戏外的菜单。

screen quick_menu():

    ## 确保该菜单出现在其他屏幕之上，
    zorder 100

    if quick_menu:
        frame:
            xalign 0.5
            yalign 0.996
            padding (24, 4)
            background UI_QUICK_PILL

            hbox:
                style_prefix "quick"
                spacing 10
                yalign 0.5

                textbutton _("回退") hover_sound "audio/sfx/sfx_menu_hover.wav" action Rollback()
                textbutton _("历史") hover_sound "audio/sfx/sfx_menu_hover.wav" action ShowMenu('history')
                textbutton _("快进") hover_sound "audio/sfx/sfx_menu_hover.wav" action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("自动") hover_sound "audio/sfx/sfx_menu_hover.wav" action Preference("auto-forward", "toggle")
                textbutton _("保存") hover_sound "audio/sfx/sfx_menu_hover.wav" action ShowMenu('save')
                textbutton _("快存") hover_sound "audio/sfx/sfx_menu_hover.wav" action QuickSave()
                textbutton _("快读") hover_sound "audio/sfx/sfx_menu_hover.wav" action QuickLoad()
                textbutton _("设置") hover_sound "audio/sfx/sfx_menu_hover.wav" action ShowMenu('preferences')


## 此代码确保只要用户没有主动隐藏界面，就会在游戏中显示 quick_menu 屏幕。
define config.overlay_screens += [ "quick_menu" ]

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## 标题和游戏菜单屏幕
################################################################################

## 导航屏幕 ########################################################################
##
## 该屏幕包含在标题菜单和游戏菜单中，并提供导航到其他菜单，以及启动游戏。

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("开始游戏") action Start()
            textbutton _("烟雨回想室") action Show("gallery_screen")
            if is_debug_panel_enabled():
                textbutton _("开发者测试台") action Start("debug_sandbox_entry")

        else:

            textbutton _("历史") action ShowMenu("history")

            textbutton _("保存") action ShowMenu("save")

        textbutton _("读取游戏") action ShowMenu("load")

        textbutton _("设置") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("结束回放") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("标题菜单") action MainMenu()

        textbutton _("关于") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## “帮助”对移动设备来说并非必需或相关。
            textbutton _("帮助") action ShowMenu("help")

        if renpy.variant("pc"):

            ## 退出按钮在 iOS 上是被禁止使用的，在安卓和网页上也不是必要的。
            textbutton _("退出") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## 标题菜单屏幕 ######################################################################
##
## 用于在 Ren'Py 启动时显示标题菜单。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#main-menu

## 标题菜单动效与绯色六美开场屏幕 ################################################

transform mm_btn_lively:
    xoffset 0
    on hover:
        easeout_back 0.18 xoffset 16
    on idle:
        easein_quad 0.14 xoffset 0

transform mm_link_lively:
    yoffset 0
    on hover:
        easeout_quad 0.14 yoffset -3
    on idle:
        easein_quad 0.12 yoffset 0

transform mm_pill_lively:
    yoffset 0
    zoom 1.0
    on hover:
        easeout_back 0.16 yoffset -8 zoom 1.14
    on idle:
        easein_quad 0.14 yoffset 0 zoom 1.0

transform mm_heroine_pose(cx, cy, z, delay_t, focused=False):
    xanchor 0.5
    yanchor 1.0
    xpos cx
    ypos cy
    zoom (z + 0.045 if focused else z)
    yoffset (-14 if focused else 0)
    alpha (1.0 if focused else 0.90)
    pause delay_t
    block:
        easein_quad 2.3 yoffset (-20 if focused else -6)
        easeout_quad 2.3 yoffset (-14 if focused else 0)
        repeat

transform mm_petal_drift(sx, dur, dx, delay_t):
    xpos sx
    ypos -45
    alpha 0.0
    rotate 0
    pause delay_t
    block:
        xpos sx
        ypos -45
        alpha 0.0
        rotate 0
        parallel:
            linear dur ypos 1120 xpos (sx + dx)
        parallel:
            linear 1.0 alpha 0.88
            pause max(0.5, dur - 2.2)
            linear 1.2 alpha 0.0
        parallel:
            linear dur rotate 260
        repeat

transform mm_orb_float(ox, oy, dur, delay_t):
    xpos ox
    ypos oy
    alpha 0.25
    zoom 0.85
    pause delay_t
    block:
        easein_quad dur yoffset -22 alpha 0.85 zoom 1.15
        easeout_quad dur yoffset 0 alpha 0.25 zoom 0.85
        repeat

transform mm_title_glow:
    yoffset 0
    block:
        easein_quad 2.6 yoffset -4
        easeout_quad 2.6 yoffset 0
        repeat

screen main_menu():

    ## 此语句可确保替换掉任何其他菜单屏幕。
    tag menu

    default mm_focus = "xiao"

    # 1. 江南月夜桃花底图 + 绯霞绛紫暧昧微醺氛围蒙版
    add gui.main_menu_background
    add "gui/main_menu_ui/allure_overlay.png"

    # 2. 背景暖绯烛火流萤光斑
    add "gui/main_menu_ui/glow_orb.png" at mm_orb_float(620, 210, 2.8, 0.0)
    add "gui/main_menu_ui/glow_orb.png" at mm_orb_float(1060, 140, 3.3, 0.7)
    add "gui/main_menu_ui/glow_orb.png" at mm_orb_float(1480, 185, 2.6, 1.2)
    add "gui/main_menu_ui/glow_orb.png" at mm_orb_float(1790, 290, 3.1, 0.4)
    add "gui/main_menu_ui/glow_orb.png" at mm_orb_float(840, 320, 3.5, 1.5)

    # 3. 首页六位佳人全员同框（后排三侠女错落环绕 + 前排三红颜 C 位，彼此不遮脸）
    # 后排：顾清霜（左后）、沈听雨（中右后）、陆晚晴（最右后）
    add "images/sprites/sprite_gu.png" at mm_heroine_pose(715, 1085, 0.80, 0.3, mm_focus == "gu")
    add "images/sprites/sprite_shen.png" at mm_heroine_pose(1355, 1085, 0.80, 0.9, mm_focus == "shen")
    add "images/sprites/sprite_lu.png" at mm_heroine_pose(1745, 1090, 0.80, 1.4, mm_focus == "lu")

    # 前排：苏清雪（前左）、柳如烟（前右）、小桃（正中暖光 C 位）
    add "images/sprites/sprite_lin.png" at mm_heroine_pose(935, 1126, 0.93, 0.6, mm_focus == "lin")
    add "images/sprites/sprite_liu.png" at mm_heroine_pose(1545, 1128, 0.93, 1.1, mm_focus == "liu")
    add "images/sprites/expr/sprite_xiao_happy.png" at mm_heroine_pose(1215, 1134, 0.96, 0.0, mm_focus == "xiao")

    # 4. 前景轻柔飘落桃花瓣（轻量 ATL 粒子）
    add "gui/main_menu_ui/petal_1.png" at mm_petal_drift(680, 9.5, -180, 0.0)
    add "gui/main_menu_ui/petal_2.png" at mm_petal_drift(1120, 11.2, -220, 2.2)
    add "gui/main_menu_ui/petal_1.png" at mm_petal_drift(1540, 8.8, -160, 4.1)
    add "gui/main_menu_ui/petal_2.png" at mm_petal_drift(1860, 10.4, -240, 1.3)
    add "gui/main_menu_ui/petal_1.png" at mm_petal_drift(920, 12.0, -190, 5.8)

    # 5. 左上浪漫绯金题字区
    if gui.show_name:
        vbox at mm_title_glow:
            xpos 56
            ypos 46
            spacing 8

            text "[config.name!t]":
                size 56
                bold True
                color "#ffe6ee"
                outlines [ (4, "#591330e6", 0, 0), (2, "#ffb0ccaa", 0, 0), (2, "#240714cc", 3, 3) ]

            hbox:
                spacing 12
                yalign 0.5
                add Transform("gui/dialogue_themes/ctc_blossom.png", xysize=(24, 24)) yalign 0.5
                text _("一月烟雨 ・ 六美倾心 ・ 绯色古风恋爱志") size 21 bold True color "#ffd6a8" outlines [ (2, "#380d1fe6", 1, 1) ] yalign 0.5

            text "v[config.version]" size 16 color "#f0b8cc" outlines [ (1, "#2b0a18cc", 1, 1) ]

    # 6. 左侧严格等宽（336x60）轻透古风丝绸书签五键阵列
    vbox:
        xpos 54
        ypos 278
        spacing 16

        # 主键：开始游戏（与其余四键严格等宽等高，仅以绯红鎏金高光突出）
        button at mm_btn_lively:
            xysize (336, 60)
            padding (0, 0)
            background "gui/main_menu_ui/ribbon_primary_idle.png"
            hover_background "gui/main_menu_ui/ribbon_primary_hover.png"
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            action Start()
            text _("开始游戏"):
                xpos 68
                yalign 0.5
                size 25
                bold True
                color "#fff6e0"
                outlines [ (2, "#4a0e26e0", 1, 1) ]

        button at mm_btn_lively:
            xysize (336, 60)
            padding (0, 0)
            background "gui/main_menu_ui/ribbon_sub_idle.png"
            hover_background "gui/main_menu_ui/ribbon_sub_hover.png"
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            action ShowMenu("load")
            text _("读取进度"):
                xpos 68
                yalign 0.5
                size 24
                bold True
                color "#ffeaf2"
                outlines [ (2, "#340a1ee0", 1, 1) ]

        button at mm_btn_lively:
            xysize (336, 60)
            padding (0, 0)
            background "gui/main_menu_ui/ribbon_sub_idle.png"
            hover_background "gui/main_menu_ui/ribbon_sub_hover.png"
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            action Show("gallery_screen")
            text _("烟雨回想"):
                xpos 68
                yalign 0.5
                size 24
                bold True
                color "#ffe6b8"
                outlines [ (2, "#340a1ee0", 1, 1) ]

        button at mm_btn_lively:
            xysize (336, 60)
            padding (0, 0)
            background "gui/main_menu_ui/ribbon_sub_idle.png"
            hover_background "gui/main_menu_ui/ribbon_sub_hover.png"
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            action ShowMenu("preferences")
            text _("偏好设置"):
                xpos 68
                yalign 0.5
                size 24
                bold True
                color "#ffeaf2"
                outlines [ (2, "#340a1ee0", 1, 1) ]

        if renpy.variant("pc"):
            button at mm_btn_lively:
                xysize (336, 60)
                padding (0, 0)
                background "gui/main_menu_ui/ribbon_sub_idle.png"
                hover_background "gui/main_menu_ui/ribbon_sub_hover.png"
                hover_sound "audio/sfx/sfx_menu_hover.wav"
                action Quit(confirm=False)
                text _("退出游戏"):
                    xpos 68
                    yalign 0.5
                    size 24
                    bold True
                    color "#ffd6dc"
                    outlines [ (2, "#340a1ee0", 1, 1) ]

    # 左下极简轻巧辅助捷径链（关于 ・ 帮助 ・ 开发者测试台）
    hbox:
        xpos 64
        yalign 0.945
        spacing 14

        textbutton _("关于") at mm_link_lively:
            padding (6, 4)
            background None
            hover_sound "audio/sfx/sfx_menu_hover.wav"
            text_size 19
            text_color "#e8c4d4"
            text_hover_color "#ffe699"
            text_outlines [ (2, "#2b0918e0", 1, 1) ]
            action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            text "・" size 20 color "#c98ea8" yalign 0.5
            textbutton _("帮助") at mm_link_lively:
                padding (6, 4)
                background None
                hover_sound "audio/sfx/sfx_menu_hover.wav"
                text_size 19
                text_color "#e8c4d4"
                text_hover_color "#ffe699"
                text_outlines [ (2, "#2b0918e0", 1, 1) ]
                action ShowMenu("help")

        if is_debug_panel_enabled():
            text "・" size 20 color "#c98ea8" yalign 0.5
            textbutton _("测试台") at mm_link_lively:
                padding (6, 4)
                background None
                hover_sound "audio/sfx/sfx_menu_hover.wav"
                text_size 19
                text_color "#d9b8ff"
                text_hover_color "#fff0b3"
                text_outlines [ (2, "#240a33e0", 1, 1) ]
                action Start("debug_sandbox_entry")

    # 7. 右下互动区：六位佳人 Q 版头像切换栏 + 微醺暧昧私语条
    $ _fc_meta = CHAR_META[mm_focus]
    $ _fc_whisper = MAIN_MENU_WHISPERS.get(mm_focus, MAIN_MENU_WHISPERS["xiao"])

    vbox:
        xpos 760
        yalign 0.975
        spacing 8

        hbox:
            xalign 0.5
            spacing 16
            for _mcid in ("gu", "lin", "xiao", "shen", "liu", "lu"):
                $ _mtheme = get_dialogue_theme(_mcid)
                $ _is_sel = (mm_focus == _mcid)
                button at mm_pill_lively:
                    xysize (74, 74)
                    padding (0, 0)
                    background None
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    hovered SetScreenVariable("mm_focus", _mcid)
                    action SetScreenVariable("mm_focus", _mcid)
                    fixed:
                        xysize (74, 74)
                        add Transform(_mtheme["frame"], xysize=(74, 74)) alpha (1.0 if _is_sel else 0.72)
                        if _mtheme["chibi"] and renpy.loadable(_mtheme["chibi"]):
                            add Transform(_mtheme["chibi"], xysize=(64, 64), fit="contain") xalign 0.5 yalign 0.42

        frame:
            xalign 0.5
            xysize (880, 84)
            padding (62, 12)
            background "gui/main_menu_ui/whisper_bar.png"
            vbox:
                xalign 0.5
                yalign 0.5
                spacing 2
                hbox:
                    xalign 0.5
                    spacing 10
                    text "[_fc_meta['name']!t]" size 20 bold True color _fc_meta["color"] outlines [ (2, "#2e081ae0", 1, 1) ]
                    text "・ [_fc_meta['title']!t]" size 17 color "#f7d4e2" yalign 0.65 outlines [ (1, "#2e081ae0", 1, 1) ]
                text "[_fc_whisper!t]" size 19 color "#fff4f8" xalign 0.5 outlines [ (2, "#360a1ee0", 1, 1) ]


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## 游戏菜单屏幕 ######################################################################
##
## 此屏幕列出了游戏菜单的基本共同结构。可使用屏幕标题调用，并显示背景、标题和导
## 航菜单。
##
## scroll 参数可以是 None，也可以是 viewport 或 vpgrid。此屏幕旨在与一个或多个子
## 屏幕同时使用，这些子屏幕将被嵌入（放置）在其中。

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background
    add "gui/main_menu_ui/allure_overlay.png"

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## 导航部分的预留空间。
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"
                background UI_PANEL_DARK
                padding (36, 28)

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("返回"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## 关于屏幕 ########################################################################
##
## 此屏幕提供有关游戏和 Ren'Py 的制作人员和版权信息。
##
## 此屏幕没有什么特别之处，因此它也可以作为一个例子来说明如何制作一个自定义屏
## 幕。

screen about():

    tag menu

    ## 此 use 语句将 game_menu 屏幕包含到了这个屏幕内。子级 vbox 将包含在
    ## game_menu 屏幕的 viewport 内。
    use game_menu(_("关于"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("版本 [config.version!t]\n")

            ## gui.about 通常在 options.rpy 中设置。
            if gui.about:
                text "[gui.about!t]\n"

            text _("引擎：{a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## 读取和保存屏幕 #####################################################################
##
## 这些屏幕负责让用户保存游戏并能够再次读取。由于它们几乎完全一样，因此这两个屏
## 幕都是以第三个屏幕 file_slots 来实现的。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#save https://doc.renpy.cn/zh-
## CN/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("保存"))


screen load():

    tag menu

    use file_slots(_("读取游戏"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("第 {} 页"), auto=_("自动存档"), quick=_("快速存档"))

    use game_menu(title):

        fixed:

            ## 此代码确保输入控件在任意按钮执行前可以获取 enter 事件。
            order_reverse True

            ## 页面名称，可以通过单击按钮进行编辑。
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## 存档位网格。
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%Y-%m-%d %H:%M"), empty=_("空存档位")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## 用于访问其他页面的按钮。
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) 给出 1 到 9 之间的数字。
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("上传同步"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("下载同步"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## 设置屏幕 ########################################################################
##
## 设置屏幕允许用户配置游戏，使其更适合自己。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("设置"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("显示")
                        textbutton _("窗口") action Preference("display", "window")
                        textbutton _("全屏") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("快进")
                    textbutton _("未读文本") action Preference("skip", "toggle")
                    textbutton _("选项后继续") action Preference("after choices", "toggle")
                    textbutton _("忽略转场") action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "radio"
                    label _("语言")
                    for _lang_id, _lang_label in SUPPORTED_LANGUAGES:
                        textbutton _lang_label action Language(_lang_id) substitute False

                ## 可在此处添加 radio_pref 或 check_pref 类型的额外 vbox，以添加
                ## 额外的创建者定义的偏好设置。

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("文字速度")

                    bar value Preference("text speed")

                    label _("自动前进时间")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("音乐音量")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("音效音量")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("测试") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("语音音量")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("测试") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("全部静音"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## 历史屏幕 ########################################################################
##
## 这是一个向用户显示对话历史的屏幕。虽然此屏幕没有什么特别之处，但它必须访问储
## 存在 _history_list 中的对话历史记录。
##
## https://doc.renpy.cn/zh-CN/history.html

screen history():

    tag menu

    ## 避免预缓存此屏幕，因为它可能非常大。
    predict False

    use game_menu(_("历史"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## 此代码可确保如果 history_height 为 None 时仍可正常显示条目。
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## 从 Character 对象中获取叙述角色的文字颜色，如果设置了
                        ## 的话。
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("尚无对话历史记录。")


## 此代码决定了允许在历史记录屏幕上显示哪些标签。

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## 帮助屏幕 ########################################################################
##
## 提供有关键盘和鼠标映射信息的屏幕。它使用其它屏幕（keyboard_help、mouse_help
## 和 gamepad_help）来显示实际的帮助内容。

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("帮助"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("键盘") action SetScreenVariable("device", "keyboard")
                textbutton _("鼠标") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("手柄") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("回车")
        text _("推进对话并激活界面。")

    hbox:
        label _("空格")
        text _("在没有选择的情况下推进对话。")

    hbox:
        label _("方向键")
        text _("导航界面。")

    hbox:
        label _("Esc")
        text _("访问游戏菜单。")

    hbox:
        label _("键盘")
        text _("按住时快进对话。")

    hbox:
        label _("Tab")
        text _("切换对话快进。")

    hbox:
        label _("上一页")
        text _("回退至先前的对话。")

    hbox:
        label _("下一页")
        text _("向前至后来的对话。")

    hbox:
        label "H"
        text _("隐藏用户界面。")

    hbox:
        label "S"
        text _("截图。")

    hbox:
        label "V"
        text _("切换辅助{a=https://doc.renpy.cn/zh-CN/self_voicing.html}机器朗读{/a}。")

    hbox:
        label "Shift+A"
        text _("打开无障碍菜单。")


screen mouse_help():

    hbox:
        label _("左键点击")
        text _("推进对话并激活界面。")

    hbox:
        label _("中键点击")
        text _("隐藏用户界面。")

    hbox:
        label _("右键点击")
        text _("访问游戏菜单。")

    hbox:
        label _("鼠标滚轮上")
        text _("回退至先前的对话。")

    hbox:
        label _("鼠标滚轮下")
        text _("向前至后来的对话。")


screen gamepad_help():

    hbox:
        label _("右扳机键\nA/底键")
        text _("推进对话并激活界面。")

    hbox:
        label _("左扳机键\n左肩键")
        text _("回退至先前的对话。")

    hbox:
        label _("右肩键")
        text _("向前至后来的对话。")

    hbox:
        label _("十字键，摇杆")
        text _("导航界面。")

    hbox:
        label _("开始，向导，B/右键")
        text _("访问游戏菜单。")

    hbox:
        label _("Y/顶键")
        text _("隐藏用户界面。")

    textbutton _("校准") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## 其他屏幕
################################################################################


## 确认屏幕 ########################################################################
##
## 当 Ren'Py 需要询问用户有关确定或取消的问题时，会调用确认屏幕。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## 显示此屏幕时，确保其他屏幕无法输入。
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        background UI_PANEL_ALLURE
        padding (56, 44)
        xalign 0.5
        yalign 0.5

        vbox:
            xalign .5
            yalign .5
            spacing 38

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 60

                textbutton _("确定") at ui_hover_lift:
                    padding (38, 12)
                    background UI_BTN_GOLD_IDLE
                    hover_background UI_BTN_GOLD_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_size 24
                    text_color "#fff6dc"
                    action yes_action

                textbutton _("取消") at ui_hover_lift:
                    padding (38, 12)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_size 24
                    text_color "#ffe8f0"
                    action no_action

    ## 右键点击退出并答复 no（取消）。
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## 快进指示屏幕 ######################################################################
##
## skip_indicator 屏幕用于指示快进正在进行中。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("正在快进")

            text "▶" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▶" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▶" at delayed_blink(0.4, 1.0) style "skip_triangle"


## 此变换用于一个接一个地闪烁箭头。
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## 我们必须使用包含“▶”（黑色右旋小三角）字形的字体。
    font "DejaVuSans.ttf"


## 通知屏幕 ########################################################################
##
## 通知屏幕用于向用户显示消息。（例如，当游戏快速保存或进行截屏时。）
##
## https://doc.renpy.cn/zh-CN/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL 模式屏幕 ####################################################################
##
## 此屏幕用于 NVL 模式的对话和菜单。
##
## https://doc.renpy.cn/zh-CN/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## 在 vpgrid 或 vbox 中显示对话框。
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## 显示菜单，如果给定的话。如果 config.narrator_menu 设置为 True，则菜单
        ## 可能显示不正确。
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## 此语句控制一次可以显示的 NVL 模式条目的最大数量。
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## 对话气泡屏幕 ######################################################################
##
## 对话气泡屏幕用于以对话气泡的形式向玩家显示对话。对话气泡屏幕的参数与 say 屏幕
## 相同，必须创建一个 id 为 what 的可视控件，并且可以创建 id 为 namebox、who 和
## window 的可视控件。
##
## https://doc.renpy.cn/zh-CN/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## 移动设备界面
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## 由于可能没有鼠标，我们将快捷菜单替换为一个使用更少、更大按钮的版本，这样更容
## 易触摸。
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("回退") action Rollback()
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton _("菜单") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
