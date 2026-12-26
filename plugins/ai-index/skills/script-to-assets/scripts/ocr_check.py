#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图片文字核验：用 tesseract OCR 检测画面是否含可读文字。

依赖: tesseract 已安装且含 chi_sim 语言包（可选；缺失时输出降级提示）。
用法: python3 ocr_check.py <图片路径...>
输出: 每张图的检测结果；'无可见文字' = 通过。
"""
import shutil
import subprocess
import sys


def check(path):
    if not shutil.which("tesseract"):
        return None, "tesseract 未安装：降级为人工核验（或用平台 OCR 能力）"
    try:
        r = subprocess.run(
            ["tesseract", path, "stdout", "-l", "chi_sim+eng", "--psm", "11"],
            capture_output=True, text=True, timeout=60,
        )
        if r.returncode != 0:
            return None, f"OCR 执行失败（文件不存在或格式不支持）：{r.stderr.strip()[:120]}"
        text = (r.stdout or "").strip()
        if not text:
            return "", "无可见文字 ✓"
        # 过滤纯符号/单字符噪声
        meaningful = [t for t in text.splitlines() if len(t.strip()) >= 2]
        if not meaningful:
            return text, "无可读文字（仅符号噪声）✓"
        return text, f"检出文字：{text[:200]!r}"
    except Exception as e:
        return None, f"OCR 失败：{e}"


def main():
    if len(sys.argv) < 2:
        print("用法: python3 ocr_check.py <图片路径...>")
        return 2
    all_pass = True
    for p in sys.argv[1:]:
        raw, verdict = check(p)
        print(f"{p}\n  → {verdict}")
        if raw is None:  # OCR 执行失败（文件缺失/格式不支持）
            all_pass = False
        elif len([t for t in raw.splitlines() if len(t.strip()) >= 2]):
            all_pass = False
    print("汇总:", "全部无文字" if all_pass else "存在文字问题（按文字门禁处理）")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
