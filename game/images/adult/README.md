# 成人 / 风月向美术资源专用目录（`game/images/adult/`）

本目录用于物理隔离所有风月/亲密扩展模式专属美术资源，仅在玩家开启【风月/亲密扩展模式（`adult_consent = True`）】后由引擎自动加载。

## 1. 闺房 / 亲密态全身立绘：`game/images/adult/sprites/`
当玩家开启风月模式，并在**深度互动面板、闺房夜话、骤雨夜留宿**场景中与佳人相处时，引擎自动优先读取本目录对应角色的透明 PNG 立绘（若不存在则回退至 `game/images/sprites/`）：
- `sprite_lin_adult.png` — 苏清雪（书阁轻纱寝衣）
- `sprite_liu_adult.png` — 柳如烟（红烛薄纱绸缎寝衣）
- `sprite_xiao_adult.png` — 小桃（桃粉软纱寝衣）
- `sprite_gu_adult.png` — 顾清霜（竹舍浴后轻纱浴衣）
- `sprite_shen_adult.png` — 沈听雨（青衣密阁蕾丝丝绸睡袍）
- `sprite_lu_adult.png` — 陆晚晴（药泉薄纱沐浴仙衣）

## 2. 专属亲密 CG 槽位：`game/images/adult/cg/`
引擎优先检索本目录（同时向后兼容旧 `game/images/cg/`），支持 `.png` / `.jpg` / `.webp`，建议尺寸 `1920x1080`：
- 命名规则：`cg_<角色id>_<姿态id>.png`
- 角色 ID：`lin`（苏清雪）、`liu`（柳如烟）、`xiao`（小桃）、`gu`（顾清霜）、`shen`（沈听雨）、`lu`（陆晚晴）
- 姿态 ID：`pose_basic`（灯下相偎）、`pose_curtain`（罗帐缠绵）、`pose_screen`（屏风映月）、`pose_spring`（鸳鸯灵泉）
- 示例：`cg_lin_pose_screen.png`、`cg_liu_pose_curtain.png`、`cg_gu_pose_spring.jpg`

## 3. 高阶情绪差分自定义槽位：`game/images/adult/sprites/`
引擎在闺房亲密多轮对话中通过 `char_mood_sprite(char_id, mood)` 自动按以下优先级加载：
- **动情/微醺态（`mood="aroused"`）**：优先读取 `sprite_<id>_aroused.png`（你可自行放入外部高尺度素材），若不存在则自动回退至内置 `sprite_<id>_adult_shy.png` -> `sprite_<id>_adult.png`。
- **余韵/沉醉态（`mood="climax"`）**：优先读取 `sprite_<id>_climax.png`（你可自行放入外部高尺度素材），若不存在则自动回退至内置 `sprite_<id>_adult_bliss.png` -> `sprite_<id>_adult.png`。
- 示例（小桃）：`sprite_xiao_aroused.png`、`sprite_xiao_climax.png`。
