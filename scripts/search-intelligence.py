#!/usr/bin/env python3
"""
Build repeatable search-intelligence inventories from the Hugo output.

The inventory command uses only repository-controlled HTML and sitemaps.
The optional gsc command analyzes a user-supplied Search Console export and
never invents missing metrics or volume estimates.
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import statistics
import sys
import tempfile
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


BASE_URL = "https://techcarbonworks.com"
LANGUAGES = {"de", "es", "fr", "ja"}
INVENTORY_COLUMNS = [
    "url",
    "page_type",
    "language",
    "commercial_relevance",
    "indexability_configuration",
    "canonical",
    "sitemap_status",
    "priority",
    "evidence",
    "notes",
    "title",
    "h1",
    "inbound_internal_links",
    "search_console_status",
]
GSC_COLUMNS = ["query", "page", "clicks", "impressions", "ctr", "position"]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.robots = ""
        self.canonical = ""
        self.h1 = []
        self.hrefs = []
        self._in_title = False
        self._in_h1 = False
        self._h1_parts = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attr = {key.lower(): (value or "") for key, value in attrs}
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self._in_h1 = True
            self._h1_parts = []
        elif tag == "meta":
            name = attr.get("name", "").lower()
            if name == "description":
                self.description = attr.get("content", "").strip()
            elif name == "robots":
                self.robots = attr.get("content", "").strip()
        elif tag == "link":
            if attr.get("rel", "").lower() == "canonical":
                self.canonical = attr.get("href", "").strip()
        elif tag == "a" and attr.get("href"):
            self.hrefs.append(attr["href"].strip())

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "title":
            self._in_title = False
        elif tag == "h1" and self._in_h1:
            value = " ".join("".join(self._h1_parts).split())
            if value:
                self.h1.append(value)
            self._in_h1 = False
            self._h1_parts = []

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_h1:
            self._h1_parts.append(data)


def normalize_path(value: str) -> str:
    path = unquote(value or "/")
    if path.startswith(("http://", "https://")):
        path = urlsplit(path).path
    if not path.startswith("/"):
        path = "/" + path
    if "." not in path.rsplit("/", 1)[-1] and not path.endswith("/"):
        path += "/"
    return path


def expected_path(public_dir: Path, html_file: Path) -> str:
    relative = html_file.relative_to(public_dir).as_posix()
    if relative == "index.html":
        return "/"
    if relative.endswith("/index.html"):
        return "/" + relative[: -len("index.html")]
    return "/" + relative


def sitemap_paths(public_dir: Path) -> set[str]:
    paths = set()
    pattern = re.compile(r"<loc>\s*(.*?)\s*</loc>", re.IGNORECASE)
    for sitemap in public_dir.rglob("sitemap*.xml"):
        content = sitemap.read_text(encoding="utf-8", errors="replace")
        for value in pattern.findall(content):
            if value.lower().endswith(".xml"):
                continue
            paths.add(normalize_path(value))
    return paths


def route_language(route: str) -> str:
    first = route.strip("/").split("/", 1)[0]
    return first if first in LANGUAGES else "en"


def without_language(route: str) -> str:
    parts = route.strip("/").split("/", 1)
    if len(parts) == 2 and parts[0] in LANGUAGES:
        return "/" + parts[1]
    return route


def classify(route: str, robots: str) -> tuple[str, str, str, str]:
    """Return page type, commercial relevance, priority and reason."""
    base = without_language(route)
    language = route_language(route)
    if route.startswith(("/tags/", "/categories/")) or "/tags/" in route or "/categories/" in route:
        return "taxonomy", "none", "EXCLUDED", "Intentional noindex taxonomy"
    if base.startswith("/thank-you/"):
        return "confirmation", "conversion support", "EXCLUDED", "Confirmation page"
    if base.startswith("/quality-documentation/"):
        return "evidence-readiness", "trust support", "EXCLUDED", "Evidence pending verification"
    if "noindex" in robots.lower():
        return "excluded", "none", "EXCLUDED", "Robots noindex"
    if base == "/request-a-quote/":
        return "conversion", "direct", "P0", "Primary RFQ destination"
    if base == "/blog/":
        page_type = "content-hub"
        relevance = "supporting"
        priority = "P2"
        reason = "Engineering content hub"
    elif base.startswith("/blog/"):
        if any(token in base for token in ("design", "material", "guide", "layup", "finishes")):
            page_type = "engineering-guide"
            relevance = "supporting"
            priority = "P2"
            reason = "Technical content supports commercial pages"
        else:
            page_type = "informational"
            relevance = "supporting"
            priority = "P3"
            reason = "Informational content"
    elif any(token in base for token in ("robotic-arm", "uav-frames")):
        page_type = "commercial-child"
        relevance = "high"
        priority = "P1"
        reason = "Vertical commercial landing page"
    elif any(token in base for token in ("robotics-", "uav-")):
        page_type = "commercial-category"
        relevance = "high"
        priority = "P1"
        reason = "Vertical commercial category"
    elif "design-for-manufacturability" in base:
        page_type = "commercial-guide"
        relevance = "high"
        priority = "P1"
        reason = "Commercial DFM entry point"
    elif any(
        token in base
        for token in (
            "manufacturing-services",
            "custom-carbon-fiber-parts",
            "cnc-machining",
            "prototyping",
            "mold-making",
            "surface-finishing",
            "shapes",
        )
    ):
        page_type = "commercial-service"
        relevance = "direct"
        priority = "P1"
        reason = "Core manufacturing service"
    elif any(token in base for token in ("aerospace-", "motorsport-")):
        page_type = "commercial-industry"
        relevance = "high"
        priority = "P1"
        reason = "Industry landing page"
    elif base == "/":
        page_type = "commercial-home"
        relevance = "direct"
        priority = "P0"
        reason = "Homepage"
    else:
        page_type = "informational"
        relevance = "low"
        priority = "P3"
        reason = "Supporting page"

    if language != "en" and priority in {"P1", "P2"}:
        priority = "P2"
        reason += "; localized page"
    return page_type, relevance, priority, reason


def internal_target(href: str) -> str | None:
    parsed = urlsplit(href)
    if parsed.scheme in {"mailto", "tel", "javascript"}:
        return None
    if parsed.netloc and parsed.netloc.lower() not in {
        "techcarbonworks.com",
        "www.techcarbonworks.com",
    }:
        return None
    if not parsed.path:
        return None
    return normalize_path(parsed.path)


def build_inventory(public_dir: Path) -> list[dict]:
    sitemap = sitemap_paths(public_dir)
    records = []
    for html_file in sorted(public_dir.rglob("*.html")):
        html = html_file.read_text(encoding="utf-8", errors="replace")
        if re.search(r"http-equiv=[\"']?refresh", html, re.IGNORECASE):
            continue
        parser = PageParser()
        parser.feed(html)
        route = expected_path(public_dir, html_file)
        page_type, relevance, priority, reason = classify(route, parser.robots)
        records.append(
            {
                "route": route,
                "html_file": html_file,
                "parser": parser,
                "page_type": page_type,
                "commercial_relevance": relevance,
                "priority": priority,
                "reason": reason,
            }
        )

    inbound = Counter()
    for record in records:
        for href in record["parser"].hrefs:
            target = internal_target(href)
            if target and target != record["route"]:
                inbound[target] += 1

    rows = []
    for record in records:
        parser = record["parser"]
        route = record["route"]
        robots = parser.robots or "indexable by default"
        include = "included" if route in sitemap else "excluded"
        h1 = parser.h1[0] if parser.h1 else ""
        notes = (
            f"{record['reason']}; {inbound[route]} inbound internal links; "
            f"sitemap={include}; H1={h1 or 'missing'}"
        )
        rows.append(
            {
                "url": BASE_URL + route,
                "page_type": record["page_type"],
                "language": route_language(route),
                "commercial_relevance": record["commercial_relevance"],
                "indexability_configuration": robots,
                "canonical": parser.canonical,
                "sitemap_status": include,
                "priority": record["priority"],
                "evidence": (
                    "Hugo production build; rendered metadata; sitemap membership; "
                    "no Search Console property available"
                ),
                "notes": notes,
                "title": " ".join(parser.title.split()),
                "h1": h1,
                "inbound_internal_links": inbound[route],
                "search_console_status": "UNKNOWN - property unavailable",
            }
        )
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3, "EXCLUDED": 4}
    rows.sort(key=lambda row: (order[row["priority"]], row["language"], row["url"]))
    return rows


def write_csv(path: Path, columns: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def parse_number(value: str, percent: bool = False) -> float:
    text = (value or "").strip()
    has_percent = text.endswith("%")
    text = text.rstrip("%").replace(",", "")
    number = float(text or "0")
    if percent and has_percent:
        number /= 100
    return number


def read_gsc_export(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        aliases = {name.lower().strip(): name for name in (reader.fieldnames or [])}
        missing = [name for name in GSC_COLUMNS if name not in aliases]
        if missing:
            raise ValueError(
                "Search Console export is missing columns: " + ", ".join(missing)
            )
        rows = []
        for raw in reader:
            try:
                rows.append(
                    {
                        "query": raw[aliases["query"]].strip(),
                        "page": normalize_path(raw[aliases["page"]].strip()),
                        "clicks": int(round(parse_number(raw[aliases["clicks"]]))),
                        "impressions": int(
                            round(parse_number(raw[aliases["impressions"]]))
                        ),
                        "ctr": parse_number(raw[aliases["ctr"]], percent=True),
                        "position": parse_number(raw[aliases["position"]]),
                    }
                )
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid Search Console row: {raw}") from exc
    return rows


def position_band(position: float) -> str:
    if position <= 3:
        return "1-3"
    if position <= 7:
        return "4-7"
    if position <= 12:
        return "8-12"
    if position <= 20:
        return "13-20"
    return "21+"


def analyze_gsc(rows: list[dict], min_impressions: int) -> tuple[list[dict], list[dict]]:
    band_ctrs = defaultdict(list)
    for row in rows:
        if row["impressions"] >= min_impressions:
            band_ctrs[position_band(row["position"])].append(row["ctr"])
    medians = {
        band: statistics.median(values)
        for band, values in band_ctrs.items()
        if len(values) >= 3
    }

    opportunities = []
    for row in rows:
        band = position_band(row["position"])
        median_ctr = medians.get(band)
        ctr_ratio = row["ctr"] / median_ctr if median_ctr and median_ctr > 0 else None
        ranking_opportunity = (
            row["impressions"] >= min_impressions and 8 <= row["position"] <= 20
        )
        ctr_opportunity = (
            row["impressions"] >= min_impressions
            and ctr_ratio is not None
            and ctr_ratio < 0.6
        )
        if not ranking_opportunity and not ctr_opportunity:
            continue
        opportunities.append(
            {
                "query": row["query"],
                "page": BASE_URL + row["page"],
                "clicks": row["clicks"],
                "impressions": row["impressions"],
                "ctr_percent": round(row["ctr"] * 100, 2),
                "position": round(row["position"], 2),
                "position_band": band,
                "band_median_ctr_percent": round(median_ctr * 100, 2)
                if median_ctr is not None
                else "",
                "ctr_vs_band_median": round(ctr_ratio, 3)
                if ctr_ratio is not None
                else "",
                "signal": "CTR below empirical band median"
                if ctr_opportunity
                else "Ranking position 8-20",
            }
        )
    opportunities.sort(
        key=lambda row: (-row["impressions"], row["position"], row["query"])
    )

    grouped = defaultdict(list)
    for row in rows:
        grouped[row["query"]].append(row)
    cannibalization = []
    for query, query_rows in grouped.items():
        pages = {row["page"] for row in query_rows}
        total_impressions = sum(row["impressions"] for row in query_rows)
        if len(pages) < 2 or total_impressions < min_impressions:
            continue
        ordered = sorted(query_rows, key=lambda row: (-row["clicks"], row["position"]))
        cannibalization.append(
            {
                "query": query,
                "page_count": len(pages),
                "total_clicks": sum(row["clicks"] for row in query_rows),
                "total_impressions": total_impressions,
                "pages": " | ".join(BASE_URL + row["page"] for row in ordered),
                "best_position": round(min(row["position"] for row in query_rows), 2),
                "status": "CANDIDATE - verify intent separation in Search Console",
            }
        )
    cannibalization.sort(key=lambda row: (-row["total_impressions"], row["query"]))
    return opportunities, cannibalization


def self_test() -> None:
    rows = [
        {"query": "carbon fiber arm", "page": "/a/", "clicks": 1, "impressions": 100, "ctr": 0.01, "position": 9},
        {"query": "carbon fiber arm", "page": "/b/", "clicks": 4, "impressions": 100, "ctr": 0.04, "position": 11},
        {"query": "other", "page": "/c/", "clicks": 8, "impressions": 100, "ctr": 0.08, "position": 9},
        {"query": "third", "page": "/d/", "clicks": 10, "impressions": 100, "ctr": 0.10, "position": 10},
    ]
    opportunities, cannibalization = analyze_gsc(rows, 20)
    assert opportunities
    assert cannibalization and cannibalization[0]["query"] == "carbon fiber arm"
    assert parse_number("12.5%", percent=True) == 0.125
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        assert normalize_path("https://example.com/a") == "/a/"
        output = root / "test.csv"
        write_csv(output, INVENTORY_COLUMNS, [])
        assert output.exists()
        gsc_input = root / "gsc.csv"
        with gsc_input.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=GSC_COLUMNS)
            writer.writeheader()
            writer.writerow(
                {
                    "query": "carbon fiber arm",
                    "page": "/a/",
                    "clicks": "1",
                    "impressions": "100",
                    "ctr": "1%",
                    "position": "9",
                }
            )
        parsed = read_gsc_export(gsc_input)
        assert parsed[0]["ctr"] == 0.01
        assert parsed[0]["page"] == "/a/"
    print("self-test: PASS")


def run_inventory(args) -> int:
    public_dir = Path(args.public_dir)
    if not public_dir.is_dir():
        print(f"ERROR: public directory not found: {public_dir}", file=sys.stderr)
        return 2
    rows = build_inventory(public_dir)
    write_csv(Path(args.output), INVENTORY_COLUMNS, rows)
    counts = Counter(row["priority"] for row in rows)
    print(f"inventory rows: {len(rows)}")
    print("priorities:", ", ".join(f"{key}={counts[key]}" for key in sorted(counts)))
    print(f"output: {args.output}")
    return 0


def run_gsc(args) -> int:
    try:
        rows = read_gsc_export(Path(args.input))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    opportunities, cannibalization = analyze_gsc(rows, args.min_impressions)
    opportunity_columns = [
        "query",
        "page",
        "clicks",
        "impressions",
        "ctr_percent",
        "position",
        "position_band",
        "band_median_ctr_percent",
        "ctr_vs_band_median",
        "signal",
    ]
    cannibalization_columns = [
        "query",
        "page_count",
        "total_clicks",
        "total_impressions",
        "pages",
        "best_position",
        "status",
    ]
    write_csv(Path(args.output), opportunity_columns, opportunities)
    write_csv(Path(args.cannibalization_output), cannibalization_columns, cannibalization)
    print(f"GSC rows: {len(rows)}")
    print(f"opportunity rows: {len(opportunities)}")
    print(f"cannibalization candidates: {len(cannibalization)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    subparsers = parser.add_subparsers(dest="command")

    inventory = subparsers.add_parser("inventory")
    inventory.add_argument("--public-dir", default="public")
    inventory.add_argument("--output", required=True)

    gsc = subparsers.add_parser("gsc")
    gsc.add_argument("--input", required=True)
    gsc.add_argument("--output", required=True)
    gsc.add_argument("--cannibalization-output", required=True)
    gsc.add_argument("--min-impressions", type=int, default=20)

    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.command == "inventory":
        return run_inventory(args)
    if args.command == "gsc":
        return run_gsc(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
