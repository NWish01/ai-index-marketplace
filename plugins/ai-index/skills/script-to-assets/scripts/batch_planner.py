#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批次规划：按待生成张数给出最稳的批次拆分（单批 1-2 张）。

实证：image_gen 单次 6/3 张批量会报 Length mismatch（6 vs 5、3 vs 2），
单批 1-2 张最稳；10 张批量成功属特例，不依赖。

用法: python3 batch_planner.py <总张数> [--max N]
"""
import argparse


def plan(total, max_per_batch=2):
    batches = []
    while total > 0:
        take = min(max_per_batch, total)
        batches.append(take)
        total -= take
    return batches


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("total", type=int, help="待生成张数")
    ap.add_argument("--max", type=int, default=2, help="单批最大张数（默认2）")
    args = ap.parse_args()
    if args.total <= 0:
        print("张数必须 > 0")
        return 2
    batches = plan(args.total, args.max)
    print(f"总张数 {args.total} → 建议分 {len(batches)} 批（单批≤{args.max}）：{batches}")
    print("提示：批量>3 易触发 Length mismatch，若仍报错则改为单批 1 张逐个生成。")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
