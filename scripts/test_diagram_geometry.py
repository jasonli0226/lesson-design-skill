"""Regression tests for the text checks in skills/diagram-design/scripts/verify_geometry.py.

Runtime: Python 3.10+ (standard library only).
Usage:   python3 -m unittest scripts/test_diagram_geometry.py   (from the repository root)
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "skills" / "diagram-design" / "scripts" / "verify_geometry.py"


def load_checker():
    spec = importlib.util.spec_from_file_location("verify_geometry_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


geometry = load_checker()

MARKER = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4"><path d="M0,0 L8,4 L0,8 z"/></marker></defs>'


def findings(body: str) -> list[str]:
    source = f'<svg viewBox="0 0 400 300" role="img">{MARKER}\n{body}\n</svg>'
    return geometry.check_source(Path("t.html"), source)


def text(x: float, y: float, words: str, size: int = 12, extra: str = "") -> str:
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="sans-serif" {extra}>{words}</text>'


class TextOverlapTests(unittest.TestCase):
    def test_overlapping_texts_are_reported(self):
        result = findings(text(20, 50, "weighted sum") + "\n" + text(60, 54, "plus bias"))
        self.assertEqual(len(result), 1, result)
        self.assertIn("'weighted sum'", result[0])
        self.assertIn("'plus bias'", result[0])
        self.assertIn("overlap", result[0])

    def test_stacked_title_and_sublabel_are_fine(self):
        self.assertEqual(findings(text(20, 50, "Reader") + "\n" + text(20, 66, "Browser", size=9)), [])

    def test_faint_watermark_behind_text_is_fine(self):
        mark = text(20, 60, "01", size=32, extra='fill="rgba(45,49,66,0.06)"')
        self.assertEqual(findings(mark + "\n" + text(20, 50, "Origin")), [])

    def test_middle_anchor_is_measured_around_x(self):
        # 'abcdef' at 12px is 43.2px under the budget: centred on 100 it spans 78.4..121.6.
        left = text(100, 50, "abcdef", extra='text-anchor="middle"')
        self.assertEqual(findings(left + "\n" + text(124, 50, "next")), [])
        self.assertEqual(len(findings(left + "\n" + text(112, 50, "next"))), 1)

    def test_small_overlap_within_budget_error_is_fine(self):
        # 3px into a 28.8px word is under 15% of it: the budget itself runs that wide.
        self.assertEqual(findings(text(20, 50, "abcdef") + "\n" + text(60.2, 50, "next")), [])

    def test_dy_moves_the_text(self):
        label = text(20, 50, "06-09") + "\n" + text(28, 50, "24", size=8, extra='dy="16"')
        self.assertEqual(findings(label), [])

    def test_animated_svg_is_skipped(self):
        frames = "<style>@keyframes show { to { opacity: 1 } }</style>" + text(20, 50, "2/5") + text(22, 50, "5/5")
        self.assertEqual(findings(frames), [])


class ArrowThroughTextTests(unittest.TestCase):
    ARROW = '<path d="M 60 20 L 60 120" fill="none" stroke="#000" marker-end="url(#a)"/>'

    def test_arrow_crossing_a_label_is_reported(self):
        result = findings(self.ARROW + "\n" + text(30, 70, "w = (0.5, 0.3)"))
        self.assertEqual(len(result), 1, result)
        self.assertIn("runs through the text 'w = (0.5, 0.3)'", result[0])

    def test_label_on_a_mask_painted_after_the_arrow_is_fine(self):
        mask = '<rect x="26" y="60" width="90" height="14" fill="#fff"/>'
        self.assertEqual(findings(self.ARROW + "\n" + mask + "\n" + text(30, 70, "w = (0.5, 0.3)")), [])

    def test_arrow_beside_a_label_is_fine(self):
        self.assertEqual(findings(self.ARROW + "\n" + text(66, 70, "w = (0.5, 0.3)")), [])

    def test_unarrowed_axis_line_is_not_a_connector(self):
        axis = '<line x1="60" y1="20" x2="60" y2="120" stroke="#000"/>'
        self.assertEqual(findings(axis + "\n" + text(30, 70, "w = (0.5, 0.3)")), [])


class HiddenArrowTipTests(unittest.TestCase):
    ARROW = '<path d="M 60 20 L 60 70" fill="none" stroke="#000" marker-end="url(#a)"/>'

    def test_tip_under_a_later_plate_is_reported(self):
        plate = '<rect x="20" y="62" width="200" height="16" fill="#fff"/>'
        result = findings(self.ARROW + "\n" + plate)
        self.assertEqual(len(result), 1, result)
        self.assertIn("ends under", result[0])

    def test_tip_attached_to_a_node_is_fine(self):
        node = '<rect x="20" y="72" width="120" height="48" fill="#fff" stroke="#000"/>'
        self.assertEqual(findings(self.ARROW + "\n" + node), [])

    def test_plate_painted_before_the_arrow_is_fine(self):
        plate = '<rect x="20" y="62" width="200" height="16" fill="#fff"/>'
        self.assertEqual(findings(plate + "\n" + self.ARROW), [])


class ShippedAssetsTests(unittest.TestCase):
    def test_every_shipped_asset_stays_clean(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--all"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout[-2000:])


if __name__ == "__main__":
    unittest.main()
