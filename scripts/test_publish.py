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

    def test_asterisks_inside_inline_code_are_not_emphasis(self):
        out = publish.inline("from `visuals/*.html` to `images/*.svg`")
        self.assertEqual(out, "from <code>visuals/*.html</code> to <code>images/*.svg</code>")

    def test_link_syntax_inside_inline_code_is_literal(self):
        out = publish.inline("write `[text](url)` for a link")
        self.assertIn("<code>[text](url)</code>", out)

    def test_link_and_bold_may_wrap_inline_code(self):
        out = publish.inline("see [`publish.py`](scripts/publish.py) and **`x`**")
        self.assertEqual(out, 'see <a href="scripts/publish.py"><code>publish.py</code></a> and <strong><code>x</code></strong>')

    def test_emphasis_outside_code_still_works(self):
        self.assertEqual(publish.inline("*a* `b` **c**"), "<em>a</em> <code>b</code> <strong>c</strong>")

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

    def test_table_sits_in_a_keyboard_scrollable_region(self):
        html = publish.render("| a | b |\n|---|---|\n| 1 | 2 |\n")
        self.assertTrue(html.startswith('<div class="table-scroll" role="region" tabindex="0" aria-label="Table (scrolls sideways)"><table>'))
        self.assertTrue(html.endswith("</tbody></table></div>"))

    def test_image_without_caption_gets_default_caption(self):
        html = publish.render('<div class="visual-image" data-src="../images/a.svg" data-alt="A diagram"></div>\n')
        self.assertIn("Self-authored static SVG diagram", html)

    def test_image_caption_is_not_double_escaped(self):
        html = publish.render('<div class="visual-image" data-src="x.jpg" data-alt="Photo" data-caption="Smith &amp; Jones, CC BY"></div>\n')
        self.assertIn("Smith &amp; Jones", html)
        self.assertNotIn("&amp;amp;", html)


class ScriptTests(unittest.TestCase):
    def test_cdn_libraries_are_pinned_to_exact_versions(self):
        scripts = publish.page_scripts('<div class="mermaid"></div> \\( x \\)')
        self.assertRegex(scripts, r"npm/mermaid@\d+\.\d+\.\d+/")
        self.assertRegex(scripts, r"npm/mathjax@\d+\.\d+\.\d+/")


class StructureTests(unittest.TestCase):
    def structured(self, md: str) -> str:
        return "\n".join(publish.structure(publish.render_blocks(md)))

    def test_objectives_section_becomes_learning_card(self):
        html = self.structured("## By the end, you can\n\n- do a thing\n\n## The idea\n\nText.\n")
        self.assertIn('<section class="learning-card" aria-labelledby="by-the-end-you-can"><h2', html)
        self.assertIn('<section aria-labelledby="the-idea">', html)

    def test_teaching_sections_get_component_classes(self):
        html = self.structured(
            "## Checkpoint\n\nQ?\n\n## Worked example — by hand\n\nE.\n\n"
            "## Practical activity (20 minutes)\n\nA.\n\n## Exercise — tune it\n\nX.\n"
        )
        self.assertIn('<section class="callout" aria-labelledby="checkpoint">', html)
        self.assertIn('<section class="example" aria-labelledby="worked-example--by-hand">', html)
        self.assertIn('<section class="exercise" aria-labelledby="practical-activity-20-minutes">', html)
        self.assertIn('<section class="exercise" aria-labelledby="exercise--tune-it">', html)

    def test_section_closes_before_next_section(self):
        html = self.structured("## Checkpoint\n\nQ?\n\n## Summary\n\nS.\n")
        self.assertIn("<p>Q?</p>\n</section>\n<section", html)

    def test_analogy_subsection_becomes_aside_until_next_subsection(self):
        html = self.structured("## The idea\n\nI.\n\n### Analogy: a die\n\nA.\n\n### Next\n\nN.\n")
        self.assertIn('<aside class="analogy" role="note" aria-labelledby="analogy-a-die"><h3', html)
        self.assertIn("<p>A.</p>\n</aside>\n<h3", html)

    def test_lesson_heading_becomes_lesson_header_with_lede(self):
        html = self.structured("# Lesson 01 — What is it?\n\n> **One-sentence takeaway:** it predicts.\n\nBody.\n")
        self.assertIn('<header class="lesson-header"><p class="lesson-number">Lesson 01</p>', html)
        self.assertIn('<h1 id="lesson-01--what-is-it">What is it?</h1>', html)
        self.assertIn('<p class="lede">it predicts.</p></header>', html)
        self.assertNotIn("<blockquote>", html)

    def test_non_lesson_heading_is_left_alone(self):
        html = self.structured("# Bibliography\n\nText.\n")
        self.assertTrue(html.startswith('<h1 id="bibliography">Bibliography</h1>'))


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

    def test_hidden_folders_are_not_published(self):
        site = self.build({"README.md": "# T\n", ".agents/skills/tutor/SKILL.md": "# Tutor\n", ".jas/notes.md": "# N\n"})
        self.assertEqual(sorted(p.name for p in site.rglob("*.html")), ["README.html", "index.html"])

    def test_reviews_are_not_published(self):
        site = self.build({"README.md": "# T\n", "reviews/01-brief.md": "# Brief\n", "lessons/01.md": "# L\n"})
        self.assertFalse((site / "reviews").exists())
        self.assertTrue((site / "lessons" / "01.html").is_file())

    LESSONS = {
        "README.md": "# Topic\n",
        "lessons/01-first.md": "# Lesson 01 — First\n\n> **One-sentence takeaway:** first & best.\n",
        "lessons/02-second.md": "# Lesson 02 — Second\n",
        "lessons/03-third.md": "# Lesson 03 — Third\n",
    }

    def test_lesson_page_title_and_description_come_from_content(self):
        page = (self.build(self.LESSONS) / "lessons" / "01-first.html").read_text(encoding="utf-8")
        self.assertIn("<title>First · Topic</title>", page)
        self.assertIn('<meta name="description" content="first &amp; best.">', page)

    def test_middle_lesson_links_to_neighbours(self):
        page = (self.build(self.LESSONS) / "lessons" / "02-second.html").read_text(encoding="utf-8")
        self.assertIn('<a href="01-first.html" rel="prev">', page)
        self.assertIn('<a href="03-third.html" rel="next">', page)
        self.assertIn("Lesson 03: Third", page)

    def test_first_lesson_has_no_previous_link(self):
        page = (self.build(self.LESSONS) / "lessons" / "01-first.html").read_text(encoding="utf-8")
        self.assertNotIn('rel="prev"', page)
        self.assertIn('<a href="02-second.html" rel="next">', page)

    def test_page_uses_tutor_template_without_review_note(self):
        page = (self.build(self.LESSONS) / "README.html").read_text(encoding="utf-8")
        self.assertIn('<a class="skip-link" href="#main-content">', page)
        self.assertNotIn("{{", page)
        self.assertNotIn("review publication", page)

    def test_code_fence_can_include_a_topic_file(self):
        site = self.build({"README.md": '# T\n\n```python\n--8<-- "code/hello.py"\n```\n', "code/hello.py": "print('hi')\n"})
        page = (site / "README.html").read_text(encoding="utf-8")
        self.assertIn('<span class="token-string">&#x27;hi&#x27;</span>', page)
        self.assertNotIn("--8&lt;--", page)

    def test_unreferenced_author_assets_are_not_published(self):
        site = self.build({
            "README.md": "# T\n",
            "visuals/l01-source.html": "<html></html>",
            "diagrams/concept-map.mmd": "graph TD; A-->B",
            "ontology.yml": "concepts: []\n",
        })
        self.assertFalse((site / "visuals").exists())
        self.assertFalse((site / "diagrams").exists())
        self.assertFalse((site / "ontology.yml").exists())

    def test_referenced_visual_and_linked_source_are_published(self):
        site = self.build({
            "README.md": "# T\n\nSee the [concept map source](diagrams/concept-map.mmd).\n",
            "lessons/01.md": '# L\n\n<div class="visual-embed" data-src="../visuals/l01-loop.html" data-title="Loop"></div>\n',
            "visuals/l01-loop.html": "<html></html>",
            "visuals/l01-unused.html": "<html></html>",
            "diagrams/concept-map.mmd": "graph TD; A-->B",
        })
        self.assertTrue((site / "visuals" / "l01-loop.html").is_file())
        self.assertFalse((site / "visuals" / "l01-unused.html").exists())
        self.assertTrue((site / "diagrams" / "concept-map.mmd").is_file())

    def test_missing_template_fails_with_clear_message(self):
        css_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, css_dir)
        shutil.copy2(STYLESHEET, css_dir / "styles.css")
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root)
        (root / "README.md").write_text("# T\n", encoding="utf-8")
        shutil.copy2(PUBLISH, root / "publish.py")
        env = {**os.environ, "LESSON_STYLESHEET": str(css_dir / "styles.css")}
        result = subprocess.run([sys.executable, str(root / "publish.py")], env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("lesson-template.html", result.stderr)


if __name__ == "__main__":
    unittest.main()
