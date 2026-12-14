#!/usr/bin/env python3
"""
Stealth antidetect Playwright scraper with:
- Country-matched residential proxy (sticky or rotating)
- Timezone + locale alignment matching proxy country
- WebRTC leak mitigation + automation flag cleanup
- Bandwidth-saving media/font blocker (cuts GB usage 60-80%)

Usage:
    python stealth_playwright.py --url https://example.com --country de --sticky 30
"""
import argparse
import asyncio
import os
import uuid
from playwright.async_api import async_playwright

GEO_PROFILES = {
    "us": ("en-US", "America/New_York"),
    "gb": ("en-GB", "Europe/London"),
    "de": ("de-DE", "Europe/Berlin"),
    "fr": ("fr-FR", "Europe/Paris"),
    "tr": ("tr-TR", "Europe/Istanbul"),
    "jp": ("ja-JP", "Asia/Tokyo"),
    "br": ("pt-BR", "America/Sao_Paulo"),
}

STEALTH_INIT_JS = """
Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
window.chrome = window.chrome || { runtime: {} };
"""


async def scrape(url: str, country: str, sticky_minutes: int, save_bandwidth: bool):
    host = os.environ.get("PROXY_HOST", "rs.hasproxy.com")
    port = os.environ.get("PROXY_HTTP_PORT", "8082")
    user = os.environ["PROXY_USER"]
    password = os.environ["PROXY_PASS"]

    session_id = uuid.uuid4().hex[:10]
    proxy_user = (
        f"{user}+country={country}+mode=normal+session={session_id}+time={sticky_minutes}"
        if sticky_minutes > 0
        else f"{user}+country={country}+mode=fast"
    )
    locale, tz = GEO_PROFILES.get(country, ("en-US", "America/New_York"))

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--webrtc-ip-handling-policy=disable_non_proxied_udp",
            ],
        )
        context = await browser.new_context(
            proxy={"server": f"http://{host}:{port}", "username": proxy_user, "password": password},
            locale=locale,
            timezone_id=tz,
            viewport={"width": 1366, "height": 768},
        )
        await context.add_init_script(STEALTH_INIT_JS)
        page = await context.new_page()

        if save_bandwidth:
            await page.route(
                "**/*",
                lambda r: r.abort() if r.request.resource_type in ("image", "font", "media") else r.continue_(),
            )

        await page.goto("https://hasproxy.com/api/tools/my-ip", wait_until="domcontentloaded")
        print("Exit IP check:", await page.inner_text("body"))

        await page.goto(url, wait_until="domcontentloaded", timeout=45000)
        print("Page title:", await page.title())
        await browser.close()


def main():
    ap = argparse.ArgumentParser(description="Stealth Playwright scraper with residential proxies")
    ap.add_argument("--url", default="https://example.com")
    ap.add_argument("--country", default=os.environ.get("PROXY_COUNTRY", "us"))
    ap.add_argument("--sticky", type=int, default=30, help="Sticky TTL in minutes (0 = rotating)")
    ap.add_argument("--no-block-media", action="store_true")
    args = ap.parse_args()
    asyncio.run(scrape(args.url, args.country.lower(), args.sticky, not args.no_block_media))


if __name__ == "__main__":
    main()
