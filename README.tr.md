# Nodriver & Playwright Stealth Antidetect Scraper (Türkçe)

[English Documentation (README.md)](./README.md)

**Playwright** ve **nodriver** için ülke/saat dilimi eşleştirmeli, WebRTC sızıntı korumalı, **%60–80 trafik tasarruflu** residential proxy stealth scraping başlangıç paketi.

## Dosyalar

- `stealth_playwright.py` — Proxy ülkesiyle birebir uyumlu `locale` + `timezoneId`, WebRTC UDP koruması, sticky/rotating oturum ve görsel/font engelleyici.
- `nodriver_proxy_auth.py` — IP whitelist destekli eklentisiz `nodriver` başlatıcısı.

## Hızlı Başlangıç

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env

python stealth_playwright.py --url https://example.com --country tr --sticky 30
```

## Ücretsiz Sızıntı & Proxy Kontrol Araçları

- [HTTP Header Sızıntı Testi](https://hasproxy.com/tr/tools/header-checker)
- [Toplu Proxy Kontrol](https://hasproxy.com/tr/tools/proxy-checker)
- [IP & ASN Sorgulama](https://hasproxy.com/tr/tools/ip-lookup)
- [Web Scraping Proxy Rehberi](https://hasproxy.com/tr/use-cases/web-scraping)

**[HasProxy](https://hasproxy.com/tr)** — 195+ ülkede süresi dolmayan residential proxy (**$1/GB**'dan başlayan fiyatlarla, IP whitelist + HTTP/SOCKS5, Kart & Kripto).
