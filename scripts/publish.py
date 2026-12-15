"""Publish the topic's Markdown files as reviewable, dependency-free HTML."""
from __future__ import annotations

import html
import re
import json
import os
import shutil
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).parent
OUT = ROOT / "site"

CSS_REL = Path('tutor') / 'assets' / 'styles.css'
CITE_HREF = "__CITE_HREF__"


def topic_title() -> str:
    """The topic name: the first '# ' heading of the topic README, else the folder name."""
    readme = ROOT / "README.md"
    heading = first_h1(readme.read_text(encoding="utf-8")) if readme.is_file() else ""
    return heading or ROOT.name.replace("-", " ").title()


def _active_jas_profile(jas_home: Path) -> str:
    """Active profile name, approximated as JAS_PROFILE > global config > 'default'."""
    name = os.environ.get('JAS_PROFILE', '').strip()
    if not name:
        try:
            cfg = json.loads((jas_home / 'config.json').read_text(encoding='utf-8'))
            value = cfg.get('profile') if isinstance(cfg, dict) else None
            name = value.strip() if isinstance(value, str) else ''
        except (OSError, ValueError):
            name = ''
    return name or 'default'


def _jas_profile_skill_dirs() -> list[Path]:
    """Skills folders of the active Jas profile, then of the profiles it extends."""
    jas_home = Path(os.environ.get('JAS_HOME') or Path.home() / '.jas').expanduser()
    dirs: list[Path] = []
    name = _active_jas_profile(jas_home)
    seen: set[str] = set()
    while name and name not in seen and len(seen) < 3:  # Jas allows chains of at most 3
        seen.add(name)
        profile = jas_home / 'profiles' / name
        dirs.append(profile / 'skills')
        parent = ''
        try:
            for line in (profile / 'profile.yaml').read_text(encoding='utf-8').splitlines():
                key, sep, value = line.partition(':')
                if sep and key.strip() == 'extends':
                    parent = value.split('#', 1)[0].strip().strip('\'\"')
        except OSError:
            pass
        name = parent
    return dirs


def find_stylesheet(argv: list[str] | None = None) -> Path:
    """Locate the tutor stylesheet, wherever the publisher and skills live.

    Order: --stylesheet PATH, LESSON_STYLESHEET, a stylesheet bundled next to
    this script, the skills/ (or .agents/skills/) folder of this script's
    folder or any folder above it, then the active Jas profile's skills
    folder (JAS_HOME or ~/.jas; JAS_PROFILE or the configured profile).
    """
    argv = sys.argv[1:] if argv is None else argv
    override = ''
    for i, arg in enumerate(argv):
        if arg == '--stylesheet' and i + 1 < len(argv):
            override = argv[i + 1]
        elif arg.startswith('--stylesheet='):
            override = arg.split('=', 1)[1]
    override = override or os.environ.get('LESSON_STYLESHEET', '').strip()
    if override:
        path = Path(override).expanduser()
        if path.is_dir():
            path = path / CSS_REL
        if path.is_file():
            return path
        raise SystemExit(f'Stylesheet override not found: {path}')

    here = Path(__file__).resolve().parent
    candidates = [here / 'styles.css', here / 'assets' / 'styles.css']
    for base in (here, *here.parents):
        candidates.append(base / 'skills' / CSS_REL)
        candidates.append(base / '.agents' / 'skills' / CSS_REL)
    candidates += [d / CSS_REL for d in _jas_profile_skill_dirs()]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    tried = '\n  '.join(str(c) for c in candidates)
    raise SystemExit(
        'Could not find the tutor stylesheet (skills/tutor/assets/styles.css). '
        'Pass --stylesheet PATH or set LESSON_STYLESHEET. Tried:\n  ' + tried
    )


def find_template(stylesheet: Path) -> Path:
    """The page shell lives next to the stylesheet it was designed for."""
    template = stylesheet.parent / 'lesson-template.html'
    if not template.is_file():
        raise SystemExit(
            f'Could not find lesson-template.html next to {stylesheet}. '
            'Keep the tutor assets folder together (styles.css and lesson-template.html).'
        )
    return template


def inline(value: str) -> str:
    value = html.escape(value, quote=False)
    # Set inline code and inline/display math aside, so `images/*.svg`, `ids = [0]` and
    # \( a_{[1]} \) stay intact while links and emphasis can still wrap them.
    protected: list[str] = []
    def protect(match: re.Match[str]) -> str:
        protected.append(f"<code>{match.group(1)}</code>" if match.group(1) else match.group(0))
        return f"\x00{len(protected) - 1}\x00"
    value = re.sub(r"`([^`]+)`|\\\(.*?\\\)|\\\[.*?\\\]", protect, value)
    value = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', value)
    value = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)
    # Numeric citations such as [3] link to the bibliography entry.
    value = re.sub(r"(?<!\w)\[(\d+)\](?!\()", rf'<a class="cite" href="{CITE_HREF}#ref-\1">[\1]</a>', value)
    return re.sub(r"\x00(\d+)\x00", lambda m: protected[int(m.group(1))], value)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", text.lower()).strip().replace(" ", "-")


def highlight_code(source: str, language: str) -> str:
    """Apply small, dependency-free syntax coloring while preserving textContent."""
    language = language.lower().split("-", 1)[0]
    if language not in {"python", "py", "bash", "sh", "shell", "javascript", "js", "json"}:
        return html.escape(source)
    token_pattern = re.compile(
        r"(?P<comment>#[^\n]*|//[^\n]*)"
        r'''|(?P<string>'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*")'''
        r"|(?P<number>\b(?:0x[\da-fA-F]+|\d+(?:\.\d+)?)\b)"
        r"|(?P<keyword>\b(?:and|as|assert|async|await|break|case|class|const|continue|def|del|elif|else|export|False|finally|for|from|function|if|import|in|is|let|None|not|null|or|pass|print|raise|return|True|try|var|while|with|yield)\b)"
        r"|(?P<function>\b[A-Za-z_][A-Za-z0-9_]*(?=\s*\())"
    )
    parts: list[str] = []
    end = 0
    classes = {"comment": "token-comment", "string": "token-string", "number": "token-number", "keyword": "token-keyword", "function": "token-function"}
    for match in token_pattern.finditer(source):
        parts.append(html.escape(source[end:match.start()]))
        parts.append(f'<span class="{classes[match.lastgroup]}">{html.escape(match.group())}</span>')
        end = match.end()
    parts.append(html.escape(source[end:]))
    return "".join(parts)


def render(md: str, anchor_items: bool = False) -> str:
    """Render Markdown to HTML. With anchor_items, numbered list items get id="ref-<number>"
    so citations such as [3] can link to the exact bibliography entry."""
    return "\n".join(render_blocks(md, anchor_items))


def read_include(raw_code: str) -> str | None:
    """A fence whose only line is --8<-- "path" shows that topic file, so lesson code stays runnable."""
    include = re.fullmatch(r'--8<--\s*"(.+)"', raw_code.strip())
    if not include:
        return None
    path = ROOT / include.group(1)
    if not path.is_file():
        raise SystemExit(f'Code include not found: {include.group(1)} (resolved to {path})')
    return path.read_text(encoding="utf-8").rstrip("\n")


def render_blocks(md: str, anchor_items: bool = False) -> list[str]:
    """Render Markdown to a list of top-level HTML blocks."""
    lines = md.replace("\r\n", "\n").splitlines()
    out: list[str] = []
    used_ids: set[str] = set()
    code_number = 0
    i = 0
    paragraph: list[str] = []
    def flush() -> None:
        if paragraph:
            out.append(f"<p>{inline(' '.join(x.strip() for x in paragraph))}</p>")
            paragraph.clear()
    while i < len(lines):
        line = lines[i]
        visual = re.fullmatch(r'<div class="visual-embed" data-src="([^"]+)" data-title="([^"]+)"></div>', line.strip())
        image = re.fullmatch(r'<div class="visual-image" data-src="([^"]+)" data-alt="([^"]+)"(?: data-caption="([^"]+)")?></div>', line.strip())
        raw_anchor = re.fullmatch(r'<a id="[^"]+"></a>', line.strip())
        if raw_anchor:
            flush(); out.append(line.strip()); i += 1; continue
        if line.strip() == '<details>' or line.strip().startswith('<details '):
            flush(); raw = [line.strip()]; i += 1
            while i < len(lines):
                raw.append(lines[i].strip());
                closing = lines[i].strip() == '</details>'
                i += 1
                if closing: break
            out.append(''.join(raw)); continue
        if visual:
            src, title = visual.groups()
            out.append(f'<figure class="embedded-visual"><iframe src="{html.escape(src, quote=True)}" title="{html.escape(title, quote=True)}" loading="lazy"></iframe><figcaption>{html.escape(title)}. If the visual frame is unavailable, use the text alternative above.</figcaption></figure>')
            i += 1
            continue
        if line.strip() == r"\[":
            flush(); math_lines = []; i += 1
            while i < len(lines) and lines[i].strip() != r"\]":
                math_lines.append(lines[i]); i += 1
            if i < len(lines): i += 1
            formula = "\\[\n" + "\n".join(math_lines) + "\n\\]"
            out.append(f'<div class="math-display">{html.escape(formula)}</div>')
            continue
        if image:
            src, alt, caption = image.groups()
            # External images carry their own caption with the credit and license.
            caption_html = inline(html.unescape(caption)) if caption else 'Self-authored static SVG diagram. The complete explanation and text alternative are provided in the lesson.'
            out.append(f'<figure class="embedded-visual static-visual"><img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}" loading="lazy"><figcaption>{caption_html}</figcaption></figure>')
            i += 1
            continue
        if line.startswith("```"):
            flush(); language = line[3:].strip(); body=[]; i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i]); i += 1
            i += 1
            raw_code = "\n".join(body)
            included = read_include(raw_code)
            raw_code = raw_code if included is None else included
            code = highlight_code(raw_code, language)
            if language == "mermaid":
                out.append(f'<figure class="diagram"><div class="mermaid" role="img" aria-label="Self-authored diagram; a text alternative follows">{code}</div><details class="diagram-source"><summary>View diagram source</summary><pre><code>{code}</code></pre></details><figcaption>Self-authored Mermaid diagram. If JavaScript or the Mermaid CDN is unavailable, use the source and the text explanation in the lesson.</figcaption></figure>')
            else:
                code_number += 1
                label = html.escape(language or "text")
                code_id = f"code-{code_number}"
                out.append(f'<div class="code-card"><div class="code-card-header"><span class="code-language">{label}</span><button type="button" class="copy-button" data-copy="{code_id}">Copy</button><span class="copy-status" aria-live="polite"></span></div><pre><code id="{code_id}" class="language-{label}">{code}</code></pre></div>')
            continue
        if re.match(r"^#{1,6} ", line):
            flush(); m=re.match(r"^(#+) (.*)$", line); level=len(m.group(1)); text=m.group(2)
            out.append(f'<h{level} id="{slug(text)}">{inline(text)}</h{level}>'); i += 1; continue
        if line.startswith("> "):
            flush(); quote=[]
            while i<len(lines) and lines[i].startswith("> "):
                quote.append(lines[i][2:]); i+=1
            out.append(f'<blockquote><p>{inline(" ".join(quote))}</p></blockquote>'); continue
        if line.startswith("|") and i+1<len(lines) and lines[i+1].startswith("|"):
            flush(); rows=[]
            while i<len(lines) and lines[i].startswith("|"):
                cells=[c.strip() for c in lines[i].strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells): rows.append(cells)
                i+=1
            if rows:
                # A wide table scrolls inside its own box instead of widening the page;
                # tabindex lets keyboard users scroll it too.
                out.append('<div class="table-scroll" role="region" tabindex="0" aria-label="Table (scrolls sideways)">'
                           "<table><thead><tr>"+"".join(f"<th>{inline(c)}</th>" for c in rows[0])+"</tr></thead><tbody>")
                for row in rows[1:]: out.append("<tr>"+"".join(f"<td>{inline(c)}</td>" for c in row)+"</tr>")
                out.append("</tbody></table></div>")
            continue
        m=re.match(r"^([-*]) (.+)$", line)
        if m:
            flush(); items=[]
            while i<len(lines):
                x=re.match(r"^[-*] (.+)$", lines[i])
                if not x: break
                items.append(f"<li>{inline(x.group(1))}</li>"); i+=1
            out.append("<ul>"+"".join(items)+"</ul>"); continue
        m=re.match(r"^(\d+)\. (.+)$", line)
        if m:
            flush(); items=[]; first = int(m.group(1))
            while i<len(lines):
                x=re.match(r"^(\d+)\. (.+)$", lines[i])
                if not x: break
                number = int(x.group(1))
                item = [f"<p>{inline(x.group(2))}</p>"]; i += 1
                # Preserve a fenced block indented under a list item. Without
                # this, Markdown examples inside activities become literal text.
                while i < len(lines) and (not lines[i].strip() or lines[i].startswith("   ")):
                    nested = lines[i]
                    if nested.startswith("   ```"):
                        language = nested[6:].strip(); body = []; i += 1
                        while i < len(lines) and not lines[i].startswith("   ```"):
                            body.append(lines[i][3:] if lines[i].startswith("   ") else lines[i]); i += 1
                        if i < len(lines): i += 1
                        item.append(f'<pre><code class="language-{html.escape(language or "text", quote=True)}">{html.escape(chr(10).join(body))}</code></pre>')
                    elif nested.strip():
                        item.append(f"<p>{inline(nested.strip())}</p>"); i += 1
                    else:
                        i += 1
                # One anchor per number: a second list that restarts at 1 must not duplicate ids.
                item_id = ""
                if anchor_items and f"ref-{number}" not in used_ids:
                    used_ids.add(f"ref-{number}")
                    item_id = f' id="ref-{number}"'
                items.append(f"<li{item_id}>"+"".join(item)+"</li>")
            # Keep the source numbering: a list that starts at 18 must not render as 1.
            start = f' start="{first}"' if first != 1 else ""
            out.append(f"<ol{start}>"+"".join(items)+"</ol>"); continue
        if not line.strip(): flush(); i+=1; continue
        if re.fullmatch(r"---+", line): flush(); out.append("<hr>"); i+=1; continue
        paragraph.append(line); i+=1
    flush(); return out


def rewrite_links(content: str) -> str:
    return re.sub(r'(href=")([^"#]+)\.md(#[^"]*)?"', lambda m: m.group(1)+m.group(2)+".html"+(m.group(3) or "")+'"', content)


SECTION_CLASSES = (
    (("by the end", "learning objectives"), "learning-card"),
    (("checkpoint",), "callout"),
    (("worked example",), "example"),
    (("exercise", "practical activity", "try it yourself"), "exercise"),
)
HEADING = re.compile(r'<h([1-6]) id="([^"]*)">(.*)</h\1>', re.S)
LESSON_H1 = re.compile(r'<h1 id="([^"]*)">Lesson (\d+)\s*[—–-]+\s*(.*)</h1>', re.S)
TAKEAWAY_HTML = re.compile(r'<blockquote><p><strong>One-sentence takeaway:</strong>\s*(.*)</p></blockquote>', re.S)


def plain(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def section_class(heading_html: str) -> str:
    text = plain(heading_html).lower()
    for prefixes, css_class in SECTION_CLASSES:
        if text.startswith(prefixes):
            return css_class
    return ""


def lesson_header(blocks: list[str]) -> list[str]:
    """Turn "# Lesson 01 — Title" and its takeaway quote into the template's lesson header."""
    match = LESSON_H1.fullmatch(blocks[0]) if blocks else None
    if not match:
        return blocks
    anchor, number, title = match.groups()
    header = f'<header class="lesson-header"><p class="lesson-number">Lesson {number}</p><h1 id="{anchor}">{title}</h1>'
    rest = blocks[1:]
    takeaway = TAKEAWAY_HTML.fullmatch(rest[0]) if rest else None
    if takeaway:
        header += f'<p class="lede">{takeaway.group(1)}</p>'
        rest = rest[1:]
    return [header + "</header>", *rest]


def structure(blocks: list[str]) -> list[str]:
    """Group rendered blocks into the stylesheet's components: one <section> per h2,
    teaching sections get a component class, and "### Analogy" becomes an aside."""
    out: list[str] = []
    in_section = in_aside = False
    for block in lesson_header(blocks):
        heading = HEADING.fullmatch(block)
        level = int(heading.group(1)) if heading else 0
        if in_aside and 0 < level <= 3:
            out.append("</aside>"); in_aside = False
        if in_section and 0 < level <= 2:
            out.append("</section>"); in_section = False
        if level == 2:
            css_class = section_class(heading.group(3))
            class_attr = f' class="{css_class}"' if css_class else ""
            out.append(f'<section{class_attr} aria-labelledby="{heading.group(2)}">{block}'); in_section = True
        elif level == 3 and plain(heading.group(3)).lower().startswith("analogy"):
            out.append(f'<aside class="analogy" role="note" aria-labelledby="{heading.group(2)}">{block}'); in_aside = True
        else:
            out.append(block)
    if in_aside: out.append("</aside>")
    if in_section: out.append("</section>")
    return out


class PageInfo(NamedTuple):
    number: str
    title: str
    description: str


def first_h1(md: str) -> str:
    """The first '# ' heading outside code fences, or ''."""
    in_fence = False
    for line in md.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("# "):
            return line[2:].strip()
    return ""


def page_info(src: Path, md: str) -> PageInfo:
    heading = plain(inline(first_h1(md)))
    lesson = re.fullmatch(r"Lesson (\d+)\s*[—–-]+\s*(.*)", heading)
    number, title = lesson.groups() if lesson else ("", heading or src.stem.replace("-", " ").title())
    takeaway = re.search(r"^> \*\*One-sentence takeaway:\*\*\s*(.*(?:\n> .*)*)", md, re.M)
    description = plain(inline(takeaway.group(1).replace("\n> ", " "))) if takeaway else ""
    return PageInfo(number, title, description)


def lesson_label(info: PageInfo) -> str:
    return html.escape(f"Lesson {info.number}: {info.title}" if info.number else info.title)


def lesson_nav(lessons: list[tuple[Path, PageInfo]], src: Path, rel: str) -> tuple[str, str]:
    """Header links and the bottom pager. Only pages in lessons/ get Previous / Next."""
    contents = f'<a href="{rel}index.html">Course contents</a>'
    paths = [path for path, _ in lessons]
    if src not in paths:
        return contents, ""
    i = paths.index(src)
    prev = lessons[i - 1] if i > 0 else None
    nxt = lessons[i + 1] if i + 1 < len(lessons) else None
    prev_href = f'<a href="{prev[0].stem}.html" rel="prev">' if prev else ""
    next_href = f'<a href="{nxt[0].stem}.html" rel="next">' if nxt else ""
    header = "".join((
        f"{prev_href}← Previous</a>" if prev else "<span></span>",
        contents,
        f"{next_href}Next →</a>" if nxt else "<span></span>",
    ))
    pager = "".join((
        f'{prev_href}<span>← Previous</span>{lesson_label(prev[1])}</a>' if prev else "<span></span>",
        f'{next_href}<span>Next →</span>{lesson_label(nxt[1])}</a>' if nxt else "<span></span>",
    ))
    return header, f'<nav class="pager" aria-label="Previous and next lesson">{pager}</nav>'


def page_scripts(body: str) -> str:
    mermaid_script = """<script type="module">import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11.17.2/dist/mermaid.esm.min.mjs'; mermaid.initialize({startOnLoad:true, securityLevel:'strict', theme:'base', themeVariables:{primaryColor:'#e8f1ff',primaryTextColor:'#172033',primaryBorderColor:'#2457a6',lineColor:'#536078'}});</script>""" if 'class="mermaid"' in body else ''
    mathjax_script = """<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};</script><script async src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>""" if ('\\[' in body or '\\(' in body) else ''
    return mermaid_script + mathjax_script


def fill(template: str, values: dict[str, str]) -> str:
    """Replace {{NAME}} placeholders in one pass, so inserted content is never re-scanned."""
    def value(match: re.Match[str]) -> str:
        if match.group(1) not in values:
            raise SystemExit(f"lesson-template.html uses an unknown placeholder: {match.group(0)}")
        return values[match.group(1)]
    return re.sub(r"\{\{([A-Z_]+)\}\}", value, template)


def page(template: str, info: PageInfo, body: str, rel: str, nav: tuple[str, str]) -> str:
    body = rewrite_links(body).replace('href="site/index.html"', 'href="index.html"').replace(CITE_HREF, f'{rel}references/bibliography.html')
    topic = topic_title()
    return fill(template, {
        "PAGE_TITLE": html.escape(info.title),
        "TOPIC_TITLE": html.escape(topic),
        "DESCRIPTION": html.escape(info.description or topic, quote=True),
        "ROOT": rel,
        "HEADER_NAV": nav[0],
        "CONTENT": body,
        "PAGER": nav[1],
        "SCRIPTS": page_scripts(body),
    })


LOCAL_REFERENCE = re.compile(r'(?:src|href)="([^"#?:]+)')


def referenced_files(site: Path) -> set[Path]:
    """Local files that published pages link to or embed, relative to the site root."""
    root = site.resolve()
    found: set[Path] = set()
    for page_path in site.rglob("*.html"):
        for target in LOCAL_REFERENCE.findall(page_path.read_text(encoding="utf-8")):
            resolved = (page_path.parent / target).resolve()
            if resolved.is_relative_to(root):
                found.add(resolved.relative_to(root))
    return found


def for_students(rel: Path) -> bool:
    """Topic files that may reach the student site. reviews/ holds reviewer briefs, reports
    and scratch work; dot-folders hold agent and tool state (.agents/skills, .jas, .git)."""
    return "site" not in rel.parts and "reviews" not in rel.parts and not any(part.startswith(".") for part in rel.parts)


def main() -> None:
    stylesheet = find_stylesheet()
    template = find_template(stylesheet).read_text(encoding="utf-8")
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copy2(stylesheet, OUT / "styles.css")
    lessons = [(src, page_info(src, src.read_text(encoding="utf-8"))) for src in sorted((ROOT / "lessons").glob("*.md"))]
    for src in ROOT.rglob("*.md"):
        rel = src.relative_to(ROOT)
        if not for_students(rel): continue
        dest = OUT / rel.with_suffix(".html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        depth = len(dest.relative_to(OUT).parts)-1
        prefix = "../" * depth
        md = src.read_text(encoding="utf-8")
        body = "\n".join(structure(render_blocks(md, anchor_items=src.name == "bibliography.md")))
        dest.write_text(page(template, page_info(src, md), body, prefix, lesson_nav(lessons, src, prefix)), encoding="utf-8")
    # README is the canonical course home; expose the conventional index URL too.
    shutil.copy2(OUT / "README.html", OUT / "index.html")
    # Author sources (diagram-design HTML, Mermaid drafts, ontology) ship only when a page uses them.
    referenced = referenced_files(OUT)
    sources = [*(ROOT / "visuals").glob("*.html"), *ROOT.rglob("*.mmd"), *ROOT.rglob("*.yml")]
    for src in sources:
        rel = src.relative_to(ROOT)
        if not for_students(rel) or rel not in referenced: continue
        dest=OUT / rel; dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    # Every image asset (diagram SVGs, charts, local photo copies), keeping subfolders.
    for src in (ROOT / "images").rglob("*"):
        if not src.is_file(): continue
        dest=OUT / src.relative_to(ROOT); dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    print(f"Published {len(list(OUT.rglob('*.html')))} HTML pages to {OUT}")

if __name__ == "__main__": main()
