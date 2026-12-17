#!/usr/bin/env python3
"""Static HTML generator and publisher for Kodu Radar reports on hugopedro.tech/radar/."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
DEFAULT_REPORTS_DIR = BASE_DIR / "relatorios"

MONTHS_PT = {
    1: "jan",
    2: "fev",
    3: "mar",
    4: "abr",
    5: "mai",
    6: "jun",
    7: "jul",
    8: "ago",
    9: "set",
    10: "out",
    11: "nov",
    12: "dez",
}

CALLOUT_META = {
    "NOTE": ("note", "Nota"),
    "TIP": ("tip", "Dica"),
    "IMPORTANT": ("important", "Importante"),
    "WARNING": ("warning", "Atenção"),
    "CAUTION": ("caution", "Alerta crítico"),
}

FILENAME_DT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_(\d{2}-\d{2}-\d{2})")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^(\s*)```([A-Za-z0-9_+-]*)\s*$")
UL_RE = re.compile(r"^(\s*)[*-]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
HR_RE = re.compile(r"^\s*(?:---+|\*\*\*+)\s*$")
CALLOUT_RE = re.compile(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
BARE_URL_RE = re.compile(r"(?<!['\"=])(https?://[^\s<>)\]]+)")
COVERAGE_RE = re.compile(r"\*\*Cobertura:\*\*\s*`?([^|`\n]+)`?")
LINES_RE = re.compile(r"\*\*Linhas/Msgs:\*\*\s*`?([^|`\n]+)`?")


@dataclass
class ReportItem:
    slug: str
    source_path: Path
    date_label: str
    time_label: str
    iso_stamp: str
    title: str
    coverage: str
    counts: str
    summary_snippet: str
    html_body: str
    sections: list[tuple[str, str]]


def slugify(text: str, used: set[str]) -> str:
    """Create a deterministic unique anchor id from heading text."""
    clean = re.sub(r"[`*_~]", "", text).lower()
    clean = re.sub(r"[^a-z0-9áàâãéêíóôõúç]+", "-", clean).strip("-")
    base = clean or "secao"
    candidate = base
    idx = 2
    while candidate in used:
        candidate = f"{base}-{idx}"
        idx += 1
    used.add(candidate)
    return candidate


def is_safe_url(url: str) -> bool:
    """Allow only safe HTTP(S) URLs."""
    return url.startswith(("http://", "https://"))


def trim_url_trailing(url: str) -> tuple[str, str]:
    """Strip unbalanced trailing punctuation from bare URLs."""
    trailing = ""
    while url and url[-1] in ".,;:!?":
        trailing = url[-1] + trailing
        url = url[:-1]
    while url.endswith(")") and url.count(")") > url.count("("):
        trailing = ")" + trailing
        url = url[:-1]
    return url, trailing


def render_inline(text: str) -> str:
    """Render inline Markdown safely with HTML escaping and clickable URLs."""
    placeholders: list[str] = []

    def stash(html_snippet: str) -> str:
        token = f"\x00PH{len(placeholders)}\x00"
        placeholders.append(html_snippet)
        return token

    def replace_code(match: re.Match[str]) -> str:
        raw = match.group(1)
        escaped = html.escape(raw)
        if is_safe_url(raw.strip()) and " " not in raw.strip():
            href = html.escape(raw.strip(), quote=True)
            return stash(
                f'<a class="code-link" href="{href}" target="_blank" rel="noopener noreferrer">'
                f"<code>{escaped}</code></a>"
            )
        return stash(f"<code>{escaped}</code>")

    # 1. Extract inline code spans first so inner chars aren't parsed
    work = re.sub(r"`([^`\n]+)`", replace_code, text)

    # 2. Extract Markdown links [label](https://...)
    def replace_md_link(match: re.Match[str]) -> str:
        label_raw, url_raw = match.group(1), match.group(2)
        if not is_safe_url(url_raw):
            return html.escape(match.group(0))
        label_html = render_inline_emphasis(html.escape(label_raw))
        for i, ph in enumerate(placeholders):
            label_html = label_html.replace(f"\x00PH{i}\x00", ph)
        href = html.escape(url_raw, quote=True)
        return stash(
            f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label_html}</a>'
        )

    work = MD_LINK_RE.sub(replace_md_link, work)

    # 3. Escape remaining raw HTML
    work = html.escape(work)

    # 4. Auto-link bare HTTP(S) URLs
    def replace_bare_url(match: re.Match[str]) -> str:
        raw_url = html.unescape(match.group(1))
        clean_url, trailing = trim_url_trailing(raw_url)
        href = html.escape(clean_url, quote=True)
        label = html.escape(clean_url)
        return (
            stash(f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>')
            + html.escape(trailing)
        )

    work = BARE_URL_RE.sub(replace_bare_url, work)

    # 5. Bold and italic emphasis
    work = render_inline_emphasis(work)

    # 6. Restore stashed HTML tokens (iterate in reverse in case of nested tokens)
    for i in range(len(placeholders) - 1, -1, -1):
        work = work.replace(f"\x00PH{i}\x00", placeholders[i])
    return work


def render_inline_emphasis(escaped_text: str) -> str:
    """Apply **bold** and *italic* formatting on already HTML-escaped text."""
    out = re.sub(r"\*\*([^\n*]+(?:\*[^\n*]+)*?)\*\*", r"<strong>\1</strong>", escaped_text)
    out = re.sub(r"(?<!\*)\*([^\s*\n](?:[^\n*]*?[^\s*\n])?)\*(?!\*)", r"<em>\1</em>", out)
    return out


def split_table_row(line: str) -> list[str]:
    """Split a GFM pipe table row into trimmed cells, respecting inline code pipes."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    buf: list[str] = []
    in_code = False
    i = 0
    while i < len(stripped):
        ch = stripped[i]
        if ch == "`":
            in_code = not in_code
            buf.append(ch)
        elif ch == "\\" and i + 1 < len(stripped) and stripped[i + 1] == "|":
            buf.append("|")
            i += 1
        elif ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def is_table_separator(line: str) -> bool:
    """Check whether a line is a GFM table alignment separator row."""
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = split_table_row(stripped)
    return bool(cells) and all(re.match(r"^:?-{3,}:?$", c) for c in cells)


def dedent_lines(lines: list[str]) -> list[str]:
    """Remove common leading whitespace from non-empty lines."""
    indents = [len(l) - len(l.lstrip(" ")) for l in lines if l.strip()]
    if not indents:
        return lines
    pad = min(indents)
    return [l[pad:] if len(l) >= pad else l.lstrip(" ") for l in lines]


def render_code_block(lang: str, code_lines: list[str]) -> str:
    """Render a fenced code block with language badge and copy button."""
    label = html.escape(lang or "texto")
    cls = f' class="language-{html.escape(lang)}"' if lang else ""
    body = html.escape("\n".join(code_lines))
    return (
        '<div class="code-block">'
        f'<div class="code-head"><span class="code-lang">{label}</span>'
        '<button type="button" class="copy-btn" data-copy>Copiar</button></div>'
        f"<pre><code{cls}>{body}</code></pre>"
        "</div>"
    )


def render_markdown(md_text: str, sections_out: list[tuple[str, str]] | None = None) -> str:
    """Convert forensic GFM Markdown into clean, safe HTML."""
    used_ids: set[str] = set()
    lines = md_text.replace("\r\n", "\n").splitlines()
    return _render_blocks(lines, used_ids, sections_out)


def _render_blocks(
    lines: list[str], used_ids: set[str], sections_out: list[tuple[str, str]] | None
) -> str:
    out: list[str] = []
    i = 0
    total = len(lines)

    while i < total:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # 1. Fenced code block
        fence_match = FENCE_RE.match(line)
        if fence_match:
            lang = fence_match.group(2)
            i += 1
            code_lines: list[str] = []
            while i < total and not FENCE_RE.match(lines[i]):
                code_lines.append(lines[i])
                i += 1
            if i < total:
                i += 1
            out.append(render_code_block(lang, dedent_lines(code_lines)))
            continue

        # 2. <details> ... </details> block (supports Markdown inside)
        if stripped.startswith("<details"):
            i += 1
            summary_text = "Detalhes"
            inner_lines: list[str] = []
            depth = 1
            while i < total and depth > 0:
                cur = lines[i].strip()
                if cur.startswith("<details"):
                    depth += 1
                    inner_lines.append(lines[i])
                elif cur.startswith("</details>"):
                    depth -= 1
                    if depth > 0:
                        inner_lines.append(lines[i])
                elif depth == 1 and cur.startswith("<summary>") and cur.endswith("</summary>"):
                    summary_text = cur[len("<summary>") : -len("</summary>")].strip()
                else:
                    inner_lines.append(lines[i])
                i += 1
            inner_html = _render_blocks(dedent_lines(inner_lines), used_ids, None)
            out.append(
                '<details class="report-details">'
                f"<summary>{render_inline(summary_text)}</summary>"
                f'<div class="details-body">{inner_html}</div>'
                "</details>"
            )
            continue

        # 3. Horizontal rule
        if HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue

        # 4. Headings (# .. ####)
        heading_match = HEADING_RE.match(stripped)
        if heading_match:
            level = len(heading_match.group(1))
            raw_title = heading_match.group(2)
            anchor = slugify(raw_title, used_ids)
            if sections_out is not None and level in (2, 3):
                plain_label = re.sub(r"[`*_]", "", raw_title).strip()
                if level == 2 or len(sections_out) < 12:
                    sections_out.append((anchor, plain_label))
            out.append(f'<h{level} id="{anchor}">{render_inline(raw_title)}</h{level}>')
            i += 1
            continue

        # 5. Blockquotes & GFM Callouts (> [!WARNING], etc.)
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < total and lines[i].strip().startswith(">"):
                q = lines[i].strip()[1:]
                quote_lines.append(q[1:] if q.startswith(" ") else q)
                i += 1
            first_q = quote_lines[0].strip() if quote_lines else ""
            callout_match = CALLOUT_RE.match(first_q)
            if callout_match:
                kind_key = callout_match.group(1)
                css_kind, label = CALLOUT_META[kind_key]
                rest = [callout_match.group(2)] if callout_match.group(2) else []
                rest.extend(quote_lines[1:])
                body_html = _render_blocks(rest, used_ids, None)
                out.append(
                    f'<aside class="callout callout-{css_kind}">'
                    f'<div class="callout-label">{label}</div>'
                    f'<div class="callout-body">{body_html}</div>'
                    "</aside>"
                )
            else:
                body_html = _render_blocks(quote_lines, used_ids, None)
                out.append(f'<blockquote class="meta-quote">{body_html}</blockquote>')
            continue

        # 6. GFM Table
        if "|" in stripped and i + 1 < total and is_table_separator(lines[i + 1]):
            headers = split_table_row(lines[i])
            i += 2
            rows: list[list[str]] = []
            while i < total and "|" in lines[i].strip() and not HR_RE.match(lines[i]):
                if not lines[i].strip():
                    break
                rows.append(split_table_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{render_inline(cell)}</th>" for cell in headers)
            tbody_rows = []
            for row in rows:
                padded = row + [""] * max(0, len(headers) - len(row))
                tds = "".join(f"<td>{render_inline(cell)}</td>" for cell in padded[: len(headers)])
                tbody_rows.append(f"<tr>{tds}</tr>")
            out.append(
                '<div class="table-wrap"><table>'
                f"<thead><tr>{thead}</tr></thead>"
                f"<tbody>{''.join(tbody_rows)}</tbody>"
                "</table></div>"
            )
            continue

        # 7. Unordered or Ordered Lists (with nesting + indented <details>/code blocks)
        if UL_RE.match(line) or OL_RE.match(line):
            list_html, i = _render_list(lines, i, used_ids)
            out.append(list_html)
            continue

        # 8. Paragraph
        para_lines: list[str] = []
        while i < total:
            cur = lines[i]
            cur_s = cur.strip()
            if (
                not cur_s
                or FENCE_RE.match(cur)
                or cur_s.startswith(("<details", ">"))
                or HEADING_RE.match(cur_s)
                or HR_RE.match(cur)
                or UL_RE.match(cur)
                or OL_RE.match(cur)
                or ("|" in cur_s and i + 1 < total and is_table_separator(lines[i + 1]))
            ):
                break
            para_lines.append(cur_s)
            i += 1
        if para_lines:
            out.append(f"<p>{render_inline(' '.join(para_lines))}</p>")

    return "\n".join(out)


def _list_item_match(line: str) -> tuple[int, str, str] | None:
    """Return (indent, 'ul'|'ol', content) if line starts a list item."""
    m_ul = UL_RE.match(line)
    if m_ul:
        return len(m_ul.group(1)), "ul", m_ul.group(2)
    m_ol = OL_RE.match(line)
    if m_ol:
        return len(m_ol.group(1)), "ol", m_ol.group(3)
    return None


def _render_list(lines: list[str], start: int, used_ids: set[str]) -> tuple[str, int]:
    """Render nested ul/ol lists, preserving indented blocks like <details> and code."""
    first = _list_item_match(lines[start])
    assert first is not None
    base_indent, tag, _ = first
    items_html: list[str] = []
    i = start
    total = len(lines)

    while i < total:
        cur = lines[i]
        stripped = cur.strip()
        if not stripped:
            # Look ahead: continue list only if next non-empty line belongs to this list
            j = i + 1
            while j < total and not lines[j].strip():
                j += 1
            if j >= total:
                i = j
                break
            nxt = _list_item_match(lines[j])
            nxt_indent = len(lines[j]) - len(lines[j].lstrip(" "))
            if (nxt and nxt[0] >= base_indent) or nxt_indent > base_indent:
                i += 1
                continue
            break

        matched = _list_item_match(cur)
        if not matched or matched[0] < base_indent or (matched[0] == base_indent and matched[1] != tag):
            break

        item_indent, _, first_text = matched
        if item_indent > base_indent:
            # Safety guard: attach unexpectedly deeper list directly
            sub_html, i = _render_list(lines, i, used_ids)
            if items_html:
                items_html[-1] = items_html[-1][:-5] + sub_html + "</li>"
            else:
                items_html.append(f"<li>{sub_html}</li>")
            continue

        i += 1
        starts_block = first_text.strip().startswith("<details")
        body_parts: list[str] = [] if starts_block else [render_inline(first_text)]
        extra_lines: list[str] = [" " * (base_indent + 2) + first_text.strip()] if starts_block else []

        while i < total:
            nxt_line = lines[i]
            nxt_s = nxt_line.strip()
            if not nxt_s:
                j = i + 1
                while j < total and not lines[j].strip():
                    j += 1
                if j >= total:
                    break
                j_indent = len(lines[j]) - len(lines[j].lstrip(" "))
                if j_indent > base_indent:
                    extra_lines.append("")
                    i += 1
                    continue
                break

            nxt_match = _list_item_match(nxt_line)
            nxt_indent = len(nxt_line) - len(nxt_line.lstrip(" "))
            if nxt_match and nxt_match[0] <= base_indent:
                break
            if nxt_indent <= base_indent:
                break
            extra_lines.append(nxt_line)
            i += 1

        if extra_lines:
            nested = _render_blocks(dedent_lines(extra_lines), used_ids, None)
            if nested:
                body_parts.append(nested)

        items_html.append(f"<li>{''.join(body_parts)}</li>")

    return f"<{tag}>{''.join(items_html)}</{tag}>", i


def parse_report_file(md_path: Path) -> ReportItem:
    """Parse a markdown report file into structured metadata + rendered HTML."""
    raw = md_path.read_text(encoding="utf-8")
    m = FILENAME_DT_RE.match(md_path.name)
    if m:
        date_str, time_str = m.group(1), m.group(2)
        dt = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H-%M-%S")
        slug = f"{date_str}_{time_str}"
        date_label = f"{dt.day:02d} {MONTHS_PT[dt.month]} {dt.year}"
        time_label = dt.strftime("%H:%M")
        iso_stamp = dt.isoformat(timespec="seconds")
    else:
        slug = md_path.stem
        dt = datetime.fromtimestamp(md_path.stat().st_mtime)
        date_label = f"{dt.day:02d} {MONTHS_PT[dt.month]} {dt.year}"
        time_label = dt.strftime("%H:%M")
        iso_stamp = dt.isoformat(timespec="seconds")

    title_match = re.search(r"^#\s+(.+)$", raw, re.M)
    title = title_match.group(1).strip() if title_match else "Panorama de Novidades, Métodos & IA"

    cov_match = COVERAGE_RE.search(raw)
    coverage = cov_match.group(1).strip() if cov_match else ""

    lines_match = LINES_RE.search(raw)
    counts = lines_match.group(1).strip() if lines_match else ""

    # Pull first bold highlight from Resumo Executivo for sidebar search/context
    bullet_titles = re.findall(r"^\*\s+\*\*([^*\n]{4,90})\*\*", raw, re.M)
    snippet = " · ".join(t.rstrip(":") for t in bullet_titles[:2])
    if len(snippet) > 96:
        snippet = snippet[:93].rstrip() + "…"

    sections: list[tuple[str, str]] = []
    html_body = render_markdown(raw, sections_out=sections)

    return ReportItem(
        slug=slug,
        source_path=md_path,
        date_label=date_label,
        time_label=time_label,
        iso_stamp=iso_stamp,
        title=title,
        coverage=coverage,
        counts=counts,
        summary_snippet=snippet,
        html_body=html_body,
        sections=sections,
    )


RADAR_CSS = """\
:root {
  --bg: #f5f3eb;
  --bg-side: #edeae0;
  --surface: #fbfaf6;
  --surface-strong: #ffffff;
  --border: #dcded3;
  --border-strong: #c5cbb6;
  --ink: #202821;
  --ink-muted: #5e685f;
  --accent: #647a4d;
  --accent-bright: #788c5d;
  --accent-hover: #4e633c;
  --accent-soft: #dce3d1;
  --code-bg: #efede4;
  --radius: 8px;
  --sidebar-w: 310px;
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-hover); text-decoration-color: rgba(100, 122, 77, 0.45); text-underline-offset: 2px; }
a:hover { color: var(--ink); text-decoration-color: var(--ink); }

.app-shell {
  display: grid;
  grid-template-columns: var(--sidebar-w) minmax(0, 1fr);
  min-height: 100vh;
}

/* Left Sidebar */
.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  background: var(--bg-side);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  z-index: 40;
}

.sidebar-head {
  padding: 22px 20px 16px;
  border-bottom: 1px solid var(--border);
}

.brand-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.brand {
  text-decoration: none;
  color: var(--ink);
  font-weight: 800;
  letter-spacing: -0.05em;
  font-size: 1.35rem;
}
.brand span { color: var(--accent-bright); }

.badge-radar {
  font-size: 0.68rem;
  font-weight: 800;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--accent);
  background: var(--accent-soft);
  padding: 4px 8px;
  border-radius: 4px;
}

.sidebar-sub {
  margin: 8px 0 14px;
  font-size: 0.82rem;
  color: var(--ink-muted);
}

.search-box {
  width: 100%;
  padding: 9px 12px;
  border: 1px solid var(--border-strong);
  border-radius: 6px;
  background: var(--surface-strong);
  color: var(--ink);
  font-size: 0.86rem;
  outline: none;
  transition: border-color 0.15s ease;
}
.search-box:focus { border-color: var(--accent); }
.search-box::placeholder { color: #879087; }

.sidebar-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 20px 8px;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink-muted);
}

.report-list {
  flex: 1;
  overflow-y: auto;
  padding: 4px 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.report-link {
  display: block;
  text-decoration: none;
  color: var(--ink);
  padding: 11px 12px;
  border-radius: 7px;
  border: 1px solid transparent;
  border-left: 3px solid transparent;
  transition: background 0.14s ease, border-color 0.14s ease;
}
.report-link:hover {
  background: rgba(255, 255, 255, 0.65);
  border-color: var(--border);
  border-left-color: var(--border-strong);
}
.report-link.is-active {
  background: var(--accent-soft);
  border-color: var(--border-strong);
  border-left-color: var(--accent);
}

.report-link-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.report-date {
  font-weight: 700;
  font-size: 0.9rem;
  letter-spacing: -0.01em;
}

.report-time {
  font-size: 0.76rem;
  color: var(--ink-muted);
  font-variant-numeric: tabular-nums;
}

.pill-latest {
  font-size: 0.64rem;
  font-weight: 750;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #ffffff;
  background: var(--accent);
  padding: 2px 6px;
  border-radius: 3px;
}

.report-snippet {
  margin-top: 4px;
  font-size: 0.77rem;
  line-height: 1.4;
  color: var(--ink-muted);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.report-counts {
  margin-top: 5px;
  font-size: 0.71rem;
  color: var(--accent);
  font-weight: 600;
}

.empty-filter {
  display: none;
  padding: 20px 12px;
  font-size: 0.84rem;
  color: var(--ink-muted);
  text-align: center;
}

.sidebar-foot {
  padding: 14px 20px;
  border-top: 1px solid var(--border);
  font-size: 0.8rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}
.sidebar-foot a {
  text-decoration: none;
  font-weight: 600;
  color: var(--ink-muted);
}
.sidebar-foot a:hover { color: var(--ink); }

/* Main Workspace */
.workspace {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.topbar {
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(245, 243, 235, 0.92);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border);
  padding: 12px 32px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}

.topbar-left {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
}

.menu-btn {
  display: none;
  border: 1px solid var(--border-strong);
  background: var(--surface-strong);
  color: var(--ink);
  border-radius: 6px;
  padding: 6px 10px;
  font-size: 0.84rem;
  font-weight: 650;
  cursor: pointer;
}

.crumb {
  font-size: 0.82rem;
  color: var(--ink-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.crumb strong { color: var(--ink); }

.topbar-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.jump-select {
  max-width: 240px;
  padding: 6px 10px;
  border: 1px solid var(--border-strong);
  border-radius: 6px;
  background: var(--surface-strong);
  color: var(--ink);
  font-size: 0.8rem;
}

.action-btn {
  border: 1px solid var(--border-strong);
  background: var(--surface-strong);
  color: var(--ink);
  border-radius: 6px;
  padding: 6px 11px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
}
.action-btn:hover { background: var(--accent-soft); border-color: var(--accent); }

/* Editorial Report Sheet */
.article-wrap {
  width: min(960px, 100%);
  margin: 0 auto;
  padding: 34px 36px 80px;
}

.report-sheet {
  background: var(--surface-strong);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 40px 44px;
  box-shadow: 0 1px 2px rgba(32, 40, 33, 0.04);
}

.report-sheet h1 {
  margin: 0 0 18px;
  font-size: clamp(1.65rem, 3vw, 2.25rem);
  line-height: 1.18;
  letter-spacing: -0.03em;
  color: var(--ink);
}

.report-sheet h2 {
  margin: 38px 0 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
  font-size: 1.32rem;
  letter-spacing: -0.02em;
  scroll-margin-top: 72px;
}

.report-sheet h3 {
  margin: 28px 0 12px;
  font-size: 1.08rem;
  letter-spacing: -0.01em;
  color: var(--ink);
  scroll-margin-top: 72px;
}

.report-sheet h4 {
  margin: 20px 0 8px;
  font-size: 0.98rem;
  color: var(--accent-hover);
}

.report-sheet p { margin: 0 0 14px; }
.report-sheet hr { border: 0; border-top: 1px solid var(--border); margin: 32px 0; }
.report-sheet ul, .report-sheet ol { margin: 0 0 16px; padding-left: 22px; }
.report-sheet li { margin-bottom: 7px; }
.report-sheet li > ul, .report-sheet li > ol { margin-top: 6px; margin-bottom: 6px; }

.report-sheet code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.85em;
  background: var(--code-bg);
  color: #2b3827;
  padding: 2px 6px;
  border-radius: 4px;
  word-break: break-word;
}

.report-sheet a.code-link { text-decoration: none; }
.report-sheet a.code-link code {
  color: var(--accent-hover);
  border: 1px solid rgba(100, 122, 77, 0.28);
}
.report-sheet a.code-link:hover code {
  background: var(--accent-soft);
}

.meta-quote {
  margin: 0 0 20px;
  padding: 13px 16px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 3px solid var(--accent);
  border-radius: 6px;
  font-size: 0.88rem;
  color: var(--ink-muted);
  overflow-wrap: anywhere;
}
.meta-quote p:last-child { margin-bottom: 0; }
.meta-quote strong { color: var(--ink); }

/* Callouts */
.callout {
  margin: 18px 0;
  padding: 14px 18px;
  border-radius: 7px;
  border: 1px solid var(--border);
  border-left-width: 4px;
}
.callout-label {
  font-size: 0.72rem;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 6px;
}
.callout-body > :last-child { margin-bottom: 0; }
.callout-note, .callout-tip { background: #eef3e8; border-color: #cbd7bd; border-left-color: #647a4d; }
.callout-note .callout-label, .callout-tip .callout-label { color: #4b6137; }
.callout-important { background: #edf1f4; border-color: #c8d3dc; border-left-color: #4b657d; }
.callout-important .callout-label { color: #395066; }
.callout-warning { background: #faf3e1; border-color: #e4d1a3; border-left-color: #b07d2b; }
.callout-warning .callout-label { color: #8c6018; }
.callout-caution { background: #faece9; border-color: #e4c1ba; border-left-color: #b54a3c; }
.callout-caution .callout-label { color: #96362a; }

/* Tables */
.table-wrap {
  margin: 16px 0 22px;
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: 7px;
  background: var(--surface-strong);
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.85rem;
  line-height: 1.5;
}
th, td {
  padding: 10px 12px;
  text-align: left;
  vertical-align: top;
  border-bottom: 1px solid var(--border);
  overflow-wrap: anywhere;
}
thead th {
  background: var(--bg-side);
  font-weight: 700;
  font-size: 0.78rem;
  letter-spacing: 0.03em;
  color: var(--ink);
  white-space: nowrap;
}
tbody tr:nth-child(even) { background: var(--surface); }
tbody tr:last-child td { border-bottom: 0; }

/* Collapsible details */
.report-details {
  margin: 12px 0 16px;
  border: 1px solid var(--border);
  border-radius: 7px;
  background: var(--surface);
  overflow: hidden;
}
.report-details summary {
  padding: 11px 15px;
  cursor: pointer;
  font-weight: 650;
  font-size: 0.9rem;
  color: var(--ink);
  background: #f2f0e7;
  user-select: none;
}
.report-details summary:hover { background: var(--accent-soft); }
.details-body {
  padding: 14px 18px 6px;
  border-top: 1px solid var(--border);
}

/* Code blocks */
.code-block {
  margin: 14px 0 18px;
  border: 1px solid var(--border-strong);
  border-radius: 7px;
  overflow: hidden;
  background: var(--code-bg);
}
.code-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 6px 12px;
  background: #e5e2d7;
  border-bottom: 1px solid var(--border);
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--ink-muted);
}
.copy-btn {
  border: 1px solid var(--border-strong);
  background: var(--surface-strong);
  color: var(--ink);
  border-radius: 4px;
  padding: 3px 8px;
  font-size: 0.72rem;
  font-weight: 600;
  cursor: pointer;
}
.copy-btn:hover { background: var(--accent-soft); }
.code-block pre {
  margin: 0;
  padding: 14px 16px;
  overflow-x: auto;
  font-size: 0.84rem;
  line-height: 1.55;
}
.code-block pre code {
  background: transparent;
  padding: 0;
  border-radius: 0;
  word-break: normal;
}

.backdrop {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(32, 40, 33, 0.35);
  z-index: 35;
}

@media (max-width: 960px) {
  .app-shell { grid-template-columns: 1fr; }
  .sidebar {
    position: fixed;
    left: 0;
    top: 0;
    width: min(86vw, 320px);
    transform: translateX(-100%);
    transition: transform 0.2s ease;
    box-shadow: 0 12px 32px rgba(32, 40, 33, 0.18);
  }
  body.drawer-open .sidebar { transform: translateX(0); }
  body.drawer-open .backdrop { display: block; }
  .menu-btn { display: inline-flex; align-items: center; gap: 6px; }
  .topbar { padding: 11px 16px; }
  .article-wrap { padding: 18px 14px 56px; }
  .report-sheet { padding: 24px 18px; }
  .jump-select { display: none; }
}

@media print {
  .sidebar, .topbar, .backdrop, .copy-btn { display: none !important; }
  .app-shell { display: block; }
  .article-wrap { padding: 0; width: 100%; }
  .report-sheet { border: 0; box-shadow: none; padding: 0; }
}
"""

RADAR_JS = """\
(function () {
  const body = document.body;
  const menuBtn = document.getElementById("menu-toggle");
  const backdrop = document.getElementById("drawer-backdrop");
  const searchInput = document.getElementById("sidebar-search");
  const items = Array.from(document.querySelectorAll(".report-link"));
  const emptyMsg = document.getElementById("empty-filter");
  const jumpSelect = document.getElementById("jump-section");

  function closeDrawer() { body.classList.remove("drawer-open"); }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      body.classList.toggle("drawer-open");
    });
  }
  if (backdrop) backdrop.addEventListener("click", closeDrawer);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeDrawer();
  });

  if (searchInput) {
    searchInput.addEventListener("input", function () {
      const q = searchInput.value.trim().toLowerCase();
      let visible = 0;
      items.forEach(function (el) {
        const hay = (el.getAttribute("data-search") || "").toLowerCase();
        const show = !q || hay.indexOf(q) !== -1;
        el.style.display = show ? "" : "none";
        if (show) visible++;
      });
      if (emptyMsg) emptyMsg.style.display = visible === 0 ? "block" : "none";
    });
  }

  if (jumpSelect) {
    jumpSelect.addEventListener("change", function () {
      const targetId = jumpSelect.value;
      if (!targetId) return;
      const target = document.getElementById(targetId);
      if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      jumpSelect.selectedIndex = 0;
    });
  }

  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const pre = btn.closest(".code-block")?.querySelector("pre code");
      if (!pre) return;
      navigator.clipboard.writeText(pre.textContent || "").then(function () {
        const prev = btn.textContent;
        btn.textContent = "Copiado!";
        setTimeout(function () { btn.textContent = prev; }, 1400);
      });
    });
  });
})();
"""


def render_page_html(
    active: ReportItem,
    all_reports: list[ReportItem],
    *,
    is_root_index: bool,
) -> str:
    """Render full static HTML page with shared left sidebar and report body."""
    prefix = "" if is_root_index else "../"
    home_href = "../" if is_root_index else "../../"

    sidebar_items: list[str] = []
    for idx, item in enumerate(all_reports):
        href = f"{prefix}relatorios/{item.slug}.html"
        active_cls = " is-active" if item.slug == active.slug else ""
        latest_pill = '<span class="pill-latest">Recente</span>' if idx == 0 else ""
        search_blob = html.escape(
            f"{item.date_label} {item.time_label} {item.slug} {item.coverage} {item.summary_snippet}",
            quote=True,
        )
        counts_html = f'<div class="report-counts">{html.escape(item.counts)}</div>' if item.counts else ""
        snippet_html = (
            f'<div class="report-snippet">{html.escape(item.summary_snippet)}</div>'
            if item.summary_snippet
            else ""
        )
        sidebar_items.append(
            f'<a class="report-link{active_cls}" href="{href}" data-search="{search_blob}">'
            '<div class="report-link-top">'
            f'<span class="report-date">{html.escape(item.date_label)}</span>'
            f'<span class="report-time">{html.escape(item.time_label)} {latest_pill}</span>'
            "</div>"
            f"{snippet_html}"
            f"{counts_html}"
            "</a>"
        )

    jump_opts = ['<option value="">Ir para seção…</option>']
    for anchor, label in active.sections:
        short = label if len(label) <= 46 else label[:43].rstrip() + "…"
        jump_opts.append(f'<option value="{html.escape(anchor, quote=True)}">{html.escape(short)}</option>')

    page_title = f"Radar · {active.date_label} ({active.time_label}) — Hugo Pedro"
    total_label = f"{len(all_reports)} relatório" + ("s" if len(all_reports) != 1 else "")

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f5f3eb">
  <meta name="description" content="Arquivo de relatórios técnicos Kodu Radar — {html.escape(active.date_label)}.">
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="{prefix}assets/radar.css">
</head>
<body>
  <div class="backdrop" id="drawer-backdrop" aria-hidden="true"></div>
  <div class="app-shell">
    <aside class="sidebar" aria-label="Histórico de relatórios">
      <div class="sidebar-head">
        <div class="brand-row">
          <a class="brand" href="{home_href}">hugo<span>.</span></a>
          <span class="badge-radar">Radar</span>
        </div>
        <p class="sidebar-sub">Relatórios de varredura técnica exportados em HTML.</p>
        <input class="search-box" id="sidebar-search" type="search" placeholder="Filtrar por data ou assunto…" aria-label="Filtrar relatórios">
      </div>
      <div class="sidebar-meta">
        <span>Relatórios</span>
        <span>{html.escape(total_label)}</span>
      </div>
      <nav class="report-list" aria-label="Lista de relatórios">
        {"".join(sidebar_items)}
        <div class="empty-filter" id="empty-filter">Nenhum relatório encontrado.</div>
      </nav>
      <div class="sidebar-foot">
        <a href="{home_href}">← hugopedro.tech</a>
        <span>{html.escape(active.date_label)}</span>
      </div>
    </aside>

    <div class="workspace">
      <header class="topbar">
        <div class="topbar-left">
          <button type="button" class="menu-btn" id="menu-toggle" aria-label="Abrir lista de relatórios">☰ Relatórios</button>
          <div class="crumb">hugopedro.tech / radar / <strong>{html.escape(active.date_label)} · {html.escape(active.time_label)}</strong></div>
        </div>
        <div class="topbar-actions">
          <select class="jump-select" id="jump-section" aria-label="Ir para seção">
            {"".join(jump_opts)}
          </select>
          <button type="button" class="action-btn" onclick="window.print()">Imprimir / PDF</button>
        </div>
      </header>

      <main class="article-wrap">
        <article class="report-sheet">
          {active.html_body}
        </article>
      </main>
    </div>
  </div>
  <script src="{prefix}assets/radar.js" defer></script>
</body>
</html>
"""


def render_empty_index_html() -> str:
    """Fallback HTML page when no reports exist yet."""
    return """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Radar — Hugo Pedro</title>
  <link rel="stylesheet" href="assets/radar.css">
</head>
<body>
  <main class="article-wrap">
    <article class="report-sheet">
      <h1>Radar de Relatórios</h1>
      <p>Nenhum relatório publicado ainda. Execute o Kodu Radar para gerar o primeiro relatório.</p>
      <p><a href="../">← Voltar para hugopedro.tech</a></p>
    </article>
  </main>
</body>
</html>
"""


def write_readable(path: Path, content: str) -> None:
    """Write UTF-8 text file and ensure 0644 permissions for local web servers."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    path.chmod(0o644)


def build_site(reports_dir: Path, site_repo_dir: Path, subpath: str = "radar") -> dict[str, Any]:
    """Generate static HTML files for all markdown reports into site_repo_dir/subpath."""
    out_root = site_repo_dir / subpath
    assets_dir = out_root / "assets"
    rel_dir = out_root / "relatorios"
    assets_dir.mkdir(parents=True, exist_ok=True)
    rel_dir.mkdir(parents=True, exist_ok=True)

    write_readable(assets_dir / "radar.css", RADAR_CSS)
    write_readable(assets_dir / "radar.js", RADAR_JS)

    md_files = sorted(reports_dir.glob("*.md"), key=lambda p: p.name, reverse=True)
    reports = [parse_report_file(p) for p in md_files]

    valid_html_names: set[str] = set()
    for item in reports:
        filename = f"{item.slug}.html"
        valid_html_names.add(filename)
        html_doc = render_page_html(item, reports, is_root_index=False)
        write_readable(rel_dir / filename, html_doc)

    # Remove stale HTML files whose markdown source no longer exists
    for old_html in rel_dir.glob("*.html"):
        if old_html.name not in valid_html_names:
            old_html.unlink()

    if reports:
        index_html = render_page_html(reports[0], reports, is_root_index=True)
    else:
        index_html = render_empty_index_html()
    write_readable(out_root / "index.html", index_html)

    manifest = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "count": len(reports),
        "latest": reports[0].slug if reports else None,
        "reports": [
            {
                "slug": r.slug,
                "date_label": r.date_label,
                "time_label": r.time_label,
                "iso_stamp": r.iso_stamp,
                "coverage": r.coverage,
                "counts": r.counts,
                "path": f"relatorios/{r.slug}.html",
            }
            for r in reports
        ],
    }
    write_readable(out_root / "manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")

    return {
        "out_root": out_root,
        "count": len(reports),
        "latest_slug": reports[0].slug if reports else None,
        "latest_html": (rel_dir / f"{reports[0].slug}.html") if reports else (out_root / "index.html"),
    }


def push_site_repo(site_repo_dir: Path, subpath: str, commit_msg: str) -> bool:
    """Stage, commit, and push generated HTML changes in the site Git repository."""
    if not (site_repo_dir / ".git").exists() or not shutil.which("git"):
        print(f"⚠️  Repositório Git não encontrado em {site_repo_dir}.", file=sys.stderr)
        return False
    try:
        subprocess.run(["git", "-C", str(site_repo_dir), "add", "--", subpath], check=True)
        diff = subprocess.run(
            ["git", "-C", str(site_repo_dir), "diff", "--cached", "--quiet"],
            check=False,
        )
        if diff.returncode == 0:
            print("ℹ️  Site hugopedro.tech já está atualizado (sem alterações para commit).")
            return True
        subprocess.run(["git", "-C", str(site_repo_dir), "commit", "-m", commit_msg], check=True)
        subprocess.run(["git", "-C", str(site_repo_dir), "push"], check=True)
        return True
    except subprocess.CalledProcessError as exc:
        print(f"⚠️  Erro ao publicar no repositório do site ({site_repo_dir}): {exc}", file=sys.stderr)
        return False


def publish_all(
    reports_dir: Path,
    site_repo_dir: Path,
    subpath: str = "radar",
    base_url: str = "https://hugopedro.tech/radar/",
    do_push: bool = True,
    label: str | None = None,
) -> dict[str, Any]:
    """Build static HTML site and optionally push it to GitHub Pages."""
    info = build_site(reports_dir, site_repo_dir, subpath=subpath)
    pushed = False
    if do_push:
        tag = label or info.get("latest_slug") or datetime.now().strftime("%Y-%m-%d_%H-%M")
        pushed = push_site_repo(site_repo_dir, subpath, f"docs(radar): publica relatorio HTML {tag}")
    info["pushed"] = pushed
    latest_slug = info.get("latest_slug")
    base = base_url.rstrip("/") + "/"
    info["live_url"] = f"{base}relatorios/{latest_slug}.html" if latest_slug else base
    return info


def main() -> int:
    parser = argparse.ArgumentParser(description="Exporta relatórios .md para HTML e publica em hugopedro.tech/radar/.")
    parser.add_argument("--reports-dir", type=Path, help="Diretório contendo os arquivos .md")
    parser.add_argument("--site-dir", type=Path, help="Repositório local do hugopedro.tech")
    parser.add_argument("--subpath", type=str, help="Subpasta dentro do site (padrão: radar)")
    parser.add_argument("--push", action="store_true", help="Fazer commit e push no repositório do site")
    args = parser.parse_args()

    cfg: dict[str, Any] = {}
    if CONFIG_FILE.exists():
        cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))

    reports_dir = args.reports_dir or DEFAULT_REPORTS_DIR
    site_dir = args.site_dir or Path(cfg.get("site_repo_dir", "/var/www/html/pessoal"))
    subpath = args.subpath or cfg.get("site_subpath", "radar")
    base_url = cfg.get("site_base_url", "https://hugopedro.tech/radar/")

    result = publish_all(reports_dir, site_dir, subpath=subpath, base_url=base_url, do_push=args.push)
    print(f"✅ {result['count']} relatório(s) HTML gerados em: {result['out_root']}")
    print(f"🌐 URL: {result['live_url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
