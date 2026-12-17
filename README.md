# Nodriver & Playwright Stealth Antidetect Scraper

[Türkçe Dokümantasyon (README.tr.md)](./README.tr.md) · [Русская документация (README.ru.md)](./README.ru.md)

Clean, minimal Python stealth browser scraping starter combining **Playwright** and **nodriver** with **geo-aligned residential proxies**, WebRTC/SOCKS5 UDP leak testing, and a **60–80% bandwidth-saving** asset blocker.

## What's Inside

- `stealth_playwright.py` — Country-matched `locale` + `timezoneId`, WebRTC leak protection, `AutomationControlled` cleanup, sticky/rotating residential proxy switching, and media/font blocking.
- `nodriver_proxy_auth.py` — CDP-native `nodriver` launcher ready for **IP-whitelisted** Residential (`p1.hasproxy.com:11000/:12000`), Premium Residential (`rs.hasproxy.com:1082`), or Unlimited Residential (`:32123`, SOCKS5 TCP+UDP) gateways without Chrome proxy-auth extension hacks.

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env

python stealth_playwright.py --url https://example.com --country us --sticky 30
```

## Guides & Free Diagnostic Tools

- **[Nodriver Proxy Integration Guide (EN)](https://hasproxy.com/en/integrations/nodriver)** · **[Гайд по Nodriver (RU)](https://hasproxy.com/ru/integrations/nodriver)**
- **[socks5-udp-checker](https://github.com/voltYazilim/socks5-udp-checker)** — Verify real RFC 1928 SOCKS5 UDP (WebRTC STUN / QUIC) support before launching browsers
- [Protocols & SOCKS5 UDP Port Matrix](https://hasproxy.com/en/protocols)
- [HTTP Header Leak Checker](https://hasproxy.com/en/tools/header-checker) · [Bulk Proxy Checker](https://hasproxy.com/en/tools/proxy-checker) · [IP Lookup & ASN Check](https://hasproxy.com/en/tools/ip-lookup)

Built by **[HasProxy](https://hasproxy.com)** — Residential Proxies in 195+ countries from **$1/GB** (never-expiring GB, SOCKS5 UDP, IP whitelist + user:pass auth, Card & Crypto with **+5% crypto bonus**).
