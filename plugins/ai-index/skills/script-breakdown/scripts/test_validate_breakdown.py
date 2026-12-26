import json
import tempfile
import unittest
from pathlib import Path

from validate_breakdown import compare_baseline, parse_segments


class BreakdownValidatorTests(unittest.TestCase):
    def test_parses_scene_segments_cuts_and_windows(self):
        markdown = """## 第一场（S01，6s）
### Seg-01（S01｜6s）对话
| 切 | 时间 | 景别/机位 | 画面内容 | 覆盖模式 |
| ① | 0-3s | 中景 | A 开口说：你好 | M2 说话中 |
| ② | 3-6s | 近景 | B 点头回应 | M4 反应覆盖 |
【W1 0-3s】A 说话。【W2 3-6s】B 反应。
"""
        segments = parse_segments(markdown)
        self.assertEqual(len(segments), 1)
        self.assertEqual(segments[0]["scene"], "S01")
        self.assertEqual(segments[0]["duration_seconds"], 6)
        self.assertEqual(segments[0]["cuts"], 2)
        self.assertEqual(segments[0]["windows"], 2)
        self.assertEqual(segments[0]["timing_issues"], [])

    def test_reads_range_duration_and_reports_timing_gap(self):
        markdown = """### 第一场（S01，14s）
#### Seg-01（0-14s）定场
| ① | 0-6s | 大远景 | 定场 | M1 定位 |
| ② | 7-14s | 远景 | 横移 | M1 定位 |
【W1 0-6s】空镜。【W2 6-14s】看台。
"""
        segment = parse_segments(markdown)[0]
        self.assertEqual(segment["scene"], "S01")
        self.assertEqual(segment["duration_seconds"], 14)
        self.assertTrue(any("缺口或重叠" in issue for issue in segment["timing_issues"]))

    def test_baseline_returns_review_warning_for_large_drift(self):
        summary = {
            "total_duration_seconds": 600,
            "segment_count": 40,
            "cut_count": 100,
            "window_count": 40,
            "segments": [{"scene": "S01", "duration_seconds": 60}],
        }
        baseline = {
            "total_duration_seconds": 660,
            "segment_count": 50,
            "cut_count": 250,
            "window_count": 100,
            "scene_durations_seconds": {"S01": 90},
            "tolerances": {
                "total_duration_percent": 1,
                "segment_count": 5,
                "cut_count_percent": 10,
                "window_count_percent": 10,
                "scene_duration_percent": 10,
            },
        }
        warnings = compare_baseline(summary, baseline)
        self.assertEqual(len(warnings), 5)
        self.assertTrue(any("S01 时长" in warning for warning in warnings))


if __name__ == "__main__":
    unittest.main()
