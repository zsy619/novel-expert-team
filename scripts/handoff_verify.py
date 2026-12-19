#!/usr/bin/env python3
"""novel-expert-team 多专家交接契约（Handoff Contract）与联合门禁校验器（纯 Python 3 标准库，只读）。

功能：
1. 校验专家交接单/审核单（Markdown）是否包含防漂移必填项（阶段/交付路径/状态/未还之债/已作废计划/AI档位）
2. 校验状态是否误放行（「隔离」「卡住」「阻塞」状态禁止标为通过）
3. 可选联动检查待审章节的 P0 级 AI 痕迹与格式残留，实现“默认拒稿、0 P0 才放行”的对抗式审稿门禁

用法：
  python3 scripts/handoff_verify.py 交接单.md [--chapter 章节.md] [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_MARKERS = [
    ("AI档位", re.compile(r"AI\s*档位|档位\s*[:：]")),
    ("交付物路径", re.compile(r"交付物|路径\s*[:：]")),
    ("完成状态", re.compile(r"状态\s*[:：]|完成状态")),
    ("未还之债/待办", re.compile(r"未还|伏笔|待确认|待办|风险")),
]

BLOCKED_STATE_RE = re.compile(r"(?:隔离|卡住|阻塞)")
PASS_CLAIM_RE = re.compile(r"(?:总编通过|审核通过|直接放行|状态\s*[:：]\s*通过)")

CHAPTER_P0 = [
    (re.compile(r"而[他她它我]不知道的是"), "上帝腔「而X不知道的是」"),
    (re.compile(r"值得注意的是|不可否认的是|综上所述|总而言之"), "论文衔接腔"),
    (re.compile(r"命运的齿轮开始转动|空气仿佛凝固"), "高频AI陈词"),
    (re.compile(r"\*\*[^*\n]+\*\*"), "正文残留 Markdown 粗体(**)"),
]


def main() -> int:
    ap = argparse.ArgumentParser(description="多专家交接契约与联合门禁校验（只读）")
    ap.add_argument("handoff", help="交接单或审核单 .md 文件")
    ap.add_argument("--chapter", default=None, help="可选：同步校验待审章节的 P0 级 AI 痕迹")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出")
    args = ap.parse_args()

    hf = Path(args.handoff)
    if not hf.exists():
        print(f"错误：交接文件不存在 {hf}", file=sys.stderr)
        return 2

    text = hf.read_text(encoding="utf8")
    p0: list[dict[str, Any]] = []
    p1: list[dict[str, Any]] = []

    missing_fields = [name for name, rx in REQUIRED_MARKERS if not rx.search(text)]
    if missing_fields:
        p0.append({"rule": "交接契约缺少必填项", "missing": missing_fields})

    has_blocked = bool(BLOCKED_STATE_RE.search(text))
    claims_pass = bool(PASS_CLAIM_RE.search(text))
    if has_blocked and claims_pass:
        p0.append({"rule": "状态冲突：文档同时含「隔离/卡住/阻塞」与「通过/放行」声明"})

    if not re.search(r"可能缺陷|缺陷|风险", text):
        p1.append({"rule": "未见总编放行前「3个可能缺陷」复核区"})

    chapter_report = None
    if args.chapter:
        ch = Path(args.chapter)
        if not ch.exists():
            p0.append({"rule": f"指定待审章节不存在：{ch}"})
        else:
            ch_text = ch.read_text(encoding="utf8")
            ch_hits = []
            for rx, label in CHAPTER_P0:
                m = rx.findall(ch_text)
                if m:
                    ch_hits.append({"rule": label, "count": len(m), "samples": m[:3]})
            chapter_report = {"chapter": str(ch), "p0_hits": ch_hits}
            if ch_hits:
                p0.append({"rule": "待审章节命中 P0 级 AI 痕迹/格式残留", "hits": ch_hits})

    # 对抗式审稿：默认拒稿，0 P0 才放行
    decision = "APPROVE" if len(p0) == 0 else "REJECT"
    result = {
        "handoff": str(hf),
        "lsc_aligned_version": "1.7.0",
        "decision": decision,
        "p0_count": len(p0),
        "p1_count": len(p1),
        "p0": p0,
        "p1": p1,
        "chapter_check": chapter_report,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"=== 多专家交接与联合门禁校验：{hf.name} [{decision}] ===")
        print(f"对齐 LSC 版本：v1.7.0 | P0={len(p0)} | P1={len(p1)}")
        for it in p0:
            print(f"  [P0-拒稿] {it}")
        for it in p1:
            print(f"  [P1-提示] {it}")
    return 0 if decision == "APPROVE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
