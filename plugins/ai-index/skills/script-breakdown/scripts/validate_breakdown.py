#!/usr/bin/env python3
"""Count segment durations, coverage cuts, and generation windows in a breakdown.

Uses only the Python standard library. The report is an audit aid: baseline
differences are warnings, not a substitute for reviewing story coverage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


SEGMENT_RE = re.compile(r"^#{2,6}\s+.*?\bSeg[-‐‑–— ]?0*\d+\b", re.IGNORECASE)
DURATION_RE = re.compile(r"(\d+(?:\.\d+)?)\s*s\b", re.IGNORECASE)
RANGE_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:-|–|—|~|至)\s*(\d+(?:\.\d+)?)\s*s\b", re.IGNORECASE)
WINDOW_RE = re.compile(
    r"【\s*W(\d+)\s+(\d+(?:\.\d+)?)\s*(?:s)?\s*(?:-|–|—|~|至)\s*"
    r"(\d+(?:\.\d+)?)\s*s\b",
    re.IGNORECASE,
)
CUT_ROW_RE = re.compile(
    r"^\|\s*(?:[①-⑳❶-❿]|\d{1,2})\s*\|\s*"
    r"(\d+(?:\.\d+)?)\s*(?:s)?\s*(?:-|–|—|~|至)\s*"
    r"(\d+(?:\.\d+)?)\s*(?:s)?\s*\|",
    re.IGNORECASE,
)
SCENE_RE = re.compile(r"\bS\s*0*(\d+)\b", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(
    r"旁白交代|旁白补充|信息完成后停住|台词略|对白略|按原文处理|待补|TODO|"
    r"动作或信息完成，视线承接下一切",
    re.IGNORECASE,
)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def parse_segments(text: str) -> list[dict[str, Any]]:
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if SEGMENT_RE.match(line.strip())]
    segments: list[dict[str, Any]] = []
    current_scene: str | None = None
    segment_starts = set(starts)
    for pos, start in enumerate(starts):
        end = starts[pos + 1] if pos + 1 < len(starts) else len(lines)
        for prior in range((starts[pos - 1] + 1) if pos else 0, start):
            if prior not in segment_starts:
                scene_heading = SCENE_RE.search(lines[prior])
                if scene_heading and lines[prior].lstrip().startswith("#"):
                    current_scene = f"S{int(scene_heading.group(1)):02d}"
        heading = lines[start].strip()
        body = lines[start + 1 : end]
        duration_range = RANGE_RE.search(heading)
        duration_match = DURATION_RE.search(heading)
        scene_match = SCENE_RE.search(heading)
        cut_rows = [m for line in body if (m := CUT_ROW_RE.match(line.strip()))]
        window_ranges = [m for line in body for m in WINDOW_RE.finditer(line)]
        windows = sorted({int(m.group(1)) for m in window_ranges})
        duration = (
            float(duration_range.group(2)) - float(duration_range.group(1))
            if duration_range
            else (float(duration_match.group(1)) if duration_match else None)
        )
        cut_intervals = [(float(m.group(1)), float(m.group(2))) for m in cut_rows]
        timing_issues: list[str] = []
        if cut_intervals:
            if abs(cut_intervals[0][0]) > 0.05:
                timing_issues.append(f"切点从 {cut_intervals[0][0]:g}s 开始，未从 0s 起")
            for idx in range(1, len(cut_intervals)):
                prev_end = cut_intervals[idx - 1][1]
                next_start = cut_intervals[idx][0]
                if abs(prev_end - next_start) > 0.05:
                    timing_issues.append(f"第 {idx} 与第 {idx + 1} 切之间有缺口或重叠")
            if duration is not None and abs(cut_intervals[-1][1] - duration) > 0.05:
                timing_issues.append(
                    f"最后一切结束于 {cut_intervals[-1][1]:g}s，标题片段时长为 {duration:g}s"
                )
        for m in window_ranges:
            window_duration = float(m.group(3)) - float(m.group(2))
            if window_duration < 3.0 - 0.05:
                timing_issues.append(f"W{m.group(1)} 仅 {window_duration:g}s，短于 3s 稳定窗口建议")
        segments.append(
            {
                "heading": heading,
                "scene": f"S{int(scene_match.group(1)):02d}" if scene_match else current_scene,
                "duration_seconds": duration,
                "cuts": len(cut_rows),
                "windows": len(windows),
                "timing_issues": timing_issues,
                "placeholder_hits": [
                    {"line": start + offset + 2, "text": line.strip()[:180]}
                    for offset, line in enumerate(body)
                    if PLACEHOLDER_RE.search(line)
                ],
            }
        )
    return segments


def percent_diff(actual: float, expected: float) -> float:
    if expected == 0:
        return 0.0 if actual == 0 else float("inf")
    return abs(actual - expected) / abs(expected) * 100


def compare_baseline(summary: dict[str, Any], baseline: dict[str, Any]) -> list[str]:
    warnings: list[str] = []
    tolerances = baseline.get("tolerances", {})
    exact_keys = {
        "total_duration_seconds": "total_duration_percent",
        "segment_count": "segment_count",
        "cut_count": "cut_count_percent",
        "window_count": "window_count_percent",
    }
    for metric, tolerance_key in exact_keys.items():
        expected = baseline.get(metric)
        actual = summary.get(metric)
        if expected is None or actual is None:
            continue
        tolerance = tolerances.get(tolerance_key)
        if tolerance is None:
            continue
        delta = abs(actual - expected)
        if tolerance_key.endswith("_percent"):
            if percent_diff(actual, expected) > float(tolerance):
                warnings.append(
                    f"{metric}: 当前 {actual:g}，基线 {expected:g}，偏差 {percent_diff(actual, expected):.1f}% "
                    f"（参考容差 {float(tolerance):g}%）；请核对内容和节奏原因。"
                )
        elif delta > float(tolerance):
            warnings.append(
                f"{metric}: 当前 {actual:g}，基线 {expected:g}，相差 {delta:g} "
                f"（参考容差 ±{float(tolerance):g}）。"
            )

    expected_scenes = baseline.get("scene_durations_seconds", {})
    if expected_scenes:
        by_scene: dict[str, float] = {}
        for segment in summary["segments"]:
            if segment["scene"] and segment["duration_seconds"] is not None:
                by_scene[segment["scene"]] = by_scene.get(segment["scene"], 0.0) + segment["duration_seconds"]
        scene_tol = float(tolerances.get("scene_duration_percent", 10))
        for scene, expected in expected_scenes.items():
            actual = by_scene.get(scene)
            if actual is None:
                warnings.append(f"{scene}: 拆解稿未识别到可统计的场次时长。")
            elif percent_diff(actual, float(expected)) > scene_tol:
                warnings.append(
                    f"{scene} 时长: 当前 {actual:g}s，基线 {float(expected):g}s，"
                    f"偏差 {percent_diff(actual, float(expected)):.1f}%（参考容差 {scene_tol:g}%）。"
                )
    return warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("breakdown", type=Path, help="Markdown 分镜拆解文件")
    parser.add_argument("--baseline", type=Path, help="项目基线 JSON；只输出偏差警示")
    parser.add_argument("--output", type=Path, help="可选 JSON 报告路径（UTF-8）")
    args = parser.parse_args()

    if not args.breakdown.is_file():
        parser.error(f"拆解文件不存在：{args.breakdown}")
    text = read_text(args.breakdown)
    segments = parse_segments(text)
    durations = [s["duration_seconds"] for s in segments if s["duration_seconds"] is not None]
    summary: dict[str, Any] = {
        "file": str(args.breakdown.resolve()),
        "segment_count": len(segments),
        "duration_seconds_total": sum(durations) if durations else None,
        "duration_missing_count": len(segments) - len(durations),
        "cut_count": sum(s["cuts"] for s in segments),
        "segments_without_cut_table": sum(1 for s in segments if s["cuts"] == 0),
        "window_count": sum(s["windows"] for s in segments),
        "segments_missing_windows": sum(1 for s in segments if s["windows"] == 0),
        "timing_issue_count": sum(len(s["timing_issues"]) for s in segments),
        "placeholder_hit_count": sum(len(segment["placeholder_hits"]) for segment in segments),
        "placeholder_hits": [hit for segment in segments for hit in segment["placeholder_hits"]][:20],
        "segments": segments,
    }
    # Alias expected by the baseline schema.
    summary["total_duration_seconds"] = summary["duration_seconds_total"]

    errors: list[str] = []
    warnings: list[str] = []
    if not segments:
        errors.append("未识别到 Seg-xx 标题；请确认标题格式或扩展解析器。")
    if summary["duration_missing_count"]:
        errors.append(f"有 {summary['duration_missing_count']} 个片段标题未识别到时长。")
    if summary["segments_without_cut_table"]:
        errors.append(f"有 {summary['segments_without_cut_table']} 个片段未识别到覆盖切明细表。")
    if summary["segments_missing_windows"]:
        warnings.append(f"有 {summary['segments_missing_windows']} 个片段未识别到生成窗标签。")
    if summary["timing_issue_count"]:
        errors.append(f"发现 {summary['timing_issue_count']} 项时间轴或生成窗时长问题；详见各片段 timing_issues。")
    if summary["placeholder_hit_count"]:
        warnings.append(
            f"发现 {summary['placeholder_hit_count']} 行疑似占位描述，请逐项人工核对；JSON 仅列出前 20 行。"
        )

    if args.baseline:
        if not args.baseline.is_file():
            parser.error(f"基线文件不存在：{args.baseline}")
        try:
            baseline = json.loads(read_text(args.baseline))
        except (json.JSONDecodeError, OSError) as exc:
            parser.error(f"无法读取基线 JSON：{exc}")
        warnings.extend(compare_baseline(summary, baseline))
        summary["baseline_label"] = baseline.get("label")
    summary["errors"] = errors
    summary["warnings"] = warnings

    rendered = json.dumps(summary, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered if not args.output else f"JSON report written: {args.output.resolve()}")
    if errors:
        print("\nERRORS", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
    if warnings:
        print("\nWARNINGS", file=sys.stderr)
        for warning in warnings:
            print(f"- {warning}", file=sys.stderr)
    if not errors and not warnings:
        print("\nNo structural warnings detected.", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

