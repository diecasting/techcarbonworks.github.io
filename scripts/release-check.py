#!/usr/bin/env python3
"""
release-check.py - cumulative release checks for the TechCarbonWorks candidate.

Complements the general SEO/schema/growth audits with checks that are specific
to commercial release safety: required candidate URLs, RFQ attribution fields,
confirmation-page indexability, staged analytics state, sitemap membership, and
obvious tracked-secret patterns.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path


REQUIRED_INDEXABLE = {
    "/": "index.html",
    "/carbon-fiber-manufacturing-services/": "carbon-fiber-manufacturing-services/index.html",
    "/custom-carbon-fiber-parts-manufacturer/": "custom-carbon-fiber-parts-manufacturer/index.html",
    "/carbon-fiber-prototyping-services/": "carbon-fiber-prototyping-services/index.html",
    "/cnc-machining-carbon-fiber-parts/": "cnc-machining-carbon-fiber-parts/index.html",
    "/carbon-fiber-design-for-manufacturability/": "carbon-fiber-design-for-manufacturability/index.html",
    "/carbon-fiber-robotic-arm-components/": "carbon-fiber-robotic-arm-components/index.html",
    "/carbon-fiber-uav-frames-and-structures/": "carbon-fiber-uav-frames-and-structures/index.html",
    "/robotics-carbon-fiber-parts-manufacturer/": "robotics-carbon-fiber-parts-manufacturer/index.html",
    "/uav-carbon-fiber-components-manufacturer/": "uav-carbon-fiber-components-manufacturer/index.html",
    "/blog/carbon-fiber-robot-arm-design/": "blog/carbon-fiber-robot-arm-design/index.html",
    "/blog/carbon-fiber-drone-frame-design/": "blog/carbon-fiber-drone-frame-design/index.html",
    "/blog/carbon-fiber-material-selection-guide/": "blog/carbon-fiber-material-selection-guide/index.html",
}

RFQ_ROUTES = {
    "/": "index.html",
    "/request-a-quote/": "request-a-quote/index.html",
    "/carbon-fiber-design-for-manufacturability/": "carbon-fiber-design-for-manufacturability/index.html",
    "/blog/carbon-fiber-robot-arm-design/": "blog/carbon-fiber-robot-arm-design/index.html",
    "/blog/carbon-fiber-drone-frame-design/": "blog/carbon-fiber-drone-frame-design/index.html",
    "/blog/carbon-fiber-material-selection-guide/": "blog/carbon-fiber-material-selection-guide/index.html",
}

CONFIRMATION_ROUTES = {
    "/thank-you/": "thank-you/index.html",
    "/de/thank-you/": "de/thank-you/index.html",
    "/es/thank-you/": "es/thank-you/index.html",
    "/fr/thank-you/": "fr/thank-you/index.html",
    "/ja/thank-you/": "ja/thank-you/index.html",
}

EVIDENCE_ROUTE = "/quality-documentation/"
EVIDENCE_FILE = "quality-documentation/index.html"

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:api[_-]?key|client[_-]?secret|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]


@dataclass(frozen=True)
class Finding:
    severity: str
    category: str
    message: str


class ReleaseParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.robots = ""
        self.canonical = ""
        self.forms = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        attr = {name.lower(): (value or "") for name, value in attrs}
        if tag == "meta" and attr.get("name", "").lower() == "robots":
            self.robots = attr.get("content", "")
        elif tag == "link" and attr.get("rel", "").lower() == "canonical":
            self.canonical = attr.get("href", "")
        elif tag == "form" and "rfq-form" in attr.get("class", "").split():
            self._form = {
                "action": attr.get("action", ""),
                "enctype": attr.get("enctype", ""),
                "inputs": [],
                "has_attachment_notice": False,
            }
        elif tag in {"input", "textarea"} and self._form is not None:
            self._form["inputs"].append(attr)
        elif self._form is not None and "rfq-attachment-note" in attr.get("class", "").split():
            self._form["has_attachment_notice"] = True

    def handle_endtag(self, tag):
        if tag == "form" and self._form is not None:
            self.forms.append(self._form)
            self._form = None


def parse_page(path: Path) -> ReleaseParser:
    parser = ReleaseParser()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    return parser


def sitemap_urls(public_dir: Path) -> set[str]:
    urls = set()
    for sitemap in public_dir.glob("sitemap*.xml"):
        content = sitemap.read_text(encoding="utf-8", errors="replace")
        urls.update(re.findall(r"<loc>(.*?)</loc>", content))
    for sitemap in public_dir.glob("*/sitemap.xml"):
        content = sitemap.read_text(encoding="utf-8", errors="replace")
        urls.update(re.findall(r"<loc>(.*?)</loc>", content))
    return urls


def tracked_text_files(repo_root: Path):
    try:
        output = subprocess.check_output(
            ["git", "-C", str(repo_root), "ls-files", "-z"],
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return []

    files = []
    for raw in output.split(b"\0"):
        if not raw:
            continue
        path = repo_root / raw.decode("utf-8", errors="replace")
        if not path.is_file() or path.stat().st_size > 1_000_000:
            continue
        if path.suffix.lower() in {".webp", ".jpg", ".jpeg", ".png", ".gif", ".woff", ".woff2"}:
            continue
        files.append(path)
    return files


def check(repo_root: Path, public_dir: Path) -> dict:
    findings = []

    def add(severity, category, message):
        findings.append(Finding(severity, category, message))

    urls = sitemap_urls(public_dir)

    for route, rel_path in REQUIRED_INDEXABLE.items():
        page_path = public_dir / rel_path
        if not page_path.is_file():
            add("error", "required-page", f"Missing required route {route}")
            continue
        page = parse_page(page_path)
        if "noindex" in page.robots.lower():
            add("error", "required-page", f"Required commercial route is noindex: {route}")
        url = f"https://techcarbonworks.com{route}"
        if url not in urls:
            add("error", "sitemap", f"Required commercial route is absent from sitemap: {route}")

    for route, rel_path in RFQ_ROUTES.items():
        page_path = public_dir / rel_path
        if not page_path.is_file():
            add("error", "rfq", f"RFQ page missing: {route}")
            continue
        page = parse_page(page_path)
        if len(page.forms) != 1:
            add("error", "rfq", f"{route} should contain exactly one RFQ form, found {len(page.forms)}")
            continue
        form = page.forms[0]
        if not form["action"].startswith("https://formspree.io/f/"):
            add("error", "rfq", f"{route} has an unexpected form endpoint")
        if form["enctype"] != "multipart/form-data":
            add("error", "rfq", f"{route} form is missing multipart encoding")

        by_name = {item.get("name", ""): item for item in form["inputs"]}
        for required in ("_next", "_language", "source_page", "name", "company", "email", "project_details"):
            if required not in by_name:
                add("error", "rfq", f"{route} form is missing field {required}")
        for required in ("name", "company", "email", "project_details"):
            if required in by_name and "required" not in by_name[required]:
                add("error", "rfq", f"{route} field {required} is not required")
        if "_next" in by_name and not by_name["_next"].get("value", "").endswith("/thank-you/"):
            add("error", "rfq", f"{route} form has an invalid localized confirmation URL")
        if not form["has_attachment_notice"]:
            add("error", "rfq", f"{route} is missing the email-attachments notice")
        if "attachment" in by_name or any(item.get("type") == "file" for item in form["inputs"]):
            add("error", "rfq", f"{route} still contains a file-upload control")

    for route, rel_path in CONFIRMATION_ROUTES.items():
        page_path = public_dir / rel_path
        if not page_path.is_file():
            add("error", "confirmation", f"Missing confirmation page {route}")
            continue
        page = parse_page(page_path)
        if "noindex" not in page.robots.lower():
            add("error", "confirmation", f"Confirmation page is not noindex: {route}")
        if f"https://techcarbonworks.com{route}" in urls:
            add("error", "confirmation", f"Confirmation page is in sitemap: {route}")

    evidence_path = public_dir / EVIDENCE_FILE
    if not evidence_path.is_file():
        add("error", "evidence", "Evidence documentation page is missing")
    else:
        evidence_page = parse_page(evidence_path)
        if "noindex" not in evidence_page.robots.lower():
            add("error", "evidence", "Candidate evidence page must remain noindex until verified")
        if f"https://techcarbonworks.com{EVIDENCE_ROUTE}" in urls:
            add("error", "evidence", "Noindex evidence page appears in a sitemap")

    config_path = repo_root / "config" / "_default" / "params.toml"
    try:
        config = tomllib.loads(config_path.read_text(encoding="utf-8"))
        enabled = config.get("analytics", {}).get("enable_rfq_events")
        if enabled is not False:
            add("error", "analytics", "RFQ event instrumentation must remain inactive by default")
    except Exception as exc:
        add("error", "analytics", f"Could not validate analytics configuration: {exc}")

    rfq_forms_discovered = 0
    for html_file in public_dir.rglob("*.html"):
        content = html_file.read_text(encoding="utf-8", errors="replace")
        if "analytics-events" in content or "__TCW_ANALYTICS__" in content:
            add("error", "analytics", f"Staged analytics loaded while disabled: {html_file.relative_to(public_dir)}")
        page = parse_page(html_file)
        for form in page.forms:
            rfq_forms_discovered += 1
            if not form["has_attachment_notice"]:
                add(
                    "error",
                    "rfq",
                    f"RFQ form lacks attachment instructions: {html_file.relative_to(public_dir)}",
                )
            if any(
                item.get("name") == "attachment" or item.get("type") == "file"
                for item in form["inputs"]
            ):
                add(
                    "error",
                    "rfq",
                    f"RFQ form still contains a file upload: {html_file.relative_to(public_dir)}",
                )

    for forbidden in ("/tags/", "/categories/", "/thank-you/", EVIDENCE_ROUTE):
        candidates = [url for url in urls if forbidden in url]
        if candidates:
            add("error", "sitemap", f"Noindex route pattern present in sitemap: {forbidden}")

    for path in tracked_text_files(repo_root):
        name = path.name.lower()
        if name == ".env" or path.suffix.lower() in {".pem", ".key"}:
            add("error", "secrets", f"Sensitive file type is tracked: {path.relative_to(repo_root)}")
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                add("error", "secrets", f"Potential secret pattern in {path.relative_to(repo_root)}")
                break

    summary = {
        "sitemap_urls": len(urls),
        "required_routes": len(REQUIRED_INDEXABLE),
        "rfq_routes": len(RFQ_ROUTES),
        "rfq_forms_discovered": rfq_forms_discovered,
        "confirmation_routes": len(CONFIRMATION_ROUTES),
        "errors": sum(f.severity == "error" for f in findings),
        "warnings": sum(f.severity == "warning" for f in findings),
        "findings": [asdict(f) for f in findings],
    }
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("public_dir", nargs="?", default="public")
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--json")
    args = parser.parse_args()

    public_dir = Path(args.public_dir)
    repo_root = Path(args.repo_root)
    if not public_dir.is_dir():
        print(f"ERROR: Public directory not found: {public_dir}", file=sys.stderr)
        return 2

    report = check(repo_root.resolve(), public_dir.resolve())
    print("=" * 72)
    print("TechCarbonWorks Cumulative Release Check")
    print("=" * 72)
    print(f"Sitemap URLs:       {report['sitemap_urls']}")
    print(f"Required routes:    {report['required_routes']}")
    print(f"RFQ routes:         {report['rfq_routes']}")
    print(f"RFQ forms:          {report['rfq_forms_discovered']}")
    print(f"Confirmation pages: {report['confirmation_routes']}")
    print(f"Errors:             {report['errors']}")
    print(f"Warnings:           {report['warnings']}")

    for finding in report["findings"]:
        print(
            f"  [{finding['severity'].upper()}] {finding['category']}: "
            f"{finding['message']}"
        )
    print("\nSTATUS:", "FAIL" if report["errors"] else "PASS")

    if args.json:
        Path(args.json).write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
