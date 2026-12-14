#!/usr/bin/env python3
"""
Minimal nodriver (CDP-native undetected Chromium) launcher using a local
authenticated proxy forwarder pattern so credentials never leak on the CLI.

For production multi-profile setups, pair with a local HTTP forwarder or IP whitelist.
"""
import asyncio
import os
import nodriver as uc


async def main():
    # If your proxy provider supports IP Whitelisting, you can pass host:port directly with zero auth extension:
    proxy_host = os.environ.get("PROXY_HOST", "rs.hasproxy.com")
    proxy_port = os.environ.get("PROXY_HTTP_PORT", "8082")

    browser = await uc.start(
        headless=False,
        browser_args=[
            f"--proxy-server=http://{proxy_host}:{proxy_port}",
            "--webrtc-ip-handling-policy=disable_non_proxied_udp",
        ],
    )
    page = await browser.get("https://hasproxy.com/en/tools/header-checker")
    await page.sleep(3)
    print("Title:", await page.evaluate("document.title"))
    browser.stop()


if __name__ == "__main__":
    uc.loop().run_until_complete(main())
