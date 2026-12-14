"""Publish the topic's Markdown files as reviewable, dependency-free HTML."""
from __future__ import annotations

import html
import re
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "site"

CSS_REL = Path('tutor') / 'assets' / 'styles.css'
CITE_HREF = "__CITE_HREF__"


def topic_title() -> str:
    """The topic name: the first '# ' heading of the topic README, else the folder name."""
    readme = ROOT / "README.md"
    if readme.is_file():
        in_fence = False
        for line in readme.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                in_fence = not in_fence
            elif not in_fence and line.startswith("# "):
                return line[2:].strip()
    return ROOT.name.replace("-", " ").title()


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


ASSET_CSS = find_stylesheet()

def inline(value: str) -> str:
    value = html.escape(value, quote=False)
    value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
    value = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', value)
    value = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)
    # Numeric citations such as [3] link to the bibliography entry. Inline code and
    # inline/display math are left alone, so `ids = [0]` and \( a_{[1]} \) stay intact.
    parts = re.split(r"(<code>.*?</code>|\\\(.*?\\\)|\\\[.*?\\\])", value)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(?<!\w)\[(\d+)\](?!\()", rf'<a class="cite" href="{CITE_HREF}#ref-\1">[\1]</a>', parts[i])
    return "".join(parts)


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
                out.append("<table><thead><tr>"+"".join(f"<th>{inline(c)}</th>" for c in rows[0])+"</tr></thead><tbody>")
                for row in rows[1:]: out.append("<tr>"+"".join(f"<td>{inline(c)}</td>" for c in row)+"</tr>")
                out.append("</tbody></table>")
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
    flush(); return "\n".join(out)


def rewrite_links(content: str) -> str:
    return re.sub(r'(href=")([^"#]+)\.md(#[^"]*)?"', lambda m: m.group(1)+m.group(2)+".html"+(m.group(3) or "")+'"', content)


def page(title: str, body: str, rel: str) -> str:
    body = rewrite_links(body).replace('href="site/index.html"', 'href="index.html"').replace(CITE_HREF, f'{rel}references/bibliography.html')
    topic = html.escape(topic_title())
    shell = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)} · {topic}</title><link rel="stylesheet" href="{rel}styles.css"></head><body><a class="skip-link" href="#main-content">Skip to main content</a><header class="site-header"><div class="shell"><p class="eyebrow">{topic}</p><nav aria-label="Course navigation"><a href="{rel}index.html">Course contents</a></nav></div></header><main id="main-content" class="shell"><article class="lesson">{body}</article></main><footer class="site-footer"><div class="shell"><p>Markdown is the canonical source. This HTML is a review publication.</p></div></footer>'''
    mermaid_script = """<script type="module">import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs'; mermaid.initialize({startOnLoad:true, securityLevel:'strict', theme:'base', themeVariables:{primaryColor:'#e8f1ff',primaryTextColor:'#172033',primaryBorderColor:'#2457a6',lineColor:'#536078'}});</script>""" if 'class="mermaid"' in body else ''
    mathjax_script = """<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']]},options:{skipHtmlTags:['script','noscript','style','textarea','pre','code']}};</script><script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>""" if ('\\[' in body or '\\(' in body) else ''
    scripts = mermaid_script + mathjax_script + """<script>document.querySelectorAll('[data-copy]').forEach((button)=>button.addEventListener('click',async()=>{const text=document.getElementById(button.dataset.copy).textContent;const status=button.nextElementSibling;try{if(navigator.clipboard&&window.isSecureContext){await navigator.clipboard.writeText(text);}else{const area=document.createElement('textarea');area.value=text;area.style.position='fixed';area.style.opacity='0';document.body.append(area);area.select();document.execCommand('copy');area.remove();}button.textContent='Copied';status.textContent='Copied to clipboard';setTimeout(()=>{button.textContent='Copy';status.textContent='';},1400);}catch(error){status.textContent='Select and copy the code manually.';}}));</script></body></html>"""
    return shell + scripts


def main() -> None:
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copy2(ASSET_CSS, OUT / "styles.css")
    for src in ROOT.rglob("*.md"):
        # reviews/ holds reviewer briefs, reports and scratch work: author-only, not for students.
        if "site" in src.parts or "reviews" in src.relative_to(ROOT).parts: continue
        rel = src.relative_to(ROOT)
        dest = OUT / rel.with_suffix(".html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        depth = len(dest.relative_to(OUT).parts)-1
        prefix = "../" * depth
        dest.write_text(page(src.stem.replace("-", " ").title(), render(src.read_text(encoding="utf-8"), anchor_items=src.name == "bibliography.md"), prefix), encoding="utf-8")
    # README is the canonical course home; expose the conventional index URL too.
    shutil.copy2(OUT / "README.html", OUT / "index.html")
    for src in ROOT.rglob("*.mmd"):
        if "site" in src.parts: continue
        dest=OUT/src.relative_to(ROOT); dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    for src in ROOT.rglob("*.yml"):
        if "site" in src.parts: continue
        dest=OUT/src.relative_to(ROOT); dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    for src in (ROOT / "visuals").glob("*.html"):
        dest=OUT / "visuals" / src.name; dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    # Every image asset (diagram SVGs, charts, local photo copies), keeping subfolders.
    for src in (ROOT / "images").rglob("*"):
        if not src.is_file(): continue
        dest=OUT / src.relative_to(ROOT); dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dest)
    print(f"Published {len(list(OUT.rglob('*.html')))} HTML pages to {OUT}")

if __name__ == "__main__": main()
