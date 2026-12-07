# ==============================================================================
# 静态设定模块 ・ 角色立绘声明、背景声明、核心常量与七位核心人物档案
# （修改人物小传、性格、行为习惯、私密癖好、日程与最心动姿态请改此文件）
# ==============================================================================

# 角色立绘图像声明（透明底高清古风全身立绘）
image hero = "images/sprites/sprite_player.png"
image lin = "images/sprites/sprite_lin.png"
image liu = "images/sprites/sprite_liu.png"
image xiao = "images/sprites/sprite_xiao.png"
image xiao_happy = "images/sprites/expr/sprite_xiao_happy.png"
image xiao_blush = "images/sprites/expr/sprite_xiao_blush.png"
image xiao_pout = "images/sprites/expr/sprite_xiao_pout.png"
image gu = "images/sprites/sprite_gu.png"
image shen = "images/sprites/sprite_shen.png"
image lu = "images/sprites/sprite_lu.png"

# 风月 / 成人专属闺房轻纱立绘（物理隔离于 game/images/adult/sprites/）
image lin_adult = "images/adult/sprites/sprite_lin_adult.png"
image lin_adult_shy = "images/adult/sprites/sprite_lin_adult_shy.png"
image lin_adult_bliss = "images/adult/sprites/sprite_lin_adult_bliss.png"
image liu_adult = "images/adult/sprites/sprite_liu_adult.png"
image liu_adult_shy = "images/adult/sprites/sprite_liu_adult_shy.png"
image liu_adult_bliss = "images/adult/sprites/sprite_liu_adult_bliss.png"
image xiao_adult = "images/adult/sprites/sprite_xiao_adult.png"
image xiao_adult_shy = "images/adult/sprites/sprite_xiao_adult_shy.png"
image xiao_adult_bliss = "images/adult/sprites/sprite_xiao_adult_bliss.png"
image gu_adult = "images/adult/sprites/sprite_gu_adult.png"
image gu_adult_shy = "images/adult/sprites/sprite_gu_adult_shy.png"
image gu_adult_bliss = "images/adult/sprites/sprite_gu_adult_bliss.png"
image shen_adult = "images/adult/sprites/sprite_shen_adult.png"
image shen_adult_shy = "images/adult/sprites/sprite_shen_adult_shy.png"
image shen_adult_bliss = "images/adult/sprites/sprite_shen_adult_bliss.png"
image lu_adult = "images/adult/sprites/sprite_lu_adult.png"
image lu_adult_shy = "images/adult/sprites/sprite_lu_adult_shy.png"
image lu_adult_bliss = "images/adult/sprites/sprite_lu_adult_bliss.png"

# 立绘常用站位变换
transform sprite_center:
    xalign 0.5
    yalign 1.0
    zoom 0.96

transform sprite_right:
    xalign 0.78
    yalign 1.0
    zoom 0.94

transform sprite_left:
    xalign 0.22
    yalign 1.0
    zoom 0.94

# 角色定义（绑定 show_speaker_id 驱动多色 Q 版对话框与专属头像；player 支持开局及随时自定义取名）
define player = Character("[player_name]", color="#ffdf7a", dynamic=True, show_speaker_id="player")
define lin = Character(_("苏清雪"), color="#9ae0ff", show_speaker_id="lin")
define liu = Character(_("柳如烟"), color="#ff96c8", show_speaker_id="liu")
define xiao = Character(_("小桃"), color="#ffd480", show_speaker_id="xiao")
define gu = Character(_("顾清霜"), color="#c6d4ff", show_speaker_id="gu")
define shen = Character(_("沈听雨"), color="#8ef6d8", show_speaker_id="shen")
define lu = Character(_("陆晚晴"), color="#cdf5a4", show_speaker_id="lu")
define merchant = Character(_("货郎老周"), color="#f0ca7d", show_speaker_id="merchant")

init -1 python:
    # 各说话人专属 Q 版对话框主题配置（色系底框 / 名牌 / 头像圆环 / Q 版头像 / 名字字色）
    DIALOGUE_THEME_CFG = {
        "xiao": {
            "box": "gui/dialogue_themes/box_xiao.png",
            "name": "gui/dialogue_themes/name_xiao.png",
            "frame": "gui/dialogue_themes/frame_xiao.png",
            "chibi": "images/chibi/chibi_xiao.png",
            "text_color": "#fff5f8",
            "name_color": "#fff4d6",
            "outline": "#421526e0",
        },
        "lin": {
            "box": "gui/dialogue_themes/box_lin.png",
            "name": "gui/dialogue_themes/name_lin.png",
            "frame": "gui/dialogue_themes/frame_lin.png",
            "chibi": "images/chibi/chibi_lin.png",
            "text_color": "#f2fbff",
            "name_color": "#e6f8ff",
            "outline": "#102840e0",
        },
        "liu": {
            "box": "gui/dialogue_themes/box_liu.png",
            "name": "gui/dialogue_themes/name_liu.png",
            "frame": "gui/dialogue_themes/frame_liu.png",
            "chibi": "images/chibi/chibi_liu.png",
            "text_color": "#fff2f7",
            "name_color": "#ffe8a8",
            "outline": "#400d24e0",
        },
        "gu": {
            "box": "gui/dialogue_themes/box_gu.png",
            "name": "gui/dialogue_themes/name_gu.png",
            "frame": "gui/dialogue_themes/frame_gu.png",
            "chibi": "images/chibi/chibi_gu.png",
            "text_color": "#f2f5ff",
            "name_color": "#e6ecff",
            "outline": "#14183ae0",
        },
        "shen": {
            "box": "gui/dialogue_themes/box_shen.png",
            "name": "gui/dialogue_themes/name_shen.png",
            "frame": "gui/dialogue_themes/frame_shen.png",
            "chibi": "images/chibi/chibi_shen.png",
            "text_color": "#f0fffb",
            "name_color": "#dbfff2",
            "outline": "#0d3030e0",
        },
        "lu": {
            "box": "gui/dialogue_themes/box_lu.png",
            "name": "gui/dialogue_themes/name_lu.png",
            "frame": "gui/dialogue_themes/frame_lu.png",
            "chibi": "images/chibi/chibi_lu.png",
            "text_color": "#f5fff0",
            "name_color": "#eaffd4",
            "outline": "#18331ae0",
        },
        "player": {
            "box": "gui/dialogue_themes/box_player.png",
            "name": "gui/dialogue_themes/name_player.png",
            "frame": "gui/dialogue_themes/frame_player.png",
            "chibi": "images/chibi/chibi_player.png",
            "text_color": "#fff9ee",
            "name_color": "#fff0bd",
            "outline": "#2e1f12e0",
        },
        "merchant": {
            "box": "gui/dialogue_themes/box_merchant.png",
            "name": "gui/dialogue_themes/name_merchant.png",
            "frame": "gui/dialogue_themes/frame_merchant.png",
            "chibi": "images/chibi/chibi_merchant.png",
            "text_color": "#fff7eb",
            "name_color": "#ffe9b8",
            "outline": "#362010e0",
        },
        "default": {
            "box": "gui/dialogue_themes/box_default.png",
            "name": "gui/dialogue_themes/name_default.png",
            "frame": "gui/dialogue_themes/frame_default.png",
            "chibi": None,
            "text_color": "#f8f1e5",
            "name_color": "#f5e3c2",
            "outline": "#1c1511e0",
        },
    }

    PLAYER_NAME_PRESETS = (
        _("林云舟"),
        _("沈清安"),
        _("顾长风"),
        _("少侠"),
    )

    def player_display_name():
        nm = (store.player_name or "").strip() if hasattr(store, "player_name") else ""
        return nm if nm else tr(_("少侠"))

    def set_player_name_input(val):
        store.player_name_input = (val or "")[:8]

    def apply_player_name(raw=None):
        src = store.player_name_input if raw is None else raw
        clean = (src or "").strip().replace("[", "").replace("]", "").replace("{", "").replace("}", "")[:8]
        store.player_name = clean if clean else tr(_("少侠"))
        store.player_name_input = store.player_name
        return store.player_name

    def get_dialogue_theme(speaker_id):
        if speaker_id in DIALOGUE_THEME_CFG:
            return DIALOGUE_THEME_CFG[speaker_id]
        return DIALOGUE_THEME_CFG["default"]

    # 开场首页六位佳人专属暧昧欢迎私语（悬停/点选 Q 版头像或立绘时实时切换）
    MAIN_MENU_WHISPERS = {
        "xiao": _("「少爷可算回来啦……今晚灯火暖融融的，要先牵小桃的手进屋吗？」"),
        "lin": _("「烟雨夜微凉，书阁的灯我一直为你留着……莫让旁人等久了。」"),
        "liu": _("「咯咯，公子目光这么滚烫，是在挑今夜先翻哪位红颜的牌子么？」"),
        "gu": _("「……既踏入这烟雨江湖，你的后背交给我，今夜也别轻易走远。」"),
        "shen": _("「嘘——满镇风声我都打听好了，至于报酬嘛，待会儿关上门再慢慢算。」"),
        "lu": _("「夜露深重，我刚温好安神灵泉与药茶……少侠累了，便来晚晴怀里歇歇吧。」"),
    }

# 3D 风格古风场景背景（19 个子区域与烟雨镇全景图均铺满 1920x1080）
image bg town_bg = Transform("images/town_map.jpg", xysize=(1920, 1080))
image bg ending_bg = Transform("images/rooms/manor_hall.jpg", xysize=(1920, 1080))

image bg academy_day = Transform("images/rooms/academy_hall.jpg", xysize=(1920, 1080))
image bg academy_night = Transform("images/rooms/academy_library.jpg", xysize=(1920, 1080))
image bg academy_library = Transform("images/rooms/academy_library.jpg", xysize=(1920, 1080))
image bg academy_lin_room = Transform("images/rooms/academy_lin_room.jpg", xysize=(1920, 1080))

image bg brothel_day = Transform("images/rooms/brothel_hall.jpg", xysize=(1920, 1080))
image bg brothel_night = Transform("images/rooms/brothel_vip.jpg", xysize=(1920, 1080))
image bg brothel_vip = Transform("images/rooms/brothel_vip.jpg", xysize=(1920, 1080))
image bg brothel_liu_room = Transform("images/rooms/brothel_liu_room.jpg", xysize=(1920, 1080))

image bg hotspring_day = Transform("images/rooms/hotspring_pool.jpg", xysize=(1920, 1080))
image bg hotspring_night = Transform("images/rooms/hotspring_villa.jpg", xysize=(1920, 1080))

image bg forest_day = Transform("images/rooms/forest_stream.jpg", xysize=(1920, 1080))
image bg forest_night = Transform("images/rooms/forest_hut.jpg", xysize=(1920, 1080))
image bg forest_hut = Transform("images/rooms/forest_hut.jpg", xysize=(1920, 1080))

image bg market_bg = Transform("images/rooms/market_street.jpg", xysize=(1920, 1080))
image bg manor_bg = Transform("images/rooms/manor_hall.jpg", xysize=(1920, 1080))
image bg manor_xiao_room = Transform("images/rooms/manor_xiao_room.jpg", xysize=(1920, 1080))

# 核心只读常量
define MAX_DAYS = 30
define PERIODS = ("上午", "下午", "夜晚")
define WEATHERS = ("晴朗", "烟雨", "骤雨")
define MAIN_CHARS = ("lin", "liu", "xiao")
define KNIGHT_CHARS = ("gu", "shen", "lu")
define CHAR_ORDER = ("lin", "liu", "xiao", "gu", "shen", "lu")

init -1 python:
    PLAYER_PROFILE = {
        "name": _("少侠"),
        "title": _("烟雨镇新客 ・ 遗匣追查人"),
        "color": "#f5d061",
        "sprite": "images/sprites/sprite_player.png",
        "bio": _("出身没落书香武门，携五十两盘缠与一柄旧剑踏入烟雨镇。为查明一月后府衙启封的旧宅遗匣真相而来，却在江南烟雨间与三位红颜、三位江湖侠女结下难解情缘。"),
        "personality": _("温润洒脱而不失锋芒，重情守义、进退有度；既能于书院论学、溪畔垂钓，亦敢于月夜横剑破敌、于红颜危难时挺身担当。"),
        "habits": _("清晨习惯于府邸庭院吐纳舒筋；随身常备桂花糕与鱼饵，遇到佳人私托总记在心头第一时间去办；遇事沉着，唯有被数位佳人同时打趣时会微微耳热。"),
        "fetish_hint": _("欣赏各具风骨的红颜与侠女，偏爱在烟雨微凉的夜晚与知己围炉对饮、细水长流。"),
        "fetish": _("【反差心动 ・ 默契共鸣】最难抗拒冷艳佳人卸下伪装时的瞬间娇羞，亦偏爱在暗处屏息心跳的刺激感与双方心意同步的完美契合。"),
    }

    CHAR_META = {
        "lin": {
            "name": _("苏清雪"),
            "role": "main",
            "title": _("清风书院才女"),
            "color": "#7ec8e3",
            "avatar": "images/avatars/avatar_lin.jpg",
            "sprite": "images/sprites/sprite_lin.png",
            "adult_sprite": "images/adult/sprites/sprite_lin_adult.png",
            "schedule": _("上午书院讲堂、下午藏经阁；突破20后夜晚居【清雪闺房】"),
            "desc": _("书院执卷人，外冷内热，暗中追查苏家旧案。"),
            "bio": _("江南书香名门苏氏之后。七年前苏家因旧宅遗匣一案遭权贵构陷没落，她隐姓埋名入清风书院执掌藏经阁，一面授业清修，一面借翻检前朝县志暗查父亲蒙冤铁证。"),
            "personality": _("外冷内热、清高克己，言语疏离而守礼；实则心思极细，一旦交付真心便孤注一掷、死心塌地，藏着强烈的占有欲与反差娇羞。"),
            "habits": _("研读时总爱用玉指轻捻袖口或书角；每次动心或窘迫时会下意识端起早已凉透的清茶抿一口来掩饰；书案笔墨摆放分毫不差，唯独允许你碰她的端溪砚。"),
            "fetish_hint": _("对沉香墨气与耳畔低沉书声毫无招架之力，越是庄重肃穆的书案前越容易心神失守。"),
            "fetish": _("【礼教反差 ・ 书阁偷欢】平日越端庄守礼，私下越迷恋被信任之人打破规矩的禁忌悸动；极度敏感于耳廓轻吻与被从背后环腰握着执笔，在书院屏风暗处压低呼吸的背德感最令她浑身酥软。"),
            "fav_pose": "pose_screen",
        },
        "liu": {
            "name": _("柳如烟"),
            "role": "main",
            "title": _("醉红楼头牌"),
            "color": "#ff7eb6",
            "avatar": "images/avatars/avatar_liu.jpg",
            "sprite": "images/sprites/sprite_liu.png",
            "adult_sprite": "images/adult/sprites/sprite_liu_adult.png",
            "schedule": _("下午红楼花厅/如烟闺房，夜晚二楼雅间/如烟闺房"),
            "desc": _("八面玲珑、消息灵通，实则借商旅账目寻脱身之机。"),
            "bio": _("原是官宦乐师之女，家变后流落烟雨镇醉红楼，凭一曲《烟雨词》与过人胆识成为红楼头牌。表面周旋于豪商权贵之间，暗中却默默攒银录账，只待寻得可托付之人赎身脱籍、脱离樊笼。"),
            "personality": _("八面玲珑、风情万种、擅长以退为进撩拨人心；看似游刃有余、嘴上不饶人，实则最怕虚情假意，被真心直球反攻时反而瞬间败下阵来。"),
            "habits": _("笑时习惯用团扇半遮红唇、眼波先流转半拍再开口；夜深独处爱对镜慢梳长发、在颈侧与腕间轻点兰麝香膏；见你来时总会故意先逗你几句，再悄悄替你温好酒。"),
            "fetish_hint": _("嘴上爱占上风，实则极度贪恋被人霸道揽入怀中、不容推拒的踏实安全感。"),
            "fetish": _("【主从逆转 ・ 红烛罗帐】人前习惯掌控全场，私下却偏爱卸下强撑的防备，被心上人反客为主轻扣手腕、以丝带轻束于红烛罗帐之间；极度迷恋慢节奏的颈侧轻吻与柔声唤她真名。"),
            "fav_pose": "pose_curtain",
        },
        "xiao": {
            "name": _("小桃"),
            "role": "main",
            "title": _("府中贴身侍女"),
            "color": "#ffd166",
            "avatar": "images/avatars/avatar_xiao.jpg",
            "sprite": "images/sprites/sprite_xiao.png",
            "adult_sprite": "images/adult/sprites/sprite_xiao_adult.png",
            "schedule": _("上午温泉浴池、下午集市主街、夜晚府邸【小桃闺房】"),
            "desc": _("元气伶俐、寸步相随，幼时曾见过旧宅秘事。"),
            "bio": _("自幼在少侠旧宅长大的孤女，当年宅变后一路追随少爷来到烟雨镇打理府邸起居。看似天真无忧，实则幼时曾亲眼目睹神秘人出入旧宅秘道，一直小心翼翼替少爷守着这方温暖小家。"),
            "personality": _("元气伶俐、单纯赤诚、极度粘人又爱吃醋；只要少爷夸她一句便能开心一整天，为了帮上忙常常逞强，是最毫无保留把整颗心交给你的人。"),
            "habits": _("高兴时会轻快地原地转半圈、发带跟着晃动；睡前总要确认你房中灯火熄了才肯回房；做桂花糕时爱偷尝第一口，脸上沾了甜粉还浑然不觉。"),
            "fetish_hint": _("极其依赖肢体亲近与头顶轻抚，哪怕只是牵手或靠在肩头听你心跳便会耳根通红。"),
            "fetish": _("【全心侍奉 ・ 撒娇依赖】天生带着极强的侍奉欲与被宠溺渴求，喜欢穿着柔软寝衣蜷缩在少爷怀里被从头到脚温柔哄宠；对贴身拥抱、轻抚发丝与听少爷在耳边说「只看着你」毫无抵抗力。"),
            "fav_pose": "pose_basic",
        },
        "gu": {
            "name": _("顾清霜"),
            "role": "knight",
            "title": _("断刀侠女"),
            "color": "#b8c9ff",
            "avatar": "images/avatars/avatar_gu.jpg",
            "sprite": "images/sprites/sprite_gu.png",
            "adult_sprite": "images/adult/sprites/sprite_gu_adult.png",
            "schedule": _("白日烟雨溪畔练刀，夜晚居野外【溪林竹舍】"),
            "desc": _("背负断刀的冷艳退隐女侠，知晓当年旧宅委托惨变。"),
            "bio": _("曾名动江湖的冷锋女刀客，三年前因接下一桩护送烟雨镇旧宅秘卷的委托而遭黑道设伏，佩刀折断、同门星散。此后隐居烟雨溪林竹舍日夜磨砺残刃，只为查明幕后黑手、了结旧怨。"),
            "personality": _("冷艳孤傲、寡言少语、恩怨分明；外在如寒冰铁石般生人勿近，内心却极度重情守诺，面对温柔照料往往手足无措、嘴硬心软。"),
            "habits": _("不论晴雨每日白日必在溪畔练刀百式；坐下时习惯背靠墙壁、断刀横置触手可及之处；喝烈酒从不用小杯，只有在你替她上药时会乖乖低头不再躲闪。"),
            "fetish_hint": _("越是强硬的攻势越会激起她的战意，唯有以柔克刚的贴身照料与并肩破敌才能彻底融化她的冰壳。"),
            "fetish": _("【强强臣服 ・ 体温贪恋】常年独行风霜令她极度渴望滚烫的体温与旗鼓相当的征服感；迷恋切磋力竭或温泉解乏后卸下防备的相拥，尤其沉溺于被强者稳稳按住手腕、在热雾水声中融化冷傲伪装的反差悸动。"),
            "fav_pose": "pose_spring",
        },
        "shen": {
            "name": _("沈听雨"),
            "role": "knight",
            "title": _("青衣女密探"),
            "color": "#8ef0d0",
            "avatar": "images/avatars/avatar_shen.jpg",
            "sprite": "images/sprites/sprite_shen.png",
            "adult_sprite": "images/adult/sprites/sprite_shen_adult.png",
            "schedule": _("上午集市茶摊、下午野外【青松林地】、夜晚醉红楼雅间"),
            "desc": _("佩剑摇扇的江湖百晓生，暗查京城权贵截匣动向。"),
            "bio": _("江湖情报网「青衣楼」在江南一带的王牌暗探，手持折扇、腰佩软剑。表面是爱听戏品茶的洒脱游侠，实则奉命潜入烟雨镇紧盯京城权贵截夺遗匣的动向。"),
            "personality": _("机敏狡黠、笑里藏锋、最爱试探人心与掌控情报；表面玩世不恭从不吃亏，唯有遇上同样聪慧且真心护她的少侠时，才会收起所有面具露出少见的娇俏真性情。"),
            "habits": _("思索或算计他人时折扇敲击掌心节奏极稳；习惯记住每个人的脚步声与茶杯摆放习惯；每次说完真话后总爱加一句玩笑来试探你的反应。"),
            "fetish_hint": _("平日习惯看透别人，反倒对出其不意的反撩与被当面拆穿心事毫无抵抗力。"),
            "fetish": _("【险境心跳 ・ 暗处调情】骨子里流着密探嗜险的血，极度迷恋在半公开雅间、屏风隔墙等随时可能被察觉的紧张氛围里偷尝禁果；享受与心上人唇枪舌剑的暧昧博弈，越是危险屏息的时刻越令她兴奋沉醉。"),
            "fav_pose": "pose_screen",
        },
        "lu": {
            "name": _("陆晚晴"),
            "role": "knight",
            "title": _("云游医仙"),
            "color": "#c6f09e",
            "avatar": "images/avatars/avatar_lu.jpg",
            "sprite": "images/sprites/sprite_lu.png",
            "adult_sprite": "images/adult/sprites/sprite_lu_adult.png",
            "schedule": _("上午书院藏经阁、下午后山药坡、夜晚野外【药泉别院】"),
            "desc": _("背负药篓的温润女医侠，精通奇门机关与古籍密墨。"),
            "bio": _("出身隐世药谷的奇门医侠，通晓古方本草与机关秘墨。因追寻一味传闻藏于烟雨镇旧宅的失传药录而云游至此，常在后山药坡采露、于药泉别院悬壶济世。"),
            "personality": _("温润如玉、悲悯沉静、处变不惊；看似清雅无欲、总带着包容笑意，实则对人体经络与情欲反应有着医者特有的好奇与细腻掌控欲。"),
            "habits": _("与人交谈时会不自觉观察对方气色与脉象；衣袖间常年萦绕清苦草木与兰露幽香；制药前必净手焚香，唯独为你诊脉时指尖会在你腕间多停两息。"),
            "fetish_hint": _("习惯照料世人，却极少被人反过来呵护；一旦被你温柔照料或贴近轻嗅她颈间药香便会悄然动情。"),
            "fetish": _("【经络感官 ・ 药泉慢调】作为精通穴位与香药的医者，极其偏爱循序渐进的感官挑逗与温热药泉中的贴身摩挲；擅长用推拿点穴与熏香慢慢拉长彼此的悸动，享受在热雾药香中将心上人彻底融化的绵长欢愉。"),
            "fav_pose": "pose_spring",
        },
    }

