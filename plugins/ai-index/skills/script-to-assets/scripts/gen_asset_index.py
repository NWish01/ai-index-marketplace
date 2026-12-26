#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""分镜表 → 资产调用索引骨架：解析拆解文档的场次/片段/切结构，生成索引表骨架。

人工补充"资产名→镜头"映射列（基准图=首现镜头+复用场次；变体图=专属镜头）。
用法: python3 gen_asset_index.py <分镜拆解.md> [-o 输出.md]
"""
import argparse
import re


def parse(path):
    text = open(path, encoding="utf-8").read()
    scenes = []
    # 场次标题：### 第一场 · 青冥问剑，两山压顶（S01，90s，7 段）
    scene_pat = re.compile(r"###\s+第[一二三四五六七八九十]+场[^\n]*[（(](S\d+)[，,、]")
    seg_pat = re.compile(r"####\s+(Seg-\d+)[（(]0-(\d+(?:\.\d+)?)s[)）]\s*([^\n【]*)【([^】]*)】")
    scene_matches = list(scene_pat.finditer(text))
    for si, sm in enumerate(scene_matches):
        s_end = scene_matches[si + 1].start() if si + 1 < len(scene_matches) else len(text)
        body = text[sm.end():s_end]
        segs = []
        seg_matches = list(seg_pat.finditer(body))
        for gi, m in enumerate(seg_matches):
            seg_body = body[m.end():seg_matches[gi + 1].start() if gi + 1 < len(seg_matches) else len(body)]
            cuts = len(re.findall(r"\|\s*[①②③④⑤⑥⑦⑧⑨⑩]\s*\|\s*\d", seg_body)) or None
            segs.append((m.group(1), float(m.group(2)), m.group(3).strip(), m.group(4).strip(), cuts))
        scenes.append({"scene": sm.group(1), "segs": segs})
    return scenes


def render(scenes):
    out = ["# 资产调用索引骨架（人工补『资产名/链接』列）\n", "> 说明：镜头(切)列由拆解文档切表自动统计；请在每行后填对应资产名与调用链接。\n"]
    out.append("| 场次 | 片段 | 时长(s) | 切数 | 镜头(切) | 资产名 | 用途 | 链接 |")
    out.append("|---|---|---|---|---|---|---|---|")
    for s in scenes:
        for seg, dur, name, rhythm, cuts in s["segs"]:
            cuts_str = f"{cuts}切" if cuts else "—"
            out.append(f"| {s['scene']} | {seg} | {dur:.1f} | {cuts_str} | {name}【{rhythm}】 | | | |")
    out.append("\n## 按场次速查（人工填）\n| 场次 | 本场调用图片（出场顺序） |\n|---|---|")
    for s in scenes:
        out.append(f"| {s['scene']} | |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md", help="分镜拆解文档路径")
    ap.add_argument("-o", "--out", default=None, help="输出文件路径（默认打印到 stdout）")
    args = ap.parse_args()
    scenes = parse(args.md)
    if not scenes:
        print("未解析到场次，请检查格式")
        return 1
    md = render(scenes)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(md)
        print(f"已生成索引骨架: {args.out}（{len(scenes)} 场 / {sum(len(s['segs']) for s in scenes)} 段）")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
