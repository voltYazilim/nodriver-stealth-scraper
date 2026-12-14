# Nodriver & Playwright Stealth Antidetect Scraper

[Türkçe Dokümantasyon (README.tr.md)](./README.tr.md)

Clean, minimal Python stealth browser scraping starter combining **Playwright** and **nodriver** with **geo-aligned residential proxies**, WebRTC leak protection, and a **60–80% bandwidth-saving** asset blocker.

## What's Inside

- `stealth_playwright.py` — Country-matched `locale` + `timezoneId`, WebRTC UDP leak protection, `AutomationControlled` cleanup, sticky/rotating residential proxy switching, and media/font blocking.
- `nodriver_proxy_auth.py` — CDP-native `nodriver` launcher ready for IP-whitelisted residential gateways without browser extensions.

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env

python stealth_playwright.py --url https://example.com --country de --sticky 30
```

## Verify Leaks & Proxy Quality (Free Online Tools)

- [HTTP Header Leak Checker](https://hasproxy.com/en/tools/header-checker) — verify zero `Via` / `X-Forwarded-For` exposure
- [Bulk Proxy Checker](https://hasproxy.com/en/tools/proxy-checker) — test up to 200 proxies at once
- [IP Lookup & ASN Check](https://hasproxy.com/en/tools/ip-lookup) — confirm clean residential ASN
- [Web Scraping Residential Proxy Guide](https://hasproxy.com/en/use-cases/web-scraping)

Built by **[HasProxy](https://hasproxy.com)** — Residential Proxies in 195+ countries starting at **$1/GB** (never-expiring GB, IP whitelist + user:pass auth, HTTP/SOCKS5, Card & Crypto).
