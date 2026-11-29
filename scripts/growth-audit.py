#!/usr/bin/env python3
"""
growth-audit.py - repository-level SEO and conversion readiness checks.

The audit reads the built Hugo output and validates metadata, canonical and
hreflang basics, structured data, images, internal links and indexability.
It is intentionally dependency-free so it can run in the existing GitHub
Actions workflow.

Usage:
  python scripts/growth-audit.py [public_dir] [--json report.json]
  python scripts/growth-audit.py public --fail-on-warnings
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


BASE_URL = "https://techcarbonworks.com/"
SAME_HOSTS = {"techcarbonworks.com", "www.techcarbonworks.com"}
LOCAL_ASSET_ROOT = "/images/"


@dataclass(frozen=True)
class Finding:
    severity: str
    category: str
    page: str
    message: str


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.robots = ""
        self.canonical = ""
        self.hreflang = []
        self.og = {}
        self.headings = []
        self.images = []
        self.hrefs = []
        self.jsonld = []
        self.visible_text = []
        self._in_title = False
        self._in_jsonld = False
        self._json_parts = []
        self._in_style = False

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attr = {key.lower(): (value or "") for key, value in attrs}

        if tag == "title":
            self._in_title = True
        elif tag == "style":
            self._in_style = True
        elif tag == "meta":
            name = attr.get("name", "").lower()
            prop = attr.get("property", "").lower()
            if name == "description":
                self.description = attr.get("content", "").strip()
            elif name == "robots":
                self.robots = attr.get("content", "").strip()
            elif prop.startswith("og:"):
                self.og[prop] = attr.get("content", "").strip()
        elif tag == "link":
            rel = attr.get("rel", "").lower()
            if rel == "canonical":
                self.canonical = attr.get("href", "").strip()
            elif rel == "alternate" and attr.get("hreflang"):
                self.hreflang.append(
                    (attr["hreflang"].strip(), attr.get("href", "").strip())
                )
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append(tag)
        elif tag == "img":
            self.images.append(attr)
        elif tag == "a":
            href = attr.get("href", "").strip()
            if href:
                self.hrefs.append(href)
        elif tag == "script":
            if attr.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._json_parts = []

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "title":
            self._in_title = False
        elif tag == "style":
            self._in_style = False
        elif tag == "script" and self._in_jsonld:
            block = "".join(self._json_parts).strip()
            if block:
                self.jsonld.append(block)
            self._in_jsonld = False
            self._json_parts = []

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self._in_jsonld:
            self._json_parts.append(data)
        elif not self._in_style:
            text = data.strip()
            if text:
                self.visible_text.append(text)


def normalize_path(value: str) -> str:
    path = unquote(value or "/")
    if not path.startswith("/"):
        path = f"/{path}"
    if "." not in path.rsplit("/", 1)[-1] and not path.endswith("/"):
        path += "/"
    return path


def expected_path(public_dir: Path, html_file: Path) -> str:
    relative = html_file.relative_to(public_dir).as_posix()
    if relative == "index.html":
        return "/"
    if relative.endswith("/index.html"):
        return normalize_path("/" + relative[: -len("index.html")])
    return normalize_path("/" + relative)


def route_language(route: str) -> str:
    parts = route.strip("/").split("/")
    return parts[0] if parts and parts[0] in {"de", "es", "fr", "ja"} else "en"


def local_path_exists(public_dir: Path, path: str) -> bool:
    candidate = public_dir / unquote(path).lstrip("/")
    return candidate.is_file() or (candidate / "index.html").is_file()


def same_site_path(href: str) -> str | None:
    parsed = urlsplit(href)
    if parsed.scheme in {"mailto", "tel", "javascript"}:
        return None
    if parsed.scheme and parsed.scheme not in {"http", "https"}:
        return None
    if parsed.netloc and parsed.netloc.lower() not in SAME_HOSTS:
        return None
    if not parsed.path:
        return None
    return normalize_path(parsed.path)


def extract_schema_types(block):
    types = []
    if isinstance(block, dict):
        if block.get("@type"):
            value = block["@type"]
            if isinstance(value, list):
                types.extend(str(item) for item in value)
            else:
                types.append(str(value))
    elif isinstance(block, list):
        for item in block:
            types.extend(extract_schema_types(item))
    return types


def add(findings, severity, category, page, message):
    findings.append(Finding(severity, category, page, message))


def audit(public_dir: Path) -> dict:
    findings: list[Finding] = []
    parsed_pages = {}
    route_counts = Counter()
    inbound = Counter()
    title_groups = defaultdict(list)
    description_groups = defaultdict(list)
    schema_counts = Counter()
    jsonld_blocks = 0
    redirect_pages = 0
    noindex_routes = set()

    html_files = sorted(public_dir.rglob("*.html"))
    if not html_files:
        raise RuntimeError(f"No HTML files found under {public_dir}")

    for html_file in html_files:
        rel = html_file.relative_to(public_dir).as_posix()
        html = html_file.read_text(encoding="utf-8", errors="replace")
        parser = PageParser()
        parser.feed(html)

        if re.search(r"http-equiv=[\"']?refresh", html, flags=re.IGNORECASE):
            redirect_pages += 1
            continue

        parsed_pages[rel] = parser
        route = expected_path(public_dir, html_file)
        route_counts[route] += 1
        title = " ".join(parser.title.split())
        description = " ".join(parser.description.split())
        robots = parser.robots.lower()

        if not title:
            add(findings, "error", "metadata", rel, "Missing title")
        elif "noindex" not in robots and not 15 <= len(title) <= 70:
            add(findings, "warning", "metadata", rel, f"Title length is {len(title)} characters")

        if not description:
            add(findings, "error", "metadata", rel, "Missing meta description")
        elif "noindex" not in robots and len(description) > 160:
            add(findings, "warning", "metadata", rel, f"Description length is {len(description)} characters")

        if title and "noindex" not in robots:
            title_groups[(route_language(route), title)].append(rel)
        if description and "noindex" not in robots:
            description_groups[(route_language(route), description)].append(rel)

        if not parser.canonical:
            add(findings, "error", "canonical", rel, "Missing canonical")
        else:
            canonical_path = normalize_path(urlsplit(parser.canonical).path)
            if canonical_path != route:
                add(
                    findings,
                    "error",
                    "canonical",
                    rel,
                    f"Canonical path {canonical_path} does not match output route {route}",
                )

        if not parser.hreflang:
            add(findings, "warning", "hreflang", rel, "No hreflang alternates")
        elif not any(code == "x-default" for code, _ in parser.hreflang):
            add(findings, "error", "hreflang", rel, "Missing x-default alternate")

        h1_count = parser.headings.count("h1")
        if h1_count != 1 and "noindex" not in robots:
            add(findings, "error", "content", rel, f"Expected one h1, found {h1_count}")

        for required in ("og:title", "og:description", "og:url", "og:image"):
            if not parser.og.get(required):
                add(findings, "error", "social", rel, f"Missing {required}")

        if "noindex" in robots:
            noindex_routes.add(route)

        for image in parser.images:
            src = image.get("src", "")
            if src and src.startswith("/"):
                path = urlsplit(src).path
                if path.startswith(LOCAL_ASSET_ROOT) and not local_path_exists(public_dir, path):
                    add(findings, "error", "images", rel, f"Missing local image: {path}")
            if "alt" not in image:
                add(findings, "error", "images", rel, f"Image without alt attribute: {src}")
            if not image.get("width") or not image.get("height"):
                add(findings, "warning", "images", rel, f"Image without intrinsic dimensions: {src}")

        for href in parser.hrefs:
            target = same_site_path(href)
            if not target:
                continue
            if target.startswith("/cdn-cgi/"):
                continue
            inbound[target] += 1
            if not local_path_exists(public_dir, target):
                add(findings, "error", "links", rel, f"Broken internal link: {target}")

        for block_text in parser.jsonld:
            jsonld_blocks += 1
            try:
                block = json.loads(block_text)
            except json.JSONDecodeError as exc:
                add(findings, "error", "structured-data", rel, f"Invalid JSON-LD: {exc}")
                continue
            types = extract_schema_types(block)
            schema_counts.update(types)
            if "Product" in types:
                add(
                    findings,
                    "warning",
                    "structured-data",
                    rel,
                    "Product schema should not be used without offer, review or pricing data",
                )

        if not parser.jsonld and "noindex" not in robots:
            add(findings, "error", "structured-data", rel, "No JSON-LD on indexable page")

    for title, pages in title_groups.items():
        if len(pages) > 1:
            for page in pages:
                add(findings, "warning", "metadata", page, f"Duplicate title shared by {len(pages)} pages")

    for description, pages in description_groups.items():
        if len(pages) > 1:
            for page in pages:
                add(
                    findings,
                    "warning",
                    "metadata",
                    page,
                    f"Duplicate description shared by {len(pages)} pages",
                )

    content_routes = {
        route
        for route in route_counts
        if not route.startswith(("/tags/", "/categories/"))
        and route not in {"/", "/thank-you/"}
    }
    for route in sorted(content_routes):
        if route in noindex_routes:
            continue
        if inbound[route] == 0:
            add(findings, "warning", "links", route, "No inbound internal links detected")

    sitemap_urls = set()
    for sitemap in public_dir.glob("sitemap*.xml"):
        text = sitemap.read_text(encoding="utf-8", errors="replace")
        for loc in re.findall(r"<loc>(.*?)</loc>", text):
            if loc.lower().endswith(".xml"):
                continue
            sitemap_urls.add(normalize_path(urlsplit(loc).path))
    for route in noindex_routes & sitemap_urls:
        add(
            findings,
            "warning",
            "indexability",
            route,
            "Noindex page is listed in the generated sitemap",
        )

    summary = {
        "html_files": len(html_files),
        "redirect_pages": redirect_pages,
        "checked_pages": len(parsed_pages),
        "unique_routes": len(route_counts),
        "jsonld_blocks": jsonld_blocks,
        "schema_types": dict(schema_counts.most_common()),
        "errors": sum(f.severity == "error" for f in findings),
        "warnings": sum(f.severity == "warning" for f in findings),
        "findings": [asdict(f) for f in findings],
    }
    return summary


def print_report(report: dict):
    print("=" * 72)
    print("TechCarbonWorks SEO Growth Audit")
    print("=" * 72)
    print(f"HTML files:       {report['html_files']}")
    print(f"Redirect pages:   {report['redirect_pages']}")
    print(f"Indexable checks: {report['checked_pages']}")
    print(f"Unique routes:    {report['unique_routes']}")
    print(f"JSON-LD blocks:   {report['jsonld_blocks']}")
    print(f"Errors:           {report['errors']}")
    print(f"Warnings:         {report['warnings']}")

    if report["schema_types"]:
        print("\nSchema types:")
        for schema_type, count in report["schema_types"].items():
            print(f"  {schema_type}: {count}")

    if report["findings"]:
        print("\nFindings:")
        for item in report["findings"]:
            print(
                f"  [{item['severity'].upper()}] {item['category']} "
                f"{item['page']}: {item['message']}"
            )

    print("\nSTATUS:", "FAIL" if report["errors"] else "PASS")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("public_dir", nargs="?", default="public")
    parser.add_argument("--json", dest="json_path")
    parser.add_argument("--fail-on-warnings", action="store_true")
    args = parser.parse_args()

    public_dir = Path(args.public_dir)
    if not public_dir.is_dir():
        print(f"ERROR: Directory not found: {public_dir}", file=sys.stderr)
        return 2

    try:
        report = audit(public_dir)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print_report(report)
    if args.json_path:
        Path(args.json_path).write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    failed = report["errors"] > 0 or (args.fail_on_warnings and report["warnings"] > 0)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
