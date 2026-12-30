#!/usr/bin/env python3
"""Fail if SUMMARY.md or internal Markdown links point at missing files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".github", "scripts", "node_modules"}

MD_LINK = re.compile(r"(?<!!)\[(?:[^\]]*)\]\(([^)]+)\)")
MD_IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
HTML_REF = re.compile(r"""(?:href|src)=["']([^"']+)["']""", re.I)
CONTENT_REF = re.compile(r"""\{%\s*content-ref\s+url=["']([^"']+)["']""")
ASSET_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp4", ".webm", ".md"}


def is_external(href: str) -> bool:
    h = href.strip()
    return h.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#"))


def split_href(raw: str, markdown: bool = True) -> str:
    href = raw.strip()
    if href.startswith("<") and ">" in href:
        href = href[1 : href.index(">")]
    elif markdown:
        href = href.split()[0]
    return href.strip("<>")


def resolve(base: Path, href_path: str) -> Path | None:
    if href_path.startswith("/"):
        target = (ROOT / href_path.lstrip("/")).resolve()
    else:
        target = (base / href_path).resolve()
    options = [target]
    suffix = Path(href_path).suffix.lower()
    if suffix == "":
        options.append(Path(str(target) + ".md"))
        options.append(target / "README.md")
        for ext in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp4"):
            options.append(Path(str(target) + ext))
    for cand in options:
        try:
            cand.relative_to(ROOT)
        except ValueError:
            continue
        if cand.exists():
            return cand
    return None


def iter_markdown() -> list[Path]:
    files = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def strip_fences(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def check_summary() -> list[str]:
    errors: list[str] = []
    summary = ROOT / "SUMMARY.md"
    if not summary.exists():
        return ["SUMMARY.md is missing"]
    text = summary.read_text(encoding="utf-8")
    seen: dict[str, int] = {}
    link_rx = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
    for i, line in enumerate(text.splitlines(), 1):
        for match in link_rx.finditer(line):
            href = split_href(match.group(2))
            if is_external(href):
                continue
            path = href.split("#")[0].split("?")[0]
            if not path:
                continue
            target = (ROOT / path).resolve()
            if not target.is_file():
                errors.append(f"SUMMARY.md:{i}: missing file {path}")
                continue
            key = str(target.relative_to(ROOT))
            if key in seen:
                errors.append(
                    f"SUMMARY.md:{i}: duplicate page {path} (first listed on line {seen[key]})"
                )
            else:
                seen[key] = i
    return errors


def check_markdown() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for path in iter_markdown():
        rel = path.relative_to(ROOT)
        text = strip_fences(path.read_text(encoding="utf-8", errors="replace"))
        items: list[tuple[str, str]] = []
        for match in MD_LINK.finditer(text):
            items.append(("link", split_href(match.group(1))))
        for match in MD_IMAGE.finditer(text):
            items.append(("image", split_href(match.group(1))))
        for match in HTML_REF.finditer(text):
            items.append(("html", split_href(match.group(1), markdown=False)))
        for match in CONTENT_REF.finditer(text):
            items.append(("content-ref", split_href(match.group(1))))
        for kind, href in items:
            if is_external(href):
                continue
            href_path = href.split("#")[0].split("?")[0]
            if not href_path:
                continue
            suffix = Path(href_path).suffix.lower()
            found = resolve(path.parent, href_path)
            if found:
                continue
            # GitBook HTML figures often omit the stored file extension.
            if kind == "html" and suffix == "":
                warnings.append(f"{rel}: unresolved html asset {href}")
                continue
            if kind in {"link", "content-ref"} or suffix in ASSET_EXTS or kind == "image":
                errors.append(f"{rel}: broken {kind} {href}")
            else:
                warnings.append(f"{rel}: unresolved {kind} {href}")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show-warnings", action="store_true")
    args = parser.parse_args()
    errors = check_summary()
    md_errors, warnings = check_markdown()
    errors.extend(md_errors)
    if args.show_warnings and warnings:
        print(f"{len(warnings)} unresolved asset warning(s):")
        for warning in warnings:
            print(f"  {warning}")
    if errors:
        print(f"{len(errors)} broken internal link(s):")
        for err in errors:
            print(f"  {err}")
        return 1
    print("Link check passed: SUMMARY entries and internal links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
