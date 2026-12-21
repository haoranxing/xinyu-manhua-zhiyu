#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 Agnes AI（agnes-image-2.1-flash，免费、OpenAI 兼容）生成单张治愈漫画图。

用法:
    python agnes_generate.py --prompt "<完整提示词>" --out <输出png> [--size 1024x1365]

或从 prompts.md 按格号提取：
    python agnes_generate.py --prompts-file prompts.md --n 5 --out out.png

Key 来源：环境变量 AGNES_API_KEY，或 ~/.workbuddy/skills/agnes-image-gen/.env
"""
from __future__ import annotations
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

API_URL = os.getenv("AGNES_API_URL", "https://api.agnes-ai.cn/v1/images/generations")
MODEL = os.getenv("AGNES_MODEL", "agnes-image-2.5-flash")
DEFAULT_ENV = Path.home() / ".workbuddy/skills/agnes-image-gen/.env"


def load_key() -> str:
    # 优先 AGNES_TOKEN（可访问 api.agnes-ai.cn 新网关的 key）
    for env_name in ("AGNES_TOKEN", "AGNES_API_KEY"):
        key = os.getenv(env_name)
        if key:
            return key.strip()
    # 依次尝试 .env 与 agnes-media 的 settings.json
    candidates = [
        DEFAULT_ENV,
        Path.home() / ".workbuddy/skills/agnes-media/configs/settings.json",
    ]
    for c in candidates:
        if not c.exists():
            continue
        raw = c.read_text(encoding="utf-8")
        if c.suffix == ".json":
            try:
                k = json.loads(raw).get("api_key")
                if k:
                    return k.strip()
            except Exception:
                pass
        else:
            for line in raw.splitlines():
                line = line.strip()
                if line.startswith("AGNES_API_KEY="):
                    return line.split("=", 1)[1].strip()
    raise SystemExit("找不到 AGNES_API_KEY（环境变量或 .env）")


def extract_prompt(prompts_file: Path, n: int) -> str:
    text = prompts_file.read_text(encoding="utf-8")
    # 按分隔符切块，找包含「第 n 格」的块
    for block in re.split(r"\n\s*---\s*\n", text):
        if f"第 {n} 格" in block:
            # 去掉首行【治愈漫画…提示词…】标题行
            lines = block.strip().splitlines()
            if lines and lines[0].startswith("【治愈漫画九张"):
                lines = lines[1:]
            return "\n".join(lines).strip()
    raise SystemExit(f"prompts 文件中找不到第 {n} 格")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", help="完整提示词")
    ap.add_argument("--prompts-file", help="prompts.md 路径（与 --n 搭配）")
    ap.add_argument("--n", type=int, help="格号")
    ap.add_argument("--out", required=True, help="输出 png 路径")
    ap.add_argument("--size", default="1024x1365", help="尺寸，默认 1024x1365（约为 3:4）")
    args = ap.parse_args()

    if args.prompt:
        prompt = args.prompt
    elif args.prompts_file and args.n:
        prompt = extract_prompt(Path(args.prompts_file), args.n)
    else:
        raise SystemExit("需要 --prompt 或 (--prompts-file 与 --n)")

    key = load_key()
    payload = json.dumps({
        "model": MODEL,
        "prompt": prompt,
        "size": args.size,
    }).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {key}",
        },
        method="POST",
    )

    print(f"[agnes] 提交生成（{args.size}）…")
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            body = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "ignore")
        raise SystemExit(f"[agnes] HTTP {e.code}: {detail[:500]}")

    data = json.loads(body)
    url = data.get("data", [{}])[0].get("url") or data.get("url")
    if not url:
        raise SystemExit(f"[agnes] 响应无图片 url: {body[:500]}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    print(f"[agnes] 下载 {url[:80]}…")
    urllib.request.urlretrieve(url, str(out))
    print(f"[agnes] 已保存: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
