# ==============================================================================
# 多语言国际化核心模块（简体中文默认 / 繁體中文 / English）
# 基于 Ren'Py 原生 tl/<lang>/ 管线：零存档破坏、切换语言即时生效
# ==============================================================================

init -2 python:
    # 已注册的支持语言列表：(Ren'Py language id, 母语显示名)
    # 新增语种只需在此追加一项，并运行 renpy translate <lang> 生成 game/tl/<lang>/ 目录
    SUPPORTED_LANGUAGES = [
        (None, "简体中文"),
        ("traditional_chinese", "繁體中文"),
        ("english", "English"),
    ]

    # 供 Ren'Py 提取工具扫描的内部枚举显示词（底层变量值保持不变以兼容旧存档与逻辑判断）
    I18N_ENUM_STRINGS = (
        _("上午"),
        _("下午"),
        _("夜晚"),
        _("晴朗"),
        _("烟雨"),
        _("骤雨"),
    )

    def tr(text):
        """将静态配置字典文本或内部枚举值实时翻译为当前激活语言。"""
        if not text:
            return text
        if not isinstance(text, str):
            return str(text)
        return renpy.translate_string(text)

    def trf(template, **kwargs):
        """先翻译带命名占位符的模板文本，再填充动态参数（模板字面量请包裹 _() 以供提取）。"""
        if not template:
            return template
        translated = renpy.translate_string(template)
        if kwargs:
            return translated.format(**kwargs)
        return translated


# ------------------------------------------------------------------------------
# 分语言排版与字体适配（后续若需为繁中/日文/韩文指定独立字体，可直接在对应块覆盖）
# ------------------------------------------------------------------------------

translate english style default:
    language "western"

translate english style say_dialogue:
    size 30

translate english style say_label:
    size 38

translate traditional_chinese style default:
    language "unicode"
