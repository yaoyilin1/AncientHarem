# ==============================================================================
# 双美同场奇遇（含风月双美版）与 7 组场景状态化专属互动
# ==============================================================================

# ==============================================================================
# 场景状态化专属互动处理（让 19 个 3D 房间内的角色呈现鲜活日常）
# ==============================================================================

label handle_char_status_action(char_id, st_id):
    $ status_acted_today.add(st_id)
    if st_id == "st_xiao_bath":
        show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
        "水雾朦胧，温热泉眼腾起层层白烟。小桃正靠在青石池畔轻撩泉水，几缕湿润发丝贴在她泛着粉晕的锁骨间，忽然见你隔雾递来一条烘暖的干帕，惊得耳尖一下红到了颈窝。"
        xiao "呀！少爷怎么悄没声地从雾气里走过来，还突然递帕子……讨厌，泉水本来就热，您这样盯着人家看，小桃脸都快烧起来啦！"
        player "雾气这么浓，怕你泡久了发闷，特意带了温热的干帕与酸梅汤过来。"
        show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
        "小桃裹紧湿润微透的浴巾，眨巴着水汪汪的大眼睛向池沿挪近两步，手肘轻轻撑在青石上仰脸看你。"
        xiao "嘿嘿，就知道少爷最心疼我了……不过我两只手都湿漉漉的，帕子接过去一会儿就全浸湿了嘛，少爷能不能再帮人帮到底呀？"
        player "哦？小桃大管家这是在暗示我亲自伺候你擦水珠？"
        show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
        xiao "才、才不是让您伺候呢……只是背上和肩头水珠流下来好痒，小桃自己够不着嘛！就擦一下下，好不好？"
        menu:
            "热雾萦绕间，少女白皙泛红的香肩近在眼前，她咬着唇羞怯又期待地看你——"
            "执起温热干帕，隔着水雾轻柔替她按干肩头与后颈的水珠，指腹不经意蹭过她温滑肌肤":
                show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
                xiao "唔……少爷的手好轻好暖和，隔着帕子按在颈窝上酥酥麻麻的，比温泉水还让人舒服呢……"
                player "擦干些，别待会儿起身被山风吹着凉了。"
                show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
                xiao "那礼尚往来，小桃也要替少爷擦擦额头的薄汗！您弯一下腰嘛……嘿嘿，趁机偷偷闻到了少爷身上的味道，好安心呀。"
            "坏心眼俯身凑近她微烫的耳畔低笑：「雾这么浓，怎么连小桃脸红得像水蜜桃都藏不住呢？」":
                show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
                xiao "呜呀！少爷又贴着耳朵逗人家！热气吹过来耳朵都软啦……再笑话我，我可要泼水把少爷衣裳全淋湿咯！"
                player "你敢泼，我就把你一起抱回池子里再泡半个时辰。"
                show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
                xiao "讨厌……少爷明知道小桃最怕您说这种撩人的话，还不许人还手！好嘛好嘛，分少爷半杯酸梅汤，咱们靠着池石一起歇会儿！"
        $ _de = recover_energy(12)
        $ _da = change_aff("xiao", 3)
        $ change_intimacy("xiao", 3)
        "温热泉雾伴着少女娇笑与淡淡花香，周身神思顿时清朗。（精力 +[_de]，小桃好感 +[_da]、亲密 +3）"
    elif st_id == "st_xiao_snack":
        show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
        "暖黄灯火下，小桃正守着炭火小炉慢煨一盅桂花莲子甜汤，柔顺的长发松松挽在脑后，几缕碎发垂在微红颊侧。见你推门进来，她立刻眉开眼笑地端起青瓷小碗迎上来，还鼓起小嘴细细吹了吹热气。"
        xiao "少爷忙了一整天肯定饿坏啦！我听见院门口有脚步声，刚刚好把火熄了盛出来。今晚特意多放了一勺新酿的桂花蜜，快坐下来尝尝嘛！"
        player "隔着两道门就闻见甜香了。瞧你额头都烤出细汗了，怎么自己守在灶边这么久？"
        show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
        xiao "火候大了莲子会散，火候小了又不够软糯呀……反正等少爷回家的时候也没什么事做，守着小炉子想着您待会儿喝汤笑起来的模样，时间一下子就过得飞快。"
        player "你呀，总把心思全花在我身上。来，先别站着，坐到我身旁歇口气。"
        "你拉着她在圆凳上挨着自己坐下，抬手用袖帕轻轻替她拭去鼻尖沾染的一点细汗，小桃顿时乖乖仰着脸一动不动，只红着耳根把白瓷汤匙递到你眼前。"
        xiao "汤温刚刚好不烫嘴啦！少爷快张嘴尝一口，看看今夜的甜度合不合心意？"
        menu:
            "桂香扑鼻，小桃满眼期待地凑近半步望向你——"
            "接过汤匙顺手舀起一勺先喂到她唇边：「你守炉子最辛苦，第一口当然归小桃。」":
                show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
                xiao "呀……少爷居然反过来喂我喝……我、我手都不知道往哪儿放了啦！"
                "小桃红着脸轻轻含住瓷匙抿下一口甜汤，眼尾弯起盈盈水光，又害羞地把同一把汤匙盛满递回你唇边。"
                xiao "好甜……比我自己试味的时候甜了十倍呢！这下轮到少爷喝啦——不许嫌弃这是小桃刚刚用过的勺子哦……"
                player "我巴不得天天和你共这一把勺子。"
                show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
                xiao "唔……少爷太坏了，喝个夜宵都让人家心跳得这么厉害！"
            "大口喝完夸她手艺胜过醉红楼大厨，并伸手轻揉她柔软的发顶顺势将她揽近":
                show expression char_mood_sprite("xiao", "happy") at sprite_right as active_char with dissolve
                xiao "嘿嘿，少爷真的觉得比醉红楼还好吃吗？那以后少爷嘴馋了就别老往外面跑，只回府里吃小桃做的点心好不好？"
                player "一言为定，全镇上下也就你熬的汤最合我胃口。"
                show expression char_mood_sprite("xiao", "blush") at sprite_right as active_char with dissolve
                "小桃开心地靠上你的胳膊轻蹭了两下，眼里满是小女儿的得意与甜蜜。"
                xiao "只要少爷爱喝，小桃每天晚上都在房里给您温着！喝完汤也别急着走，再陪小桃靠着暖炉坐一会儿嘛。"
        $ _ds = recover_stamina(15)
        $ _da = change_aff("xiao", 3)
        $ change_trust("xiao", 3)
        "暖香甜汤入腹，寒意与倦意尽散。（体力 +[_ds]，小桃好感 +[_da]、信任 +3）"
    elif st_id == "st_lin_ink":
        show expression char_mood_sprite("lin", "normal") at sprite_right as active_char with dissolve
        "藏经阁午后光影斜斜落上紫檀书案，松烟墨气清幽。苏清雪正伏案细核一叠泛黄的旧县志，雪白袖口挽起半寸露出纤细皓腕，见你主动拿起墨锭站到身侧，清冷眉眼顿时柔和了几分。"
        lin "这方端溪砚素来极少容旁人触碰……不过你研墨的力道倒意外沉稳，既不飞溅也不滞涩。有你在旁研墨递卷，这些繁杂旧志竟变得顺畅许多……多谢。"
        player "替苏大才女红袖添香，那可是求之不得的雅事。只是苏姑娘连续抄了半个时辰，手腕都酸了吧？"
        show expression char_mood_sprite("lin", "blush") at sprite_right as active_char with dissolve
        "你一面说着，一面借着递卷的空档指腹极轻地掠过她微凉的手背，顺势把一方温热棉帕垫在了她腕下。苏清雪纤指微蜷，耳尖瞬间泛起薄红，端起手边茶盏欲掩饰窘态，却发现杯里早已凉透。"
        menu:
            "紫檀案前墨香袅袅，清冷才女正端着凉茶悄悄偷瞄你的神色——"
            "坏心眼俯身凑近她耳畔低笑：「苏姑娘，茶又凉了——莫非是我站得太近，让你连批注都写走神了？」":
                show expression char_mood_sprite("lin", "blush") at sprite_right as active_char with dissolve
                lin "胡、胡说八道！书阁重地，谁许你突然贴着耳朵说话的……墨汁都差点滴到县志上了！快站直些，替我把左面那卷舆图递过来！"
                player "遵命，苏先生。不过先生刚才写的那行批注，墨迹怎么抖得像波浪似的？"
                show expression char_mood_sprite("lin", "pout") at sprite_right as active_char with dissolve
                lin "……还说！再笑话我，今儿这方端溪砚便罚你洗上三遍！"
            "顺手轻轻按揉她微酸的纤细手腕，温声道：「歇半盏茶工夫吧，剩下这几页我替你朗声念出来，你闭目听着便好。」":
                show expression char_mood_sprite("lin", "happy") at sprite_right as active_char with dissolve
                lin "……你的手心总是这样暖，按在腕脉上竟真叫人松快不少。那便劳烦公子念给我听吧——只是不许趁我闭眼，又偷看我书案最里头那本私密手札。"
                player "君子一言，绝不偷看。顶多……光明正大盯着苏姑娘安静听书的俏脸多看几眼。"
                show expression char_mood_sprite("lin", "blush") at sprite_right as active_char with dissolve
                lin "……真拿你没办法。念书吧！"
        $ add_talent(4)
        $ _da = change_aff("lin", 3)
        $ change_trust("lin", 2)
        "红袖添香间你对典籍脉络大有领悟。（才情 +4，苏清雪好感 +[_da]、信任 +2）"
    elif st_id == "st_liu_comb":
        show expression char_mood_sprite("liu", "happy") at sprite_right as active_char with dissolve
        "红烛映照着雕花铜镜，满室幽幽兰香浮动。柳如烟散开如瀑青丝坐在妆台前，手中正握着一把雕花牛角梳，从镜中瞥见你推门而入，美眸含春地朝你扬了扬手里的梳子。"
        liu "来得正好，丫鬟手笨总爱扯痛奴家的发根。公子不是自诩心细手巧么？过来替奴家把这头青丝理顺、再挽个发髻，可敢接这差事？"
        player "替花魁娘子梳妆，那是求之不得的美差。不过先说好，梳得好有没有赏？"
        show expression char_mood_sprite("liu", "blush") at sprite_right as active_char with dissolve
        "柳如烟轻笑一声，将温润的牛角梳放进你掌心，顺势微微仰起天鹅般光洁的脖颈，从铜镜里直勾勾迎上你的视线。"
        liu "咯咯，公子的手倒比丫鬟还轻巧些……慢一点梳，可别扯疼奴家的青丝哟。至于赏赐嘛，得看公子待会儿的手艺能不能讨奴家欢心了。"
        "你接过牛角梳，手指穿梭在她柔滑如缎、带着淡淡兰麝幽香的黑发之间，指腹偶尔不经意掠过她微烫的耳尖与后颈，引得镜中佳人长睫轻颤。"
        menu:
            "铜镜里花魁眼波流转，雪白后颈与微红耳根就在你指尖方寸之间——"
            "替她细细理顺青丝并插好白玉步摇，俯身借镜光在她发顶落下一吻：「这手艺，够不够换柳姑娘一个笑脸？」":
                show expression char_mood_sprite("liu", "blush") at sprite_right as active_char with dissolve
                liu "呀……镜子里全瞧见你偷亲人家发顶啦！真是越来越没规矩……可偏偏被你这样仔细伺候着，奴家心口倒甜得发慌。"
                player "往后每日晨起，我都乐意替你梳这一头青丝。"
                liu "贫嘴的冤家……那这把牛角梳便归你收着了，往后奴家的头发，只许你一个人碰。"
            "故意停下梳子，抬起微凉指腹轻描她细腻的眉峰调笑：「发髻梳好了，要不要再让我替花魁画一对绝世蛾眉？」":
                show expression char_mood_sprite("liu", "happy") at sprite_right as active_char with dissolve
                liu "好啊，我倒要看看公子画眉的本事！不过先警告你，要是敢把奴家的眉画歪半分，待会儿我就拿胭脂笔在你脸上画只大乌龟！"
                player "放心，我画眉的手稳得很——只要柳姑娘别故意拿那双勾魂的眼睛一直从镜子里撩我。"
                show expression char_mood_sprite("liu", "blush") at sprite_right as active_char with dissolve
                liu "咯咯……自己定力不够，倒反过来怪奴家眼波太勾人？行了，画得真好看——赏你凑近些，闻闻奴家新换的玫瑰胭脂香。"
        $ change_intimacy("liu", 3)
        $ change_trust("liu", 3)
        "烛火映着铜镜，满室兰香与低语令人心醉。（柳如烟亲密 +3、信任 +3）"
    elif st_id == "st_gu_blade":
        show expression char_mood_sprite("gu", "normal") at sprite_right as active_char with dissolve
        "溪林竹舍火塘噼啪作响，顾清霜正挽起一截玄色衣袖，皱着眉试图单手往小臂一道新添的刀气擦痕上洒金疮药。见你推门进来顺手接过她手里药瓶与纱布，冷面侠女微怔片刻，却罕见地没有抢回去。"
        gu "……练刀时被劲风石屑划了一道小伤而已，你倒眼神毒、动作快。既多管闲事，那手脚便麻利些。"
        player "嘴上说着小伤，再不管可要渗血染红袖口了。别动，我替你撒药缠好。"
        show expression char_mood_sprite("gu", "blush") at sprite_right as active_char with dissolve
        "你蹲在竹凳旁极轻柔地替她拭净血渍、敷匀药粉，温热指腹顺着她紧致纤细的小臂绕缠素白纱布。平日横刀杀敌眉头都不皱一下的女侠，被你如此细致贴近照料，反倒耳尖悄悄泛起一抹滚烫薄红。"
        menu:
            "暖灯下断刀侠女难得卸下尖刺乖乖伸着手腕，眼神别扭却柔和地落在你身上——"
            "缠完纱布坏心眼在绷带结上系了个精致蝴蝶结，低笑调侃：「好了，这回冷面女侠也多了几分俏皮。」":
                show expression char_mood_sprite("gu", "pout") at sprite_right as active_char with dissolve
                gu "……你竟敢在我的伤臂上打这种丫头片子才系的蝴蝶结？！混账东西，信不信我立刻拿另一只手拍飞你！"
                player "别拆别拆，我这结系得最牢靠，练刀都不带散的。"
                show expression char_mood_sprite("gu", "blush") at sprite_right as active_char with dissolve
                gu "哼……算了，懒得重缠。既来了，便陪我喝完这碗温酒再走。"
            "吹了吹纱布结轻轻拍了拍她微凉手背，沉声叮嘱：「下次练刀莫太拼命，伤着我会心疼。」":
                show expression char_mood_sprite("gu", "blush") at sprite_right as active_char with dissolve
                gu "……少说这些让人分神的软话。不过……既已为你所托，我会多留几分神。来，陪我喝完这碗温酒，顺便说说镇上最新的江湖风声。"
        $ add_reputation(4)
        $ change_trust("gu", 4)
        $ _da = change_aff("gu", 2)
        "替断刀侠女细敷伤药后对饮畅谈，收获江湖秘闻。（声望 +4，顾清霜信任 +4、好感 +[_da]）"
    elif st_id == "st_shen_tea":
        show expression char_mood_sprite("shen", "happy") at sprite_right as active_char with dissolve
        "集市茶摊树影婆娑，沈听雨单手摇扇、另手支颐，正笑眯眯盯着棋盘上纠缠不休的黑白残局。见你落座，她挑眉推来一只盛满黑子的竹盒，眼底满是跃跃欲试的狡黠。"
        shen "来得正好！这盘残局我摆了一早晨，茶摊老客全输光了茶钱——少侠敢不敢执黑陪本姑娘杀一局？赢了，十二两茶资连带刚收到的商帮密信全归你；输了可要请我吃糖炒栗子！"
        player "沈大密探下棋向来爱使诈，先说好，待会儿输了可不准拿折扇掀棋盘。"
        show expression char_mood_sprite("shen", "blush") at sprite_right as active_char with dissolve
        "棋过中盘，沈听雨见局面渐紧，果真坏笑着故意倾身替你斟茶，试图拿衣袖悄悄拂偏你边角一枚关键黑子——却被你眼疾手快一把按住作案的小手，顺势在棋眼稳稳落下一记绝杀！"
        menu:
            "被当场抓包使诈的小手正暖融融压在你掌心之下，俏密探吐了吐舌头眼珠直转——"
            "坏笑轻捏她指尖调侃：「好啊，青衣楼王牌暗探下棋居然偷换棋子！除了茶资和密信，是不是还得加罚一点利息？」":
                show expression char_mood_sprite("shen", "blush") at sprite_right as active_char with dissolve
                shen "哎呀，被你抓个正着！少侠这步棋走得又毒又刁钻，愿赌服输——这十二两茶资、刚收到的商帮风声一并归你啦！至于利息嘛……等晚上进密阁再慢慢讨，街上可不准耍流氓！"
            "大度松开手笑吟吟推回半袋碎银：「棋是赢了，不过糖炒栗子我照样请——谁让沈姑娘输棋鼓腮帮的样子挺可爱。」":
                show expression char_mood_sprite("shen", "happy") at sprite_right as active_char with dissolve
                shen "哼，少拿甜枣哄人！不过冲少侠这副风度，这十二两茶资和商帮绝密风声我全数奉上，外加附赠一句——你这棋艺和哄人的本事一样，越来越难防啦！"
        $ add_silver(12)
        $ add_reputation(4)
        $ change_trust("shen", 3)
        "谈笑对弈间满载而归。（银两 +12 两，声望 +4，沈听雨信任 +3）"
    elif st_id == "st_lu_herb":
        show expression char_mood_sprite("lu", "happy") at sprite_right as active_char with dissolve
        "后山药坡清风拂面，晨露在嫩绿草叶上晶莹滚动。陆晚晴手持一只白瓷小瓢，正弯腰细心收集百草叶尖上的晨露，见你熟门熟路替她分拣好药篓里几株易混的毒草与灵草，温润眸中顿时漾开盈盈笑意。"
        lu "少侠辨草识露愈发老练了，方才那两株极难分辨的『紫云英』与『断肠藤』你一眼便挑了出来。来，分你半盏刚凝好的青露，清甜甘润、最能养神去乏。"
        player "医仙亲手采的晨露，喝一口怕是能延年益寿。不过陆姑娘一直在弯腰采露，这半盏青露还是你先喝润润喉吧。"
        show expression char_mood_sprite("lu", "blush") at sprite_right as active_char with dissolve
        "陆晚晴抿唇轻笑，端起白瓷玉盏轻轻抿下一小口，随即眼波温柔地将同一只白瓷盏递回你眼前，耳尖在日光下微微泛粉。"
        menu:
            "淡雅草木兰香随山风扑面而来，温润医仙捧着刚抿过半口的玉盏含笑望向你——"
            "毫不客气就着她刚抿过的杯沿仰头喝尽，坏笑赞叹：「果然比寻常山泉甜了十倍，也不知是露水甜还是陆姑娘唇脂甜？」":
                show expression char_mood_sprite("lu", "blush") at sprite_right as active_char with dissolve
                lu "呀……少侠竟故意对着人家刚才喝过的地方抿下去！真是个不知羞的坏家伙……不过，这清露既合你胃口，往后每日清晨晚晴都替你多采一盏便是。"
            "接过玉盏轻啜一口后，顺手替她拂去发间沾到的一朵淡紫野花，温声谢道：「甘冽清心，有劳晚晴日日费心照料。」":
                show expression char_mood_sprite("lu", "happy") at sprite_right as active_char with dissolve
                lu "少侠总是这般体贴细致。这山野药坡本就清净，能与你一同采露听风，于晚晴而言便是最好的安神良药。"
        $ _de = recover_energy(15)
        $ change_trust("lu", 3)
        $ _da = change_aff("lu", 3)
        "清冽药露沁入心脾，疲惫顿消。（精力 +[_de]，陆晚晴信任 +3、好感 +[_da]）"
    return


# ==============================================================================
# 双美同场后宫奇遇事件（中后期满好感终极爽点，支持回想室重温）
# ==============================================================================

label evt_duo_lin_lu:
    scene bg academy_library with dissolve
    show expression char_mood_sprite("lin", "normal") as lin at sprite_left with dissolve
    show lu at sprite_right with dissolve
    "午后清风拂过藏经阁雕花木窗，沉香混着清冽草木药芳萦绕梁间。平日冷清肃穆的书案前，苏清雪与云游医仙陆晚晴竟难得并肩而立，正借一盏微温药香灯细细烘烤一卷前朝密录残页。"
    lin "原来如此……陆姑娘调制的这味碧玉清露果然奇效非凡，刚一抹上纸背，那些前朝无色密墨便尽数显形。只是其中牵扯到烟雨镇旧宅机关方位，我二人还缺一位熟悉镇中虚实之人居中参详。"
    lu "咯咯，苏姐姐嘴上说得冠冕堂皇，可方才听见楼下木梯响起熟悉脚步声时，我替姐姐搭在腕上的脉象怎么一下子就乱了半拍呀？"
    show expression char_mood_sprite("lin", "blush") as lin at sprite_left with dissolve
    lin "陆、陆姑娘莫要在他面前胡乱打趣！方才分明是灯火晃眼、才气血微浮……"
    player "哟，听起来陆医仙刚替我抓到了苏大才女的现行？既被两位绝色佳人点名留客，今日我便舍命陪君子，替你们把这卷秘录参详个底朝天。"
    lu "这才像话嘛！少侠既然推门进来，今日便别想轻易脱身，须得陪我们姐妹把这卷秘录看到天黑才行。来，左面由苏姐姐研墨解字，右面由我替少侠斟上安神青露茶。"
    show expression char_mood_sprite("lin", "normal") as lin at sprite_left with dissolve
    "书香混着淡淡药草清芬，两位才貌双绝的佳人一左一右围坐在紫檀书案旁。苏清雪清冷矜持、字字珠玑，陆晚晴温润含笑、妙语解颐，两人偶尔因一句古方注解争辩半句，反倒双双偏头望向居中坐着的你评理。"
    menu:
        "清冷才女与温润医仙一左一右注视着你，书香与药香同时萦绕鼻尖——"
        "笑吟吟顺手替苏清雪拢好滑落耳畔的青丝，又接过陆晚晴递来的清露轻啜：「二位珠联璧合，我坐在这里只觉得比神仙还快活！」":
            show expression char_mood_sprite("lin", "blush") as lin at sprite_left with dissolve
            lin "咳……在陆姑娘面前突然动手动脚做什么！快专心看密录上的印记，别再分心胡闹了……"
            lu "哈哈，苏姐姐耳根子红得都快盖过朱砂印泥啦！少侠哄人的本事果然高明，连咱们清风书院这块万年寒冰都能捂出春水来。"
            lin "陆晚晴！你若再帮着他欺负我，明日便不借你藏经阁那本《青囊残篇》了！"
        "一本正经拍案点评古卷破局之法，末了坏笑补充：「不过古卷虽妙，还是眼前两位佳人更值得我细细研读一辈子。」":
            lu "噗嗤……少侠这句『细细研读』，听着怎么比医书里的虎狼之药还要撩人呢？姐姐你觉得呢？"
            show expression char_mood_sprite("lin", "blush") as lin at sprite_left with dissolve
            lin "……简直满口荒唐！不过，方才那步机关推演确有见地。有你在身旁，确比我一人独对孤灯安心得多。"
    "良久参详，整卷前朝密录终于水落石出。两位绝色佳人眉眼含笑相视，案头一盏暖茶、两缕幽香，皆是化不开的缱绻情意。"

    if adult_consent and (has_key_item("love_knot") or _in_replay):
        "【双美风月版 ・ 合欢同心结触发】"
        $ _duo_cg = find_cg_image("cg_duo_lin_lu")
        if _duo_cg:
            show expression Transform(_duo_cg, xysize=(1920, 1080)) as cg_art with dissolve
        show expression char_mood_sprite("lin", "aroused") as lin at sprite_left with dissolve
        show expression char_mood_sprite("lu", "aroused") as lu at sprite_right with dissolve
        "暮色四合，【合欢同心结】暗香催情。陆晚晴含笑点起一炉安神兰香，回身反扣书阁铜栓；苏清雪亦罕见地解开束发青丝，褪去端庄儒衫换上月白轻纱寝衣，脸颊泛着令星月失色的绝美绯红。"
        lu "苏姐姐平日总把规矩绷得太紧，连心跳都不肯让人听见……今夜便让晚晴用调息香露替姐姐舒展筋骨，再请少侠好好照料我们姐妹二人吧。"
        lin "唔……晚晴别乱说……灯影里三个人靠得这么近，实在、实在太羞耻了……可只要是你，清雪……便听你安排……"
        show expression char_mood_sprite("lin", "climax") as lin at sprite_left with dissolve
        show expression char_mood_sprite("lu", "climax") as lu at sprite_right with dissolve
        "屏风之后，书院才女的清冷克制破防与云游医仙的温润慢调交织相融，双美并肩依偎在少侠左右，谱写出一曲书香与药香缠绵的绝美夜章！"
        if _duo_cg:
            hide cg_art with dissolve

    if not _in_replay:
        $ seen_events.add("duo_lin_lu")
        $ unlock_memory("duo_lin_lu")
        $ _a1 = change_aff("lin", 8)
        $ _a2 = change_aff("lu", 8)
        $ _int_add = 16 if (adult_consent and has_key_item("love_knot")) else 10
        $ change_intimacy("lin", _int_add)
        $ change_intimacy("lu", _int_add)
        $ add_talent(8)
        $ grant_sp(10 if (adult_consent and has_key_item("love_knot")) else 8)
        $ log_daily_event(trf(_("达成双美奇遇【书院药香 ・ 清雪与晚晴】：双美亲密 +{val}、才情 +8"), val=_int_add))
        "【双美奇遇达成 ・ 书院药香】苏清雪好感 +[_a1]、陆晚晴好感 +[_a2]，双美亲密各 +[_int_add]，才情 +8！（已收录至烟雨回想室）"
    return

label evt_duo_liu_shen:
    scene bg brothel_vip with dissolve
    show expression char_mood_sprite("liu", "happy") as liu at sprite_left with dissolve
    show shen at sprite_right with dissolve
    "华灯初上，醉红楼二楼最僻静的雅间内红烛摇曳，酒香混着淡淡兰麝幽香弥漫四溢。柳如烟手执绣兰团扇斜倚锦凳，青衣女密探沈听雨则反手叩着折扇笑眯眯地靠在窗畔，二人听见推门声，竟不约而同含笑望向踏入房中的你。"
    shen "哟，咱们烟雨镇的头号风流大人物终于到场啦！柳姐姐，快掏银子吧——方才我可是跟你打赌，说少侠今夜定会先循着酒香和脂粉香摸上二楼来！"
    liu "咯咯，妹妹输了眼力还敢先要账？刚才可是你说他一进门会先看窗边情报，结果你瞧他那双眼睛，进门第一眼分明是先往奴家这边瞄的！"
    player "咳，二位女侠先停停！怎么我还没坐稳，就已经成了你们俩开盘下注的筹码了？"
    show expression char_mood_sprite("liu", "blush") as liu at sprite_left with dissolve
    "柳如烟咯咯娇笑，莲步款款上前一把拉住你的左臂；沈听雨不甘示弱，折扇一收轻巧揽住你的右腕，一妩媚一灵动两位绝色佳人竟一左一右把你夹在了主位软榻正中。"
    shen "谁让少侠魅力太大，连青衣楼的绝密卷宗和醉红楼的私房陈酿都甘愿往你怀里送呢？来来来，这壶二十年陈的女儿红，先敬我们姐妹一人三杯再说正事！"
    liu "就是嘛。妹妹探听京城严府动向的本事江湖一流，可论起考校男人的酒量与风流手段呀，还得听姐姐几句。公子，今夜你是先接妹妹的青瓷盏，还是先喝姐姐手里的白玉杯？"
    menu:
        "左手花魁兰香扑鼻、右手密探狡黠挑衅，两只盛满琥珀琼浆的酒杯同时递到了你唇边——"
        "大笑一声左右开弓，顺手揽住二人纤腰豪气道：「小孩子才做选择，今夜二位佳人的美酒，我一口气全干了！」":
            show expression char_mood_sprite("liu", "blush") as liu at sprite_left with dissolve
            liu "呀……你这贪心的坏东西，喝酒就喝酒，两只手怎么顺势就把咱们姐妹的腰全搂牢了？妹妹你瞧，他胆子简直比天还大！"
            shen "哈哈哈哈！痛快！我就喜欢少侠这副混不吝的江湖豪气！姐姐别光说他，你耳根子可红得比这灯笼还快呢！"
            player "酒喝完了，二位这回总能把今晚查到的机密和盘托出了吧？"
        "先顺手把两只酒杯轻碰一声交换了位置，笑吟吟道：「喝了交杯换盏酒，咱们三人今后便是同舟共济的自己人！」":
            shen "哟呵，少侠这手一碗水端平的功夫，放在朝堂上都能当宰相啦！行，冲你这份既机智又不偏心的巧劲儿，严府私兵的落脚点我一字不漏全告诉你！"
            show expression char_mood_sprite("liu", "happy") as liu at sprite_left with dissolve
            liu "咯咯，妹妹说得在理。既喝了这换盏酒，往后咱们一个掌红楼明暗消息，一个统青衣楼江湖耳目，替公子把烟雨镇的风浪全平了，如何？"
    "推杯换盏间，两位绝色佳人一唱一和，既将京城权贵最新调兵与账册底细全盘托出，又在微醺酒意中互相打趣调侃，不知不觉竟双双靠上了你的肩头，一左一右软香温玉，令人心神荡漾。"

    if adult_consent and (has_key_item("orchid_incense") or _in_replay):
        "【双美风月版 ・ 兰麝迷情香触发】"
        $ _duo_cg = find_cg_image("cg_duo_liu_shen")
        if _duo_cg:
            show expression Transform(_duo_cg, xysize=(1920, 1080)) as cg_art with dissolve
        show expression char_mood_sprite("liu", "aroused") as liu at sprite_left with dissolve
        show expression char_mood_sprite("shen", "aroused") as shen at sprite_right with dissolve
        "夜深更阑，【兰麝迷情香】在青铜香炉中缓缓升起一缕醉人绯烟，红楼暗阁铜栓悄然反扣。柳如烟轻解外裳换上勾人魂魄的绯红薄纱，沈听雨亦罕见收起玩世不恭的折扇，食指轻抵唇畔含笑欺近你的另一侧。"
        liu "妹妹平日总爱笑话姐姐拿捏不住他……今夜香暖灯暗，咱们姐妹联手，倒要瞧瞧这位大少侠还能不能像刚才喝酒那样游刃有余？"
        shen "唔……姐姐先别光说大话，少侠的手心烫得很，刚贴上我的腰我就快招架不住啦……少侠，今晚可不准厚此薄彼哦！"
        show expression char_mood_sprite("liu", "climax") as liu at sprite_left with dissolve
        show expression char_mood_sprite("shen", "climax") as shen at sprite_right with dissolve
        "红楼头牌的妩媚柔缠与青衣密探卸下防备后的狡黠滚烫交织奔涌，兰香浮动、红烛轻摇，谱写出一夜令人魂牵梦萦的红楼旖旎长章！"
        if _duo_cg:
            hide cg_art with dissolve

    if not _in_replay:
        $ seen_events.add("duo_liu_shen")
        $ unlock_memory("duo_liu_shen")
        $ _a1 = change_aff("liu", 8)
        $ _a2 = change_aff("shen", 8)
        $ _int_add = 16 if (adult_consent and has_key_item("orchid_incense")) else 10
        $ change_intimacy("liu", _int_add)
        $ change_intimacy("shen", _int_add)
        $ add_reputation(8)
        $ grant_sp(10 if (adult_consent and has_key_item("orchid_incense")) else 8)
        $ log_daily_event(trf(_("达成双美奇遇【红楼夜酌 ・ 如烟与听雨】：双美亲密 +{val}、声望 +8"), val=_int_add))
        "【双美奇遇达成 ・ 红楼夜酌】柳如烟好感 +[_a1]、沈听雨好感 +[_a2]，双美亲密各 +[_int_add]，声望 +8！（已收录至烟雨回想室）"
    return

label evt_duo_xiao_gu:
    scene bg hotspring_day with dissolve
    show expression char_mood_sprite("xiao", "happy") as xiao at sprite_left with dissolve
    show gu at sprite_right with dissolve
    "后山僻静灵泉白雾蒸腾，清澈泉水拍打着圆润青石，水声潺潺。平日清冷孤傲的断刀侠女顾清霜正仅披一件松垮白绸中衣倚在池畔舒缓旧伤，活泼的小桃则红着脸端着热茶与伤药在一旁殷勤照料，湿发间沾着晶莹水珠。"
    xiao "少爷你来得正好！清霜姐姐练刀太拼啦，肩膀上的筋骨僵得像块寒铁，小桃手劲小一个人按不动，快过来一起帮姐姐泡泡灵泉松松筋骨嘛！"
    gu "……小桃别胡闹，些许旧伤本就不碍事。你倒好，反倒把少侠也拉来池边看笑话。"
    player "顾姑娘平日替咱们冲锋陷阵，偶尔放松一回怎么算胡闹？我看你肩胛微红，确实该借灵泉活血化瘀。"
    show expression char_mood_sprite("xiao", "blush") as xiao at sprite_left with dissolve
    xiao "就是嘛！少爷最懂事了——而且姐姐泡在水雾里卸下长刀的样子可好看了，脸蛋都被热气熏得粉粉的，连小桃看着都忍不住想多瞧两眼呢！"
    gu "咳……胡说什么。既然人已到了，这处灵泉宽敞得很，少侠便坐过来调息片刻吧。免得某只小丫头一直拿眼睛偷偷瞟你。"
    xiao "呀！清霜姐姐怎么反过来揭小桃的短呀！少爷别听姐姐逗我，快坐到我们中间来嘛！"
    "你笑着步入温润池水中坐到二人身侧。左边是小桃娇软黏人的桂花甜香，右边是顾清霜清冽如雪却被热泉蒸出暖意的冷香，一冷一热、一静一动，令人心神荡漾。"
    player "这左拥右抱的架势，不知情的还以为我误闯了仙境瑶池。"
    gu "少贫嘴。既是来帮忙舒缓筋骨的，手劲若轻了，我可不饶你。"
    show expression char_mood_sprite("xiao", "pout") as xiao at sprite_left with dissolve
    xiao "哼，少爷可不许只顾着帮清霜姐姐按肩膀就忘了小桃！我刚才提着药箱爬山坡，小腿也酸得很呢！"
    menu:
        "热雾氤氲间，一娇一冷两位佳人皆望向你，你含笑决定——"
        "先认真替顾清霜推开肩头郁结，同时顺手把撒娇的小桃揽近身侧轻捏她的肩颈":
            gu "……唔，力道倒是恰到好处。你这双手，比我想象中稳当得多。"
            show expression char_mood_sprite("xiao", "blush") as xiao at sprite_left with dissolve
            xiao "呀……少爷两只手一起忙活也太偏心——不对，太会哄人啦！靠在少爷胳膊边被轻轻揉着，人家浑身都要酥掉了……"
            gu "……真是拿你们俩没办法。不过，有你们一左一右吵闹着，倒确实比独守孤林暖和许多。"
        "掬起一捧温热灵泉坏心眼地同时泼向二人，逗得池畔水花四溅":
            show expression char_mood_sprite("xiao", "happy") as xiao at sprite_left with dissolve
            xiao "呀！少爷偷袭！清霜姐姐快联手，咱们一起把少爷按进水里教训一顿！"
            gu "呵，既然小桃发话，我便奉陪这一回——少侠，接招吧。"
            "清冷侠女罕见地展颜轻笑，素手轻扬激起一片温润水幕，小桃更是趁乱红着脸扑过来挂在你背上，欢声笑语在白雾缭绕的山谷间久久回荡。"
    "良久闹歇，温润泉水漫过肩头。小桃俏脸绯红地依偎在你左臂，顾清霜虽仍故作镇定，湿润发梢却悄然搭上了你右侧肩头，两位佳人难得卸下所有防备，与你共度了一段令人沉醉的忘忧时光。"

    if adult_consent and (has_key_item("spring_balm") or _in_replay):
        "【双美风月版 ・ 灵泉玉髓膏触发】"
        $ _duo_cg = find_cg_image("cg_duo_xiao_gu")
        if _duo_cg:
            show expression Transform(_duo_cg, xysize=(1920, 1080)) as cg_art with dissolve
        show expression char_mood_sprite("xiao", "aroused") as xiao at sprite_left with dissolve
        show expression char_mood_sprite("gu", "aroused") as gu at sprite_right with dissolve
        "暮色渐沉，你取出【灵泉玉髓膏】溶于热泉，清雅暖香瞬间在浓郁白雾中丝丝化开。小桃披着被水打湿贴身的桃粉软纱娇羞依偎进你怀中，低声呢喃着少爷别偏心；浴后湿发披肩的顾清霜亦罕见地耳尖绯红，滑落半肩丝绸轻衣任你指腹沾着药膏细细推揉她紧致微烫的肩背。"
        xiao "唔……清霜姐姐的皮肤好滑，少爷的手心又那么烫……三个人贴在一起泡灵泉，小桃心跳得快要晕过去啦……"
        gu "……别出声，既然都到了这一步，今夜便由你……好好照料我们姐妹二人吧。"
        show expression char_mood_sprite("xiao", "climax") as xiao at sprite_left with dissolve
        show expression char_mood_sprite("gu", "climax") as gu at sprite_right with dissolve
        "娇软甜心的全心依赖与冷艳侠女卸甲后的滚烫反差冰火交融，水波轻晃、呼吸交错，谱写出后山灵泉最令人难以忘怀的共浴良宵！"
        if _duo_cg:
            hide cg_art with dissolve

    if not _in_replay:
        $ seen_events.add("duo_xiao_gu")
        $ unlock_memory("duo_xiao_gu")
        $ _a1 = change_aff("xiao", 8)
        $ _a2 = change_aff("gu", 8)
        $ _int_add = 16 if (adult_consent and has_key_item("spring_balm")) else 10
        $ change_intimacy("xiao", _int_add)
        $ change_intimacy("gu", _int_add)
        $ recover_stamina(30)
        $ recover_energy(20)
        $ grant_sp(10 if (adult_consent and has_key_item("spring_balm")) else 8)
        $ log_daily_event(trf(_("达成双美奇遇【灵泉双影 ・ 小桃与清霜】：双美亲密 +{val}、体精大回"), val=_int_add))
        "【双美奇遇达成 ・ 灵泉双影】小桃好感 +[_a1]、顾清霜好感 +[_a2]，双美亲密各 +[_int_add]，体力 +30、精力 +20！（已收录至烟雨回想室）"
    return

