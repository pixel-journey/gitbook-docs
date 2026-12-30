#!/usr/bin/env python3
"""Rewrite broken internal Markdown links to repo-root targets when unique."""

from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".github", "scripts", "node_modules"}
LINK = re.compile(r"(!?\[[^\]]*\]\()([^)]+)(\))")
CONTENT_REF = re.compile(r"""(\{%\s*content-ref\s+url=["'])([^"']+)(["'])""")

MANUAL = {
    ("education/getting-set-up-on-evm/marketplaces/README.md", "zora.md"): "https://zora.co",
    ("education/getting-set-up-on-xpr/wallets/README.md", "metal-pay-101.md"): "../xpr-wallets.md",
    ("education/getting-set-up-on-xpr/wallets/README.md", "webauth-101.md"): "../xpr-wallets.md",
    ("education/px-labs/README.md", "px-landing/README.md"): "../../pxlabs/px-landing/README.md",
    ("education/px-labs/README.md", "px-learn/README.md"): "../../pxlabs/px-learn/README.md",
    ("education/px-labs/README.md", "px-market/README.md"): "../../pxlabs/px-market/README.md",
    ("education/px-labs/README.md", "px-staking/README.md"): "../../pxlabs/px-staking/README.md",
    ("education/px-labs/README.md", "px-swap/README.md"): "../../pxlabs/px-swap/README.md",
    ("getting-started/common-pixel-pitfalls.md", "season-1/"): "../season-1/season-1-wax.md",
    ("journey-use-cases/for-you.md", "roadmap-summary.md"): "../introduction/roadmap-summary.md",
}


def is_external(href: str) -> bool:
    return href.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#"))


def split_href(raw: str) -> tuple[str, str]:
    text = raw.strip()
    title = ""
    if text.startswith("<") and ">" in text:
        end = text.index(">")
        href = text[1:end]
        title = text[end + 1 :]
        return href, title
    parts = text.split(None, 1)
    href = parts[0]
    title = (" " + parts[1]) if len(parts) > 1 else ""
    return href, title


def resolve_existing(base: Path, href_path: str) -> Path | None:
    if href_path.startswith("/"):
        target = (ROOT / href_path.lstrip("/")).resolve()
    else:
        target = (base / href_path).resolve()
    options = [target]
    if not href_path.endswith(".md"):
        options.append(Path(str(target) + ".md"))
        options.append(target / "README.md")
    for cand in options:
        try:
            cand.relative_to(ROOT)
        except ValueError:
            continue
        if cand.exists():
            return cand
    return None


def root_target(href_path: str) -> Path | None:
    cleaned = href_path.lstrip("./")
    options = [ROOT / cleaned]
    if cleaned.endswith("/"):
        options.append(ROOT / cleaned / "README.md")
    elif not cleaned.endswith(".md"):
        options.append(ROOT / (cleaned + ".md"))
        options.append(ROOT / cleaned / "README.md")
    for cand in options:
        if cand.exists():
            return cand if cand.is_file() else (cand / "README.md" if (cand / "README.md").exists() else None)
    return None


def relpath(from_file: Path, target: Path) -> str:
    rel = Path(os.path.relpath(target, from_file.parent)).as_posix()
    return rel


def rewrite_href(path: Path, href: str) -> str | None:
    raw_href, title = split_href(href)
    if is_external(raw_href):
        return None
    href_path, frag = (raw_href.split("#", 1) + [""])[:2]
    href_path, query = (href_path.split("?", 1) + [""])[:2]
    if not href_path:
        return None
    rel = str(path.relative_to(ROOT))
    manual = MANUAL.get((rel, href_path))
    if manual:
        new = manual
        if frag:
            new += "#" + frag
        return new + title
    if resolve_existing(path.parent, href_path):
        return None
    target = root_target(href_path)
    if target is None:
        # try walking extra parents for paths that already include ../
        return None
    new = relpath(path, target)
    if href_path.endswith("/") and target.name == "README.md":
        new = relpath(path, target)
    if query:
        new += "?" + query
    if frag:
        new += "#" + frag
    return new + title


def process_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    changed = False

    def repl_link(match: re.Match[str]) -> str:
        nonlocal changed
        new = rewrite_href(path, match.group(2))
        if new is None:
            return match.group(0)
        changed = True
        return f"{match.group(1)}{new}{match.group(3)}"

    def repl_ref(match: re.Match[str]) -> str:
        nonlocal changed
        new = rewrite_href(path, match.group(2))
        if new is None:
            return match.group(0)
        changed = True
        return f"{match.group(1)}{new}{match.group(3)}"

    updated = LINK.sub(repl_link, original)
    updated = CONTENT_REF.sub(repl_ref, updated)
    if changed:
        path.write_text(updated, encoding="utf-8")
    return changed


def main() -> None:
    changed_files = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "SUMMARY.md" and path.parent == ROOT:
            continue
        if process_file(path):
            changed_files.append(str(path.relative_to(ROOT)))
    print(f"updated {len(changed_files)} files")
    for name in changed_files:
        print(name)


if __name__ == "__main__":
    main()
