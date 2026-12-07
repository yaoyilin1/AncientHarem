# 《烟雨镇 ・ 古风恋爱志》文案与剧本模块化目录速查指南

本项目所有文案、静态设定与剧情剧本均按单一职责拆分至以下三大模块目录（Ren'Py 自动递归编译，无需额外导入），后续修改任意一句台词或设定均可直接定位对应小文件：

## 1. 静态文案与设定中心：`game/config/`
- `game/config/characters.rpy`：七位核心人物（少侠 + 六位佳人）的**人物小传、性格、行为习惯、私密癖好、最心动姿态、出没日程**，以及立绘/背景图像声明。
- `game/config/world_items.rpy`：六大地标与 19 个 3D 房间热区描述、商店物品、永久装备、15 种星级风物、11 件剧情奇物（8 探案 + 3 风月）、悬赏榜与每日私托文案。
- `game/config/skills_poses.rpy`：传统技艺与风月秘术技能树描述、四阶亲密姿态文案、双美奇遇配置、线索文案、回想室与结局名录。

## 2. 主线、节庆、危机与终局剧本：`game/story/`
- `game/story/main_quest.rpy`：第 3 日夜【旧宅异响】与 30 日四幕八章双轨主线（`evt_main_1` ~ `evt_main_8` 及回想入口）。
- `game/story/festivals_crisis.rpy`：第 15 日烟雨灯会、第 21~22 日【烟雨救疫】限时危机、第 25 日赏月宴、骤雨夜敲门留宿事件。
- `game/story/duo_events.rpy`：3 组双美同场奇遇（含风月双美版）与 7 组场景状态化专属互动。
- `game/story/endings.rpy`：第 30 日三轮公堂大审判与全部 6 种结局剧本。

## 3. 六位佳人独立角色脚本：`game/characters/`（一人一文件）
每位佳人所属的**日常交谈、好感阶梯突破、闺房亲密夜话**全部收拢在各自独立文件中，扩写或微调互不干扰：
- `game/characters/xiao.rpy` — 小桃（已实装完整四阶日常 + 主线时事 + 四姿态长篇亲密多轮剧本）
- `game/characters/lin.rpy` — 苏清雪
- `game/characters/liu.rpy` — 柳如烟
- `game/characters/gu.rpy` — 顾清霜
- `game/characters/shen.rpy` — 沈听雨
- `game/characters/lu.rpy` — 陆晚晴
- `game/characters/_intimate_common.rpy` — 亲密夜话通用姿态选择与结算分发流

## 4. 核心逻辑、界面与多语言（根目录与 `game/tl/`）
- `game/i18n.rpy`：多语言核心模块（注册简体中文 / 繁體中文 / English，`tr()`/`trf()` 实时翻译辅助，分语言排版与字体配置）。
- `game/tl/`：多语言翻译包目录（`english/`、`traditional_chinese/` 与源码 1:1 镜像，详见 `game/tl/README_I18N.md`）。
- `game/data.rpy`：动态可存档变量（`default`）与纯数值/交互逻辑引擎。
- `game/script.rpy`：游戏入口、30 日日程循环与主线/突破事件路由。
- `game/locations.rpy`：3D 房间探索循环、热区动作处理与角色对话路由。
- `game/minigames.rpy`：双层成功条劳作小游戏与突破试炼引擎。
- `game/minigames_daily.rpy`：六位佳人专属每日小游戏（算筹问答、拍花牌、刷碗、练体呼吸、竹林捕萤、药匣配伍）与少侠庭院晨跑。
- `game/debug_panel.rpy`：开发者测试调试台（绑定 `config.developer`，正式打包版本自动彻底隐藏；开发期可经主菜单、顶栏【测试台】或按 `F9` 呼出，跳过前置直测全角色事件与小游戏）。
- `game/screens_slg.rpy`：全部 SLG 游戏界面（全景大地图、行囊风物奇物、深度互动、档案等）。
