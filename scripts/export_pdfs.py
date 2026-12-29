#!/usr/bin/env python3
"""Export branded RevealJS slide PDFs and workbook module PDFs for BSC 495.

Serves `_book/` locally over an ephemeral localhost port and uses headless
Chromium (via Playwright) so Google/local Roboto fonts, Bio-Indigo/Genomic
Green backgrounds, logos, tables, and print CSS render accurately.
"""

from __future__ import annotations

import base64
import functools
import http.server
import os
import shutil
import socketserver
import sys
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
BOOK_DIR = REPO_ROOT / "_book"
PDF_DIR = REPO_ROOT / "pdf"
LOGO_PATH = REPO_ROOT / "BSC495logo-transparent.png"
MODULES = [
    (0, "Getting Started & Data Management"),
    (1, "Fungal Sampling"),
    (2, "Fungal Isolation"),
    (3, "Phenotypic Assays"),
    (4, "DNA Sequencing"),
    (5, "Tissue Preparation"),
    (6, "Sample Submission"),
    (7, "Genomic Analyses"),
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        pass


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def start_server(directory: Path) -> tuple[ReusableTCPServer, int, threading.Thread]:
    handler = functools.partial(QuietHandler, directory=str(directory))
    server = ReusableTCPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port, thread


def logo_data_uri() -> str:
    if not LOGO_PATH.exists():
        return ""
    encoded = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def find_chrome() -> str | None:
    for candidate in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if Path(candidate).exists():
            return candidate
    return None


def sync_assets_to_book() -> None:
    if not BOOK_DIR.exists():
        raise FileNotFoundError(f"Missing {BOOK_DIR}. Run `quarto render --to html` first.")
    for css_name in ("module-slides.css",):
        src = REPO_ROOT / css_name
        if src.exists():
            shutil.copy2(src, BOOK_DIR / css_name)
    for num, _ in MODULES:
        html_src = REPO_ROOT / f"module{num}-slides.html"
        files_src = REPO_ROOT / f"module{num}-slides_files"
        if html_src.exists():
            shutil.copy2(html_src, BOOK_DIR / html_src.name)
        if files_src.exists():
            dst = BOOK_DIR / files_src.name
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(files_src, dst)


def build_header_template(num: int, title: str, logo_uri: str) -> str:
    logo_html = (
        f'<img src="{logo_uri}" alt="" style="height:20px;width:auto;margin-right:8px;vertical-align:middle;" />'
        if logo_uri
        else ""
    )
    return f"""
<div style="width:100%;box-sizing:border-box;padding:0 0.6in 4px 0.6in;
            font-family:'Roboto',sans-serif;font-size:8px;color:#243570;
            border-bottom:2px solid #4156A1;display:flex;align-items:center;
            justify-content:space-between;">
  <span style="display:flex;align-items:center;font-weight:700;letter-spacing:0.02em;">
    {logo_html}BSC 495: The Hidden World's Code
  </span>
  <span style="color:#00684f;font-weight:600;">Module {num}: {title}</span>
</div>
""".strip()


def build_footer_template() -> str:
    return """
<div style="width:100%;box-sizing:border-box;padding:4px 0.6in 0 0.6in;
            font-family:'Roboto',sans-serif;font-size:8px;color:#3c435a;
            border-top:1px solid #cfd8ee;display:flex;align-items:center;
            justify-content:space-between;">
  <span>NC State Department of Biological Sciences &bull; CC BY 4.0 Carlos C. Goller</span>
  <span style="font-weight:600;color:#243570;">Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
</div>
""".strip()


def main() -> int:
    sync_assets_to_book()
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    book_pdf_dir = BOOK_DIR / "pdf"
    book_pdf_dir.mkdir(parents=True, exist_ok=True)

    chrome_path = find_chrome()
    logo_uri = logo_data_uri()
    server, port, _thread = start_server(BOOK_DIR)
    base_url = f"http://127.0.0.1:{port}"
    print(f"Serving {BOOK_DIR} at {base_url}")

    launch_kwargs: dict[str, object] = {
        "headless": True,
        "args": ["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"],
    }
    if chrome_path:
        launch_kwargs["executable_path"] = chrome_path

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(**launch_kwargs)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page = context.new_page()
            page.set_default_timeout(45000)

            # 1. Export all 8 RevealJS slide decks
            for num, title in MODULES:
                url = f"{base_url}/module{num}-slides.html?print-pdf"
                out_path = PDF_DIR / f"module{num}-slides.pdf"
                print(f"[Slides PDF] Module {num}: {title} -> {out_path.relative_to(REPO_ROOT)}")
                page.goto(url, wait_until="networkidle")
                page.wait_for_function(
                    "() => window.Reveal && typeof window.Reveal.isReady === 'function' && window.Reveal.isReady()",
                    timeout=30000,
                )
                page.evaluate("() => document.fonts.ready")
                time.sleep(0.4)
                # Ensure every .pdf-page wrapper displays the BSC 495 logo in print-pdf exports
                page.evaluate(
                    """() => {
                        const orig = document.querySelector('img.slide-logo');
                        if (!orig) return;
                        const src = orig.getAttribute('src');
                        document.querySelectorAll('.reveal .pdf-page').forEach(pg => {
                            if (pg.querySelector('img.slide-logo')) return;
                            const clone = document.createElement('img');
                            clone.src = src;
                            clone.className = 'slide-logo pdf-page-logo';
                            clone.setAttribute('alt', "BSC 495: The Hidden World's Code logo");
                            pg.appendChild(clone);
                        });
                    }"""
                )
                time.sleep(0.15)
                loaded_fonts = page.evaluate(
                    "() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family)"
                )
                page.pdf(
                    path=str(out_path),
                    print_background=True,
                    prefer_css_page_size=True,
                    margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                )
                shutil.copy2(out_path, book_pdf_dir / out_path.name)
                print(f"   saved {out_path.stat().st_size:,} bytes | fonts: {sorted(set(loaded_fonts))}")

            # 2. Export all 8 workbook module PDFs
            for num, title in MODULES:
                url = f"{base_url}/module{num}.html"
                out_path = PDF_DIR / f"module{num}.pdf"
                print(f"[Module PDF] Module {num}: {title} -> {out_path.relative_to(REPO_ROOT)}")
                page.goto(url, wait_until="networkidle")
                page.emulate_media(media="print")
                page.evaluate("() => document.fonts.ready")
                time.sleep(0.25)
                page.pdf(
                    path=str(out_path),
                    format="Letter",
                    landscape=False,
                    print_background=True,
                    display_header_footer=True,
                    header_template=build_header_template(num, title, logo_uri),
                    footer_template=build_footer_template(),
                    margin={"top": "0.65in", "right": "0.6in", "bottom": "0.65in", "left": "0.6in"},
                )
                shutil.copy2(out_path, book_pdf_dir / out_path.name)
                print(f"   saved {out_path.stat().st_size:,} bytes")

            browser.close()
    finally:
        server.shutdown()
        server.server_close()

    print("All 16 PDFs exported cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
