# ==============================================================================
# 烟雨镇 ・ 六位佳人专属每日小游戏 & 少侠晨跑吐纳模块
# ------------------------------------------------------------------------------
# 全部小游戏统一返回："great"（大成功） / "success"（成功） / "fail"（未达标）
#   1. 苏清雪：书院算筹・考较问答（限时数学/古风常识快答）
#   2. 柳如烟：红楼拍花牌・花魁博戏（三系克制 + 蓄力拍翻三局两胜）
#   3. 小桃  ：灶间刷碗・府邸家务（限时擦净青花碗碟 + 避开滚烫茶沫）
#   4. 顾清霜 / 少侠：溪畔练体 / 庭院晨跑（左右交替节奏吐纳锻体）
#   5. 沈听雨：竹林捕萤・捉虫特训（暗夜盯准停歇发光瞬间扑网捕虫）
#   6. 陆晚晴：药庐辨草・翻牌配伍（开局预览 + 4x3 药匣记忆配对）
# ==============================================================================

# 运行期状态变量（全部 default 声明确保 Rollback 安全）
default dmg_timer = 0.0
default dmg_feedback = ""
default mg_result_defer = False
default last_mg_summary = None

# 1. 苏清雪算筹问答状态（简单口算 + 48 题常识/史评大题库 + 清雪点拨 + 速答连击）
default dmg_math_qs = []
default dmg_math_idx = 0
default dmg_math_right = 0
default dmg_math_qtime = 14.0
default dmg_math_qmax = 14.0
default dmg_math_combo = 0
default dmg_math_max_combo = 0
default dmg_math_hint_used = False
default dmg_math_elim = []
default dmg_math_bonus_lit = 0
default dmg_math_seen_ids = []

# 2. 柳如烟拍花牌状态（押注叫阵 + 观色识牌 + 金心一掌震翻）
default dmg_card_round = 1
default dmg_card_pwin = 0
default dmg_card_lwin = 0
default dmg_card_phase = "pick"   # pick / slap
default dmg_card_liu = 0          # 0梅 / 1兰 / 2竹
default dmg_card_hidden = False
default dmg_card_player = -1
default dmg_card_zone_w = 30.0
default dmg_card_pos = 10.0
default dmg_card_dir = 1
default dmg_card_peek_used = False
default dmg_card_bet = False
default dmg_card_silver_net = 0
default dmg_card_crits = 0

# 3. 小桃灶间刷碗状态（左右键分工 + 污渍点位 + 手滑救碗 QTE + 飘字/动效/收尾缓冲）
default dmg_dish_stage = 0
default dmg_dish_spots = []
default dmg_dish_breaks = 0
default dmg_dish_slip = 0.0
default dmg_dish_slip_max = 1.25
default dmg_dish_slip_guard = 0.0
default dmg_dish_slip_cd = 3.2
default dmg_dish_combo = 0
default dmg_dish_max_time = 18.0
default dmg_dish_sp = 0
default dmg_dish_aff = 0
default dmg_dish_saved = 0
default dmg_dish_pop_time = ""
default dmg_dish_pop_sp = ""
default dmg_dish_pop_cd = 0.0
default dmg_dish_floats = []
default dmg_dish_fseq = 0
default dmg_dish_qte_fx = ""
default dmg_dish_qte_fx_cd = 0.0
default dmg_dish_qte_seq = 0
default dmg_dish_clean_flash = 0.0
default dmg_dish_mood = "happy"
default dmg_dish_mood_cd = 0.0
default dmg_dish_pending_end = ""
default dmg_dish_end_cd = 0.0

# 4. 顾清霜 / 少侠节奏练体状态（连步加速 + 空格爆发冲刺 QTE）
default dmg_run_pace = 50.0
default dmg_run_prog = 0.0
default dmg_run_last_side = ""
default dmg_run_overloads = 0
default dmg_run_mode = "gu"
default dmg_run_streak = 0
default dmg_run_max_streak = 0
default dmg_run_burst = 0.0
default dmg_run_burst_cd = 4.2
default dmg_run_bursts_hit = 0

# 5. 沈听雨竹林捕萤状态（20fps 动态飘飞 + 毒蜂陷阱 + 左右键分工 + 空格引萤灯笼 + 虫获卖银）
default dmg_bugs = []             # [{"x":float, "y":float, "vx":float, "vy":float, "kind":"firefly"|"gold"|"wasp", "state":"fly"|"rest", "cd":float}, ...]
default dmg_bug_score = 0
default dmg_bug_fireflies = 0
default dmg_bug_gold_got = 0
default dmg_bug_combo = 0
default dmg_bug_max_combo = 0
default dmg_bug_sp = 0
default dmg_bug_aff = 0
default dmg_bug_lantern_cd = 0.0
default dmg_bug_lantern_active = 0.0
default dmg_bug_floats = []
default dmg_bug_fseq = 0
default dmg_bug_net_x = 0
default dmg_bug_net_y = 0
default dmg_bug_net_cd = 0.0
default dmg_bug_net_seq = 0
default dmg_bug_pending_end = ""
default dmg_bug_end_cd = 0.0
default dmg_bug_est_silver = 0
default dmg_bug_rush_notified = False

# 6. 陆晚晴药庐翻牌配伍状态（连配加时 + 闻香识药高亮 + 赠药入囊）
default dmg_herbs = []            # [{"kind":..., "label":..., "flipped":bool, "matched":bool}, ...]
default dmg_herb_sel = []
default dmg_herb_lock = 0.0
default dmg_herb_moves = 0
default dmg_herb_preview = 0.0
default dmg_herb_combo = 0
default dmg_herb_max_combo = 0
default dmg_herb_hint_used = False
default dmg_herb_hint_pair = []
default dmg_herb_hint_cd = 0.0
default dmg_herb_gift_name = ""

init python:
    import math
    # ==========================================================================
    # 1. 苏清雪：书院算筹・考较问答（简单算式口算 + 48 题常识与史评大题库 + 点拨/连击）
    # ==========================================================================
    MATH_LORE_POOL = (
        # --- 一、古今文化、节气、诗词与烟雨镇风物常识（26 题） ---
        {
            "id": "c01",
            "q": __("古时一日分十二时辰，每逢深夜「子时」对应现今哪一时间段？"),
            "opts": [__("夜半十一点至次日一点"), __("清晨五点至七点"), __("正午十一点至一点"), __("傍晚七点至九点")],
            "ans": 0,
        },
        {
            "id": "c02",
            "q": __("文房四宝之中，素有「砚中之王」美誉、苏清雪书案珍藏的是哪一种？"),
            "opts": [__("端溪砚"), __("宣城纸"), __("徽州墨"), __("湖州笔")],
            "ans": 0,
        },
        {
            "id": "c03",
            "q": __("烟雨镇每逢骤雨或烟雨时节，于书院研读经史有何益处？"),
            "opts": [__("才情收益大幅提升"), __("银两凭空翻倍"), __("直接跳至第三十日"), __("免除所有突破试炼")],
            "ans": 0,
        },
        {
            "id": "c04",
            "q": __("名句「青箬笠，绿蓑衣，斜风细雨不须归」描绘的是哪一种闲适雅事？"),
            "opts": [__("溪畔垂钓"), __("山林伐木"), __("红楼品酒"), __("公堂断案")],
            "ans": 0,
        },
        {
            "id": "c05",
            "q": __("传统二十四节气中，标志春季最后一个节气、雨水滋润百谷生长的是哪一个？"),
            "opts": [__("谷雨"), __("清明"), __("惊蛰"), __("立夏")],
            "ans": 0,
        },
        {
            "id": "c06",
            "q": __("古代男子满二十岁行加冠礼，常被称作什么雅称？"),
            "opts": [__("弱冠"), __("而立"), __("不惑"), __("花甲")],
            "ans": 0,
        },
        {
            "id": "c07",
            "q": __("中国传统国画常赞「岁寒三友」，是指哪三种凌寒不凋的植物？"),
            "opts": [__("松、竹、梅"), __("梅、兰、菊"), __("荷、桂、柳"), __("兰、竹、松")],
            "ans": 0,
        },
        {
            "id": "c08",
            "q": __("「落霞与孤鹜齐飞，秋水共长天一色」出自初唐才子王勃哪篇名作？"),
            "opts": [__("《滕王阁序》"), __("《岳阳楼记》"), __("《醉翁亭记》"), __("《兰亭集序》")],
            "ans": 0,
        },
        {
            "id": "c09",
            "q": __("江南三大名楼通常指滕王阁、黄鹤楼以及哪一座名楼？"),
            "opts": [__("岳阳楼"), __("蓬莱阁"), __("鹳雀楼"), __("大观楼")],
            "ans": 0,
        },
        {
            "id": "c10",
            "q": __("古代科举乡试、会试、殿试皆夺第一名，被誉为何种殊荣？"),
            "opts": [__("连中三元"), __("五子登科"), __("探花及第"), __("榜眼折桂")],
            "ans": 0,
        },
        {
            "id": "c11",
            "q": __("「先天下之忧而忧，后天下之乐而乐」出自哪位北宋名臣笔下？"),
            "opts": [__("范仲淹"), __("欧阳修"), __("苏轼"), __("王安石")],
            "ans": 0,
        },
        {
            "id": "c12",
            "q": __("我国传统医学典籍《本草纲目》是由明代哪位医药大家历时近三十年著成？"),
            "opts": [__("李时珍"), __("张仲景"), __("华佗"), __("孙思邈")],
            "ans": 0,
        },
        {
            "id": "c13",
            "q": __("日常饮食中，下列哪种中草药最常用于清热解毒、泡茶降火？"),
            "opts": [__("金银花"), __("生附子"), __("肉桂"), __("干姜")],
            "ans": 0,
        },
        {
            "id": "c14",
            "q": __("天文学里常说的「光年」，本质上是衡量什么的单位？"),
            "opts": [__("距离"), __("时间"), __("亮度"), __("速度")],
            "ans": 0,
        },
        {
            "id": "c15",
            "q": __("地球上昼夜交替现象的根本成因是什么？"),
            "opts": [__("地球自转"), __("地球公转"), __("月球绕地旋转"), __("太阳黑子周期")],
            "ans": 0,
        },
        {
            "id": "c16",
            "q": __("声音无法在以下哪种介质或环境中传播？"),
            "opts": [__("真空"), __("清水"), __("钢铁"), __("空气")],
            "ans": 0,
        },
        {
            "id": "c17",
            "q": __("人体面积最大、承担感知冷暖与抵御病菌屏障的器官是哪一个？"),
            "opts": [__("皮肤"), __("肝脏"), __("肺脏"), __("心脏")],
            "ans": 0,
        },
        {
            "id": "c18",
            "q": __("世界四大洋之中，面积最大、最深的大洋是哪一个？"),
            "opts": [__("太平洋"), __("大西洋"), __("印度洋"), __("北冰洋")],
            "ans": 0,
        },
        {
            "id": "c19",
            "q": __("我国古代「四大发明」除造纸术、印刷术、火药之外，还有哪一项？"),
            "opts": [__("指南针"), __("地动仪"), __("算盘"), __("浑天仪")],
            "ans": 0,
        },
        {
            "id": "c20",
            "q": __("传统重阳节（农历九月初九）除登高赏菊外，民间还有佩戴哪种植物避邪的习俗？"),
            "opts": [__("茱萸"), __("艾草"), __("菖蒲"), __("柳枝")],
            "ans": 0,
        },
        {
            "id": "c21",
            "q": __("「人生自古谁无死，留取丹心照汗青」是哪位南宋民族英雄的绝命明志诗？"),
            "opts": [__("文天祥"), __("岳飞"), __("辛弃疾"), __("陆游")],
            "ans": 0,
        },
        {
            "id": "c22",
            "q": __("成语「破釜沉舟」典出秦末巨鹿之战，主角是哪位历史名将？"),
            "opts": [__("项羽"), __("韩信"), __("霍去病"), __("卫青")],
            "ans": 0,
        },
        {
            "id": "c23",
            "q": __("古代计时常说「一炷香」大约相当于现今多长时间？"),
            "opts": [__("半个时辰左右（约半小时至一小时）"), __("仅仅三秒钟"), __("整整十二个时辰"), __("三天三夜")],
            "ans": 0,
        },
        {
            "id": "c24",
            "q": __("在厨房常识里，热水壶内壁结出的白色水垢，用以下哪种家用调料最易浸泡去除？"),
            "opts": [__("食醋"), __("食盐"), __("白糖"), __("花生油")],
            "ans": 0,
        },
        {
            "id": "c25",
            "q": __("汉代开辟陆上丝绸之路、两度出使西域的著名外交家是谁？"),
            "opts": [__("张骞"), __("班超"), __("玄奘"), __("郑和")],
            "ans": 0,
        },
        {
            "id": "c26",
            "q": __("「醉翁之意不在酒，在乎山水之间也」出自哪位北宋文学家之手？"),
            "opts": [__("欧阳修"), __("柳永"), __("李清照"), __("陆游")],
            "ans": 0,
        },
        # --- 二、历史反思与满清统治弊端批判（22 题，史实确凿、紧扣士林风骨） ---
        {
            "id": "q01",
            "q": __("清初强行推行「剃发易服」，以「留头不留发，留发不留头」血腥镇压反抗，其本质危害在于？"),
            "opts": [__("以暴力摧毁华夏千年衣冠礼制、强行驯化民众气节"), __("只是为了夏季凉快省布料"), __("响应江南百姓主动请愿"), __("为了推广先进纺织机械")],
            "ans": 0,
        },
        {
            "id": "q02",
            "q": __("1645年清军攻破扬州后制造惨绝人寰的「扬州十日」，此前率军死守扬州壮烈殉国的抗清名将是谁？"),
            "opts": [__("史可法"), __("吴三桂"), __("洪承畴"), __("钱谦益")],
            "ans": 0,
        },
        {
            "id": "q03",
            "q": __("清初江南士民反抗剃发令，遭清军与降将李成栋接连屠城，史称哪一血案？"),
            "opts": [__("嘉定三屠"), __("土木之变"), __("靖康之难"), __("安史之乱")],
            "ans": 0,
        },
        {
            "id": "q04",
            "q": __("康雍乾三朝大兴「文字狱」，因一句「清风不识字，何故乱翻书」被处死的清代翰林是谁？"),
            "opts": [__("徐骏"), __("顾炎武"), __("袁枚"), __("纪晓岚")],
            "ans": 0,
        },
        {
            "id": "q05",
            "q": __("乾隆朝胡中藻因诗句「一把心肠论浊清」被罗织杀头，清代文字狱造成的最深远恶果是？"),
            "opts": [__("彻底窒息士林思想自由，令读书人噤若寒蝉、学术转向避世"), __("极大繁荣了明清白话小说创作"), __("让科举公平公正、人才辈出"), __("推动了近代科学自由辩论")],
            "ans": 0,
        },
        {
            "id": "q06",
            "q": __("清代诗人龚自珍写下「九州生气恃风雷，万马齐喑究可哀」，痛斥的是当时怎样的社会病态？"),
            "opts": [__("高压专制与思想禁锢下朝野死气沉沉、人才凋零"), __("驿站马匹数量不足"), __("江南稻田连年歉收"), __("戏曲班社唱腔不够响亮")],
            "ans": 0,
        },
        {
            "id": "q07",
            "q": __("乾隆朝编纂《四库全书》在文化史上饱受史家批判，鲁迅等人指其「寓禁于征」，原因在于？"),
            "opts": [__("借修书之名大规模禁毁、篡改不利于清廷统治的珍贵古籍"), __("纸张质量太差容易受潮"), __("编纂速度太慢未能成书"), __("只收录了西域番邦文献")],
            "ans": 0,
        },
        {
            "id": "q08",
            "q": __("清初为孤立抗清力量，强令东南沿海居民内迁数十里、焚毁村舍田园，史称什么暴政？"),
            "opts": [__("迁界禁海"), __("摊丁入亩"), __("一条鞭法"), __("两税法")],
            "ans": 0,
        },
        {
            "id": "q09",
            "q": __("乾隆二十二年下旨关闭江、浙、闽三海关，仅留广州一处「一口通商」，这一政策的历史恶果是？"),
            "opts": [__("闭关锁国隔绝世界潮流，使中国错失工业革命并沦为落后挨打"), __("让中国迅速建成全球最强远洋舰队"), __("使沿海商民家家富甲天下"), __("彻底杜绝了西方鸦片走私")],
            "ans": 0,
        },
        {
            "id": "q10",
            "q": __("1793年英国马戛尔尼使团带来近代火器与天文仪器，乾隆却傲慢宣称「天朝物产丰盈，无所不有」，折射出？"),
            "opts": [__("满清统治者盲目自大、对世界巨变一无所知的愚昧封闭"), __("当时清军火器已领先欧洲百年"), __("英国有意向清廷学习蒸汽机"), __("乾隆正秘密推进工业化改革")],
            "ans": 0,
        },
        {
            "id": "q11",
            "q": __("清初八旗贵族大规模强占京畿民田、驱赶汉民为奴，史称哪一掠夺性恶政？"),
            "opts": [__("圈地运动（圈地令）"), __("均田制"), __("更名田"), __("青苗法")],
            "ans": 0,
        },
        {
            "id": "q12",
            "q": __("清廷在各省要冲筑「满城」实行满汉分居、旗人享终身俸禄「铁杆庄稼」，这一制度最终导致？"),
            "opts": [__("旗人阶层堕落寄生、消耗巨额国帑且加剧族群隔阂"), __("八旗兵战力百年如一日天下无敌"), __("彻底消除了满汉之间的法律不平等"), __("让江南赋税减免了九成")],
            "ans": 0,
        },
        {
            "id": "q13",
            "q": __("民间谚语「和珅跌倒，嘉庆吃饱」讽刺的是清代哪一顽疾？"),
            "opts": [__("所谓盛世表象下权贵巨贪横行、吏治从根子上腐烂"), __("嘉庆皇帝特别爱吃满汉全席"), __("清代国库粮食连年滞销"), __("和珅生前乐善好施散尽家财")],
            "ans": 0,
        },
        {
            "id": "q14",
            "q": __("清廷中后期愈演愈烈的「捐纳制度」（花银子买官爵），最直接地造成了何种恶果？"),
            "opts": [__("卖官鬻爵泛滥，买官者上任便疯狂搜刮百姓回本"), __("选拔出大批清廉干练的实干官员"), __("大幅提高了科举八股文水平"), __("让寒门学子人人都能当宰相")],
            "ans": 0,
        },
        {
            "id": "q15",
            "q": __("1842年清廷在鸦片战争惨败后签订中国近代史上第一个不平等条约，割让香港岛，它是？"),
            "opts": [__("《南京条约》"), __("《马关条约》"), __("《辛丑条约》"), __("《北京条约》")],
            "ans": 0,
        },
        {
            "id": "q16",
            "q": __("1860年英法联军攻入北京火烧「万园之园」圆明园时，咸丰皇帝采取的举动是？"),
            "opts": [__("仓皇携妃嫔逃往热河行宫，置京城百姓与国宝于不顾"), __("亲率八旗精锐血战通州大胜"), __("立即下诏实行君主立宪"), __("微服潜入江南组织义军")],
            "ans": 0,
        },
        {
            "id": "q17",
            "q": __("甲午战败前夕，慈禧太后竟挪用北洋水师海军军费修缮哪座皇家园林以备祝寿？"),
            "opts": [__("颐和园"), __("避暑山庄"), __("明十三陵"), __("未央宫")],
            "ans": 0,
        },
        {
            "id": "q18",
            "q": __("1895年清廷签订丧权辱国的《马关条约》，除赔款二亿两白银外，还被迫割让了哪片宝岛？"),
            "opts": [__("台湾全岛及所有附属岛屿与澎湖列岛"), __("海南岛"), __("舟山群岛"), __("崇明岛")],
            "ans": 0,
        },
        {
            "id": "q19",
            "q": __("1901年《辛丑条约》签订后，慈禧太后竟厚颜宣称「量中华之物力，结与国之欢心」，暴露了清廷？"),
            "opts": [__("彻底沦为列强统治中国的工具，宁卖国家主权不舍一姓私权"), __("高瞻远瞩的外交大智慧"), __("打算将银两全数返还民间减税"), __("准备立刻发兵收复所有失地")],
            "ans": 0,
        },
        {
            "id": "q20",
            "q": __("1898年戊戌变法被慈禧顽固派血腥扼杀，谭嗣同等人喋血菜市口，说明了什么历史教训？"),
            "opts": [__("腐朽的满清权贵绝不肯放弃既得特权，自上而下的改良已彻底无望"), __("中国百姓当时反对一切学校与报馆"), __("变法持续了整整十年才缓慢结束"), __("康有为和谭嗣同反对兴办实业")],
            "ans": 0,
        },
        {
            "id": "q21",
            "q": __("明末清初思想家黄宗羲在《明夷待访录》中振聋发聩地批判封建帝王专制，提出了哪句千古名言？"),
            "opts": [__("「天下为主，君为客；为天下之大害者，君而已矣」"), __("「宁赠友邦，不予家奴」"), __("「天朝物产丰盈，无所不有」"), __("「祖宗之法不可变」")],
            "ans": 0,
        },
        {
            "id": "q22",
            "q": __("明末清初大儒顾炎武区分「亡国（朝廷易姓）」与「亡天下（文明礼义沦丧）」，凝练为哪句传世箴言？"),
            "opts": [__("「天下兴亡，匹夫有责」"), __("「万般皆下品，惟有读书高」"), __("「量中华之物力，结与国之欢心」"), __("「防民之口，甚于防川」")],
            "ans": 0,
        },
    )

    def dmg_math_make_oral_question():
        """简单轻快的四则算式口算题（一眼可算、节奏明快）。"""
        kind = renpy.random.choice(["add", "sub", "mul", "div", "mix"])
        if kind == "add":
            a = renpy.random.randint(18, 69)
            b = renpy.random.randint(13, 49)
            ans = a + b
            qtxt = trf(_("书院快速口算：{a} + {b} = ？"), a=a, b=b)
        elif kind == "sub":
            a = renpy.random.randint(52, 98)
            b = renpy.random.randint(14, 46)
            ans = a - b
            qtxt = trf(_("书院快速口算：{a} - {b} = ？"), a=a, b=b)
        elif kind == "mul":
            a = renpy.random.randint(6, 16)
            b = renpy.random.randint(3, 9)
            ans = a * b
            qtxt = trf(_("书院快速口算：{a} × {b} = ？"), a=a, b=b)
        elif kind == "div":
            b = renpy.random.randint(3, 9)
            ans = renpy.random.randint(6, 15)
            a = b * ans
            qtxt = trf(_("书院快速口算：{a} ÷ {b} = ？"), a=a, b=b)
        else:
            a = renpy.random.randint(4, 9)
            b = renpy.random.randint(3, 8)
            c = renpy.random.randint(5, 19)
            ans = a * b + c
            qtxt = trf(_("书院快速口算：{a} × {b} + {c} = ？"), a=a, b=b, c=c)

        cand_set = {ans}
        offsets = [-10, -4, -2, -1, 1, 2, 3, 5, 10]
        renpy.random.shuffle(offsets)
        for off in offsets:
            v = ans + off
            if v > 0 and v not in cand_set:
                cand_set.add(v)
            if len(cand_set) >= 4:
                break
        opts = list(cand_set)
        renpy.random.shuffle(opts)
        return {
            "tag": __("口算"),
            "q": qtxt,
            "opts": [str(v) for v in opts],
            "ans": opts.index(ans),
        }

    def dmg_math_build_questions():
        global dmg_math_seen_ids
        qs = [dmg_math_make_oral_question()]

        # 跨局去重抽取 3 道常识 / 历史批判题（优先从未答过的题池中抽取，答过 32 题后自动轮换）
        if len(dmg_math_seen_ids) >= len(MATH_LORE_POOL) - 6:
            dmg_math_seen_ids = []
        avail = [item for item in MATH_LORE_POOL if item["id"] not in dmg_math_seen_ids]
        if len(avail) < 3:
            avail = list(MATH_LORE_POOL)
        # 优先保证每局既有生活/文化常识又有历史反思批判题，体验丰满
        commons = [x for x in avail if x["id"].startswith("c")]
        critics = [x for x in avail if x["id"].startswith("q")]
        picked = []
        if critics:
            picked.append(renpy.random.choice(critics))
        if commons:
            picked.append(renpy.random.choice(commons))
        rem_pool = [x for x in avail if x not in picked]
        renpy.random.shuffle(rem_pool)
        while len(picked) < 3 and rem_pool:
            picked.append(rem_pool.pop())

        for item in picked:
            dmg_math_seen_ids.append(item["id"])
            idx_order = [0, 1, 2, 3]
            renpy.random.shuffle(idx_order)
            tag_lbl = __("史评") if item["id"].startswith("q") else __("常识")
            qs.append({
                "tag": tag_lbl,
                "q": item["q"],
                "opts": [item["opts"][i] for i in idx_order],
                "ans": idx_order.index(item["ans"]),
            })
        renpy.random.shuffle(qs)
        return qs

    def dmg_math_init():
        global dmg_math_qs, dmg_math_idx, dmg_math_right, dmg_math_qtime, dmg_math_qmax
        global dmg_math_combo, dmg_math_max_combo, dmg_math_hint_used, dmg_math_elim, dmg_math_bonus_lit, dmg_feedback
        dmg_math_qs = dmg_math_build_questions()
        dmg_math_idx = 0
        dmg_math_right = 0
        dmg_math_qmax = round(14.0 + get_max_energy() / 20.0, 1)
        dmg_math_qtime = dmg_math_qmax
        dmg_math_combo = 0
        dmg_math_max_combo = 0
        dmg_math_hint_used = False
        dmg_math_elim = []
        dmg_math_bonus_lit = 0
        dmg_feedback = __("苏清雪展卷轻笑：四道口算与文史史评考题，答对三题通关；5 秒内速答奖才情，遇难题可按 H 请我点拨一次！")

    def dmg_math_use_hint():
        global dmg_math_hint_used, dmg_math_elim, dmg_feedback
        if dmg_math_hint_used or dmg_math_idx >= len(dmg_math_qs):
            return
        cur = dmg_math_qs[dmg_math_idx]
        wrongs = [i for i in range(len(cur["opts"])) if i != cur["ans"]]
        renpy.random.shuffle(wrongs)
        dmg_math_elim = wrongs[:2]
        dmg_math_hint_used = True
        renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
        dmg_feedback = __("【清雪点拨！】苏清雪玉指轻敲卷面，替你划去两项谬误干扰项！")

    def dmg_math_tick():
        global dmg_math_qtime
        dmg_math_qtime = max(0.0, dmg_math_qtime - 0.1)
        if dmg_math_qtime <= 0.0:
            dmg_math_answer(-1)

    def dmg_math_answer(opt_idx):
        global dmg_math_idx, dmg_math_right, dmg_math_qtime, dmg_math_qmax
        global dmg_math_combo, dmg_math_max_combo, dmg_math_elim, dmg_math_bonus_lit, dmg_feedback
        if opt_idx in dmg_math_elim:
            return
        cur = dmg_math_qs[dmg_math_idx]
        elapsed = dmg_math_qmax - dmg_math_qtime
        next_bonus_t = 0.0
        if opt_idx == cur["ans"]:
            dmg_math_right += 1
            dmg_math_combo += 1
            if dmg_math_combo > dmg_math_max_combo:
                dmg_math_max_combo = dmg_math_combo
            renpy.sound.play("audio/sfx/sfx_fish_great.wav")
            if elapsed <= 5.0:
                dmg_math_bonus_lit += 1
                next_bonus_t = 2.0
                dmg_feedback = trf(_("【妙思速答 ×{c}！】不到五息一语中的！才情额外 +1，下题加时 +2s！"), c=dmg_math_combo)
            elif dmg_math_combo >= 2:
                dmg_feedback = trf(_("【{c} 连对！】苏清雪眼波盈笑：「见解透彻，颇具士林风骨！」"), c=dmg_math_combo)
            else:
                dmg_feedback = __("苏清雪抿茶轻笑：「切中肯綮，思路比前几日利落多了。」")
        elif opt_idx == -1:
            dmg_math_combo = 0
            renpy.sound.play("audio/sfx/sfx_error.wav")
            dmg_feedback = __("苏清雪轻敲书案：「时辰到了哟，下一题可要抓紧心思。」")
        else:
            dmg_math_combo = 0
            renpy.sound.play("audio/sfx/sfx_error.wav")
            dmg_feedback = trf(_("苏清雪微蹙柳眉：「差了一步，正解应是【{ans}】。」"), ans=tr(cur["opts"][cur["ans"]]))

        dmg_math_idx += 1
        dmg_math_elim = []
        if dmg_math_idx >= len(dmg_math_qs):
            if dmg_math_right >= 4:
                dmg_math_bonus_lit += 2
                renpy.end_interaction("great")
            elif dmg_math_right >= 3:
                renpy.end_interaction("success")
            else:
                renpy.end_interaction("fail")
            return
        dmg_math_qmax = round(14.0 + get_max_energy() / 20.0 + next_bonus_t, 1)
        dmg_math_qtime = dmg_math_qmax

    # ==========================================================================
    # 2. 柳如烟：红楼拍花牌・花魁博戏（三系克制 + 蓄力拍翻）
    #    0=梅, 1=兰, 2=竹 ：梅克兰(0>1)、兰克竹(1>2)、竹克梅(2>0)
    # ==========================================================================
    CARD_SUITS = (
        {"id": 0, "name": _("红梅牌"), "beat": _("克幽兰"), "color": "#ff8ab8", "img": "images/minigames/card_plum.png"},
        {"id": 1, "name": _("幽兰牌"), "beat": _("克青竹"), "color": "#9ecaff", "img": "images/minigames/card_orchid.png"},
        {"id": 2, "name": _("青竹牌"), "beat": _("克红梅"), "color": "#8ef0b0", "img": "images/minigames/card_bamboo.png"},
    )

    CARD_POEM_HINTS = (
        (
            __("柳如烟团扇半遮红唇：「奴家这回藏了一张寒冬凌雪之花……公子可猜得出？」"),
            __("柳如烟轻笑眨眼：「墙角数枝独自开，暗香疏影最相宜——公子猜猜？」"),
            __("柳如烟指尖轻点牌背：「绯红如胭脂、偏爱雪夜傲放的，是哪一张花牌呢？」"),
        ),
        (
            __("柳如烟眼波流转：「空谷幽香、最合奴家闺阁熏香的，是哪一张花牌呢？」"),
            __("柳如烟掩唇娇笑：「王者之香、清雅幽蓝，公子可别猜偏了哟。」"),
            __("柳如烟轻倚香案：「不争桃李艳、独抱空谷芳——这句暗语够直白了吧？」"),
        ),
        (
            __("柳如烟掩唇轻笑：「清风摇影、虚心有节，公子方才在书院外见过哟。」"),
            __("柳如烟摇扇打趣：「宁可食无肉、不可居无它——公子可知是哪张花牌？」"),
            __("柳如烟眉眼弯弯：「岁寒傲雪、青翠挺拔，敲起来还带着脆响呢！」"),
        ),
    )

    def dmg_card_init():
        global dmg_card_round, dmg_card_pwin, dmg_card_lwin
        global dmg_card_peek_used, dmg_card_bet, dmg_card_silver_net, dmg_card_crits
        dmg_card_round = 1
        dmg_card_pwin = 0
        dmg_card_lwin = 0
        dmg_card_peek_used = False
        dmg_card_bet = False
        dmg_card_silver_net = 0
        dmg_card_crits = 0
        dmg_card_setup_round()

    def dmg_card_setup_round():
        global dmg_card_phase, dmg_card_liu, dmg_card_hidden, dmg_card_player, dmg_card_pos, dmg_card_dir, dmg_card_bet, dmg_feedback
        dmg_card_phase = "pick"
        dmg_card_liu = renpy.random.randint(0, 2)
        dmg_card_hidden = (dmg_card_round == 2) or (dmg_card_round == 3 and renpy.random.randint(1, 100) <= 65)
        dmg_card_player = -1
        dmg_card_pos = 10.0
        dmg_card_dir = 1
        dmg_card_bet = False
        if dmg_card_hidden:
            dmg_feedback = renpy.random.choice(CARD_POEM_HINTS[dmg_card_liu])
        else:
            sname = tr(CARD_SUITS[dmg_card_liu]["name"])
            dmg_feedback = trf(_("第 {r} 局：柳如烟亮出【{suit}】！选克制牌可加宽绿区，也可先押 10 两加注叫阵！"), r=dmg_card_round, suit=sname)

    def dmg_card_toggle_bet():
        global dmg_card_bet, dmg_feedback
        if dmg_card_phase != "pick":
            return
        if not dmg_card_bet:
            if silver < 10:
                renpy.sound.play("audio/sfx/sfx_error.wav")
                dmg_feedback = __("行囊不足 10 两银子，无法加注叫阵哦！")
                return
            dmg_card_bet = True
            renpy.sound.play("audio/sfx/sfx_choice_click.wav")
            dmg_feedback = __("【加注叫阵！】本局押注 10 两银子——赢下立赚 +20 两，柳如烟兴致大起！")
        else:
            dmg_card_bet = False
            renpy.sound.play("audio/sfx/sfx_choice_click.wav")
            dmg_feedback = __("已撤回本局加注，稳打稳扎出牌吧。")

    def dmg_card_peek():
        global dmg_card_peek_used, dmg_card_hidden, dmg_feedback
        if dmg_card_peek_used or (not dmg_card_hidden) or dmg_card_phase != "pick":
            return
        dmg_card_peek_used = True
        dmg_card_hidden = False
        renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
        sname = tr(CARD_SUITS[dmg_card_liu]["name"])
        dmg_feedback = trf(_("【观色识牌！】你看穿柳如烟眼波流向——她暗扣的正是【{suit}】！快选克制花牌！"), suit=sname)

    def dmg_card_pick(suit_id):
        global dmg_card_player, dmg_card_phase, dmg_card_zone_w, dmg_feedback
        dmg_card_player = suit_id
        dmg_card_phase = "slap"
        # 克制关系：(player - liu) % 3 == 2 -> 0克1, 1克2, 2克0
        rel = (suit_id - dmg_card_liu) % 3
        if rel == 2:
            dmg_card_zone_w = min(64.0, 50.0 + minigame_energy_zone())
            dmg_feedback = __("【属性克制！】翻牌绿区大幅加宽！瞄准中央金心可触发【惊堂一拍】额外 +10 两！")
        elif rel == 0:
            dmg_card_zone_w = min(46.0, 30.0 + minigame_energy_zone())
            dmg_feedback = __("【同系势均！】稳住手劲，正中金心更有【惊堂一拍】+10 两彩头！")
        else:
            dmg_card_zone_w = min(32.0, 18.0 + minigame_energy_zone())
            dmg_feedback = __("【遭到克制！】绿区缩窄，但若正中金心照样绝地反杀赢彩头！")

    def dmg_card_tick():
        global dmg_card_pos, dmg_card_dir
        if dmg_card_phase != "slap":
            return
        spd = max(1.6, 3.6 * (1.0 - minigame_stamina_slow()))
        dmg_card_pos += dmg_card_dir * spd
        if dmg_card_pos >= 100.0:
            dmg_card_pos = 100.0
            dmg_card_dir = -1
        elif dmg_card_pos <= 0.0:
            dmg_card_pos = 0.0
            dmg_card_dir = 1

    def dmg_card_slap():
        global dmg_card_pwin, dmg_card_lwin, dmg_card_round, dmg_card_silver_net, dmg_card_crits, dmg_feedback
        if dmg_card_phase != "slap":
            return
        half = dmg_card_zone_w * 0.5
        is_crit = (47.2 <= dmg_card_pos <= 52.8)
        if is_crit or ((50.0 - half) <= dmg_card_pos <= (50.0 + half)):
            dmg_card_pwin += 1
            gain_sv = 0
            if dmg_card_bet:
                change_silver(20)
                dmg_card_silver_net += 20
                gain_sv += 20
            if is_crit:
                dmg_card_crits += 1
                change_silver(10)
                dmg_card_silver_net += 10
                gain_sv += 10
                renpy.sound.play("audio/sfx/sfx_fish_great.wav")
                dmg_feedback = trf(_("【惊堂一拍！】正中金心花牌连翻两圈！（立赚彩头 +{sv} 两）柳如烟惊呼掩唇！"), sv=gain_sv)
            else:
                renpy.sound.play("audio/sfx/sfx_wood_chop.wav")
                if gain_sv > 0:
                    dmg_feedback = trf(_("啪！花牌凌空翻转！加注得胜立赚 +{sv} 两，柳如烟娇嗔不依！"), sv=gain_sv)
                else:
                    dmg_feedback = __("啪！花牌凌空翻转！柳如烟娇嗔：「哎呀，公子这掌劲可真不小呢！」")
        else:
            dmg_card_lwin += 1
            renpy.sound.play("audio/sfx/sfx_fish_miss.wav")
            if dmg_card_bet:
                change_silver(-10)
                dmg_card_silver_net -= 10
                dmg_feedback = __("花牌纹丝不动！本局加注 -10 两，柳如烟笑吟吟收起筹码：「多谢公子请茶咯~」")
            else:
                dmg_feedback = __("花牌纹丝不动！柳如烟摇扇轻笑：「差了一寸火候，这局算奴家赢下啦。」")

        if dmg_card_pwin >= 2:
            renpy.end_interaction("great" if (dmg_card_lwin == 0 or dmg_card_crits >= 1) else "success")
            return
        if dmg_card_lwin >= 2:
            renpy.end_interaction("fail")
            return
        dmg_card_round += 1
        dmg_card_setup_round()

    # ==========================================================================
    # 3. 小桃：灶间刷碗・双工具工序 × 污渍点位 × 手滑救碗 QTE
    # ==========================================================================
    DISH_WAVES = (
        {"name": _("青花茶碗"),   "img": "images/minigames/dish_0.jpg", "grease": 2, "char": 0, "foam": 2, "slip_int": 3.8},
        {"name": _("酱油汤盘"),   "img": "images/minigames/dish_1.jpg", "grease": 3, "char": 1, "foam": 1, "slip_int": 3.4},
        {"name": _("薄胎细瓷碟"), "img": "images/minigames/dish_2.jpg", "grease": 2, "char": 1, "foam": 3, "slip_int": 2.9},
        {"name": _("焦底炖锅"),   "img": "images/minigames/dish_3.jpg", "grease": 2, "char": 3, "foam": 1, "slip_int": 3.2},
        {"name": _("描金官窑碗"), "img": "images/minigames/dish_4.jpg", "grease": 3, "char": 2, "foam": 2, "slip_int": 2.6},
    )

    # 7 个精确落在 780x360 俯拍圆碗内部釉面上的污渍中心坐标
    DISH_SPOT_SLOTS = (
        (390, 180),
        (322, 114), (458, 114),
        (296, 184), (484, 184),
        (332, 248), (448, 248),
    )

    def dmg_dish_slip_window():
        return round(1.22 + minigame_stamina_slow() * 0.70, 2)

    def dmg_dishes_spawn_wave(stage_idx):
        global dmg_dish_spots, dmg_dish_slip, dmg_dish_slip_cd
        wave = DISH_WAVES[stage_idx]
        kinds = (["char"] * wave["char"]) + (["grease"] * wave["grease"]) + (["foam"] * wave["foam"])
        slots = list(DISH_SPOT_SLOTS)
        renpy.random.shuffle(slots)
        spots = []
        for idx, k in enumerate(kinds):
            sx, sy = slots[idx]
            spots.append({
                "x": sx + renpy.random.randint(-8, 8),
                "y": sy + renpy.random.randint(-8, 8),
                "kind": k,
                "hp": 2 if k == "char" else 1,
            })
        dmg_dish_spots = spots
        dmg_dish_slip = 0.0
        dmg_dish_slip_cd = wave["slip_int"]

    def dmg_dish_spawn_float(x, y, text_val, color="#ffe066"):
        global dmg_dish_floats, dmg_dish_fseq
        dmg_dish_fseq += 1
        dmg_dish_floats.append({
            "id": dmg_dish_fseq,
            "x": int(x),
            "y": int(y),
            "text": text_val,
            "color": color,
            "life": 0.95,
        })
        if len(dmg_dish_floats) > 10:
            dmg_dish_floats = dmg_dish_floats[-10:]

    def dmg_dishes_init():
        global dmg_dish_stage, dmg_dish_breaks, dmg_dish_combo, dmg_timer, dmg_dish_max_time, dmg_feedback
        global dmg_dish_sp, dmg_dish_aff, dmg_dish_saved, dmg_dish_pop_time, dmg_dish_pop_sp, dmg_dish_pop_cd, dmg_dish_floats
        global dmg_dish_qte_fx, dmg_dish_qte_fx_cd, dmg_dish_clean_flash, dmg_dish_slip_guard, dmg_dish_slip_max
        global dmg_dish_mood, dmg_dish_mood_cd, dmg_dish_pending_end, dmg_dish_end_cd
        dmg_dish_stage = 0
        dmg_dish_breaks = 0
        dmg_dish_combo = 0
        dmg_dish_sp = 0
        dmg_dish_aff = 0
        dmg_dish_saved = 0
        dmg_dish_pop_time = ""
        dmg_dish_pop_sp = ""
        dmg_dish_pop_cd = 0.0
        dmg_dish_floats = []
        dmg_dish_qte_fx = ""
        dmg_dish_qte_fx_cd = 0.0
        dmg_dish_clean_flash = 0.0
        dmg_dish_slip_guard = 0.0
        dmg_dish_slip_max = dmg_dish_slip_window()
        dmg_dish_mood = "happy"
        dmg_dish_mood_cd = 0.0
        dmg_dish_pending_end = ""
        dmg_dish_end_cd = 0.0
        dmg_dish_max_time = round(17.0 + get_max_energy() / 40.0, 1)
        dmg_timer = dmg_dish_max_time
        dmg_dishes_spawn_wave(0)
        dmg_feedback = __("【左键】刷油焦，【右键】擦泡沫！洗净器皿 +SP/+好感，每 8 连击额外 +1 SP，滑碗按空格救回 +1.5s！")

    def dmg_dish_catch_slip(via_click=False):
        global dmg_dish_slip, dmg_dish_slip_cd, dmg_dish_slip_guard, dmg_timer, dmg_feedback
        global dmg_dish_saved, dmg_dish_pop_time, dmg_dish_pop_cd
        global dmg_dish_qte_fx, dmg_dish_qte_fx_cd, dmg_dish_qte_seq, dmg_dish_mood, dmg_dish_mood_cd
        if dmg_dish_pending_end or dmg_dish_slip <= 0.0:
            return
        if via_click and dmg_dish_slip_guard > 0.0:
            return
        dmg_dish_slip = 0.0
        dmg_dish_slip_guard = 0.0
        dmg_dish_slip_cd = DISH_WAVES[dmg_dish_stage]["slip_int"]
        dmg_dish_saved += 1
        dmg_timer = min(dmg_dish_max_time + 4.0, dmg_timer + 1.5)
        dmg_dish_pop_time = "+1.5s!"
        dmg_dish_pop_cd = 1.2
        dmg_dish_qte_seq += 1
        dmg_dish_qte_fx = "caught"
        dmg_dish_qte_fx_cd = 0.9
        dmg_dish_mood = "blush"
        dmg_dish_mood_cd = 1.6
        renpy.sound.play("audio/sfx/sfx_catch.wav")
        dmg_dish_spawn_float(390, 115, "+1.5s!", "#7dff9b")
        dmg_feedback = __("【稳稳接住！】好险没摔碎！剩余时间实时 +1.5 秒，小桃拍拍胸口直夸你手快！")

    def dmg_dishes_tick():
        global dmg_timer, dmg_dish_slip, dmg_dish_slip_cd, dmg_dish_slip_guard, dmg_dish_slip_max
        global dmg_dish_breaks, dmg_dish_combo, dmg_feedback
        global dmg_dish_pop_time, dmg_dish_pop_sp, dmg_dish_pop_cd, dmg_dish_floats
        global dmg_dish_qte_fx, dmg_dish_qte_fx_cd, dmg_dish_qte_seq, dmg_dish_clean_flash
        global dmg_dish_mood, dmg_dish_mood_cd, dmg_dish_pending_end, dmg_dish_end_cd

        if dmg_dish_clean_flash > 0.0:
            dmg_dish_clean_flash = max(0.0, dmg_dish_clean_flash - 0.1)
        if dmg_dish_qte_fx_cd > 0.0:
            dmg_dish_qte_fx_cd = max(0.0, dmg_dish_qte_fx_cd - 0.1)
            if dmg_dish_qte_fx_cd <= 0.0:
                dmg_dish_qte_fx = ""
        if dmg_dish_mood_cd > 0.0:
            dmg_dish_mood_cd = max(0.0, dmg_dish_mood_cd - 0.1)
            if dmg_dish_mood_cd <= 0.0:
                dmg_dish_mood = "blush" if dmg_dish_combo >= 8 else "happy"
        if dmg_dish_floats:
            alive = []
            for fl in dmg_dish_floats:
                fl["life"] = round(fl["life"] - 0.1, 2)
                if fl["life"] > 0.0:
                    alive.append(fl)
            dmg_dish_floats = alive
        if dmg_dish_pop_cd > 0.0:
            dmg_dish_pop_cd = max(0.0, dmg_dish_pop_cd - 0.1)
            if dmg_dish_pop_cd <= 0.0:
                dmg_dish_pop_time = ""
                dmg_dish_pop_sp = ""

        # 收尾展示缓冲：让最后一碗洁净高光/飘字或最后一次碎碗动画播完后再进结算
        if dmg_dish_pending_end:
            dmg_dish_end_cd = max(0.0, dmg_dish_end_cd - 0.1)
            if dmg_dish_end_cd <= 0.0:
                res = dmg_dish_pending_end
                dmg_dish_pending_end = ""
                renpy.end_interaction(res)
            return

        dmg_timer = max(0.0, dmg_timer - 0.1)
        if dmg_timer <= 0.0:
            dmg_dish_pending_end = "fail"
            dmg_dish_end_cd = 0.5
            renpy.sound.play("audio/sfx/sfx_error.wav")
            return

        if dmg_dish_slip > 0.0:
            if dmg_dish_slip_guard > 0.0:
                dmg_dish_slip_guard = max(0.0, dmg_dish_slip_guard - 0.1)
            dmg_dish_slip = max(0.0, dmg_dish_slip - 0.1)
            if dmg_dish_slip <= 0.0:
                dmg_dish_breaks += 1
                dmg_dish_combo = 0
                dmg_timer = max(0.0, dmg_timer - 1.5)
                dmg_dish_pop_time = "-1.5s"
                dmg_dish_pop_cd = 1.1
                dmg_dish_qte_seq += 1
                dmg_dish_qte_fx = "broken"
                dmg_dish_qte_fx_cd = 0.9
                dmg_dish_mood = "pout"
                dmg_dish_mood_cd = 2.0
                renpy.sound.play("audio/sfx/sfx_break.wav")
                dmg_dish_spawn_float(390, 115, "-1.5s", "#ff6b6b")
                dmg_dish_slip_cd = DISH_WAVES[dmg_dish_stage]["slip_int"]
                dmg_feedback = trf(_("啪嚓！瓷碗滑手磕碎了！（失手 {b}/3，耗时 -1.5s）小桃委屈地连忙收起碎瓷！"), b=dmg_dish_breaks)
                if dmg_dish_breaks >= 3 or dmg_timer <= 0.0:
                    dmg_dish_pending_end = "fail"
                    dmg_dish_end_cd = 0.75
                    return
        else:
            dmg_dish_slip_cd -= 0.1
            if dmg_dish_slip_cd <= 0.0:
                dmg_dish_slip_max = dmg_dish_slip_window()
                dmg_dish_slip = dmg_dish_slip_max
                dmg_dish_slip_guard = 0.25
                dmg_dish_qte_seq += 1
                dmg_dish_qte_fx = ""
                dmg_dish_qte_fx_cd = 0.0
                dmg_dish_mood = "pout"
                dmg_dish_mood_cd = 1.5
                dmg_feedback = __("【不好！碗滑手了！】快按空格或点击红框【稳住瓷碗！】接住立奖 +1.5 秒！")

    def dmg_dish_check_combo_bonus(fx, fy):
        global dmg_dish_sp, dmg_dish_pop_sp, dmg_dish_pop_cd, dmg_dish_mood, dmg_dish_mood_cd
        if dmg_dish_combo > 0 and dmg_dish_combo % 8 == 0:
            dmg_dish_sp += 1
            dmg_dish_pop_sp = "+1 SP!"
            dmg_dish_pop_cd = 1.1
            dmg_dish_mood = "blush"
            dmg_dish_mood_cd = 1.6
            dmg_dish_spawn_float(fx, max(44, fy - 34), trf(_("{c}连击! +1 SP"), c=dmg_dish_combo), "#f2a6ff")

    def dmg_dish_scrub(idx, tool="brush"):
        global dmg_dish_stage, dmg_dish_spots, dmg_dish_slip_cd, dmg_dish_combo, dmg_timer, dmg_feedback
        global dmg_dish_sp, dmg_dish_aff, dmg_dish_pop_time, dmg_dish_pop_sp, dmg_dish_pop_cd
        global dmg_dish_clean_flash, dmg_dish_mood, dmg_dish_mood_cd, dmg_dish_pending_end, dmg_dish_end_cd
        if dmg_dish_pending_end:
            return
        if dmg_dish_slip > 0.0:
            dmg_feedback = __("碗正在滑落！先按空格或点中间红框【稳住瓷碗】再继续刷！")
            return
        if idx >= len(dmg_dish_spots):
            return
        sp = dmg_dish_spots[idx]
        fx = sp["x"]
        fy = sp["y"] - 14
        k = sp["kind"]
        if tool == "brush":
            if k == "char":
                sp["hp"] -= 1
                dmg_dish_combo += 1
                renpy.sound.play("audio/sfx/sfx_brush.wav")
                if sp["hp"] <= 0:
                    sp["kind"] = "foam"
                    sp["hp"] = 1
                    dmg_dish_spawn_float(fx, fy, __("去焦!"), "#ffd166")
                    dmg_feedback = __("焦块刷松化作泡沫啦！快用【右键】一抹即净！")
                else:
                    dmg_dish_spawn_float(fx, fy, __("松动!"), "#ffad66")
                    dmg_feedback = __("顽固焦锅垢松动一层！再【左键】补刷一下！")
                dmg_dish_check_combo_bonus(fx, fy)
            elif k == "grease":
                sp["kind"] = "foam"
                sp["hp"] = 1
                dmg_dish_combo += 1
                renpy.sound.play("audio/sfx/sfx_brush.wav")
                dmg_dish_spawn_float(fx, fy, __("去油!"), "#ffe082")
                dmg_feedback = __("厚油垢刷散成泡沫了！马上【右键】擦净！")
                dmg_dish_check_combo_bonus(fx, fy)
            else:
                dmg_dish_combo = 0
                dmg_dish_slip_cd = max(0.3, dmg_dish_slip_cd - 1.0)
                renpy.sound.play("audio/sfx/sfx_error.wav")
                dmg_dish_spawn_float(fx, fy, __("请用右键!"), "#ff8585")
                dmg_feedback = __("别拿硬刷子左键搓泡沫呀！容易手滑，直接用【右键】擦净！")
        else:
            if k == "foam":
                dmg_dish_spots.pop(idx)
                dmg_dish_combo += 1
                if len(dmg_dish_spots) == 0:
                    add_sp = 4 if dmg_dish_stage == (len(DISH_WAVES) - 1) else 2
                    dmg_dish_sp += add_sp
                    dmg_dish_aff += 1
                    dmg_dish_pop_sp = "+{} SP / +1".format(add_sp)
                    dmg_dish_pop_cd = 1.3
                    dmg_dish_clean_flash = 0.5
                    renpy.sound.play("audio/sfx/sfx_clean.wav")
                    dmg_dish_spawn_float(fx, fy, trf(_("+{sp} SP ・ 好感+1"), sp=add_sp), "#ffe066")
                    dmg_dish_check_combo_bonus(fx, fy)
                    dmg_dish_stage += 1
                    if dmg_dish_stage >= len(DISH_WAVES):
                        is_great = (dmg_dish_breaks == 0 and dmg_timer >= 3.0)
                        dmg_dish_mood = "blush" if is_great else "happy"
                        dmg_dish_mood_cd = 2.0
                        dmg_dish_pending_end = "great" if is_great else "success"
                        dmg_dish_end_cd = 0.70
                        dmg_feedback = __("全部五只器皿光洁如新！小桃欢呼着替你递上热茶！")
                        return
                    dmg_dishes_spawn_wave(dmg_dish_stage)
                    wname = tr(DISH_WAVES[dmg_dish_stage]["name"])
                    dmg_feedback = trf(_("闪亮洗净！实时收获 +{sp} SP、小桃好感 +1！递来下一只【{w}】！"), sp=add_sp, w=wname)
                else:
                    renpy.sound.play("audio/sfx/sfx_wipe.wav")
                    dmg_dish_spawn_float(fx, fy, __("洁净!"), "#99e6ff")
                    dmg_dish_check_combo_bonus(fx, fy)
                    dmg_feedback = trf(_("清透闪亮！当前碗还剩 {left} 处污渍（连击 {c}）！"), left=len(dmg_dish_spots), c=dmg_dish_combo)
            else:
                dmg_dish_combo = 0
                dmg_timer = max(0.0, dmg_timer - 0.5)
                dmg_dish_pop_time = "-0.5s"
                dmg_dish_pop_cd = 1.0
                renpy.sound.play("audio/sfx/sfx_error.wav")
                dmg_dish_spawn_float(fx, fy, "-0.5s", "#ff6b6b")
                dmg_feedback = __("右键清水巾擦不掉厚油焦垢！请先【左键】刷油！（耗时 -0.5s）")
                if dmg_timer <= 0.0:
                    dmg_dish_pending_end = "fail"
                    dmg_dish_end_cd = 0.5


# ==============================================================================
# 小游戏界面 1：苏清雪 ・ 书院算筹考较（口算+48题大题库 + 清雪点拨 H + 速答连击）
# ==============================================================================
screen daily_mg_math_screen():
    modal True
    zorder 88

    $ _cur_q = dmg_math_qs[dmg_math_idx] if dmg_math_idx < len(dmg_math_qs) else None

    timer 0.1 repeat True action Function(dmg_math_tick)
    if _cur_q:
        key "1" action Function(dmg_math_answer, 0)
        key "2" action Function(dmg_math_answer, 1)
        key "3" action Function(dmg_math_answer, 2)
        if len(_cur_q["opts"]) >= 4:
            key "4" action Function(dmg_math_answer, 3)
        key "h" action Function(dmg_math_use_hint)

    add "#000000c2"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 740)
        padding (42, 28)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 26

            vbox:
                xsize 790
                yfill True
                spacing 12

                hbox:
                    xfill True
                    text _("书院算筹 ・ 考较问答") size 34 bold True color "#9ae0ff" outlines [ (2, "#0d1a26e0", 1, 1) ]
                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 10
                        if dmg_math_combo >= 2:
                            text _("连对 ×[dmg_math_combo]") size 19 bold True color "#ffdf66" yalign 0.5
                        if dmg_math_bonus_lit > 0:
                            text _("才情 +[dmg_math_bonus_lit]") size 19 bold True color "#9be8b0" yalign 0.5
                        text _("题次 [dmg_math_idx + 1]/4") size 20 bold True color "#ffe085" yalign 0.5
                        for _mi in range(4):
                            add Transform("images/icons/ui_star_on.png" if _mi < dmg_math_right else "images/icons/ui_star_off.png", xysize=(22, 22)) yalign 0.5

                # 倒计时条 + 清雪点拨按钮
                hbox:
                    xfill True
                    yalign 0.5
                    hbox:
                        spacing 10
                        yalign 0.5
                        text _("燃香计时：") size 18 color "#d6e2ed"
                        bar:
                            value dmg_math_qtime
                            range max(1.0, dmg_math_qmax)
                            xsize 340
                            ysize 18
                            yalign 0.5
                            left_bar Solid("#56b8e6" if dmg_math_qtime > 4.5 else "#e05a4c")
                            right_bar Solid("#202a36")
                        text "[round(dmg_math_qtime, 1)]s" size 19 bold True color ("#ffd966" if dmg_math_qtime > 4.5 else "#ff8a80")
                    textbutton (_("清雪点拨・删2错 (H)") if not dmg_math_hint_used else _("点拨已用")) at ui_hover_lift:
                        xalign 1.0
                        padding (16, 7)
                        background (UI_BTN_GOLD_IDLE if not dmg_math_hint_used else UI_PANEL_CARD)
                        hover_background UI_BTN_GOLD_HOVER
                        text_size 17
                        text_bold True
                        text_color ("#fff8d6" if not dmg_math_hint_used else "#8c867e")
                        sensitive (not dmg_math_hint_used)
                        action Function(dmg_math_use_hint)

                if _cur_q:
                    # 古风宣纸卷轴题板（带题型分类徽标）
                    fixed:
                        xysize (760, 176)
                        xalign 0.5
                        add "images/minigames/math_scroll_bg.png"
                        frame:
                            xpos 48
                            ypos 18
                            padding (10, 3)
                            background "#6e3b24e8"
                            text "[_cur_q['tag']!t]" size 15 bold True color "#ffeec2"
                        text tr(_cur_q["q"]):
                            xalign 0.5
                            yalign 0.54
                            xsize 648
                            text_align 0.5
                            size 23
                            bold True
                            color "#2e1f14"
                            substitute False

                    vbox:
                        xfill True
                        spacing 10
                        for _oi, _opt_txt in enumerate(_cur_q["opts"]):
                            $ _is_elim = (_oi in dmg_math_elim)
                            button at ui_hover_lift:
                                xfill True
                                padding (22, 12)
                                background (UI_PANEL_CARD if _is_elim else UI_BTN_WOOD_IDLE)
                                hover_background (UI_PANEL_CARD if _is_elim else UI_BTN_GOLD_HOVER)
                                hover_sound "audio/sfx/sfx_menu_hover.wav"
                                sensitive (not _is_elim)
                                action Function(dmg_math_answer, _oi)
                                hbox:
                                    spacing 14
                                    yalign 0.5
                                    text "[_oi + 1]." size 21 bold True color ("#6e6963" if _is_elim else "#ffdf85")
                                    text (tr(_opt_txt) if not _is_elim else _("（已由苏清雪划去谬误）")) size 21 color ("#7a756f" if _is_elim else "#fff8eb") substitute False

                text dmg_feedback size 18 color "#ffe49e" substitute False

                hbox:
                    xfill True
                    yalign 1.0
                    textbutton _("暂且停笔放弃") at ui_hover_lift:
                        padding (22, 9)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        text_size 18
                        text_color "#ffdede"
                        action Return("fail")
                    text _("键盘 1~4 快速作答 ・ H 清雪点拨 ・ 5秒速答奖才情") size 16 color "#a6b8c9" xalign 1.0 yalign 0.5

            # 右侧苏清雪立绘陪伴
            fixed:
                xsize 320
                yfill True
                add Transform("images/sprites/sprite_lin.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0


# ==============================================================================
# 小游戏界面 2：柳如烟 ・ 红楼拍花牌（鎏金梅兰竹插画牌面 + 雕花拍掌轨）
# ==============================================================================
screen daily_mg_card_screen():
    modal True
    zorder 88

    timer 0.025 repeat True action Function(dmg_card_tick)
    if dmg_card_phase == "slap":
        key "K_SPACE" action Function(dmg_card_slap)
    elif dmg_card_hidden and not dmg_card_peek_used:
        key "h" action Function(dmg_card_peek)

    add "#000000c2"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 750)
        padding (40, 26)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 24

            vbox:
                xsize 800
                yfill True
                spacing 11

                hbox:
                    xfill True
                    text _("红楼拍花牌 ・ 三局两胜") size 34 bold True color "#ff9ec4" outlines [ (2, "#290c18e0", 1, 1) ]
                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 14
                        if dmg_card_silver_net != 0:
                            text _("彩头：[('+' + str(dmg_card_silver_net)) if dmg_card_silver_net > 0 else str(dmg_card_silver_net)]两") size 20 bold True color ("#ffe066" if dmg_card_silver_net > 0 else "#ff9999")
                        text _("第 [dmg_card_round] 局 | 少侠 [dmg_card_pwin]:[dmg_card_lwin] 如烟") size 21 bold True color "#ffe085"

                # 锦缎对阵牌桌（可视化亮牌/暗扣牌背）
                frame:
                    xfill True
                    padding (20, 10)
                    background "#331822eb"
                    vbox:
                        spacing 6
                        text _("红梅克幽兰 ・ 幽兰克青竹 ・ 青竹克红梅 ｜ 正中金心触发【惊堂一拍 +10两】") size 16 color "#f2cfd9" xalign 0.5
                        hbox:
                            xalign 0.5
                            spacing 42
                            yalign 0.5
                            hbox:
                                spacing 12
                                yalign 0.5
                                if dmg_card_hidden and dmg_card_phase == "pick":
                                    add Transform("images/minigames/card_back.png", xysize=(72, 94))
                                    vbox:
                                        yalign 0.5
                                        spacing 4
                                        text _("柳如烟暗扣") size 17 color "#e8bfd0"
                                        text _("？？？ 暗语诗谜") size 21 bold True color "#ffd6e6"
                                else:
                                    $ _lsuit = CARD_SUITS[dmg_card_liu]
                                    add Transform(_lsuit["img"], xysize=(72, 94))
                                    vbox:
                                        yalign 0.5
                                        spacing 4
                                        text _("柳如烟亮出") size 17 color "#e8bfd0"
                                        text "[_lsuit['name']!t]" size 23 bold True color _lsuit["color"]
                            text "VS" size 25 bold True color "#ffdf85" yalign 0.5
                            hbox:
                                spacing 12
                                yalign 0.5
                                if dmg_card_player >= 0:
                                    $ _psuit = CARD_SUITS[dmg_card_player]
                                    add Transform(_psuit["img"], xysize=(72, 94))
                                    vbox:
                                        yalign 0.5
                                        spacing 4
                                        text _("少侠出牌") size 17 color "#e8bfd0"
                                        text "[_psuit['name']!t]" size 23 bold True color _psuit["color"]
                                else:
                                    add Transform("images/minigames/card_back.png", xysize=(72, 94), alpha=0.45)
                                    vbox:
                                        yalign 0.5
                                        spacing 4
                                        text _("少侠出牌") size 17 color "#bfa6b0"
                                        text _("待选花牌…") size 19 color "#bfa6b0"

                if dmg_card_phase == "pick":
                    hbox:
                        xfill True
                        yalign 0.5
                        text _("第一步：挑选花牌应战") size 20 bold True color "#ffe6a3" yalign 0.5
                        hbox:
                            xalign 1.0
                            spacing 10
                            if dmg_card_hidden:
                                textbutton (_("观色识牌 (H)") if not dmg_card_peek_used else _("识牌已用")) at ui_hover_lift:
                                    padding (14, 6)
                                    background (UI_BTN_GOLD_IDLE if not dmg_card_peek_used else UI_PANEL_CARD)
                                    hover_background UI_BTN_GOLD_HOVER
                                    text_size 16
                                    text_bold True
                                    text_color ("#fff8d6" if not dmg_card_peek_used else "#8c867e")
                                    sensitive (not dmg_card_peek_used)
                                    action Function(dmg_card_peek)
                            textbutton (_("已加注 10 两（胜 +20 两）") if dmg_card_bet else _("加注 10 两叫阵（胜 +20 两）")) at ui_hover_lift:
                                padding (14, 6)
                                background (UI_BTN_CRIMSON_HOVER if dmg_card_bet else UI_BTN_WOOD_IDLE)
                                hover_background UI_BTN_CRIMSON_HOVER
                                text_size 16
                                text_bold True
                                text_color ("#fff0a8" if dmg_card_bet else "#f2dce4")
                                action Function(dmg_card_toggle_bet)
                    hbox:
                        xalign 0.5
                        spacing 28
                        for _cs in CARD_SUITS:
                            button at ui_hover_lift:
                                padding (0, 0)
                                background None
                                hover_sound "audio/sfx/sfx_menu_hover.wav"
                                activate_sound "audio/sfx/sfx_choice_click.wav"
                                action Function(dmg_card_pick, _cs["id"])
                                fixed:
                                    xysize (190, 248)
                                    add _cs["img"]
                                    vbox:
                                        xalign 0.5
                                        yalign 0.92
                                        spacing 2
                                        text "[_cs['name']!t]" size 24 bold True color _cs["color"] xalign 0.5 outlines [ (2, "#1c0810e8", 1, 1) ]
                                        text "[_cs['beat']!t]" size 16 color "#f7e6ec" xalign 0.5 outlines [ (1, "#1c0810e0", 1, 1) ]
                else:
                    text _("第二步：趁指针落入绿区/金心，一掌拍翻花牌！（绿区 [int(round(dmg_card_zone_w))]% ｜ 金心 +10 两）") size 19 bold True color "#9be8b0" xalign 0.5
                    fixed:
                        xalign 0.5
                        xysize (740, 76)
                        add Transform("images/minigames/fish_track_bg.png", xysize=(740, 56)) yalign 0.5
                        $ _cx = int(round((50.0 - dmg_card_zone_w * 0.5) * 7.4))
                        $ _cw = max(24, int(round(dmg_card_zone_w * 7.4)))
                        add Solid("#2d945ed8") xpos _cx xysize (_cw, 40) yalign 0.5
                        add Solid("#f5c742") xpos 349 xysize (42, 48) yalign 0.5
                        $ _px = max(0, min(732, int(round(dmg_card_pos * 7.4)) - 4))
                        add Solid("#fff9e6") xpos _px xysize (8, 66) yalign 0.5

                    button at ui_hover_lift:
                        xalign 0.5
                        padding (38, 14)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        action Function(dmg_card_slap)
                        hbox:
                            spacing 12
                            yalign 0.5
                            add Transform("images/minigames/key_space_q.png", ysize=30, fit="contain") yalign 0.5
                            text _("拍掌翻牌！（空格 / 点击）") size 24 bold True color "#fff5f8" yalign 0.5

                text dmg_feedback size 18 color "#ffe49e" xalign 0.5 substitute False

                textbutton _("认输罢手") at ui_hover_lift:
                    xalign 0.0
                    yalign 1.0
                    padding (22, 9)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 18
                    text_color "#ffdede"
                    action Return("fail")

            fixed:
                xsize 320
                yfill True
                add Transform("images/sprites/sprite_liu.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0


# 点击处平滑上升淡出飘字变换 & Q版洗碗 QTE 动效
transform dish_float_up:
    alpha 1.0
    yoffset 0
    parallel:
        easeout 0.85 yoffset -54
    parallel:
        pause 0.30
        linear 0.55 alpha 0.0

transform qte_bowl_fall:
    anchor (0.5, 0.5)
    yoffset -32
    rotate -8
    parallel:
        easein 1.25 yoffset 26
    parallel:
        linear 0.12 rotate 10
        linear 0.12 rotate -10
        repeat

transform qte_bowl_caught:
    anchor (0.5, 0.5)
    zoom 0.65
    alpha 1.0
    easeout_back 0.22 zoom 1.08
    linear 0.12 zoom 1.0
    pause 0.28
    linear 0.25 alpha 0.0

transform qte_bowl_broken:
    anchor (0.5, 0.5)
    alpha 1.0
    xoffset 0
    parallel:
        linear 0.05 xoffset -12
        linear 0.05 xoffset 12
        linear 0.05 xoffset -8
        linear 0.05 xoffset 8
        linear 0.05 xoffset 0
    parallel:
        pause 0.45
        linear 0.40 alpha 0.0

transform stain_hover:
    on idle:
        ease 0.07 zoom 1.0
    on hover:
        ease 0.07 zoom 1.11

# ==============================================================================
# 小游戏界面 3：小桃 ・ 灶间刷碗（双工具工序 + 污渍点位 + 手滑救碗 QTE）
# ==============================================================================
screen daily_mg_dishes_screen():
    modal True
    zorder 88

    $ _wave = DISH_WAVES[min(dmg_dish_stage, len(DISH_WAVES) - 1)]
    $ _xiao_img = char_mood_sprite("xiao", "pout" if dmg_dish_slip > 0.0 else dmg_dish_mood)

    timer 0.1 repeat True action Function(dmg_dishes_tick)
    key "K_SPACE" action Function(dmg_dish_catch_slip, False)
    key "mouseup_3" action NullAction()

    add "#000000ba"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1220, 790)
        padding (36, 24)
        background "#211912f8"

        hbox:
            xfill True
            yfill True
            spacing 22

            vbox:
                xsize 810
                yfill True
                spacing 12

                hbox:
                    xfill True
                    yalign 0.5
                    text _("灶间刷碗 ・ 第 [dmg_dish_stage + 1]/5 只：[_wave['name']!t]") size 29 bold True color "#ffd166"
                    hbox:
                        xalign 1.0
                        spacing 12
                        yalign 0.5
                        text _("碎碗：[dmg_dish_breaks]/3") size 20 bold True color ("#9be8b0" if dmg_dish_breaks == 0 else "#ff8a80")
                        text _("剩余：[round(dmg_timer, 1)]s") size 22 bold True color ("#9be8b0" if dmg_timer > 8.0 else "#ff8a80")
                        if dmg_dish_pop_time:
                            text dmg_dish_pop_time size 22 bold True color ("#7dff9b" if dmg_dish_pop_time.startswith("+") else "#ff6b6b") substitute False

                # 实时累计奖励条（洗净每只碗与每次救碗即时跳变）
                frame:
                    xfill True
                    padding (16, 8)
                    background "#2e241bf0"
                    hbox:
                        xfill True
                        yalign 0.5
                        hbox:
                            spacing 14
                            yalign 0.5
                            text _("实时累计：") size 18 color "#dfd0ba"
                            text _("小桃好感 +[dmg_dish_aff]") size 20 bold True color "#ffd166"
                            text _("阅历 +[dmg_dish_sp] SP") size 20 bold True color "#f2a6ff"
                            if dmg_dish_pop_sp:
                                text dmg_dish_pop_sp size 20 bold True color "#ffe066" substitute False
                        hbox:
                            xalign 1.0
                            spacing 16
                            yalign 0.5
                            text _("稳碗救回：[dmg_dish_saved] 次（+[round(dmg_dish_saved * 1.5, 1)]s）") size 18 bold True color "#9be8b0"
                            text _("连击：[dmg_dish_combo]") size 18 bold True color "#ffd966"

                # 左右键图例提示栏（带直观鼠标左右键高亮图标）
                hbox:
                    xfill True
                    spacing 14
                    frame:
                        xsize 390
                        padding (14, 8)
                        background "#613c14f0"
                        hbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 10
                            add Transform("images/minigames/icon_mouse_left.png", xysize=(26, 33)) yalign 0.5
                            text _("左键 ・ 刷油垢 / 焦块") size 19 bold True color "#fff4d1" yalign 0.5
                    frame:
                        xsize 390
                        padding (14, 8)
                        background "#194d66f0"
                        hbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 10
                            add Transform("images/minigames/icon_mouse_right.png", xysize=(26, 33)) yalign 0.5
                            text _("右键 ・ 擦泡沫水渍") size 19 bold True color "#e0f6ff" yalign 0.5

                # 细长余光倒计时进度条（绿 -> 琥珀金 -> 红）
                $ _bar_col = "#56d486" if dmg_timer > 7.5 else ("#f2c138" if dmg_timer > 4.0 else "#ff5c5c")
                bar:
                    value min(dmg_timer, dmg_dish_max_time)
                    range dmg_dish_max_time
                    xsize 780
                    ysize 11
                    left_bar Solid(_bar_col)
                    right_bar Solid("#2b231d")

                # 780x360 古风木盆器皿俯拍大图画布 + 真实半透明污渍图案 + 鼠标键位提示
                frame:
                    xysize (780, 360)
                    padding (0, 0)
                    background "#16110e"
                    fixed:
                        xfill True
                        yfill True
                        # 当前器皿高清俯拍大图
                        add Transform(_wave["img"], xysize=(780, 360))
                        # 洗净整只碗时的暖金洁净高光闪耀
                        if dmg_dish_clean_flash > 0.0:
                            add Solid("#ffe89444") xysize (780, 360)
                        # 手滑险情红色警示滤镜
                        if dmg_dish_slip > 0.0:
                            add Solid("#a8141a48") xysize (780, 360)

                        # 碗面真实不规则污渍图案 + 悬停放大高亮 + 鼠标左/右键直观图标
                        for _si, _sp in enumerate(dmg_dish_spots):
                            $ _sk = _sp["kind"]
                            $ _simg = "images/minigames/stain_char.png" if _sk == "char" else ("images/minigames/stain_grease.png" if _sk == "grease" else "images/minigames/stain_foam.png")
                            $ _micon = "images/minigames/icon_mouse_right.png" if _sk == "foam" else "images/minigames/icon_mouse_left.png"
                            button:
                                xpos _sp["x"]
                                ypos _sp["y"]
                                xanchor 0.5
                                yanchor 0.5
                                xysize (124, 92)
                                padding (0, 0)
                                background None
                                hover_background None
                                at stain_hover
                                action Function(dmg_dish_scrub, _si, "brush")
                                alternate Function(dmg_dish_scrub, _si, "cloth")
                                fixed:
                                    xysize (124, 92)
                                    add Transform(_simg, xysize=(118, 86)) xalign 0.5 yalign 0.5
                                    # 右下角直观鼠标左/右键操作提示徽章
                                    hbox:
                                        xalign 0.96
                                        yalign 0.94
                                        spacing 2
                                        add Transform(_micon, xysize=(24, 30)) yalign 0.5
                                        if _sk == "char":
                                            text "×[_sp['hp']]" size 17 bold True color "#ffe082" outlines [ (2, "#000000ee", 0, 0) ] yalign 0.5

                        # 突发手滑救碗 QTE：Q 版瓷碗摇晃下落 UI + 收缩倒计时细条（含 0.25s 防连点误触）
                        if dmg_dish_slip > 0.0:
                            button:
                                xalign 0.5
                                yalign 0.5
                                xysize (540, 272)
                                padding (18, 12)
                                background "#7a141ad8"
                                hover_background "#a61c24eb"
                                action Function(dmg_dish_catch_slip, True)
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing 6
                                    fixed:
                                        xalign 0.5
                                        xysize (190, 165)
                                        add Transform("images/minigames/qte_dish_falling.png", xysize=(172, 172)) pos (95, 84) at qte_bowl_fall id ("qfall_" + str(dmg_dish_qte_seq))
                                    text _("【碗要摔啦！按空格或点此稳住！】（剩 [round(dmg_dish_slip, 1)]s）") size 22 bold True color "#fff5b8" outlines [ (2, "#000000dd", 0, 0) ] xalign 0.5
                                    bar:
                                        xalign 0.5
                                        value dmg_dish_slip
                                        range max(0.5, dmg_dish_slip_max)
                                        xsize 420
                                        ysize 10
                                        left_bar Solid("#ffe066")
                                        right_bar Solid("#3d0f12")

                        # Q 版接碗成功 / 摔碎瓷片非阻塞瞬时演出（不遮挡继续刷碗）
                        if dmg_dish_qte_fx == "caught":
                            add Transform("images/minigames/qte_dish_caught.png", xysize=(220, 220)) pos (390, 180) at qte_bowl_caught id ("qfx_" + str(dmg_dish_qte_seq))
                        elif dmg_dish_qte_fx == "broken":
                            add Transform("images/minigames/qte_dish_broken.png", xysize=(220, 220)) pos (390, 180) at qte_bowl_broken id ("qfx_" + str(dmg_dish_qte_seq))

                        # 点击处即时浮现并上飘淡出的 +XX 漂浮文字
                        for _fl in dmg_dish_floats:
                            text _fl["text"]:
                                id ("dfl_" + str(_fl["id"]))
                                xpos _fl["x"]
                                ypos _fl["y"]
                                xanchor 0.5
                                yanchor 0.5
                                size 28
                                bold True
                                color _fl["color"]
                                outlines [ (2, "#000000ee", 0, 0) ]
                                substitute False
                                at dish_float_up

                text dmg_feedback size 19 color "#ffe49e" substitute False

                hbox:
                    xfill True
                    yalign 1.0
                    textbutton _("停手放弃"):
                        padding (22, 10)
                        background "#4a2424"
                        hover_background "#6e3434"
                        text_size 18
                        text_color "#ffdede"
                        action Return("fail")
                    text _("操作：【左键】刷油焦  【右键】擦泡沫  【空格】稳滑碗") size 17 color "#c7baa6" xalign 1.0 yalign 0.5

            fixed:
                xsize 308
                yfill True
                add Transform(_xiao_img, ysize=600, fit="contain") xalign 0.5 yalign 1.0


# ==============================================================================
# 统一分发入口 & 各小游戏剧情封装 Label
# ==============================================================================
label dispatch_daily_minigame(char_id):
    if char_id == "lin":
        call daily_mg_lin_math
    elif char_id == "liu":
        call daily_mg_liu_card
    elif char_id == "xiao":
        call daily_mg_xiao_dishes
    elif char_id == "gu":
        call daily_mg_gu_train
    elif char_id == "shen":
        call daily_mg_shen_bugs
    elif char_id == "lu":
        call daily_mg_lu_herbs
    else:
        return "fail"
    return _return

label daily_mg_lin_math:
    lin "今日书院新到一批口算与文史史评考题，你既来了，便替我一同核验四题吧。"
    $ dmg_math_init()
    call screen daily_mg_math_screen
    $ _r = _return
    if dmg_math_bonus_lit > 0 and _r != "fail":
        $ change_stat("lit", dmg_math_bonus_lit)
    if _r == "great":
        $ _cmt = __("四题全中、见识卓绝……看来你并非只有一身武艺，倒真是胸怀丘壑、文武兼修。")
        lin "四题全中、见识卓绝……看来你并非只有一身武艺，倒真是胸怀丘壑、文武兼修。"
    elif _r == "success":
        $ _cmt = __("虽有一处小疵，但总体已颇具章法。多谢你替我分忧。")
        lin "虽有一处小疵，但总体已颇具章法。多谢你替我分忧。"
    else:
        $ _cmt = __("今日心神似乎有些散漫？歇口气翻两页书再来考较吧。")
        lin "今日心神似乎有些散漫？歇口气翻两页书再来考较吧。"
    $ record_mg_summary(_("书院算筹 ・ 考较问答"), "lin", _r, [(_("答对题数"), "{}/4".format(dmg_math_right)), (_("最高连对"), trf(_("{c} 连对"), c=dmg_math_max_combo)), (_("速答/全对额外才情"), ("+{}".format(dmg_math_bonus_lit) if (dmg_math_bonus_lit > 0 and _r != "fail") else "0"))], _cmt)
    if not mg_result_defer:
        $ _math_rwds = build_daily_mg_preview_rewards("lin", _r) or []
        if dmg_math_bonus_lit > 0 and _r != "fail":
            $ _math_rwds.append(trf(_("速答/全对额外才情 +{v}"), v=dmg_math_bonus_lit))
        call show_last_mg_result(_math_rwds if _math_rwds else None)
    return _r

label daily_mg_liu_card:
    liu "整日弹琴听曲也乏味，今日奴家备了一副新花牌，公子敢不敢来三局两胜？"
    $ dmg_card_init()
    call screen daily_mg_card_screen
    $ _r = _return
    if _r == "great":
        $ _cmt = __("哎呀，连赢奴家两局！公子这眼力与手劲，怕是连红楼老客都要甘拜下风呢。")
        liu "哎呀，连赢奴家两局！公子这眼力与手劲，怕是连红楼老客都要甘拜下风呢。"
    elif _r == "success":
        $ _cmt = __("险胜一局，也算公子赢下奴家啦。这赏银与彩头，便归公子所有咯。")
        liu "险胜一局，也算公子赢下奴家啦。这赏银与彩头，便归公子所有咯。"
    else:
        $ _cmt = __("咯咯，看来花牌局上还是奴家更胜一筹呢。下回练准了手劲再来找回场子吧！")
        liu "咯咯，看来花牌局上还是奴家更胜一筹呢。下回练准了手劲再来找回场子吧！"
    $ record_mg_summary(_("红楼拍花牌 ・ 花魁博戏"), "liu", _r, [(_("最终比分"), trf(_("少侠 {p} : {l} 如烟"), p=dmg_card_pwin, l=dmg_card_lwin)), (_("惊堂一拍金心"), trf(_("{n} 次"), n=dmg_card_crits)), (_("加注与彩头净盈亏"), ("+{} 两".format(dmg_card_silver_net) if dmg_card_silver_net >= 0 else "{} 两".format(dmg_card_silver_net)))], _cmt)
    if not mg_result_defer:
        $ _card_rwds = build_daily_mg_preview_rewards("liu", _r) or []
        if dmg_card_silver_net > 0:
            $ _card_rwds.append(trf(_("博戏加注与金心彩头净赚 +{v} 两"), v=dmg_card_silver_net))
        call show_last_mg_result(_card_rwds if _card_rwds else None)
    return _r

label daily_mg_xiao_dishes:
    show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
    xiao "少爷愿意帮小桃刷碗太好啦！记得【左键】刷油焦、【右键】擦泡沫，碗打滑时一定按空格接住哟！"
    $ dmg_dishes_init()
    call screen daily_mg_dishes_screen
    $ _r = _return
    if _r == "great":
        show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
        $ _cmt = __("哇！又快又亮，连一点油星都没留！少爷真厉害，快擦擦手吃块桂花糕吧！")
        xiao "哇！又快又亮，连一点油星都没留！少爷真厉害，快擦擦手吃块桂花糕吧！"
    elif _r == "success":
        show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
        $ _cmt = __("全洗完啦！跟少爷一起忙活家务，感觉厨房都暖烘烘的呢！")
        xiao "全洗完啦！跟少爷一起忙活家务，感觉厨房都暖烘烘的呢！"
    else:
        show expression char_mood_sprite("xiao", "pout") at sprite_right as active_char with dissolve
        $ _cmt = __("哎呀水都溅到袖子上啦！没关系少爷，擦干手歇会儿咱们待会儿再洗！")
        xiao "哎呀水都溅到袖子上啦！没关系少爷，擦干手歇会儿咱们待会儿再洗！"
    $ record_mg_summary(_("灶间刷碗 ・ 府邸家务"), "xiao", _r, [(_("洗净器皿"), "{}/5".format(dmg_dish_stage)), (_("成功救碗"), trf(_("{n} 次（共加时 +{t}s）"), n=dmg_dish_saved, t=round(dmg_dish_saved * 1.5, 1))), (_("失手碎碗"), "{}/3".format(dmg_dish_breaks)), (_("刷碗实时累计"), trf(_("好感 +{a} ・ +{s} SP"), a=dmg_dish_aff, s=dmg_dish_sp)), (_("剩余时间"), "{}s".format(round(dmg_timer, 1)))], _cmt)
    if not mg_result_defer:
        $ _dish_rwds = build_daily_mg_preview_rewards("xiao", _r, extra_aff=dmg_dish_aff, extra_sp=dmg_dish_sp)
        call show_last_mg_result(_dish_rwds)
    return _r


init python:
    # ==========================================================================
    # 4. 顾清霜（溪畔练体） / 少侠（庭院晨跑）：交替节奏连步加速 + 空格爆发冲刺 QTE
    # ==========================================================================
    def dmg_run_init(mode="gu"):
        global dmg_run_pace, dmg_run_prog, dmg_run_last_side, dmg_run_overloads, dmg_run_mode, dmg_timer, dmg_feedback
        global dmg_run_streak, dmg_run_max_streak, dmg_run_burst, dmg_run_burst_cd, dmg_run_bursts_hit
        dmg_run_mode = mode
        dmg_run_pace = 52.0
        dmg_run_prog = 0.0
        dmg_run_last_side = ""
        dmg_run_overloads = 0
        dmg_run_streak = 0
        dmg_run_max_streak = 0
        dmg_run_burst = 0.0
        dmg_run_burst_cd = 3.8
        dmg_run_bursts_hit = 0
        dmg_timer = 20.0 + get_max_stamina() / 25.0
        if mode == "gu":
            dmg_feedback = __("交替按 A / D 稳控气息在绿区累积连步加速；出现【横刀斩浪】信号立刻按空格爆发冲刺！")
        else:
            dmg_feedback = __("交替按 A / D 保持吐纳连步加速；出现【吐纳冲刺】信号立刻按空格暴涨进度！")

    def dmg_run_trigger_burst():
        global dmg_run_burst, dmg_run_burst_cd, dmg_run_prog, dmg_run_pace, dmg_run_bursts_hit, dmg_feedback
        if dmg_run_burst <= 0.0:
            return
        dmg_run_burst = 0.0
        dmg_run_burst_cd = round(renpy.random.uniform(4.2, 5.5), 1)
        dmg_run_bursts_hit += 1
        dmg_run_prog = min(100.0, dmg_run_prog + 18.0)
        dmg_run_pace = 62.0
        renpy.sound.play("audio/sfx/sfx_fish_great.wav")
        if dmg_run_mode == "gu":
            dmg_feedback = __("【横刀斩浪！】一记凌厉刀势破开溪雾：进度暴涨 +18%，气息瞬间回稳！")
        else:
            dmg_feedback = __("【吐纳冲刺！】一口真气提振身法：晨跑进度暴涨 +18%，呼吸浑然一体！")
        if dmg_run_prog >= 100.0:
            is_great = (dmg_run_overloads == 0 and (dmg_timer >= 4.0 or dmg_run_bursts_hit >= 2))
            renpy.end_interaction("great" if is_great else "success")

    def dmg_run_tick():
        global dmg_run_pace, dmg_run_prog, dmg_timer, dmg_run_overloads, dmg_run_streak
        global dmg_run_burst, dmg_run_burst_cd, dmg_feedback
        dmg_timer = max(0.0, dmg_timer - 0.1)
        if dmg_timer <= 0.0:
            renpy.end_interaction("fail")
            return
        # 爆发冲刺 QTE 触发器
        if dmg_run_burst > 0.0:
            dmg_run_burst = max(0.0, round(dmg_run_burst - 0.1, 2))
            if dmg_run_burst <= 0.0:
                dmg_run_burst_cd = 4.5
                dmg_feedback = __("错过了爆发时机！稳住交替步法等待下一波蓄气！")
        else:
            dmg_run_burst_cd = max(0.0, round(dmg_run_burst_cd - 0.1, 2))
            if dmg_run_burst_cd <= 0.0 and dmg_run_prog < 88.0:
                dmg_run_burst = 2.4
                renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
                if dmg_run_mode == "gu":
                    dmg_feedback = __("【顾清霜喝令：横刀斩浪！】快按【空格】或点爆发按钮，瞬间冲刺 +18%！")
                else:
                    dmg_feedback = __("【真气盈满：吐纳冲刺！】快按【空格】或点爆发按钮，瞬间冲刺 +18%！")

        # 气息自然回落
        decay = 1.9 if dmg_run_mode == "gu" else 1.7
        dmg_run_pace = max(0.0, dmg_run_pace - decay)
        if 45.0 <= dmg_run_pace <= 82.0:
            mult = 1.45 if dmg_run_streak >= 5 else 1.0
            gain = (1.35 + get_max_energy() * 0.004) * mult
            dmg_run_prog = min(100.0, dmg_run_prog + gain)
        elif dmg_run_pace > 86.0:
            dmg_run_streak = 0
            dmg_run_prog = max(0.0, dmg_run_prog - 0.5)
            if int(round(dmg_timer * 10)) % 5 == 0:
                dmg_run_overloads += 1
                renpy.sound.play("audio/sfx/sfx_error.wav")
                dmg_feedback = __("气息过急进入红区（断连）！稍缓半拍等呼吸回落至绿区！")
        if dmg_run_prog >= 100.0:
            is_great = (dmg_run_overloads == 0 and (dmg_timer >= 4.0 or dmg_run_bursts_hit >= 2))
            renpy.end_interaction("great" if is_great else "success")

    def dmg_run_step(side):
        global dmg_run_pace, dmg_run_last_side, dmg_run_streak, dmg_run_max_streak, dmg_feedback
        if side == dmg_run_last_side:
            dmg_run_streak = 0
            renpy.sound.play("audio/sfx/sfx_error.wav")
            dmg_feedback = __("同脚顺拐断连啦！请左右交替按键（A / D 或左右按钮）！")
            return
        dmg_run_last_side = side
        dmg_run_pace = min(100.0, dmg_run_pace + 11.5)
        if 45.0 <= dmg_run_pace <= 82.0:
            dmg_run_streak += 1
            if dmg_run_streak > dmg_run_max_streak:
                dmg_run_max_streak = dmg_run_streak
            renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
            if dmg_run_streak >= 5:
                if dmg_run_mode == "gu":
                    dmg_feedback = trf(_("【刀意贯通 ×{s}！】黄金加速 ×1.45！顾清霜目光微亮！"), s=dmg_run_streak)
                else:
                    dmg_feedback = trf(_("【身轻如燕 ×{s}！】黄金加速 ×1.45，晨跑进度飞速暴涨！"), s=dmg_run_streak)
            elif dmg_run_mode == "gu":
                dmg_feedback = __("顾清霜颔首：「步法稳健、气息绵长，保持这个节奏！」")
            else:
                dmg_feedback = __("步履生风、吐纳匀称，体魄进度稳步攀升！")
        elif dmg_run_pace > 82.0:
            dmg_run_streak = 0
            renpy.sound.play("audio/sfx/sfx_error.wav")
            dmg_feedback = __("冲得太急！放慢按键频率，别冲进过载红区！")
        else:
            renpy.sound.play("audio/sfx/sfx_choice_click.wav")
            dmg_feedback = __("加快交替步频，把气息推回绿色吐纳区！")

    # ==========================================================================
    # 5. 沈听雨：竹林捕萤・捉虫特训（盯准停歇发光瞬间扑网）
    # ==========================================================================
    # 5. 沈听雨：竹林捕萤・20fps 动态飘飞 + 毒蜂陷阱 + 左右键分工 + 空格引萤爆发
    # ==========================================================================
    def dmg_bug_spawn_float(fx, fy, txt, col):
        global dmg_bug_floats, dmg_bug_fseq
        dmg_bug_fseq += 1
        dmg_bug_floats.append({
            "id": dmg_bug_fseq,
            "x": int(clamp(fx, 40, 740)),
            "y": int(clamp(fy, 24, 345)),
            "txt": txt,
            "col": col,
            "life": 0.78,
        })
        if len(dmg_bug_floats) > 10:
            dmg_bug_floats = dmg_bug_floats[-10:]

    def dmg_bug_make_entity(kind=None, start_rest=False, rush=False):
        if kind is None:
            roll = renpy.random.randint(1, 100)
            gold_p = 36 if rush else 22
            if roll <= gold_p:
                kind = "gold"
            else:
                kind = "firefly"
        speed_mul = 1.35 if rush else 1.0
        if kind == "wasp":
            spd = renpy.random.uniform(7.5, 11.5) * speed_mul
            state = "rest"
            cd = round(renpy.random.uniform(3.5, 5.5), 2)
        elif kind == "gold":
            spd = renpy.random.uniform(7.0, 10.5) * speed_mul
            state = "rest" if start_rest else "fly"
            cd = round(renpy.random.uniform(0.75, 0.95) if state == "rest" else renpy.random.uniform(0.7, 1.3), 2)
        else:
            spd = renpy.random.uniform(4.2, 6.8) * speed_mul
            state = "rest" if start_rest else "fly"
            cd = round(renpy.random.uniform(1.0, 1.45) if state == "rest" else renpy.random.uniform(0.75, 1.35), 2)
        ang = renpy.random.uniform(0.0, 6.283)
        return {
            "x": float(renpy.random.randint(46, 730)),
            "y": float(renpy.random.randint(36, 305)),
            "vx": math.cos(ang) * spd,
            "vy": math.sin(ang) * spd,
            "kind": kind,
            "state": state,
            "cd": cd,
        }

    def dmg_bugs_init():
        global dmg_bugs, dmg_bug_score, dmg_bug_fireflies, dmg_bug_gold_got
        global dmg_bug_combo, dmg_bug_max_combo, dmg_bug_sp, dmg_bug_aff
        global dmg_bug_lantern_cd, dmg_bug_lantern_active, dmg_bug_floats, dmg_bug_fseq
        global dmg_bug_net_cd, dmg_bug_pending_end, dmg_bug_end_cd, dmg_bug_est_silver
        global dmg_bug_rush_notified, dmg_timer, dmg_feedback
        dmg_bug_score = 0
        dmg_bug_fireflies = 0
        dmg_bug_gold_got = 0
        dmg_bug_combo = 0
        dmg_bug_max_combo = 0
        dmg_bug_sp = 0
        dmg_bug_aff = 0
        dmg_bug_lantern_cd = 0.0
        dmg_bug_lantern_active = 0.0
        dmg_bug_floats = []
        dmg_bug_fseq = 0
        dmg_bug_net_cd = 0.0
        dmg_bug_pending_end = ""
        dmg_bug_end_cd = 0.0
        dmg_bug_est_silver = 0
        dmg_bug_rush_notified = False
        dmg_timer = round(18.0 + get_max_energy() / 35.0, 1)
        # 初始 7 只同场飘飞：4 青萤 + 2 鎏金萤王 + 1 暗夜毒蜂
        dmg_bugs = [
            dmg_bug_make_entity("firefly", start_rest=True),
            dmg_bug_make_entity("firefly", start_rest=True),
            dmg_bug_make_entity("firefly", start_rest=False),
            dmg_bug_make_entity("firefly", start_rest=False),
            dmg_bug_make_entity("gold", start_rest=True),
            dmg_bug_make_entity("gold", start_rest=False),
            dmg_bug_make_entity("wasp", start_rest=True),
        ]
        dmg_feedback = __("【左键】扑发光青萤(+1)/金萤王(+3,+1.2s) ・ 【右键】挥袖驱红紫毒蜂 ・ 【空格】灯笼引萤全亮！")

    def dmg_bug_check_combo(fx, fy):
        global dmg_bug_score, dmg_bug_sp, dmg_bug_aff
        if dmg_bug_combo > 0 and dmg_bug_combo % 5 == 0:
            dmg_bug_score += 2
            dmg_bug_sp += 1
            dmg_bug_aff += 1
            dmg_bug_spawn_float(fx, max(20, fy - 34), trf(_("{c}连击! +2分 +1SP"), c=dmg_bug_combo), "#f2a6ff")

    def dmg_bug_trigger_lantern():
        global dmg_bug_lantern_cd, dmg_bug_lantern_active, dmg_feedback
        if dmg_bug_pending_end:
            return
        if dmg_bug_lantern_cd > 0.0:
            return
        dmg_bug_lantern_cd = 6.0
        dmg_bug_lantern_active = 2.2
        renpy.sound.play("audio/sfx/sfx_bug_gold.wav")
        for b in dmg_bugs:
            if b["kind"] == "wasp":
                b["state"] = "fly"
                b["cd"] = 2.5
            else:
                b["state"] = "rest"
                b["cd"] = 2.2
        dmg_bug_spawn_float(380, 160, __("灯笼引萤！全萤定身发亮！"), "#ffe680")
        dmg_feedback = __("【灯笼引萤发动！】暖灯点亮全场萤虫 2.2 秒并驱散毒蜂，快趁机连扑！")

    def dmg_bugs_tick():
        global dmg_timer, dmg_bug_lantern_cd, dmg_bug_lantern_active
        global dmg_bug_floats, dmg_bug_net_cd, dmg_bug_pending_end, dmg_bug_end_cd
        global dmg_bug_rush_notified, dmg_feedback
        dt = 0.05

        if dmg_bug_floats:
            alive = []
            for fl in dmg_bug_floats:
                fl["life"] = round(fl["life"] - dt, 2)
                if fl["life"] > 0.0:
                    alive.append(fl)
            dmg_bug_floats = alive

        if dmg_bug_net_cd > 0.0:
            dmg_bug_net_cd = max(0.0, round(dmg_bug_net_cd - dt, 2))

        if dmg_bug_pending_end:
            dmg_bug_end_cd = max(0.0, round(dmg_bug_end_cd - dt, 2))
            if dmg_bug_end_cd <= 0.0:
                res = dmg_bug_pending_end
                dmg_bug_pending_end = ""
                renpy.end_interaction(res)
            return

        if dmg_bug_lantern_cd > 0.0:
            dmg_bug_lantern_cd = max(0.0, round(dmg_bug_lantern_cd - dt, 2))
        if dmg_bug_lantern_active > 0.0:
            dmg_bug_lantern_active = max(0.0, round(dmg_bug_lantern_active - dt, 2))

        dmg_timer = max(0.0, round(dmg_timer - dt, 2))
        is_rush = (dmg_timer <= 7.0)
        if is_rush and not dmg_bug_rush_notified:
            dmg_bug_rush_notified = True
            # 月夜萤潮：多刷 1 只毒蜂、加速并大幅提升金萤王概率
            dmg_bugs.append(dmg_bug_make_entity("wasp", start_rest=True, rush=True))
            dmg_bug_spawn_float(360, 90, __("【月夜萤潮】金萤倍增・虫速加快！"), "#ffd666")
            dmg_feedback = __("【月夜萤潮！】最后 7 秒金萤王频现、毒蜂增至两只，冲刺 18 分大成功！")

        if dmg_timer <= 0.0:
            if dmg_bug_score >= 18:
                dmg_bug_pending_end = "great"
            elif dmg_bug_score >= 12:
                dmg_bug_pending_end = "success"
            else:
                dmg_bug_pending_end = "fail"
            dmg_bug_end_cd = 0.55
            return

        # 实时飘飞位移与状态切换
        for idx, b in enumerate(dmg_bugs):
            # 停歇发亮或灯笼引萤时显著减速/轻摇，便于精准扑捉；飞行中快速穿梭
            if b["kind"] == "wasp":
                if b["state"] == "fly":
                    # 被驱赶隐去中
                    b["cd"] = round(b["cd"] - dt, 2)
                    if b["cd"] <= 0.0:
                        dmg_bugs[idx] = dmg_bug_make_entity("wasp", start_rest=True, rush=is_rush)
                    continue
                move_scale = 1.0 if not is_rush else 1.28
            else:
                if dmg_bug_lantern_active > 0.0:
                    b["state"] = "rest"
                    move_scale = 0.16
                elif b["state"] == "rest":
                    move_scale = 0.32 if b["kind"] == "firefly" else 0.52
                else:
                    move_scale = 1.15 if not is_rush else 1.45

            b["x"] += b["vx"] * move_scale
            b["y"] += b["vy"] * move_scale
            if b["x"] < 18.0:
                b["x"] = 18.0
                b["vx"] = abs(b["vx"])
            elif b["x"] > 748.0:
                b["x"] = 748.0
                b["vx"] = -abs(b["vx"])
            if b["y"] < 18.0:
                b["y"] = 18.0
                b["vy"] = abs(b["vy"])
            elif b["y"] > 312.0:
                b["y"] = 312.0
                b["vy"] = -abs(b["vy"])

            # 偶发轻灵变向
            if renpy.random.randint(1, 36) == 1:
                turn = renpy.random.uniform(-0.8, 0.8)
                cv, sv = math.cos(turn), math.sin(turn)
                nvx = b["vx"] * cv - b["vy"] * sv
                nvy = b["vx"] * sv + b["vy"] * cv
                b["vx"], b["vy"] = nvx, nvy

            if dmg_bug_lantern_active <= 0.0:
                b["cd"] = round(b["cd"] - dt, 2)
                if b["cd"] <= 0.0:
                    if b["kind"] == "wasp":
                        b["cd"] = round(renpy.random.uniform(2.5, 4.0), 2)
                    elif b["state"] == "rest":
                        b["state"] = "fly"
                        b["cd"] = round(renpy.random.uniform(0.75, 1.35), 2)
                    else:
                        b["state"] = "rest"
                        roll = renpy.random.randint(1, 100)
                        b["kind"] = "gold" if roll <= (42 if is_rush else 26) else "firefly"
                        if b["kind"] == "gold":
                            b["cd"] = round(renpy.random.uniform(0.75, 0.95) * (0.88 if is_rush else 1.0), 2)
                        else:
                            b["cd"] = round(renpy.random.uniform(1.05, 1.45) * (0.88 if is_rush else 1.0), 2)

    def dmg_bug_catch(idx):
        global dmg_bug_score, dmg_bug_fireflies, dmg_bug_gold_got, dmg_bug_combo, dmg_bug_max_combo
        global dmg_timer, dmg_feedback, dmg_bug_net_x, dmg_bug_net_y, dmg_bug_net_cd, dmg_bug_net_seq
        global dmg_bug_pending_end, dmg_bug_end_cd
        if dmg_bug_pending_end or idx >= len(dmg_bugs):
            return
        b = dmg_bugs[idx]
        fx = int(b["x"]) + 10
        fy = int(b["y"])
        dmg_bug_net_x = int(b["x"]) - 14
        dmg_bug_net_y = int(b["y"]) - 14
        dmg_bug_net_cd = 0.28
        dmg_bug_net_seq += 1
        is_rush = (dmg_timer <= 7.0)

        # 误点红紫毒蜂！严厉惩罚
        if b["kind"] == "wasp":
            dmg_bug_score = max(0, dmg_bug_score - 2)
            dmg_timer = max(0.0, round(dmg_timer - 2.0, 2))
            dmg_bug_combo = 0
            renpy.sound.play("audio/sfx/sfx_bug_sting.wav")
            dmg_bug_spawn_float(fx, fy, __("毒蜂蛰手! -2分 -2.0s"), "#ff6b7a")
            dmg_feedback = __("哎哟！扑中暗夜毒蜂被蛰了（-2分、-2.0s、断连）！遇到毒蜂请用【右键】挥袖赶走！")
            for ob in dmg_bugs:
                if ob["kind"] != "wasp" and dmg_bug_lantern_active <= 0.0:
                    ob["state"] = "fly"
                    ob["cd"] = round(renpy.random.uniform(0.8, 1.4), 2)
            dmg_bugs[idx] = dmg_bug_make_entity("wasp", start_rest=True, rush=is_rush)
            if dmg_timer <= 0.0:
                dmg_bug_pending_end = "great" if dmg_bug_score >= 18 else ("success" if dmg_bug_score >= 12 else "fail")
                dmg_bug_end_cd = 0.55
            return

        if b["state"] == "rest":
            dmg_bug_combo += 1
            if dmg_bug_combo > dmg_bug_max_combo:
                dmg_bug_max_combo = dmg_bug_combo
            if b["kind"] == "gold":
                dmg_bug_score += 3
                dmg_bug_gold_got += 1
                dmg_timer = round(dmg_timer + 1.2, 2)
                renpy.sound.play("audio/sfx/sfx_bug_gold.wav")
                dmg_bug_spawn_float(fx, fy, __("金萤王! +3分 +1.2s"), "#ffe666")
                dmg_feedback = __("【神准捕网！】捉住稀世鎏金萤王（+3分、+1.2s、入囊卖高价）！沈听雨抚掌喝彩！")
            else:
                dmg_bug_score += 1
                dmg_bug_fireflies += 1
                renpy.sound.play("audio/sfx/sfx_bug_catch.wav")
                dmg_bug_spawn_float(fx, fy, __("青萤 +1"), "#8ef6c2")
                dmg_feedback = __("稳稳入网！青尾灵萤入囊（+1分），继续盯紧林间流光！")
            dmg_bug_check_combo(fx, fy)
            dmg_bugs[idx] = dmg_bug_make_entity(kind=None, start_rest=(dmg_bug_lantern_active > 0.0), rush=is_rush)
        else:
            # 乱点暗影飞虫：打草惊蛇
            dmg_timer = max(0.0, round(dmg_timer - 1.0, 2))
            dmg_bug_combo = 0
            renpy.sound.play("audio/sfx/sfx_error.wav")
            dmg_bug_spawn_float(fx, fy, __("扑空! -1.0s"), "#ff9e80")
            dmg_feedback = __("扑空打草惊蛇（-1.0s、断连）！等青萤停枝发亮，或按【空格】灯笼引萤再出手！")
            if dmg_timer <= 0.0:
                dmg_bug_pending_end = "great" if dmg_bug_score >= 18 else ("success" if dmg_bug_score >= 12 else "fail")
                dmg_bug_end_cd = 0.55

    def dmg_bug_shoo(idx):
        global dmg_bug_combo, dmg_bug_max_combo, dmg_feedback
        if dmg_bug_pending_end or idx >= len(dmg_bugs):
            return
        b = dmg_bugs[idx]
        fx = int(b["x"]) + 10
        fy = int(b["y"])
        if b["kind"] == "wasp" and b["state"] == "rest":
            b["state"] = "fly"
            b["cd"] = 3.2
            dmg_bug_combo += 1
            if dmg_bug_combo > dmg_bug_max_combo:
                dmg_bug_max_combo = dmg_bug_combo
            renpy.sound.play("audio/sfx/sfx_bug_shoo.wav")
            dmg_bug_spawn_float(fx, fy, __("挥袖驱蜂!"), "#99e0ff")
            dmg_feedback = __("干脆利落！【右键】一袖赶走暗夜毒蜂，连击不断，放心扑萤！")
            dmg_bug_check_combo(fx, fy)
        else:
            renpy.sound.play("audio/sfx/sfx_bug_shoo.wav")
            dmg_bug_spawn_float(fx, fy, __("左键捕萤哦!"), "#d8e6e0")
            dmg_feedback = __("青萤和金萤王请用【左键】扑网，【右键】是专门用来赶走红紫毒蜂的！")

    # ==========================================================================
    # 6. 陆晚晴：药庐辨草・4x3 药匣翻牌配伍
    # ==========================================================================
    HERB_PAIRS = (
        ("h1", _("车前草"), "#8be8a8"),
        ("h2", _("山当归"), "#ffd166"),
        ("h3", _("川贝母"), "#99d6ff"),
        ("h4", _("何首乌"), "#d9a6ff"),
        ("h5", _("百年雪莲"), "#fff4c2"),
        ("h6", _("灵泉露"), "#8ef0d0"),
    )

    HERB_LORE_NOTES = {
        "h1": __("车前草利水明目，最宜煎作夏日清饮。"),
        "h2": __("山当归补血活络，乃医家调养上药！"),
        "h3": __("川贝母润肺化痰，秋露微寒时最见奇效。"),
        "h4": __("何首乌乌发固本，百岁老根殊为难得。"),
        "h5": __("百年雪莲生于寒巅，可解百毒、续元气！"),
        "h6": __("灵泉露凝后山灵脉之气，清神解乏一绝。"),
    }

    def dmg_herbs_init():
        global dmg_herbs, dmg_herb_sel, dmg_herb_lock, dmg_herb_moves, dmg_herb_preview, dmg_timer, dmg_feedback
        global dmg_herb_combo, dmg_herb_max_combo, dmg_herb_hint_used, dmg_herb_hint_pair, dmg_herb_hint_cd, dmg_herb_gift_name
        deck = []
        for kid, name, col in HERB_PAIRS:
            deck.append({"kind": kid, "label": name, "color": col, "flipped": False, "matched": False})
            deck.append({"kind": kid, "label": name, "color": col, "flipped": False, "matched": False})
        renpy.random.shuffle(deck)
        dmg_herbs = deck
        dmg_herb_sel = []
        dmg_herb_lock = 0.0
        dmg_herb_moves = 0
        dmg_herb_preview = 2.0
        dmg_herb_combo = 0
        dmg_herb_max_combo = 0
        dmg_herb_hint_used = False
        dmg_herb_hint_pair = []
        dmg_herb_hint_cd = 0.0
        dmg_herb_gift_name = ""
        dmg_timer = 32.0 + get_max_energy() / 12.0
        dmg_feedback = __("陆晚晴轻启药匣：记住位置成对配伍！连配加时 +2.5s，3连配另赠珍稀草药；按 H 可闻香识药！")

    def dmg_herb_use_hint():
        global dmg_herb_hint_used, dmg_herb_hint_pair, dmg_herb_hint_cd, dmg_feedback
        if dmg_herb_hint_used or dmg_herb_preview > 0.0:
            return
        by_kind = {}
        for i, c in enumerate(dmg_herbs):
            if not c["matched"]:
                by_kind.setdefault(c["kind"], []).append(i)
        cands = [idxs for idxs in by_kind.values() if len(idxs) == 2]
        if not cands:
            return
        dmg_herb_hint_pair = renpy.random.choice(cands)
        dmg_herb_hint_cd = 2.0
        dmg_herb_hint_used = True
        renpy.sound.play("audio/sfx/sfx_heart_pulse.wav")
        dmg_feedback = __("【闻香识药！】陆晚晴轻挥药袖，两只同源药匣瞬间泛起淡青灵光！")

    def dmg_herbs_tick():
        global dmg_herb_preview, dmg_herb_lock, dmg_herb_sel, dmg_timer, dmg_herb_hint_cd, dmg_herb_hint_pair
        if dmg_herb_hint_cd > 0.0:
            dmg_herb_hint_cd = max(0.0, round(dmg_herb_hint_cd - 0.1, 2))
            if dmg_herb_hint_cd <= 0.0:
                dmg_herb_hint_pair = []
        if dmg_herb_preview > 0.0:
            dmg_herb_preview = max(0.0, dmg_herb_preview - 0.1)
            return
        if dmg_herb_lock > 0.0:
            dmg_herb_lock = max(0.0, dmg_herb_lock - 0.1)
            if dmg_herb_lock <= 0.0:
                for i in dmg_herb_sel:
                    dmg_herbs[i]["flipped"] = False
                dmg_herb_sel = []
        dmg_timer = max(0.0, dmg_timer - 0.1)
        if dmg_timer <= 0.0:
            renpy.end_interaction("fail")

    def dmg_herb_flip(idx):
        global dmg_herb_sel, dmg_herb_lock, dmg_herb_moves, dmg_timer, dmg_feedback
        global dmg_herb_combo, dmg_herb_max_combo
        if dmg_herb_preview > 0.0 or dmg_herb_lock > 0.0:
            return
        card = dmg_herbs[idx]
        if card["matched"] or card["flipped"]:
            return
        card["flipped"] = True
        renpy.sound.play("audio/sfx/sfx_choice_click.wav")
        dmg_herb_sel.append(idx)
        if len(dmg_herb_sel) == 2:
            dmg_herb_moves += 1
            a, b = dmg_herb_sel
            if dmg_herbs[a]["kind"] == dmg_herbs[b]["kind"]:
                dmg_herbs[a]["matched"] = True
                dmg_herbs[b]["matched"] = True
                dmg_herb_sel = []
                dmg_herb_combo += 1
                if dmg_herb_combo > dmg_herb_max_combo:
                    dmg_herb_max_combo = dmg_herb_combo
                renpy.sound.play("audio/sfx/sfx_herb_pick.wav")
                note = tr(HERB_LORE_NOTES.get(dmg_herbs[a]["kind"], ""))
                if dmg_herb_combo >= 2:
                    dmg_timer = round(dmg_timer + 2.5, 1)
                    dmg_feedback = trf(_("【妙手连配 ×{c}！加时 +2.5s】{note}"), c=dmg_herb_combo, note=note)
                else:
                    dmg_feedback = trf(_("配伍成功！【{herb}】——{note}"), herb=tr(dmg_herbs[a]["label"]), note=note)
                if all(c["matched"] for c in dmg_herbs):
                    renpy.end_interaction("great" if (dmg_herb_moves <= 10 or dmg_herb_max_combo >= 3) else "success")
            else:
                dmg_herb_combo = 0
                dmg_herb_lock = 0.55
                renpy.sound.play("audio/sfx/sfx_fish_miss.wav")
                dmg_feedback = __("这两味药性不合（连配中断），记住位置再试试下一组吧！")


# ==============================================================================
# 小游戏界面 4：顾清霜（溪畔练体） / 少侠（庭院晨跑）（实景横幅赛道 + Q 版伴跑 + 雕花吐纳仪）
# ==============================================================================
screen daily_mg_run_screen():
    modal True
    zorder 88

    timer 0.1 repeat True action Function(dmg_run_tick)
    key "a" action Function(dmg_run_step, "L")
    key "K_LEFT" action Function(dmg_run_step, "L")
    key "d" action Function(dmg_run_step, "R")
    key "K_RIGHT" action Function(dmg_run_step, "R")
    if dmg_run_burst > 0.0:
        key "K_SPACE" action Function(dmg_run_trigger_burst)

    add "#000000c2"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 740)
        padding (40, 26)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 24

            vbox:
                xsize 790
                yfill True
                spacing 11

                hbox:
                    xfill True
                    if dmg_run_mode == "gu":
                        text _("溪畔练体 ・ 断刀呼吸") size 34 bold True color "#b8c9ff" outlines [ (2, "#10162be0", 1, 1) ]
                    else:
                        text _("府邸庭院 ・ 晨跑吐纳") size 34 bold True color "#ffe085" outlines [ (2, "#24180be0", 1, 1) ]
                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 12
                        if dmg_run_streak >= 5:
                            text _("黄金加速 ×1.45") size 19 bold True color "#ffe066"
                        elif dmg_run_streak >= 2:
                            text _("连步 ×[dmg_run_streak]") size 19 bold True color "#9be8b0"
                        text _("剩 [round(dmg_timer, 1)]s | 过载 [dmg_run_overloads]") size 19 bold True color ("#9be8b0" if dmg_run_overloads == 0 else "#ff9980")

                # 实景横幅跑道 + Q 版少侠（与顾清霜并肩）动态奔跑推进
                vbox:
                    spacing 5
                    hbox:
                        xfill True
                        text _("体魄锻炼总进度") size 19 bold True color "#e8f0f8"
                        text "[int(round(dmg_run_prog))]%" size 21 bold True color "#ffe085" xalign 1.0
                    fixed:
                        xysize (740, 132)
                        add ("images/minigames/run_bg_gu.jpg" if dmg_run_mode == "gu" else "images/minigames/run_bg_hero.jpg")
                        add Transform("images/icons/ui_star_on.png", xysize=(32, 32)) xpos 694 ypos 16
                        $ _runner_x = 18 + int(round(dmg_run_prog * 6.1))
                        $ _runner_y = 22 if dmg_run_last_side == "L" else 30
                        if dmg_run_mode == "gu":
                            add Transform("images/chibi/chibi_gu.png", xysize=(86, 86), fit="contain") xpos min(636, _runner_x + 42) ypos (52 - _runner_y)
                        add Transform("images/chibi/chibi_player.png", xysize=(88, 88), fit="contain") xpos min(630, _runner_x) ypos _runner_y
                        add Solid("#ffe066" if dmg_run_streak >= 5 else "#f2c138") xpos 20 ypos 112 xysize (max(4, int(round(dmg_run_prog * 7.0))), 6)

                # 爆发冲刺 QTE 槽（固定高度零抖动）
                fixed:
                    xfill True
                    ysize 54
                    if dmg_run_burst > 0.0:
                        button at ui_hover_lift:
                            xalign 0.5
                            yalign 0.5
                            padding (30, 9)
                            background UI_BTN_CRIMSON_HOVER
                            hover_background UI_BTN_GOLD_HOVER
                            action Function(dmg_run_trigger_burst)
                            hbox:
                                spacing 12
                                yalign 0.5
                                add Transform("images/minigames/key_space_q.png", ysize=28, fit="contain") yalign 0.5
                                text ((_("【横刀斩浪！】快按空格冲刺 +18%（[round(dmg_run_burst, 1)]s）") if dmg_run_mode == "gu" else _("【吐纳冲刺！】快按空格暴涨 +18%（[round(dmg_run_burst, 1)]s）"))) size 20 bold True color "#fff7b8" yalign 0.5
                    else:
                        text _("保持绿区连步 5 次触发黄金加速 ・ 蓄气信号出现时按【空格】冲刺 +18%") size 16 color "#a6c2b8" xalign 0.5 yalign 0.5

                # 气息节奏吐纳仪
                vbox:
                    spacing 5
                    text _("气息吐纳仪：稳控指针于【绿色吐纳区 45~82】，切勿冲入右侧红区！") size 17 color "#cfe6d8"
                    fixed:
                        xsize 740
                        ysize 66
                        add Transform("images/minigames/fish_track_bg.png", xysize=(740, 52)) yalign 0.5
                        add Solid("#2d945ed8") xpos 333 xysize (274, 36) yalign 0.5
                        add Solid("#b83535e0") xpos 636 xysize (94, 36) yalign 0.5
                        $ _rx = max(0, min(732, int(round(dmg_run_pace * 7.4)) - 4))
                        add Solid("#fff9e6") xpos _rx xysize (8, 58) yalign 0.5

                # 左右交替鎏金/青铜大按钮
                hbox:
                    xalign 0.5
                    spacing 40
                    textbutton _("左步 / 吸气 (A / ←)") at ui_hover_lift:
                        xsize 310
                        ysize 78
                        background (UI_BTN_GOLD_IDLE if dmg_run_last_side != "L" else UI_PANEL_CARD)
                        hover_background UI_BTN_GOLD_HOVER
                        text_size 23
                        text_bold True
                        text_color ("#fff8e6" if dmg_run_last_side != "L" else "#9a958d")
                        action Function(dmg_run_step, "L")

                    textbutton _("右步 / 呼气 (D / →)") at ui_hover_lift:
                        xsize 310
                        ysize 78
                        background (UI_BTN_GOLD_IDLE if dmg_run_last_side != "R" else UI_PANEL_CARD)
                        hover_background UI_BTN_GOLD_HOVER
                        text_size 23
                        text_bold True
                        text_color ("#fff8e6" if dmg_run_last_side != "R" else "#9a958d")
                        action Function(dmg_run_step, "R")

                text dmg_feedback size 18 color "#ffe49e" substitute False

                textbutton _("收功放弃") at ui_hover_lift:
                    xalign 0.0
                    yalign 1.0
                    padding (22, 9)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 18
                    text_color "#ffdede"
                    action Return("fail")

            fixed:
                xsize 320
                yfill True
                if dmg_run_mode == "gu":
                    add Transform("images/sprites/sprite_gu.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0
                else:
                    add Transform("images/sprites/sprite_player.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0


# ==============================================================================
# 小游戏界面 5：沈听雨 ・ 竹林捕萤捉虫（20fps 动态月夜竹林 + Q 版虫群/毒蜂 + 引萤灯笼）
# ==============================================================================
transform bug_glow_pulse:
    zoom 1.0
    block:
        easein_quad 0.42 zoom 1.08
        easeout_quad 0.42 zoom 0.96
        repeat

transform bug_net_swoop:
    zoom 1.25
    rotate -28
    alpha 0.95
    easeout_back 0.14 zoom 0.92 rotate 12
    linear 0.14 alpha 0.0

screen daily_mg_bugs_screen():
    modal True
    zorder 88

    $ _is_rush = (dmg_timer <= 7.0)
    $ _lantern_ready = (dmg_bug_lantern_cd <= 0.0)
    $ _est_val = dmg_bug_fireflies * goods_sell_price("bug_firefly") + dmg_bug_gold_got * goods_sell_price("bug_gold")

    timer 0.05 repeat True action Function(dmg_bugs_tick)
    key "K_SPACE" action Function(dmg_bug_trigger_lantern)
    # 拦截空白处右键，既保护虫子按钮 alternate 右键驱蜂，又防止误弹系统菜单
    key "mouseup_3" action NullAction()

    add "#000000b8"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1256, 740)
        padding (32, 24)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 20

            vbox:
                xsize 870
                yfill True
                spacing 10

                # 顶栏：标题 + 分数/时间/连击 + 实时虫获估值
                hbox:
                    xfill True
                    yalign 0.5
                    hbox:
                        spacing 12
                        yalign 0.5
                        text _("竹林捕萤 ・ 月夜扑网") size 30 bold True color ("#ffe066" if _is_rush else "#8ef0d0")
                        if _is_rush:
                            text _("【月夜萤潮！】") size 20 bold True color "#ff9480" yalign 0.5
                    hbox:
                        xalign 1.0
                        spacing 18
                        yalign 0.5
                        text _("得分：[dmg_bug_score]/12（18大成功）") size 20 bold True color ("#ffe085" if dmg_bug_score >= 12 else "#d8f5e8")
                        text _("连击：[dmg_bug_combo]") size 20 bold True color ("#f2a6ff" if dmg_bug_combo >= 5 else "#c8e0d8")
                        text _("剩余：[round(dmg_timer, 1)]s") size 22 bold True color ("#ff8a80" if dmg_timer <= 5.0 else "#ffe699")

                # 操作指引 + 灯笼引萤技能栏（紧凑清爽）
                hbox:
                    xfill True
                    yalign 0.5
                    spacing 14
                    hbox:
                        spacing 8
                        yalign 0.5
                        add Transform("images/minigames/icon_mouse_left.png", xysize=(22, 22)) yalign 0.5
                        text _("扑发光萤/金萤") size 16 color "#c8f2dc" yalign 0.5
                        add Transform("images/minigames/icon_mouse_right.png", xysize=(22, 22)) yalign 0.5
                        text _("赶红紫毒蜂") size 16 color "#ffb8c4" yalign 0.5
                    text _("青萤×[dmg_bug_fireflies] 金萤×[dmg_bug_gold_got]（约[_est_val]两）") size 16 bold True color "#ffe699" yalign 0.5
                    button:
                        xalign 1.0
                        padding (14, 5)
                        background (UI_BTN_GOLD_IDLE if _lantern_ready else UI_PANEL_CARD)
                        hover_background (UI_BTN_GOLD_HOVER if _lantern_ready else UI_PANEL_CARD)
                        sensitive _lantern_ready
                        action Function(dmg_bug_trigger_lantern)
                        hbox:
                            spacing 6
                            yalign 0.5
                            add Transform("images/minigames/bug_lantern_fx.png", xysize=(24, 24)) yalign 0.5
                            if dmg_bug_lantern_active > 0.0:
                                text _("引萤中 [round(dmg_bug_lantern_active, 1)]s") size 16 bold True color "#fff8b8" yalign 0.5
                            elif _lantern_ready:
                                text _("【空格】灯笼引萤") size 16 bold True color "#fff8d6" yalign 0.5
                            else:
                                text _("引萤冷却 [round(dmg_bug_lantern_cd, 1)]s") size 15 color "#a69c90" yalign 0.5

                # 860x420 月夜竹林动态捕萤画布
                fixed:
                    xalign 0.5
                    xysize (860, 420)

                    add "images/minigames/bug_forest_bg.jpg"

                    # 灯笼引萤发动时的暖金柔光
                    if dmg_bug_lantern_active > 0.0:
                        add Solid("#ffdf7a26") xysize (860, 420)

                    # 满场飘飞的 Q 版虫群（无丑陋文字方块！）
                    for _bi, _b in enumerate(dmg_bugs):
                        $ _bk = _b["kind"]
                        $ _is_rest = (_b["state"] == "rest")
                        if not (_bk == "wasp" and not _is_rest):
                            $ _bimg = "images/minigames/bug_wasp_trap.png" if _bk == "wasp" else (("images/minigames/bug_gold_beetle.png" if _bk == "gold" else "images/minigames/bug_firefly_glow.png") if _is_rest else "images/minigames/bug_shadow_fly.png")
                            $ _bsz = 102 if (_bk == "gold" and _is_rest) else (92 if _is_rest else 78)
                            button at (bug_glow_pulse if _is_rest else stain_hover):
                                xpos int(_b["x"])
                                ypos int(_b["y"])
                                xysize (_bsz, _bsz)
                                padding (0, 0)
                                background None
                                hover_background None
                                action Function(dmg_bug_catch, _bi)
                                alternate Function(dmg_bug_shoo, _bi)
                                add Transform(_bimg, xysize=(_bsz, _bsz), fit="contain") xalign 0.5 yalign 0.5

                    # 点击处竹柄捕虫网一扑挥落特效
                    if dmg_bug_net_cd > 0.0 and dmg_bug_net_seq > 0:
                        add "images/minigames/bug_net_fx.png" id ("bug_net_%d" % dmg_bug_net_seq) at bug_net_swoop xpos dmg_bug_net_x ypos dmg_bug_net_y

                    # 点击处实时上飘淡出文字
                    for _fl in dmg_bug_floats:
                        text _fl["txt"] id ("bug_fl_%d" % _fl["id"]) at dish_float_up:
                            xpos _fl["x"]
                            ypos _fl["y"]
                            size 22
                            bold True
                            color _fl["col"]
                            outlines [ (3, "#0d1f18e8", 0, 0) ]
                            substitute False

                # 余光进度条（时间剩余）
                bar:
                    value dmg_timer
                    range (18.0 + get_max_energy() / 35.0)
                    xsize 860
                    ysize 12
                    xalign 0.5
                    left_bar (UI_BAR_ALERT if dmg_timer <= 5.0 else UI_BAR_STAMINA)
                    right_bar UI_BAR_TRACK

                text dmg_feedback size 18 color "#ffe6a3" substitute False

                hbox:
                    spacing 16
                    yalign 1.0
                    if dmg_bug_score >= 12:
                        textbutton _("已达标！收网结算") at ui_hover_lift:
                            padding (26, 10)
                            background UI_BTN_GOLD_IDLE
                            hover_background UI_BTN_GOLD_HOVER
                            hover_sound "audio/sfx/sfx_menu_hover.wav"
                            text_size 19
                            text_color "#fff8e0"
                            action Return("great" if dmg_bug_score >= 18 else "success")
                    textbutton _("收网离开") at ui_hover_lift:
                        padding (22, 10)
                        background UI_BTN_CRIMSON_IDLE
                        hover_background UI_BTN_CRIMSON_HOVER
                        hover_sound "audio/sfx/sfx_menu_hover.wav"
                        text_size 18
                        text_color "#ffe4e8"
                        action Return("fail")

            fixed:
                xsize 300
                yfill True
                add Transform("images/sprites/sprite_shen.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0


# ==============================================================================
# 小游戏界面 6：陆晚晴 ・ 药庐辨草翻牌配伍
# ==============================================================================
screen daily_mg_herbs_screen():
    modal True
    zorder 88

    $ _matched_pairs = sum(1 for c in dmg_herbs if c["matched"]) // 2

    timer 0.1 repeat True action Function(dmg_herbs_tick)
    if dmg_herb_preview <= 0.0 and not dmg_herb_hint_used:
        key "h" action Function(dmg_herb_use_hint)
    add "#000000c2"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1240, 740)
        padding (40, 26)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 24

            vbox:
                xsize 790
                yfill True
                spacing 12

                hbox:
                    xfill True
                    text _("药庐辨草 ・ 翻牌配伍") size 34 bold True color "#c6f09e" outlines [ (2, "#102412e0", 1, 1) ]
                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 12
                        if dmg_herb_combo >= 2:
                            text _("连配 ×[dmg_herb_combo]") size 19 bold True color "#ffe066"
                        text _("配齐 [_matched_pairs]/6 | 步数 [dmg_herb_moves] | 剩 [round(dmg_timer, 1)]s") size 19 bold True color "#ffe085"

                hbox:
                    xfill True
                    yalign 0.5
                    if dmg_herb_preview > 0.0:
                        text _("记忆预览中（[round(dmg_herb_preview, 1)]s）——记住六味本草药匣位置！") size 18 bold True color "#9be8b0" yalign 0.5
                    else:
                        text _("连配加时 +2.5s ・ 3连配或大成功额外获赠高星草药！") size 17 color "#d8ebd0" yalign 0.5
                    textbutton (_("闻香识药 (H)") if not dmg_herb_hint_used else _("识药已用")) at ui_hover_lift:
                        xalign 1.0
                        padding (14, 6)
                        background (UI_BTN_GOLD_IDLE if (not dmg_herb_hint_used and dmg_herb_preview <= 0.0) else UI_PANEL_CARD)
                        hover_background UI_BTN_GOLD_HOVER
                        text_size 16
                        text_bold True
                        text_color ("#fff8d6" if (not dmg_herb_hint_used and dmg_herb_preview <= 0.0) else "#8c867e")
                        sensitive (not dmg_herb_hint_used and dmg_herb_preview <= 0.0)
                        action Function(dmg_herb_use_hint)

                grid 4 3:
                    xalign 0.5
                    spacing 14
                    for _hi, _hc in enumerate(dmg_herbs):
                        $ _show_face = (dmg_herb_preview > 0.0) or _hc["flipped"] or _hc["matched"]
                        $ _is_hinted = (_hi in dmg_herb_hint_pair)
                        $ _box_img = "images/minigames/herb_box_matched.png" if _hc["matched"] else ("images/minigames/herb_box_open.png" if (_show_face or _is_hinted) else "images/minigames/herb_box_closed.png")
                        button at ui_hover_lift:
                            padding (0, 0)
                            background None
                            hover_sound "audio/sfx/sfx_menu_hover.wav"
                            sensitive (not _show_face and dmg_herb_lock <= 0.0)
                            action Function(dmg_herb_flip, _hi)
                            fixed:
                                xysize (174, 118)
                                add _box_img
                                if _show_face:
                                    hbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing 6
                                        add "images/minigames/herb_icon_{}.png".format(_hc["kind"]) yalign 0.5
                                        vbox:
                                            yalign 0.5
                                            spacing 2
                                            text "[_hc['label']!t]" size 20 bold True color _hc["color"] outlines [ (1, "#0d1a10e0", 1, 1) ]
                                            if _hc["matched"]:
                                                text _("{image=images/icons/ui_star_on.png} 已配伍") size 14 color "#ffe485"
                                elif _is_hinted:
                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing 4
                                        text _("药香同源") size 18 bold True color "#a8ffcf" xalign 0.5 outlines [ (1, "#0b2416e8", 1, 1) ]
                                        text _("快启封配对") size 15 color "#e6ffef" xalign 0.5
                                else:
                                    text _("秘制药匣") size 16 bold True color "#f0dcba" xalign 0.5 yalign 0.88 outlines [ (1, "#24140be0", 1, 1) ]

                text dmg_feedback size 18 color "#ffe49e" substitute False

                textbutton _("合匣放弃") at ui_hover_lift:
                    xalign 0.0
                    yalign 1.0
                    padding (22, 9)
                    background UI_BTN_CRIMSON_IDLE
                    hover_background UI_BTN_CRIMSON_HOVER
                    text_size 18
                    text_color "#ffdede"
                    action Return("fail")

            fixed:
                xsize 320
                yfill True
                add Transform("images/sprites/sprite_lu.png", ysize=640, fit="contain") xalign 0.5 yalign 1.0


# ==============================================================================
# 后 3 位侠女小游戏 & 少侠自主晨跑剧情封装 Label
# ==============================================================================
label daily_mg_gu_train:
    gu "想练就稳健下盘与绵长内息，靠的不是蛮力，是呼吸步法。跟上我的节拍，别掉队。"
    $ dmg_run_init("gu")
    call screen daily_mg_run_screen
    $ _r = _return
    if _r == "great":
        $ record_woodcut()
        $ _cmt = __("……竟一气呵成毫无紊乱！不错，你这身底子，足够在刀光剑影里站稳了。")
        gu "……竟一气呵成毫无紊乱！不错，你这身底子，足够在刀光剑影里站稳了。"
    elif _r == "success":
        $ _cmt = __("勉强跟上了。收功吐气，拿这壶溪水润润喉。")
        gu "勉强跟上了。收功吐气，拿这壶溪水润润喉。"
    else:
        $ _cmt = __("气息散了。稳住心神，明日再随我练过。")
        gu "气息散了。稳住心神，明日再随我练过。"
    $ record_mg_summary(_("溪畔练体 ・ 断刀呼吸"), "gu", _r, [(_("锻体总进度"), "{}%".format(int(round(dmg_run_prog)))), (_("爆发斩浪命中"), trf(_("{n} 次"), n=dmg_run_bursts_hit)), (_("最高连步"), trf(_("{n} 连步"), n=dmg_run_max_streak)), (_("气息过载"), trf(_("{n} 次"), n=dmg_run_overloads))], _cmt)
    if not mg_result_defer:
        call show_last_mg_result(build_daily_mg_preview_rewards("gu", _r))
    return _r

label daily_mg_hero_run:
    $ dmg_run_init("hero")
    call screen daily_mg_run_screen
    $ _r = _return
    $ _cmt = __("气血奔涌、步履生风，今日体魄又精进了几分！") if _r in ("great", "success") else __("方才呼吸略显散乱，调整节拍随时可再练过。")
    $ record_mg_summary(_("府邸庭院 ・ 晨跑吐纳"), "player", _r, [(_("晨跑总进度"), "{}%".format(int(round(dmg_run_prog)))), (_("吐纳冲刺命中"), trf(_("{n} 次"), n=dmg_run_bursts_hit)), (_("最高连步"), trf(_("{n} 连步"), n=dmg_run_max_streak)), (_("气息过载"), trf(_("{n} 次"), n=dmg_run_overloads))], _cmt)
    if not mg_result_defer:
        call show_last_mg_result
    return _r

label daily_mg_shen_bugs(free_mode=False):
    # 检查并消耗 1 把【竹柄捕虫网】（测试台无网时自动临时赠 1 把以便直测，正式游玩严格要求购买）
    if inventory.get("bug_net", 0) <= 0:
        if free_mode:
            "竹林捕萤需要【竹柄捕虫网】！请先前往【烟雨集市 ・ 货郎老周】购买（8 两/把）。"
            return "fail"
        elif not is_debug_panel_enabled():
            "行囊里没有【竹柄捕虫网】！请先前往【烟雨集市】购买捕虫网再来。"
            return "fail"
        else:
            $ inventory["bug_net"] = 1
            "【开发测试提示】行囊暂无捕虫网，测试台已临时补发 1 把【竹柄捕虫网】供直测。"
    $ consume_bug_net()
    if not free_mode:
        shen "青衣楼新入门的暗探都要练「暗夜辨微」——喏，握紧你的竹柄捕虫网！左键扑发光萤虫、右键挥袖赶走红紫毒蜂、危急时按空格点亮引萤灯笼，捉到的灵萤归你拿去集市卖钱！"
    $ dmg_bugs_init()
    call screen daily_mg_bugs_screen
    $ _r = _return
    $ dmg_bug_est_silver = grant_caught_bugs(dmg_bug_fireflies, dmg_bug_gold_got)
    if _r == "great":
        $ _cmt = __("好家伙，连鎏金萤王都在蜂群里被你手到擒来！这批灵萤拿到集市准能卖个大价钱！")
        if not free_mode:
            shen "好家伙，连鎏金萤王都在蜂群里被你手到擒来！少侠这眼力手速，怕是要抢我们青衣楼的饭碗咯！"
    elif _r == "success":
        $ _cmt = __("眼明手快、收网利落！入囊的灵萤记得去烟雨集市换银子哦。")
        if not free_mode:
            shen "不错不错，眼明手快！这些萤虫照着夜路还怪好看的呢，拿去集市也能卖不少银两。"
    else:
        $ _cmt = __("林间毒蜂狡猾、虫影翻飞，虽未达高分，但已经入网的萤虫依然归你入囊！")
        if not free_mode:
            shen "噗嗤，动作太大被毒蜂扰了心神吧？没关系，抓到的萤虫先收好，买把新捕虫网咱们再来！"
    $ record_mg_summary(
        _("竹林捕萤 ・ 月夜扑网"),
        "shen",
        _r,
        [
            (_("捕虫总分"), trf(_("{s} 分（12 通关 / 18 大成功）"), s=dmg_bug_score)),
            (_("青尾灵萤入囊"), trf(_("{n} 只（单价 {p} 两）"), n=dmg_bug_fireflies, p=goods_sell_price("bug_firefly"))),
            (_("鎏金萤王入囊"), trf(_("{n} 只（单价 {p} 两）"), n=dmg_bug_gold_got, p=goods_sell_price("bug_gold"))),
            (_("最高连击"), trf(_("{c} 连击"), c=dmg_bug_max_combo)),
        ],
        _cmt
    )
    if not mg_result_defer:
        $ _bug_rwds = []
        if dmg_bug_fireflies > 0:
            $ _bug_rwds.append(trf(_("获得【青尾灵萤】×{n}"), n=dmg_bug_fireflies))
        if dmg_bug_gold_got > 0:
            $ _bug_rwds.append(trf(_("获得【鎏金萤王】×{n}"), n=dmg_bug_gold_got))
        if dmg_bug_est_silver > 0:
            $ _bug_rwds.append(trf(_("集市估值约 {v} 两"), v=dmg_bug_est_silver))
        if dmg_bug_sp > 0:
            $ grant_sp(dmg_bug_sp)
            $ _bug_rwds.append(trf(_("连击赏赐 +{v} SP"), v=dmg_bug_sp))
        if dmg_bug_aff > 0 and not free_mode:
            $ _da_s = change_aff("shen", dmg_bug_aff)
            if _da_s > 0:
                $ _bug_rwds.append(trf(_("沈听雨好感 +{v}"), v=_da_s))
        if not free_mode:
            $ _bug_rwds.extend(build_daily_mg_preview_rewards("shen", _r))
        call show_last_mg_result(_bug_rwds if _bug_rwds else None)
    return _r

label daily_mg_lu_herbs:
    lu "药庐刚晒干六味灵草，分装在十二只木匣里。少侠可愿帮我凭记忆两两配伍归类？连配成功或一气呵成，我另赠珍稀灵草相谢。"
    $ dmg_herbs_init()
    call screen daily_mg_herbs_screen
    $ _r = _return
    if _r == "great" or dmg_herb_max_combo >= 3:
        $ _gift_gid = "herb_4" if _r == "great" else "herb_3"
        $ add_good(_gift_gid, 1)
        $ dmg_herb_gift_name = tr(GOODS[_gift_gid]["name"])
    if _r == "great":
        $ _cmt = __("举手投足便将六味灵草配得清清楚楚……少侠这份过目不忘的心力，实在难得，这株珍稀灵草便赠你入囊吧。")
        lu "举手投足便将六味灵草配得清清楚楚……少侠这份过目不忘的心力，实在难得，这株珍稀灵草便赠你入囊吧。"
    elif _r == "success":
        $ _cmt = __("多亏少侠相助，这批药匣总算理顺了。来，尝一盏新泡的安神花露吧。")
        lu "多亏少侠相助，这批药匣总算理顺了。来，尝一盏新泡的安神花露吧。"
    else:
        $ _cmt = __("草木繁杂，一时记混也是常事。无妨，歇口气咱们待会儿再试。")
        lu "草木繁杂，一时记混也是常事。无妨，歇口气咱们待会儿再试。"
    $ _matched_p = sum(1 for c in dmg_herbs if c["matched"]) // 2
    $ record_mg_summary(_("药庐辨草 ・ 翻牌配伍"), "lu", _r, [(_("配齐药对"), "{}/6".format(_matched_p)), (_("最高妙手连配"), trf(_("{c} 连配"), c=dmg_herb_max_combo)), (_("翻牌总步数"), trf(_("{n} 步"), n=dmg_herb_moves)), (_("额外赠药"), (dmg_herb_gift_name if dmg_herb_gift_name else __("无")))], _cmt)
    if not mg_result_defer:
        $ _lu_rwds = build_daily_mg_preview_rewards("lu", _r) or []
        if dmg_herb_gift_name:
            $ _lu_rwds.append(trf(_("陆晚晴额外赠药：【{g}】×1（已入行囊）"), g=dmg_herb_gift_name))
        call show_last_mg_result(_lu_rwds if _lu_rwds else None)
    return _r


# ==============================================================================
# 通用古风小游戏结算界面（全部每日小游戏 + 劳作/伏击小游戏共用）
# ==============================================================================
init python:
    def record_mg_summary(title, char_id, result, stats_list, comment=""):
        global last_mg_summary
        last_mg_summary = {
            "title": title,
            "char_id": char_id,
            "result": result,
            "stats": stats_list,
            "comment": comment,
        }

    def build_daily_mg_preview_rewards(char_id, result, extra_aff=0, extra_sp=0):
        """用于独立/测试台模式下同样完整展示该佳人小游戏的应得好感/信任/银两/SP 结算明细。"""
        if result == "fail":
            if extra_aff > 0 or extra_sp > 0:
                return [trf(_("过程实时累计（未通关不计完成）：好感 +{a} ・ +{s} SP"), a=extra_aff, s=extra_sp)]
            return None
        tpl = DAILY_CHAR_TASKS.get(char_id, {}).get("minigame", {})
        bonus = 1 if result == "great" else 0
        aff_total = chat_aff_gain(tpl.get("aff", 6) + bonus * 2) + extra_aff
        trust_total = tpl.get("trust", 4) + bonus * 2
        silver_total = tpl.get("silver", 0) + (bonus * 8 if tpl.get("silver", 0) > 0 else 0)
        sp_total = tpl.get("sp", 4) + bonus * 2 + extra_sp
        cname = tr(CHAR_META[char_id]["name"])
        items = [
            trf(_("{name}好感 +{v}"), name=cname, v=aff_total),
            trf(_("信任 +{v}"), v=trust_total),
        ]
        if silver_total > 0:
            items.append(trf(_("银两 +{v} 两"), v=silver_total))
        items.append(trf(_("阅历 +{v} SP"), v=sp_total))
        return items

    def mg_result_sprite(char_id, result):
        if char_id == "player" or not char_id:
            return "images/sprites/sprite_player.png"
        if char_id == "xiao":
            if result == "great":
                return char_mood_sprite("xiao", "blush")
            elif result == "fail":
                return char_mood_sprite("xiao", "pout")
            return char_mood_sprite("xiao", "happy")
        if char_id in CHAR_META:
            return CHAR_META[char_id]["sprite"]
        return "images/sprites/sprite_player.png"

label show_last_mg_result(rewards=None):
    if last_mg_summary:
        call screen minigame_result_screen(last_mg_summary, rewards=rewards)
    return

screen minigame_result_screen(summary, rewards=None):
    modal True
    zorder 92

    $ _res = summary.get("result", "fail")
    $ _cid = summary.get("char_id")
    $ _title = summary.get("title", "")
    $ _stats = summary.get("stats", [])
    $ _comment = summary.get("comment", "")

    if _res == "great":
        $ _rank_txt = __("大成功 ・ 妙手天成")
        $ _rank_col = "#ffd966"
        $ _rank_bg = "#3d2f14f8"
        $ _stars = 3
    elif _res == "success":
        $ _rank_txt = __("挑战成功 ・ 圆满达成")
        $ _rank_col = "#8ef0b0"
        $ _rank_bg = "#193326f8"
        $ _stars = 2
    elif _res == "normal":
        $ _rank_txt = __("勉强过关 ・ 小有斩获")
        $ _rank_col = "#ffb870"
        $ _rank_bg = "#362617f8"
        $ _stars = 1
    else:
        $ _rank_txt = __("惜败收手 ・ 再接再厉")
        $ _rank_col = "#ff8a80"
        $ _rank_bg = "#361919f8"
        $ _stars = 0

    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_ESCAPE" action Return(True)

    add "#000000c2"

    frame:
        xalign 0.5
        yalign 0.5
        xysize (1080, 620)
        padding (38, 30)
        background UI_PANEL_DARK

        hbox:
            xfill True
            yfill True
            spacing 26

            vbox:
                xsize 670
                yfill True
                spacing 14

                # 顶部评级徽章卡
                frame:
                    xfill True
                    padding (22, 16)
                    background _rank_bg
                    hbox:
                        xfill True
                        yalign 0.5
                        vbox:
                            spacing 4
                            text "[_title!t]" size 22 color "#e6d8c3"
                            text _rank_txt size 34 bold True color _rank_col substitute False
                        hbox:
                            xalign 1.0
                            yalign 0.5
                            spacing 6
                            for _si in range(3):
                                add Transform("images/icons/ui_star_on.png" if _si < _stars else "images/icons/ui_star_off.png", xysize=(32, 32))

                # 战绩统计明细
                frame:
                    xfill True
                    padding (20, 14)
                    background "#261f1af0"
                    vbox:
                        xfill True
                        spacing 8
                        text _("【本局战绩统计】") size 20 bold True color "#ffe085"
                        for _k, _v in _stats:
                            hbox:
                                xfill True
                                text "[_k!t]" size 20 color "#d9cbb8"
                                text str(_v) size 21 bold True color "#fff5e0" xalign 1.0 substitute False

                # 收获奖励区
                if rewards:
                    frame:
                        xfill True
                        padding (20, 12)
                        background "#1f2e24f0"
                        vbox:
                            spacing 6
                            text _("【本次收获奖励】") size 20 bold True color "#9be8b0"
                            hbox:
                                box_wrap True
                                spacing 18
                                for _rtxt in rewards:
                                    text _rtxt size 20 bold True color "#e8fff0" substitute False

                # 佳人/少侠点评语
                if _comment:
                    frame:
                        xfill True
                        padding (18, 12)
                        background "#2b221cf0"
                        text _comment size 19 color "#f2e4ce" substitute False

                # 底部确认按钮
                textbutton _("确认收讫（空格 / 回车）") at ui_hover_lift:
                    xalign 0.5
                    yalign 1.0
                    padding (44, 14)
                    background UI_BTN_GOLD_IDLE
                    hover_background UI_BTN_GOLD_HOVER
                    hover_sound "audio/sfx/sfx_menu_hover.wav"
                    text_size 24
                    text_color "#fff8e6"
                    action Return(True)

            # 右侧伴随立绘
            fixed:
                xsize 300
                yfill True
                add Transform(mg_result_sprite(_cid, _res), ysize=550, fit="contain") xalign 0.5 yalign 1.0
