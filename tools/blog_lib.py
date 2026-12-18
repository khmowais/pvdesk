"""Blog content loader and lightweight Markdown renderer for PVDesk.

Posts live in ``tools/blog/*.md`` as trusted repository content. Each file
starts with a small ``---`` front-matter block followed by Markdown using a
restricted syntax::

    ## Section heading
    ### Sub-heading
    - bullet item
    1. numbered item
    | table | columns |
    | --- | --- |
    :::tip Title
    Callout content.
    :::
    :::formula
    E = P x h x PR
    :::

Inline formatting supports ``**bold**``, ``*italic*``, ```code``` and
``[label](url)``. Raw HTML is escaped, so write symbols such as degree signs,
multiplication signs and superscripts directly as UTF-8 characters.
"""
from __future__ import annotations

import html
import re
import unicodedata
from pathlib import Path

BLOG_DIR = Path(__file__).resolve().parent / "blog"

CATEGORIES = [
    ("design", "Design & Sizing"),
    ("structures", "Structures & Mounting"),
    ("batteries", "Batteries & Storage"),
    ("cables", "Cables & Protection"),
    ("planning", "System Planning"),
    ("basics", "Solar Basics"),
    ("maintenance", "Maintenance & Troubleshooting"),
]
CATEGORY_SLUG = {label: slug for slug, label in CATEGORIES}
CATEGORY_LABEL = {slug: label for slug, label in CATEGORIES}

_IMAGE_SIZE_CACHE: dict[str, tuple[int, int] | None] = {}


def image_dimensions(src: str) -> tuple[int, int] | None:
    """Read intrinsic pixel size for local PNG assets (used for img width/height)."""
    if src in _IMAGE_SIZE_CACHE:
        return _IMAGE_SIZE_CACHE[src]
    proj_root = BLOG_DIR.parent.parent
    path = (proj_root / src.lstrip("/")).resolve()
    size: tuple[int, int] | None = None
    try:
        data = path.read_bytes()[:24]
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            width = int.from_bytes(data[16:20], "big")
            height = int.from_bytes(data[20:24], "big")
            if width and height:
                size = (width, height)
    except OSError:
        size = None
    _IMAGE_SIZE_CACHE[src] = size
    return size


REQUIRED_FIELDS = (
    "title",
    "description",
    "keywords",
    "category",
    "image",
    "image_alt",
    "read_time",
    "quick_answer",
)


def slugify(text: str) -> str:
    """Turn heading text into a stable lower-case anchor id."""
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii").lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "section"


def parse_front_matter(path: Path) -> tuple[dict, str]:
    """Split a post into its metadata dictionary and Markdown body."""
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not raw.startswith("---\n"):
        raise ValueError(f"{path.name}: missing front matter")
    end = raw.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path.name}: unterminated front matter")
    meta_lines = raw[4:end].splitlines()
    body = raw[end + 5:].lstrip("\n")
    meta: dict[str, str] = {}
    for line in meta_lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{path.name}: bad front matter line: {line!r}")
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value)>= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip()] = value
    return meta, body


def load_posts() -> list[dict]:
    """Load, validate and sort all blog posts from tools/blog/*.md."""
    posts: list[dict] = []
    for path in sorted(BLOG_DIR.glob("*.md")):
        meta, body = parse_front_matter(path)
        missing = [field for field in REQUIRED_FIELDS if not meta.get(field)]
        if missing:
            raise ValueError(f"{path.name}: missing fields {', '.join(missing)}")
        if meta["category"] not in CATEGORY_SLUG:
            raise ValueError(f"{path.name}: unknown category {meta['category']!r}")
        meta["slug"] = path.stem
        meta["body"] = body
        meta["file"] = path.name
        try:
            meta["order"] = int(meta.get("order", "999"))
        except ValueError as exc:
            raise ValueError(f"{path.name}: order must be an integer") from exc
        try:
            meta["read_time"] = int(meta["read_time"])
        except ValueError as exc:
            raise ValueError(f"{path.name}: read_time must be an integer") from exc
        meta["category_slug"] = CATEGORY_SLUG[meta["category"]]
        meta["category_label"] = CATEGORY_LABEL[meta["category_slug"]]
        meta.setdefault("published", "2026-12-16")
        meta.setdefault("image_caption", "")
        posts.append(meta)
    posts.sort(key=lambda post: (post["order"], post["title"]))
    return posts


# ---------------------------------------------------------------------------
# Inline and block rendering


def _escape(text: str) -> str:
    return html.escape(text, quote=False)


def render_inline(text: str) -> str:
    """Render the small inline Markdown subset used by PVDesk posts."""
    code_spans: list[str] = []

    def stash_code(match: re.Match) -> str:
        code_spans.append(match.group(1))
        return f"\x00CODE{len(code_spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    escaped = _escape(text)

    def link(match: re.Match) -> str:
        label, url = match.group(1), match.group(2)
        safe = url.startswith(("http://", "https://", "mailto:", "#", "/")) or bool(
            re.match(r"^[a-zA-Z0-9._-]+\.html(#[\w-]+)?$", url)
        )
        if not safe:
            return match.group(0)
        external = url.startswith(("http://", "https://"))
        extra = ' target="_blank" rel="noopener"' if external else ""
        return f'<a href="{url}"{extra}>{label}</a>'

    escaped = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", escaped)
    for index, code in enumerate(code_spans):
        escaped = escaped.replace(f"\x00CODE{index}\x00", f"<code>{_escape(code)}</code>")
    return escaped


def strip_tags(value: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value)).strip()


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def parse_blocks(markdown: str) -> list[dict]:
    """Tokenise trusted post Markdown into a small block list."""
    lines = markdown.replace("\r\n", "\n").split("\n")
    blocks: list[dict] = []
    index = 0
    count = len(lines)
    while index < count:
        line = lines[index]
        stripped = line.strip()
        if not stripped:
            index += 1
            continue

        figure = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$', stripped)
        if figure:
            blocks.append(
                {
                    "type": "figure",
                    "alt": figure.group(1),
                    "src": figure.group(2),
                    "caption": figure.group(3) or "",
                }
            )
            index += 1
            continue

        heading = re.match(r"^(#{2,3})\s+(.+?)\s*#*$", stripped)
        if heading:
            blocks.append(
                {"type": "heading", "level": len(heading.group(1)), "text": heading.group(2)}
            )
            index += 1
            continue

        container = re.match(r"^:::\s*([a-z]+)(?:\s+(.+))?$", stripped)
        if container:
            kind = container.group(1).lower()
            title = (container.group(2) or "").strip()
            if kind not in {"tip", "warning", "note", "formula"}:
                raise ValueError(f"unknown container type {kind!r}")
            inner: list[str] = []
            index += 1
            while index < count and lines[index].strip() != ":::":
                inner.append(lines[index])
                index += 1
            if index>= count:
                raise ValueError(f"unterminated ::: {kind} block")
            index += 1
            blocks.append({"type": kind, "title": title, "inner": inner})
            continue

        if stripped.startswith("|") and index + 1 < count:
            separator = lines[index + 1].strip()
            if re.match(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?$", separator):
                headers = _split_table_row(stripped)
                rows: list[list[str]] = []
                index += 2
                while index < count and lines[index].strip().startswith("|"):
                    rows.append(_split_table_row(lines[index]))
                    index += 1
                blocks.append({"type": "table", "headers": headers, "rows": rows})
                continue

        list_match = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if list_match or stripped.startswith("- "):
            ordered = bool(list_match)
            items: list[str] = []
            while index < count:
                current = lines[index].strip()
                marker = re.match(r"^(\d+)\.\s+(.*)$", current) if ordered else None
                if ordered and marker:
                    items.append(marker.group(2))
                elif not ordered and current.startswith("- "):
                    items.append(current[2:].strip())
                elif current and items and not re.match(r"^(#{2,3}\s|:::|>|\||!\[)", current):
                    items[-1] += " " + current
                else:
                    break
                index += 1
            blocks.append({"type": "list", "ordered": ordered, "items": items})
            continue

        paragraph = [stripped]
        index += 1
        while index < count:
            nxt = lines[index].strip()
            if (
                not nxt
                or re.match(r"^(#{2,3}\s|:::|>|\||- |\d+\.\s|!\[)", nxt)
            ):
                break
            paragraph.append(nxt)
            index += 1
        blocks.append({"type": "para", "text": " ".join(paragraph)})
    return blocks


class _HeadingIds:
    def __init__(self) -> None:
        self.seen: dict[str, int] = {}

    def make(self, text: str) -> str:
        base = slugify(text)
        self.seen[base] = self.seen.get(base, 0) + 1
        if self.seen[base] == 1:
            return base
        return f"{base}-{self.seen[base]}"


def render_blocks(blocks: list[dict], ids: _HeadingIds | None = None) -> str:
    """Render parsed blocks to HTML (used for both posts and callout inners)."""
    ids = ids or _HeadingIds()
    parts: list[str] = []
    for block in blocks:
        kind = block["type"]
        if kind == "heading":
            level = block["level"]
            heading_id = ids.make(block["text"])
            parts.append(
                f'<h{level} id="{heading_id}">{render_inline(block["text"])}</h{level}>'
            )
        elif kind == "para":
            parts.append(f"<p>{render_inline(block['text'])}</p>")
        elif kind == "list":
            tag = "ol" if block["ordered"] else "ul"
            items = "".join(f"<li>{render_inline(item)}</li>" for item in block["items"])
            parts.append(f"<{tag}>{items}</{tag}>")
        elif kind == "table":
            head = "".join(f"<th>{render_inline(cell)}</th>" for cell in block["headers"])
            body_rows = []
            for row in block["rows"]:
                cells = "".join(f"<td>{render_inline(cell)}</td>" for cell in row)
                body_rows.append(f"<tr>{cells}</tr>")
            parts.append(
                f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(body_rows)}</tbody></table>"
            )
        elif kind == "figure":
            dims = image_dimensions(block["src"])
            dim_attr = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
            caption = (
                f"<figcaption>{render_inline(block['caption'])}</figcaption>"
                if block["caption"]
                else ""
            )
            parts.append(
                f'<figure class="article-figure">'
                f'<img src="{html.escape(block["src"], quote=True)}" alt="{html.escape(block["alt"], quote=True)}" '
                f'loading="lazy" decoding="async"{dim_attr}>{caption}</figure>'
            )
        elif kind == "formula":
            content = "<br>".join(_escape(line.strip()) for line in block["inner"] if line.strip())
            parts.append(f'<div class="formula-box">{content}</div>')
        elif kind in {"tip", "warning", "note"}:
            inner_blocks = parse_blocks("\n".join(block["inner"]))
            inner_html = render_blocks(inner_blocks)
            title_html = ""
            if block["title"]:
                title_html = f'<strong class="callout-title">{render_inline(block["title"])}</strong>'
            css = {"tip": "callout callout-tip", "warning": "callout callout-warning", "note": "callout"}[kind]
            parts.append(f'<div class="{css}">{title_html}{inner_html}</div>')
    return "\n".join(parts)


def render_post_body(markdown: str) -> tuple[str, list[tuple[str, str]], list[tuple[str, str]]]:
    """Return article HTML, table of contents and FAQ pairs."""
    blocks = parse_blocks(markdown)
    ids = _HeadingIds()
    toc: list[tuple[str, str]] = []
    faq: list[tuple[str, str]] = []

    # Assign heading ids in document order and capture h2 TOC entries.
    html_parts: list[str] = []
    in_faq = False
    current_question: str | None = None
    current_answer: list[str] = []

    def flush_answer() -> None:
        nonlocal current_question, current_answer
        if current_question and current_answer:
            answer = strip_tags(" ".join(current_answer))
            if answer:
                faq.append((current_question, answer))
        current_question = None
        current_answer = []

    for block in blocks:
        kind = block["type"]
        if kind == "heading":
            heading_id = ids.make(block["text"])
            level = block["level"]
            if level == 2:
                flush_answer()
                in_faq = bool(re.search(r"frequently asked|\bfaq\b", block["text"], re.I))
                if not in_faq:
                    toc.append((heading_id, strip_tags(render_inline(block["text"]))))
            elif level == 3 and in_faq:
                flush_answer()
                current_question = strip_tags(render_inline(block["text"]))
            html_parts.append(
                f'<h{level} id="{heading_id}">{render_inline(block["text"])}</h{level}>'
            )
        else:
            rendered = render_blocks([block], ids)
            html_parts.append(rendered)
            if in_faq and current_question and kind in {"para", "list", "table", "tip", "warning", "note"}:
                current_answer.append(rendered)
    flush_answer()
    return "\n".join(html_parts), toc, faq


# ---------------------------------------------------------------------------
# Shared card / index helpers


def card_html(post: dict) -> str:
    search_text = " ".join(
        [post["title"], post["description"], post["category_label"], post["keywords"]]
    ).lower()
    return f"""                <div class="col-lg-4 col-md-6 blog-item" data-category="{post['category_slug']}" data-search="{html.escape(search_text, quote=True)}">
                    <article class="guide-card">
                        <a href="{post['slug']}.html" class="guide-card-media">
                            <img src="{post['image']}" alt="{html.escape(post['image_alt'], quote=True)}" loading="lazy" decoding="async" width="600" height="400">
                        </a>
                        <div class="guide-card-body">
                            <h3><a href="{post['slug']}.html">{html.escape(post['title'])}</a></h3>
                            <p>{html.escape(post['description'])}</p>
                            <div class="blog-card-foot">
                                <span class="blog-read-time">{html.escape(post['category_label'])} / {post['read_time']} min read</span>
                                <a class="guide-more" href="{post['slug']}.html">Read article<i class="fas fa-arrow-right" aria-hidden="true"></i></a>
                            </div>
                        </div>
                    </article>
                </div>"""


def filters_html(posts: list[dict]) -> str:
    counts: dict[str, int] = {}
    for post in posts:
        counts[post["category_slug"]] = counts.get(post["category_slug"], 0) + 1
    buttons = [
        f'<button type="button" class="blog-filter-btn active" data-filter="all" aria-pressed="true">All <span>{len(posts)}</span></button>'
    ]
    for slug, label in CATEGORIES:
        if counts.get(slug):
            buttons.append(
                f'<button type="button" class="blog-filter-btn" data-filter="{slug}" aria-pressed="false">{label} <span>{counts[slug]}</span></button>'
            )
    return "\n                        ".join(buttons)


def expand_index_fragment(fragment: str, posts: list[dict]) -> str:
    cards = "\n".join(card_html(post) for post in posts)
    return (
        fragment.replace("<!--BLOG_FILTERS-->", filters_html(posts))
        .replace("<!--BLOG_CARDS-->", cards)
        .replace("<!--BLOG_COUNT-->", str(len(posts)))
    )


HOME_FEATURED = (
    "how-a-solar-system-works",
    "solar-panel-ratings-explained",
    "solar-mounting-structures-types-installation",
)


def note_html(post: dict) -> str:
    """Editorial article teaser used on the homepage and related-reading bands."""
    return f"""                <a class="home-note" href="{post['slug']}.html">
                    <h3>{html.escape(post['title'])}</h3>
                    <p>{html.escape(post['description'])}</p>
                    <span class="home-note-foot">
                        <span class="home-note-meta">{html.escape(post['category_label'])} / {post['read_time']} min read</span>
                        <span class="home-note-more">Read article<i class="fas fa-arrow-right" aria-hidden="true"></i></span>
                    </span>
                </a>"""


def expand_home_fragment(fragment: str, posts: list[dict]) -> str:
    """Fill the homepage blog teaser with three cross-category articles."""
    by_slug = {post["slug"]: post for post in posts}
    selected = [by_slug[slug] for slug in HOME_FEATURED if slug in by_slug]
    if len(selected) < 3:
        extras = [post for post in posts if post not in selected]
        selected = (selected + extras)[:3]
    notes = "\n".join(note_html(post) for post in selected)
    return (
        fragment.replace("<!--HOME_BLOG_NOTES-->", notes)
        .replace("<!--BLOG_COUNT-->", str(len(posts)))
    )
