#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xinyu-manhua-zhiyu 制作单验收关卡。

用法:
    python validate_brief.py <brief.json>

可机器判定的项目：
  - 主题句非空且 <= 15 字
  - 9 格齐全（n = 1..9）
  - 每格标题 <= 7 字、讲解两行各 <= 12 字、两行都不能缺
  - 阶段标签符合起承转合（1-2 起/承, 3-4 承, 5 锚点, 6-8 转, 9 合）
  - 第 5 格暖度必须是「最暖/最暖最亮」
  - 禁用词（英文/拼音/页码/签名/水印/公众号/二维码/logo）不得出现在文案里
  - 角色设定词非空
  - 无重复空白的 27 行白名单

不可机器判定、必须在 checklist.md 人工把关：
  - 「遮住画面只读 27 行能否读出主题与起承转合」
"""
from __future__ import annotations
import json
import re
import sys

MAX_TITLE = 7
MAX_LINE = 12
MAX_TOPIC = 15

# 阶段允许的标签（宽松匹配，只要包含关键字即可）
STAGE_RULES = {
    1: ("起",),
    2: ("承", "起"),
    3: ("承",),
    4: ("承",),
    5: ("锚", "中心", "点"),
    6: ("转", "延"),
    7: ("转", "延"),
    8: ("转", "延"),
    9: ("合", "回扣", "收"),
}

BANNED_WORDS = [
    "水印", "签名", "公众号", "二维码", "logo", "Logo", "LOGO",
    "页码", "英文", "拼音", "版权", "转载", "ID", "id",
]

CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def char_count(s: str) -> int:
    """按中文字符计字数；标点不计入（避免口语标点吃掉额度）。"""
    return len(CJK_RE.findall(s or ""))


def is_ascii_alnum(s: str) -> bool:
    return any(ch.isascii() and ch.isalnum() for ch in s or "")


def validate(brief: dict) -> list[str]:
    errs: list[str] = []

    # 0. 主题
    topic = (brief.get("title") or "").strip()
    if not topic:
        errs.append("主题句为空")
    elif len(topic) > MAX_TOPIC:
        errs.append(f"主题句过长：{len(topic)}字（上限{MAX_TOPIC}）")

    # 1. 角色设定
    if not (brief.get("character_setting") or "").strip():
        errs.append("character_setting（角色设定词）为空")
    if not (brief.get("character_species") or "").strip():
        errs.append("character_species（物种）为空")

    # 2. 九格
    grid = brief.get("grid") or []
    if len(grid) != 9:
        errs.append(f"九格数量不对：实际 {len(grid)} 格")
        return errs

    seen_n = set()
    for g in grid:
        n = g.get("n")
        if n in seen_n:
            errs.append(f"第 {n} 格重复")
        seen_n.add(n)
        prefix = f"第{n}格"

        # 标题
        title = (g.get("title") or "").strip()
        if not title:
            errs.append(f"{prefix} 标题为空")
        elif char_count(title) > MAX_TITLE:
            errs.append(f"{prefix} 标题超字数：{char_count(title)}字（上限{MAX_TITLE}）「{title}」")
        if is_ascii_alnum(title):
            errs.append(f"{prefix} 标题含英文/数字「{title}」")

        # 讲解两行
        for key in ("line1", "line2"):
            line = (g.get(key) or "").strip()
            if not line:
                errs.append(f"{prefix} {key} 为空（每行讲解都必须写，不能空着）")
            else:
                if char_count(line) > MAX_LINE:
                    errs.append(f"{prefix} {key} 超字数：{char_count(line)}字（上限{MAX_LINE}）「{line}」")
                if is_ascii_alnum(line):
                    errs.append(f"{prefix} {key} 含英文/数字「{line}」")

        # 禁用词
        all_text = " ".join(str(g.get(k, "")) for k in ("title", "line1", "line2"))
        for w in BANNED_WORDS:
            if w in all_text:
                errs.append(f"{prefix} 出现禁用词「{w}」")

        # 阶段
        if n in STAGE_RULES:
            stage = (g.get("stage") or "").strip()
            if not any(k in stage for k in STAGE_RULES[n]):
                errs.append(f"{prefix} 阶段标签「{stage}」不符合起承转合（应有 {STAGE_RULES[n]} 之一）")

    # 3. 中心格暖度
    center = next((g for g in grid if g.get("n") == 5), None)
    if center is not None:
        warmth = (center.get("warmth") or "").strip()
        if not any(k in warmth for k in ("最暖", "最亮", "暖锚")):
            errs.append(f"第5格必须是中心锚点且暖度标「最暖/最亮」，当前「{warmth}」")

    # 4. 缺失 n
    missing = set(range(1, 10)) - seen_n
    if missing:
        errs.append(f"缺少格号：{sorted(missing)}")

    return errs


def main() -> int:
    if len(sys.argv) < 2:
        print("用法: python validate_brief.py <brief.json>")
        return 2
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        brief = json.load(f)

    errs = validate(brief)
    if errs:
        print("❌ 验收不通过，共 %d 项问题：" % len(errs))
        for e in errs:
            print("   -", e)
        return 1

    print("✅ 制作单验收通过：")
    print(f"   主题：{brief['title']}")
    print(f"   角色：{brief['character_species']}")
    print("   九格 27 行白名单全部合格，起承转合顺序正确，第5格为中心锚点。")
    print("   ⚠️ 仍需人工关卡：遮住画面只读 27 行，确认能读出主题与起承转合（见 checklist.md）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
