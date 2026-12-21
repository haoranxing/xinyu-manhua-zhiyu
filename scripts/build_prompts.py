#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xinyu-manhua-zhiyu 提示词生成器。

用法:
    python build_prompts.py <brief.json> [--out prompts.md]

把制作单 → 9 条独立 3:4 单张提示词（五段写死，每条只含本格 3 行文案）。
先跑 validate_brief.py，验收通过后再跑本脚本。
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

PROMPT_HEADER = "【治愈漫画九张·单张 3:4 提示词（第 {n} 格 / 共 9 张）】"


def fill_template(brief: dict, g: dict) -> str:
    n = g.get("n")
    scarf = brief.get("scarf_color") or "芥末黄"
    ratio = g.get("ratio") or ("50%" if n == 5 else "40%")
    warmth = g.get("warmth") or ("最暖最亮" if n == 5 else "弱")
    return f"""【版式几何】
竖版 3:4 单页手账（{brief.get('width', 1080)}x{brief.get('height', 1440)}）。四边留白约 5%。上半约 40% 为手写文案区、下半约 60% 为水彩小场景。无格线、无边框、无分隔线。文字只进上半留白区，不压画面、不出边。

【风格与材质】
手绘水彩治愈漫画：墨黑细线勾边略带手抖感，低饱和水彩平涂加淡淡晕染，轻微纸纹；米白纸底 + 淡彩（雾蓝、草绿、淡粉、浅橙）；{scarf}只在围巾小面积出现，其余不用高饱和色。全图一个主光感，暖光方向统一；本张光感档位：{warmth}。不用数码厚涂、3D、照片质感、荧光色。

【构图与层级】
本张只画一个动作场景：{g.get('action')}。主角占画面约 {ratio}，道具 {g.get('props')}，背景只在 {g.get('background')} 一处上淡彩，其余留白；留白 45-55%。主角必须与全套九张完全一致（同一只原创小动物、同一装扮），只换动作和表情：{brief.get('character_setting')}。

【文字系统】
白名单制，只许出现本格 3 行——标题「{g.get('title')}」（手写大字）+ 讲解「{g.get('line1')}」/「{g.get('line2')}」（小一号手写体），墨黑，只进上半留白区，不压画面、不出边。禁止页码、英文、拼音、签名、水印、公众号名。

【负面清单】
格线边框、分隔线；三等分贴图；双焦点、九格一样亮；照片写实、3D 渲染、厚涂油画、高饱和荧光色；复杂背景填满格子；真人；Logo、二维码、英文乱码；错字、多字、漏字、文案出格；主角换装换物种；恐怖悲伤表情；纯空无纸纹的白；任何签名/水印/公众号字样。"""


def main() -> int:
    if len(sys.argv) < 2:
        print("用法: python build_prompts.py <brief.json> [--out prompts.md]")
        return 2
    brief_path = Path(sys.argv[1])
    out_path = None
    if "--out" in sys.argv:
        out_path = Path(sys.argv[sys.argv.index("--out") + 1])

    with open(brief_path, "r", encoding="utf-8") as f:
        brief = json.load(f)

    blocks = []
    for g in sorted(brief["grid"], key=lambda x: x["n"]):
        blocks.append(PROMPT_HEADER.format(n=g["n"]) + "\n" + fill_template(brief, g))

    text = f"# 治愈漫画九张 · 提示词（主题：{brief['title']}）\n\n"
    text += "> 九张独立 3:4 单图，按 1→9 顺序发布；每张只出现本格 3 行文案。\n\n"
    text += "\n\n---\n\n".join(blocks)

    if out_path:
        out_path.write_text(text, encoding="utf-8")
        print(f"已写入 {out_path}（共 {len(blocks)} 条提示词）")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
