# 《烟雨镇 ・ 古风恋爱志》多语言本地化协作指南

本项目采用 Ren'Py 原生 `tl/<lang>/` 国际化架构，以**简体中文（`None`）**为源语言，已原生接入以下三语实时切换（无需重启游戏、旧存档 100% 兼容）：

| 语言 ID | 界面显示名 | 翻译目录 |
| :--- | :--- | :--- |
| `None` | 简体中文 | 源脚本（`game/`） |
| `traditional_chinese` | 繁體中文 | `game/tl/traditional_chinese/` |
| `english` | English | `game/tl/english/` |

---

## 一、翻译目录结构（与源码 1:1 镜像）

每个语言目录（例如 `game/tl/english/`）均与源码模块化结构严格对应，多人分模块翻译互不冲突：
- `i18n.rpy`：时段与天气等核心枚举词。
- `options.rpy`：游戏标题与简介。
- `screens.rpy` / `screens_slg.rpy` / `minigames.rpy`：系统菜单、SLG 自定义界面与小游戏 UI。
- `data.rpy` / `locations.rpy` / `script.rpy`：动态提示语、系统状态、探索与通用互动流程。
- `config/characters.rpy`、`world_items.rpy`、`skills_poses.rpy`：人物档案、地图地点、房间热区、道具/装备/风物/奇物、技能与姿态设定。
- `story/main_quest.rpy`、`festivals_crisis.rpy`、`duo_events.rpy`、`endings.rpy`：主线八章、节庆危机、双美奇遇与六大结局剧本。
- `characters/xiao.rpy`、`lin.rpy`、`liu.rpy`、`gu.rpy`、`shen.rpy`、`lu.rpy`、`_intimate_common.rpy`：六位佳人独立剧情与对话。

---

## 二、新增或修改文案后：一键增量更新翻译文件

当源脚本新增剧情或调整 UI 文案后，运行 Ren'Py CLI 提取命令即可**保留已有译文、仅自动追加新增词条**：

```powershell
# 增量更新英文翻译文件
& "D:\renp\renpy-8.6.2-sdk\lib\py3-windows-x86_64\python.exe" "D:\renp\renpy-8.6.2-sdk\renpy.py" "d:\work_space\code_space\testrenp\AncientHarem" translate english

# 增量更新繁体中文翻译文件
& "D:\renp\renpy-8.6.2-sdk\lib\py3-windows-x86_64\python.exe" "D:\renp\renpy-8.6.2-sdk\renpy.py" "d:\work_space\code_space\testrenp\AncientHarem" translate traditional_chinese
```

---

## 三、扩展更多语种（例如日语 / 韩语）

1. 在 `game/i18n.rpy` 的 `SUPPORTED_LANGUAGES` 中追加一行，例如 `("japanese", "日本語")`；
2. 若目标语种需独立字体（例如日文假名或韩文），将字体放入 `game/fonts/` 并在 `game/i18n.rpy` 中新增对应 `translate japanese style default:` 覆盖 `font`；
3. 运行 `renpy translate japanese` 生成该语种翻译目录即可在设置界面中直接生效。

---

## 四、译者与开发规范

1. **开发新增代码**：
   - 静态配置字典展示字段统一包裹 `_("...")`，显示层用 `[expr!t]` 或 `tr(...)` 实时转译；
   - 运行时动态拼接文本统一用 `trf(_("模板 {key}"), key=val)`，严禁在 `f"..."` 拼接后再翻译；
   - 底层枚举值（如 `weather == "骤雨"`、`current_period() == "夜晚"`）仅作内部键使用，勿翻译其存储值。
2. **译者注意事项**：
   - 保留原样变量插值（`[day]`、`[PERIODS[period_index]!t]`、`{name}`、`{amt}`）和图标标签（`{image=...}`），可根据目标语种语法自由调整语序；
   - 不要修改 `old "..."` 行，仅编辑其下方的 `new "..."` 行。
