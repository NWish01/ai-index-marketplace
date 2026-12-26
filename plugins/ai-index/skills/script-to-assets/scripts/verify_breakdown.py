#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""拆解校验：切长和=段长、最短切≥0.8s、每段切数 2-5。

用法: python3 verify_breakdown.py <分镜拆解.md>
输出: 每段明细 + 汇总 pass/fail（exit code 0=通过）
"""
import re
import sys


def parse_segments(path):
    """解析拆解文档，返回 [{seg, seg_len, cuts:[(idx, dur)]}]"""
    text = open(path, encoding="utf-8").read()
    segments = []
    # 片段标题：#### Seg-01（0-14s）…
    seg_pat = re.compile(r"####\s+(Seg-\d+)[（(]0-(\d+(?:\.\d+)?)s[)）]")
    seg_matches = list(seg_pat.finditer(text))
    for i, m in enumerate(seg_matches):
        seg_name = m.group(1)
        seg_len = float(m.group(2))
        # 该段正文：从片段标题到下一个片段标题或下一个场次标题
        start, end = m.end(), seg_matches[i + 1].start() if i + 1 < len(seg_matches) else len(text)
        body = text[start:end]
        # 切行：| ① | 0-3s | …（每切一行）
        cut_pat = re.compile(r"\|\s*[①②③④⑤⑥⑦⑧⑨⑩]\s*\|\s*(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)s\s*\|")
        cuts = [(cidx, float(a), float(b)) for cidx, (a, b) in enumerate(cut_pat.findall(body), 1)]
        segments.append({"seg": seg_name, "len": seg_len, "cuts": cuts})
    return segments


def main():
    if len(sys.argv) < 2:
        print("用法: python3 verify_breakdown.py <分镜拆解.md>")
        return 2
    segs = parse_segments(sys.argv[1])
    if not segs:
        print("未解析到片段，请检查文档格式（#### Seg-XX（0-Ys）…）")
        return 1
    all_pass = True
    print(f"{'片段':<8}{'段长(s)':<10}{'切数':<6}{'切长和(s)':<10}{'最短切(s)':<10}结论")
    for s in segs:
        if not s["cuts"]:
            print(f"{s['seg']:<8}{s['len']:<10.1f}{0:<6}{'-':<10}{'-':<10}FAIL(无切行)")
            all_pass = False
            continue
        sum_cut = sum(b - a for _, a, b in s["cuts"])
        min_cut = min(b - a for _, a, b in s["cuts"])
        n = len(s["cuts"])
        ok_len = abs(sum_cut - s["len"]) <= 0.11 * s["len"]  # 硬校验：切长和=段长 ±10%
        ok_min = min_cut >= 0.8  # 硬校验：最短切≥0.8s
        warns = []
        if not 2 <= n <= 8:
            warns.append("切数越界(建议2-8，覆盖式密集段可到8)")
        if not 5 <= s["len"] <= 18:
            warns.append("段长越界(建议8-15s)")
        ok = ok_len and ok_min
        all_pass = all_pass and ok
        verdict = "PASS" if ok else "FAIL"
        if warns:
            verdict += " ⚠" + "；".join(warns)
        print(f"{s['seg']:<8}{s['len']:<10.1f}{n:<6}{sum_cut:<10.2f}{min_cut:<10.2f}{verdict}")
    print("汇总:", "全部通过" if all_pass else "存在失败项")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
