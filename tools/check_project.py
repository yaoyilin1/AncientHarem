#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《烟雨镇 ・ 古风恋爱志》轻量静态健康自检脚本（零第三方依赖）
用法：python tools/check_project.py
检查项：
  1. 静态图片 / 音频路径引用完整性（自动跳过 Ren'Py `[prefix_]` 模板路径）
  2. 重复 label 与断链 call / jump 检查
  3. init python 函数内修改 default 变量时遗漏 global 声明检查
  4. 开发者测试台静态捕获 config.developer 隐患检查
  5. 角色亲密 CG 槽位完整性与多语言翻译覆盖度统计
"""

import glob
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
GAME_DIR = os.path.join(PROJECT_ROOT, "game")


def read_text(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read()


def collect_rpy_files():
    files = []
    for p in glob.glob(os.path.join(GAME_DIR, "**", "*.rpy"), recursive=True):
        rel = os.path.relpath(p, GAME_DIR)
        parts = rel.split(os.sep)
        if "tl" in parts:
            continue
        files.append((p, rel))
    return sorted(files)


def check_media_refs(rpy_files):
    missing_img = []
    missing_aud = []
    seen_img = set()
    seen_aud = set()

    for p, rel in rpy_files:
        txt = read_text(p)
        for m in re.findall(r'["\']((?:images|gui)/[^"\'\s\{\}\[\]]+\.(?:png|jpg|jpeg|webp))["\']', txt):
            if (m, rel) in seen_img:
                continue
            seen_img.add((m, rel))
            if not os.path.exists(os.path.join(GAME_DIR, m)):
                missing_img.append((m, rel))
        for m in re.findall(r'["\'](audio/[^"\'\s\{\}\[\]]+\.(?:wav|ogg|mp3))["\']', txt):
            if (m, rel) in seen_aud:
                continue
            seen_aud.add((m, rel))
            if not os.path.exists(os.path.join(GAME_DIR, m)):
                missing_aud.append((m, rel))

    return missing_img, missing_aud


def check_labels(rpy_files):
    all_labels = {}
    for p, rel in rpy_files:
        txt = read_text(p)
        for m in re.finditer(r"^label\s+([a-zA-Z0-9_]+)", txt, re.M):
            all_labels.setdefault(m.group(1), []).append(rel)

    dup_labels = {k: v for k, v in all_labels.items() if len(v) > 1}
    broken_calls = set()
    for p, rel in rpy_files:
        txt = read_text(p)
        for m in re.finditer(r"^\s*(?:call|jump)\s+(?!screen\b|expression\b)([a-zA-Z0-9_]+)", txt, re.M):
            lbl = m.group(1)
            if lbl not in all_labels:
                broken_calls.add((lbl, rel))
    return dup_labels, sorted(broken_calls)


def check_missing_globals(rpy_files):
    file_defaults = {}
    all_defaults = set()
    for p, rel in rpy_files:
        txt = read_text(p)
        defs = set(re.findall(r"^default\s+([a-zA-Z0-9_]+)\s*=", txt, re.M))
        file_defaults[rel] = defs
        all_defaults.update(defs)

    issues = []
    for p, rel in rpy_files:
        txt = read_text(p)
        local_defs = file_defaults[rel]
        funcs = re.split(r"\n    def ", txt)
        for f in funcs[1:]:
            if ":\n" not in f:
                continue
            sig, body = f.split(":\n", 1)
            fname = sig.split("(")[0].strip()
            params = set(re.findall(r"\b[a-zA-Z0-9_]+\b", sig))
            globs = set()
            for m in re.findall(r"^\s+global\s+([^\n#]+)", body, re.M):
                for g in m.split(","):
                    globs.add(g.strip())
            # 截断到下一个非缩进顶级块
            clean_lines = []
            for line in body.splitlines():
                if line and not line.startswith("        ") and not line.lstrip().startswith("#"):
                    break
                clean_lines.append(line)
            clean_body = "\n".join(clean_lines)
            for m in re.finditer(r"^\s+([a-zA-Z0-9_]+)\s*(\+|-|\*|/)?=\s*", clean_body, re.M):
                var = m.group(1)
                op = m.group(2)
                if var in globs or var in params:
                    continue
                # 本文件声明的 default 变量，或跨文件被复合赋值/较长命名（避免短局部变量如 sp=spot 误报）
                if var in local_defs or (var in all_defaults and (op is not None or len(var) >= 4)):
                    issues.append((rel, fname, var))
    return issues


def check_static_developer_capture(rpy_files):
    issues = []
    for p, rel in rpy_files:
        for i, line in enumerate(read_text(p).splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("#"):
                continue
            if re.search(r"^define\s+\w+\s*=\s*.*config\.developer", stripped):
                issues.append((rel, i, stripped))
    return issues


def check_cg_and_i18n():
    chars = ["lin", "liu", "xiao", "gu", "shen", "lu"]
    poses = ["pose_basic", "pose_curtain", "pose_screen", "pose_spring"]
    cg_dir = os.path.join(GAME_DIR, "images", "adult", "cg")
    cg_files = set(os.listdir(cg_dir)) if os.path.isdir(cg_dir) else set()
    missing_cgs = []
    for c in chars:
        for pos in poses:
            if not any(f.startswith(f"cg_{c}_{pos}.") for f in cg_files):
                missing_cgs.append(f"cg_{c}_{pos}")

    tl_stats = {}
    tl_root = os.path.join(GAME_DIR, "tl")
    if os.path.isdir(tl_root):
        for lang in sorted(os.listdir(tl_root)):
            lang_dir = os.path.join(tl_root, lang)
            if not os.path.isdir(lang_dir) or lang == "None":
                continue
            total = same = empty = 0
            old_val = None
            for p in glob.glob(os.path.join(lang_dir, "**", "*.rpy"), recursive=True):
                for line in read_text(p).splitlines():
                    ls = line.strip()
                    if ls.startswith("old "):
                        old_val = ls[4:].strip()
                    elif ls.startswith("new "):
                        total += 1
                        nv = ls[4:].strip()
                        if nv == '""':
                            empty += 1
                        elif old_val and nv == old_val:
                            same += 1
                        old_val = None
            translated = max(0, total - empty - same)
            tl_stats[lang] = (translated, total)
    return missing_cgs, tl_stats


def main():
    rpy_files = collect_rpy_files()
    errors = 0

    print(f"扫描脚本文件数: {len(rpy_files)}")

    missing_img, missing_aud = check_media_refs(rpy_files)
    # 排除 Ren'Py 默认可选模板文件 gui/confirm_frame.png
    real_missing_img = [(m, r) for m, r in missing_img if m != "gui/confirm_frame.png"]
    print(f"[1] 媒体引用检查: 缺失图片 {len(real_missing_img)}，缺失音频 {len(missing_aud)}")
    for m, r in real_missing_img:
        print(f"    [ERR] 缺失图片: {m} ({r})")
        errors += 1
    for m, r in missing_aud:
        print(f"    [ERR] 缺失音频: {m} ({r})")
        errors += 1

    dup_labels, broken_calls = check_labels(rpy_files)
    print(f"[2] 标签路由检查: 重复 label {len(dup_labels)}，断链调用 {len(broken_calls)}")
    for k, v in dup_labels.items():
        print(f"    [ERR] 重复 label '{k}': {v}")
        errors += 1
    for lbl, r in broken_calls:
        print(f"    [ERR] 未定义目标 '{lbl}' ({r})")
        errors += 1

    missing_globs = check_missing_globals(rpy_files)
    print(f"[3] 全局变量声明检查: 疑似遗漏 global {len(missing_globs)}")
    for rel, fn, var in missing_globs:
        print(f"    [ERR] {rel}::{fn}() 赋值 default 变量 '{var}' 但未声明 global")
        errors += 1

    dev_issues = check_static_developer_capture(rpy_files)
    print(f"[4] 发行版配置检查: 静态捕获 config.developer {len(dev_issues)}")
    for rel, ln, code in dev_issues:
        print(f"    [ERR] {rel}:{ln}: {code}")
        errors += 1

    missing_cgs, tl_stats = check_cg_and_i18n()
    print(f"[5] 资源与本地化提示（非阻断）:")
    if missing_cgs:
        print(f"    [INFO] 缺失亲密 CG 槽位 ({len(missing_cgs)}/24): {', '.join(missing_cgs)}")
    else:
        print("    [OK] 24 张亲密 CG 槽位已全部齐备")
    for lang, (tr_n, tot_n) in tl_stats.items():
        pct = (tr_n * 100.0 / tot_n) if tot_n else 0.0
        print(f"    [INFO] 翻译进度 [{lang}]: UI 字符串已译 {tr_n}/{tot_n} ({pct:.1f}%)")

    print("-" * 60)
    if errors == 0:
        print("自检通过：0 项阻断错误。")
        return 0
    print(f"自检失败：共发现 {errors} 项阻断错误。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
