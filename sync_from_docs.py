#!/usr/bin/env python3
"""Synchronize the GitHub Wiki from the VitePress documentation tree.

GitHub Wiki works best with a flat page namespace. Source docs keep their
nested VitePress layout, while translated docs live under translations/<lang>.
This script mirrors both into flat wiki pages:
  docs/getting-started/About-MiniOS.md             -> About-MiniOS.md
  docs/translations/de/getting-started/About-...md -> About-MiniOS-de.md
  docs/translations/pt-BR/...             -> Page-pt-BR.md
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


WIKI_DIR = Path(__file__).resolve().parent
DOCS_DIR = (WIKI_DIR / "../docs").resolve()
TRANSLATIONS_DIR = DOCS_DIR / "translations"
I18N_DIR = DOCS_DIR / ".vitepress" / "i18n"

OUTPUTS: dict[Path, str] = {}

ICONS = {
    "Getting started": "📋",
    "Installing MiniOS": "🚀",
    "Using MiniOS": "🖥️",
    "Preparing and customizing MiniOS": "⚙️",
    "Maintenance and recovery": "🛡️",
    "Reference": "📖",
    "Development": "🛠️",
}


def read_json(path: Path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def queue_output(path: Path, text: str) -> None:
    if path in OUTPUTS:
        raise ValueError(f"Wiki page name collision: {path.name}")
    OUTPUTS[path] = text.rstrip() + "\n"


def navigation_links(items: list[dict]):
    for item in items:
        if "link" in item and item["link"].startswith("/"):
            yield item["link"]
        yield from navigation_links(item.get("items", []))


def locale_codes() -> list[str]:
    if not TRANSLATIONS_DIR.exists():
        return []
    return sorted(p.name for p in TRANSLATIONS_DIR.iterdir() if p.is_dir())


def messages(locale: str) -> dict[str, str]:
    path = I18N_DIR / ("en.json" if locale == "en" else f"{locale}.json")
    if not path.exists():
        return {}
    data = read_json(path).get("translations", {})
    return data if isinstance(data, dict) else {}


SOURCE_MESSAGES = messages("en")


def msg(locale: str, key: str, fallback: str) -> str:
    if locale != "en":
        value = messages(locale).get(key)
        if isinstance(value, str) and value:
            return value
    return SOURCE_MESSAGES.get(key, fallback)


def page_slug_from_link(link: str) -> str:
    path = link.split("#", 1)[0].split("?", 1)[0].strip("/")
    if path.endswith(".md"):
        path = path[:-3]
    name = Path(path).name
    return "Home" if name == "index" else name


def wiki_slug(slug: str, locale: str = "en") -> str:
    return slug if locale == "en" else f"{slug}-{locale}"


def output_path_for_source(path: Path, locale: str = "en") -> Path:
    slug = "Home" if path.name == "index.md" else path.stem
    return WIKI_DIR / f"{wiki_slug(slug, locale)}.md"


def strip_frontmatter(text: str) -> str:
    return re.sub(r"\A---\s*\n.*?\n---\s*\n?", "", text, flags=re.S)


def github_heading_slug(title: str, used: dict[str, int]) -> str:
    title = re.sub(r"<[^>]+>", "", title)
    title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
    title = re.sub(r"[`*_~]", "", title).strip().lower()
    title = re.sub(r"[^a-z0-9 _-]+", "", title)
    slug = re.sub(r"\s+", "-", title).strip("-") or "section"
    count = used.get(slug, 0)
    used[slug] = count + 1
    return slug if count == 0 else f"{slug}-{count}"


def heading_slugs(text: str) -> list[tuple[int, str]]:
    used: dict[str, int] = {}
    return [(level, github_heading_slug(title, used))
            for _, level, title in markdown_headings(text)]


def markdown_headings(text: str):
    fence = None
    for index, line in enumerate(text.splitlines()):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is not None:
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match:
            yield index, len(match.group(1)), match.group(2)


def add_source_heading_anchors(text: str, source_text: str) -> str:
    source_slugs = heading_slugs(strip_frontmatter(source_text))
    if not source_slugs:
        return text
    index = 0
    out = []
    headings = {line: level for line, level, _ in markdown_headings(text)}
    for line_number, line in enumerate(text.splitlines()):
        if line_number in headings and index < len(source_slugs):
            level, slug = source_slugs[index]
            if level == headings[line_number] and f'id="{slug}"' not in line:
                out.append(f'<a id="{slug}"></a>')
            index += 1
        out.append(line)
    return "\n".join(out)


def convert_link_target(target: str, locale: str) -> str:
    if not target or re.match(r"^(https?:|mailto:|#)", target) or target.startswith("//"):
        return target
    if target.startswith("/docs/"):
        target = target[len("/docs/") :]
    target = target.lstrip("/")
    anchor = ""
    if "#" in target:
        target, anchor = target.split("#", 1)
        anchor = "#" + anchor
    if not target:
        return wiki_slug("Home", locale) + anchor
    if target.startswith("translations/"):
        parts = target.split("/")
        if len(parts) >= 3:
            target = "/".join(parts[2:])
    slug = page_slug_from_link(target)
    return wiki_slug(slug, locale) + anchor


def convert_links(text: str, locale: str) -> str:
    def repl(match: re.Match[str]) -> str:
        prefix, label, target = match.groups()
        return f"{prefix}[{label}]({convert_link_target(target, locale)})"

    return re.sub(r"(!?)\[([^\]]+)\]\(([^)]+)\)", repl, text)


def sync_markdown_file(src: Path, locale: str = "en", source_src: Path | None = None) -> None:
    text = src.read_text(encoding="utf-8")
    source_text = source_src.read_text(encoding="utf-8") if source_src and source_src.exists() else ""
    text = strip_frontmatter(text)
    if locale != "en" and source_text:
        text = add_source_heading_anchors(text, source_text)
    text = convert_links(text, locale)
    queue_output(output_path_for_source(src, locale), text)


def collect_source_files(root: Path) -> list[Path]:
    # Navigation is the source of truth for published sections. Do not silently
    # stop syncing when docs reorganizes its directories again.
    sidebar = read_json(DOCS_DIR / ".vitepress" / "sidebar.json")
    sections = set()
    for link in navigation_links(sidebar):
        relative = link.split("#", 1)[0].split("?", 1)[0].strip("/")
        if not relative:
            continue
        page = root / (relative if relative.endswith(".md") else relative + ".md")
        if not page.is_file():
            raise ValueError(f"Navigation page is missing: {page}")
        sections.add(relative.split("/", 1)[0])
    files = [page for section in sections for page in (root / section).rglob("*.md")]
    return sorted({p for p in files if p.is_file()}, key=lambda p: str(p))


def frontmatter_value(text: str, key: str) -> str:
    match = re.search(rf"^\s*{re.escape(key)}:\s*[\"']?(.*?)[\"']?\s*$", text, re.M)
    return match.group(1).strip() if match else ""


def index_features(text: str) -> list[dict[str, str]]:
    out = []
    current = None
    for line in text.splitlines():
        title = re.match(r"^\s*-\s+title:\s*(.+?)\s*$", line)
        details = re.match(r"^\s+details:\s*(.+?)\s*$", line)
        if title:
            current = {"title": title.group(1).strip(" \"'"), "details": ""}
            out.append(current)
        elif details and current is not None:
            current["details"] = details.group(1).strip(" \"'")
    return out


def nav_items(items: list[dict], locale: str, indent: str = "  ") -> list[str]:
    lines = []
    for item in items:
        text = msg(locale, item["key"], item["text"])
        if "link" in item:
            lines.append(f'{indent}- **[{text}]({wiki_slug(page_slug_from_link(item["link"]), locale)})**')
        else:
            lines.append(f"{indent}- **{text}**")
        lines.extend(nav_items(item.get("items", []), locale, indent + "  "))
    return lines


def write_home(sidebar: list[dict], locale: str = "en") -> None:
    src = DOCS_DIR / "index.md" if locale == "en" else TRANSLATIONS_DIR / locale / "index.md"
    text = src.read_text(encoding="utf-8") if src.exists() else (DOCS_DIR / "index.md").read_text(encoding="utf-8")
    hero_name = frontmatter_value(text, "name") or "MiniOS Wiki"
    hero_text = frontmatter_value(text, "text") or "Reliable and user-friendly portable Linux"
    tagline = frontmatter_value(text, "tagline")
    lines = [f"# {hero_name}", "", f"**{hero_text}**"]
    if tagline:
        lines.extend(["", tagline])
    lines.append("")
    for feature in index_features(text):
        if feature["title"]:
            lines.append(f'- **{feature["title"]}**: {feature["details"]}')
    lines.append("")
    for section in sidebar:
        title = section["text"]
        lines.append(f"## {ICONS.get(title, '📂')} {msg(locale, section['key'], title)}")
        lines.extend(nav_items(section.get("items", []), locale))
        lines.append("")
    lines.extend(
        [
            "## 🌐 Additional Resources",
            "  - **Official Website**: [minios.dev](https://minios.dev)",
            "  - **Source Code**: [GitHub Repository](https://github.com/minios-linux/minios-live)",
            "  - **Download Latest Release**: [GitHub Releases](https://github.com/minios-linux/minios-live/releases)",
            "",
        ]
    )
    queue_output(output_path_for_source(src, locale), "\n".join(lines))


def sidebar_links_for_items(items: list[dict], locale: str, indent: str = "  ") -> list[str]:
    lines = []
    for item in items:
        text = msg(locale, item["key"], item["text"])
        if "link" in item:
            lines.append(f'{indent}- [{text}]({wiki_slug(page_slug_from_link(item["link"]), locale)})')
        else:
            lines.append(f"{indent}- {text}")
        if "items" in item:
            lines.extend(sidebar_links_for_items(item["items"], locale, indent + "  "))
    return lines


def write_sidebar(sidebar: list[dict], locales: list[str]) -> None:
    lines = ["[**🏠 Home**](Home)", ""]
    if locales:
        lines.append("**🌐 Languages**")
        lines.append("  - [English](Home)")
        for locale in locales:
            lines.append(f"  - [{locale}](Home-{locale})")
        lines.append("")
    for locale in ["en"] + locales:
        title = "English" if locale == "en" else locale
        lines.append(f"## {title}")
        for section in sidebar:
            section_title = section["text"]
            lines.append(f"**{ICONS.get(section_title, '📂')} {msg(locale, section['key'], section_title)}**")
            lines.extend(sidebar_links_for_items(section.get("items", []), locale))
            lines.append("")
    queue_output(WIKI_DIR / "_Sidebar.md", "\n".join(lines))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="Report stale or missing pages without writing them")
    args = parser.parse_args()
    OUTPUTS.clear()
    sidebar = read_json(DOCS_DIR / ".vitepress" / "sidebar.json")
    locales = locale_codes()

    for src in collect_source_files(DOCS_DIR):
        sync_markdown_file(src, "en")
    write_home(sidebar, "en")

    for locale in locales:
        root = TRANSLATIONS_DIR / locale
        for src in collect_source_files(root):
            source_src = DOCS_DIR / src.relative_to(root)
            sync_markdown_file(src, locale, source_src)
        write_home(sidebar, locale)

    write_sidebar(sidebar, locales)

    # Render and validate the entire set before writing any pages.
    changed = [path for path, text in OUTPUTS.items()
               if not path.exists() or path.read_text(encoding="utf-8") != text]
    if args.check:
        for path in changed:
            print(f"Out of date: {path.name}")
        print(f"Checked {len(OUTPUTS)} wiki pages; {len(changed)} need synchronization")
        return int(bool(changed))
    for path in changed:
        path.write_text(OUTPUTS[path], encoding="utf-8")

    print(f'Synchronized {len(OUTPUTS)} pages ({len(changed)} changed), English plus {len(locales)} localized wiki sets: {", ".join(locales) or "none"}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
