#!/usr/bin/env python3
"""Generate the Managed Agents skill's index from the Qiniu Developer Center llms.txt."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import time
from urllib.error import HTTPError
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import Request, urlopen


BASE_URL = "https://developer.qiniu.com"
PRODUCT_PREFIX = "/products/managed-agents"
SOURCE = f"{BASE_URL}{PRODUCT_PREFIX}/llms.txt"
USER_AGENT = "Qiniu-Managed-Agents-Skill-Docs/1.0"
REPO_ROOT = Path(__file__).resolve().parents[2]
INDEX = REPO_ROOT / "skills/managed-agents/references/INDEX.md"

HEADING_RE = re.compile(r"^##\s+(.+?)\s*$")
ITEM_RE = re.compile(r"^-\s+\[((?:\\[^\]]|[^\]\\])+)\]\(((?:\\[^)\s]|[^)\s\\])+)\)(?:\s*:\s*(.*))?$")
NON_MD_EXT_RE = re.compile(r"\.[A-Za-z][A-Za-z0-9]{0,9}$")
LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)|`(https?://[^`\s]+)`")
UPDATED_AT_SUFFIX_RE = re.compile(r"\s*·\s*更新于\s*\d{4}-\d{2}-\d{2}\s*$")
RETRYABLE_STATUS = {429, 500, 502, 503, 504}


def check_url(url: str) -> str | None:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    message = "request failed"
    for attempt in range(1, 4):
        try:
            with urlopen(request, timeout=15) as response:
                final_url = response.geturl()
                if final_url != url:
                    return f"redirects to {final_url}"
                if response.status != 200:
                    return f"HTTP {response.status}"
                return None
        except HTTPError as error:
            message = f"HTTP {error.code}"
            error.close()
            if error.code not in RETRYABLE_STATUS:
                return message
        except OSError as error:
            message = str(error)
        if attempt < 3:
            time.sleep(attempt)
    return message


def unescape_markdown_link_text(value: str) -> str:
    return re.sub(r"\\([\[\]\\])", r"\1", value)


def unescape_markdown_link_url(value: str) -> str:
    return re.sub(r"\\([()\\])", r"\1", value)


def escape_label(value: str) -> str:
    return re.sub(r"([\\*_{}\[\]`])", r"\\\1", value)


def normalize_doc_url(href: str) -> str:
    url = urljoin(f"{BASE_URL}/", unescape_markdown_link_url(href))
    parts = urlsplit(url)
    expected_netloc = urlsplit(BASE_URL).netloc
    if parts.scheme != "https" or parts.netloc != expected_netloc:
        raise ValueError(f"unexpected documentation link: {url}")

    path = parts.path.rstrip("/")
    if path in (PRODUCT_PREFIX, f"{PRODUCT_PREFIX}.md"):
        path = f"{PRODUCT_PREFIX}.md"
    elif path.startswith(f"{PRODUCT_PREFIX}/"):
        if not path.endswith(".md"):
            leaf = path.rsplit("/", 1)[-1]
            if NON_MD_EXT_RE.search(leaf):
                raise ValueError(f"unexpected non-Markdown documentation link: {url}")
            path = f"{path}.md"
    else:
        raise ValueError(f"documentation link outside {PRODUCT_PREFIX}/: {url}")

    normalized = f"{parts.scheme}://{parts.netloc}{path}"
    if parts.query:
        normalized = f"{normalized}?{parts.query}"
    if parts.fragment:
        normalized = f"{normalized}#{parts.fragment}"
    return quote(normalized, safe=":/?&=#%+@!$,;~")


def normalize_summary(raw_summary: str | None) -> str:
    if not raw_summary:
        return ""
    cleaned = UPDATED_AT_SUFFIX_RE.sub("", raw_summary)
    return " ".join(cleaned.split())


def is_billing_entry(title: str, url: str) -> bool:
    if "计费" in title:
        return True
    slug = urlsplit(url).path.rsplit("/", 1)[-1].lower().removesuffix(".md")
    return "billing" in slug.split("-")


def render_index(llms_text: str) -> str:
    sections: list[tuple[str, list[str]]] = []
    current_heading: str | None = None
    current_items: list[str] = []

    def flush() -> None:
        nonlocal current_heading, current_items
        if current_heading is not None and current_items:
            sections.append((current_heading, current_items))
        current_heading = None
        current_items = []

    for line_no, raw_line in enumerate(llms_text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        heading_match = HEADING_RE.match(line)
        if heading_match:
            flush()
            heading = " ".join(heading_match.group(1).split())
            if "计费" in heading or "购买指南" in heading:
                current_heading = None
            else:
                current_heading = heading
            continue

        if current_heading is None:
            continue

        cleaned_line = UPDATED_AT_SUFFIX_RE.sub("", line).strip()
        item_match = ITEM_RE.match(cleaned_line)
        if not item_match:
            if cleaned_line.startswith("- ["):
                raise ValueError(f"malformed documentation item at llms.txt line {line_no}: {line}")
            continue

        title = " ".join(unescape_markdown_link_text(item_match.group(1)).split())
        if not title:
            raise ValueError(f"documentation llms.txt item at line {line_no} has an empty title")
        url = normalize_doc_url(item_match.group(2))
        if is_billing_entry(title, url):
            continue
        summary = normalize_summary(item_match.group(3))
        entry = f"- [{escape_label(title)}]({url})"
        if summary:
            entry = f"{entry}: {summary}"
        current_items.append(entry)

    flush()

    if not sections:
        raise ValueError("no documentation links found in llms.txt")

    lines = [
        "# Managed Agents 文档索引",
        "",
        f"下列链接均为七牛开发者中心纯 Markdown 直达地址（零跳转），完整机器索引见 [llms.txt]({SOURCE})。",
    ]
    for heading, items in sections:
        lines.extend(["", f"## {heading}", "", *items])

    return "\n".join(lines).rstrip() + "\n"


def collect_links(doc_path: Path, content: str, urls: dict[str, tuple[Path, int]]) -> None:
    expected_netloc = urlsplit(BASE_URL).netloc
    for number, line in enumerate(content.splitlines(), start=1):
        for match in LINK_RE.finditer(line):
            url = match.group(1) or match.group(2)
            if not url:
                continue
            parts = urlsplit(url)
            if parts.netloc != expected_netloc or not parts.path.strip("/"):
                continue
            if "<" in parts.path or ">" in parts.path or "..." in parts.path:
                continue
            urls.setdefault(url, (doc_path, number))


def check_links(index: Path, content: str) -> bool:
    urls: dict[str, tuple[Path, int]] = {}
    collect_links(index, content, urls)

    skill_doc = index.parent.parent / "SKILL.md"
    if skill_doc.exists():
        collect_links(skill_doc, skill_doc.read_text(encoding="utf-8"), urls)

    failed = 0
    with ThreadPoolExecutor(max_workers=4) as executor:
        for url, error in zip(urls, executor.map(check_url, urls)):
            if error is not None:
                source_path, line_no = urls[url]
                print(f"{source_path}:{line_no}: {url}: {error}")
                failed += 1
    print(f"Checked {len(urls)} Managed Agents documentation links. Failed: {failed}.")
    return failed == 0


def fetch_source(source_file: Path | None = None) -> str:
    if source_file is not None:
        return source_file.read_text(encoding="utf-8")

    request = Request(SOURCE, headers={"User-Agent": USER_AGENT})
    last_error: Exception | None = None
    for attempt in range(1, 4):
        try:
            with urlopen(request, timeout=15) as response:
                if response.geturl() != SOURCE:
                    raise ValueError(f"documentation index redirects to {response.geturl()}")
                if response.status != 200:
                    raise ValueError(f"unexpected HTTP status {response.status} for {SOURCE}")
                return response.read().decode("utf-8")
        except HTTPError as error:
            error.close()
            if error.code not in RETRYABLE_STATUS:
                raise ValueError(f"HTTP {error.code} for {SOURCE}") from error
            last_error = error
        except OSError as error:
            last_error = error
        if attempt < 3:
            time.sleep(attempt)
    raise ValueError(f"failed to fetch {SOURCE}: {last_error}")


def main(
    index: Path = INDEX,
    *,
    check: bool = False,
    source_file: Path | None = None,
    skip_link_check: bool = False,
) -> int:
    if check and skip_link_check:
        raise ValueError("--check cannot be combined with --skip-link-check")
    llms_text = fetch_source(source_file)
    updated = render_index(llms_text)
    if not skip_link_check and not check_links(index, updated):
        return 1
    if index.exists() and index.read_bytes() == updated.encode("utf-8"):
        print(f"{index} is up to date.")
        return 0
    if check:
        print(f"{index} differs from the official documentation llms.txt.")
        return 1

    index.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Updated {index}.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing the index.")
    parser.add_argument(
        "--source-file",
        type=Path,
        default=None,
        help="Read llms.txt from a local file instead of fetching over HTTP.",
    )
    parser.add_argument(
        "--skip-link-check",
        action="store_true",
        help="Skip HTTP link verification (for offline generation before docs go live).",
    )
    args = parser.parse_args()
    try:
        raise SystemExit(
            main(
                check=args.check,
                source_file=args.source_file,
                skip_link_check=args.skip_link_check,
            )
        )
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
