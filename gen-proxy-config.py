#!/usr/bin/env python3
"""从 .list 规则文件生成代理工具用的 JSON 分组配置。

用法：
    python3 gen-proxy-config.py            # 输出到 stdout
    python3 gen-proxy-config.py -o cfg.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent

PLAY_FILES = [
    "genshin.list",
    "star-rail.list",
    "zenless.list",
    "wuthering.list",
    "mihoyo-shared.list",
]
DIRECT_FILES = ["download-cdn-exclude.list"]


def parse_rules(path: Path):
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        line = re.split(r"\s+#", line, maxsplit=1)[0].strip()
        parts = [p.strip() for p in line.split(",", maxsplit=2)]
        if len(parts) < 2:
            continue
        yield parts[0].upper(), parts[1]


def collect(files):
    suffixes, keywords = [], []
    seen_s, seen_k = set(), set()
    for fname in files:
        for kind, value in parse_rules(REPO / fname):
            if kind in ("DOMAIN-SUFFIX", "DOMAIN"):
                if value not in seen_s:
                    seen_s.add(value)
                    suffixes.append(value)
            elif kind == "DOMAIN-KEYWORD":
                if value not in seen_k:
                    seen_k.add(value)
                    keywords.append(value)
    return suffixes, keywords


def make_group(name: str, suffixes: list[str], keywords: list[str]) -> dict:
    return {
        "name": name,
        "site": "",
        "ip": "",
        "domain_suffix": ", ".join(suffixes),
        "domain_keyword": ", ".join(keywords),
        "ip_cidr": "",
        "protocol": "",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--output", help="写入文件而非 stdout")
    ap.add_argument(
        "--direct-name",
        default="🎯 国内二游下载",
        help="下载/直连组名（合并到你的总直连组时改名或删此组）",
    )
    ap.add_argument("--play-name", default="🎮 国内二游", help="游玩代理组名")
    args = ap.parse_args()

    direct_s, direct_k = collect(DIRECT_FILES)
    play_s, play_k = collect(PLAY_FILES)

    config = [
        make_group(args.direct_name, direct_s, direct_k),
        make_group(args.play_name, play_s, play_k),
    ]

    text = json.dumps(config, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
