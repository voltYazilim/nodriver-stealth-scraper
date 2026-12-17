# Nodriver & Playwright — Стелс-парсер с резидентными прокси

[English README](./README.md) · [Türkçe (README.tr.md)](./README.tr.md)

Готовый Python-шаблон для обхода антибота и парсинга на **nodriver** и **Playwright** с резидентными прокси, экономией **60–80% трафика** и авторизацией по **IP-вайтлисту** без костыльных расширений Chrome.

## Что внутри

- `nodriver_proxy_auth.py` — запуск `nodriver` через CDP с IP-вайтлистом (поддерживается на всех тарифах HasProxy, включая **Unlimited Residential `:32123` с SOCKS5 UDP** для тяжёлых ферм).
- `stealth_playwright.py` — автоматическое совпадение `locale` + `timezoneId`, липкие/ротируемые сессии и блокировка картинок/шрифтов.

## Полезные ссылки

- [Подробный гайд по настройке Nodriver с прокси](https://hasproxy.com/ru/integrations/nodriver)
- [Таблица протоколов, портов и поддержки SOCKS5 UDP](https://hasproxy.com/ru/protocols)
- [socks5-udp-checker](https://github.com/voltYazilim/socks5-udp-checker) — живая проверка SOCKS5 UDP (WebRTC STUN / QUIC)
- [Бесплатный Proxy Checker](https://hasproxy.com/ru/tools/proxy-checker) · [Проверка заголовков](https://hasproxy.com/ru/tools/header-checker)

Поддерживается **[HasProxy](https://hasproxy.com/ru)** — резидентные прокси от **$1/ГБ** (несгораемый трафик, без KYC, оплата криптой с бонусом **+5%**).
