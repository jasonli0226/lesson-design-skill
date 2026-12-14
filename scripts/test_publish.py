"""Regression tests for scripts/publish.py.

Runtime: Python 3.10+ (standard library only).
Usage:   python3 -m unittest scripts/test_publish.py   (from the repository root)
"""
from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PUBLISH = REPO / "scripts" / "publish.py"
STYLESHEET = REPO / "skills" / "tutor" / "assets" / "styles.css"


def load_publisher():
    spec = importlib.util.spec_from_file_location("publish_under_test", PUBLISH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


publish = load_publisher()


class InlineTests(unittest.TestCase):
    def test_citation_links_to_bibliography_entry(self):
        out = publish.inline("as shown [3].")
        self.assertIn('href="__CITE_HREF__#ref-3">[3]</a>', out)

    def test_array_index_is_not_a_citation(self):
        self.assertNotIn("cite", publish.inline("use x[0] here"))

    def test_brackets_inside_inline_code_are_not_citations(self):
        out = publish.inline("token ids `[50256]` and `ids = [0]`")
        self.assertNotIn("cite", out)
        self.assertIn("<code>[50256]</code>", out)

    def test_brackets_inside_inline_math_are_not_citations(self):
        out = publish.inline(r"the term \( a_{[1]} \) matters [2]")
        self.assertIn(r"\( a_{[1]} \)", out)
        self.assertEqual(out.count('class="cite"'), 1)


class RenderTests(unittest.TestCase):
    def test_ordered_list_keeps_start_number(self):
        self.assertIn('<ol start="18">', publish.render("18. first\n19. second\n"))

    def test_list_starting_at_one_has_no_start(self):
        self.assertIn("<ol><li>", publish.render("1. a\n2. b\n"))

    def test_bibliography_ids_are_unique(self):
        html = publish.render("1. a\n2. b\n\nSome text.\n\n1. c\n", anchor_items=True)
        self.assertEqual(html.count('id="ref-1"'), 1)

    def test_image_without_caption_gets_default_caption(self):
        html = publish.render('<div class="visual-image" data-src="../images/a.svg" data-alt="A diagram"></div>\n')
        self.assertIn("Self-authored static SVG diagram", html)

    def test_image_caption_is_not_double_escaped(self):
        html = publish.render('<div class="visual-image" data-src="x.jpg" data-alt="Photo" data-caption="Smith &amp; Jones, CC BY"></div>\n')
        self.assertIn("Smith &amp; Jones", html)
        self.assertNotIn("&amp;amp;", html)


class SiteTests(unittest.TestCase):
    def build(self, files: dict[str, str | bytes]) -> Path:
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root)
        for rel, content in files.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                path.write_bytes(content)
            else:
                path.write_text(content, encoding="utf-8")
        shutil.copy2(PUBLISH, root / "publish.py")
        env = {**os.environ, "LESSON_STYLESHEET": str(STYLESHEET)}
        subprocess.run([sys.executable, str(root / "publish.py")], check=True, env=env, capture_output=True)
        return root / "site"

    def test_title_ignores_headings_inside_code_fences(self):
        site = self.build({"README.md": "```bash\n# not a title\n```\n\n# Real title\n"})
        self.assertIn("· Real title</title>", (site / "README.html").read_text(encoding="utf-8"))

    def test_raster_images_are_copied(self):
        site = self.build({"README.md": "# T\n", "images/photo.png": b"\x89PNG", "images/sub/chart.svg": "<svg/>"})
        self.assertTrue((site / "images" / "photo.png").is_file())
        self.assertTrue((site / "images" / "sub" / "chart.svg").is_file())

    def test_reviews_are_not_published(self):
        site = self.build({"README.md": "# T\n", "reviews/01-brief.md": "# Brief\n", "lessons/01.md": "# L\n"})
        self.assertFalse((site / "reviews").exists())
        self.assertTrue((site / "lessons" / "01.html").is_file())


if __name__ == "__main__":
    unittest.main()
