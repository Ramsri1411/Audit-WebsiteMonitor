import xml.etree.ElementTree as ET
import requests
from utils import get_last_notice, save_last_notice, send_telegram_alert


def _fetch_latest_rss_title(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept": "application/rss+xml, application/xml, text/xml, */*",
    }
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    try:
        root = ET.fromstring(response.content)
    except ET.ParseError:
        return ""

    title_el = root.find(".//item/title")
    if title_el is not None and title_el.text and title_el.text.strip():
        return title_el.text.strip()

    return ""


def monitor_public_site(page, site_name, site_config):
    url = site_config["url"]
    selector = site_config.get("selector")
    cache_file = site_config.get("cache_file", f"last_{site_name.lower()}.txt")

    print(f"[{site_name}] Navigating to {url}...")

    try:
        if site_config.get("type") == "rss" or site_name == "PIB":
            latest_text = _fetch_latest_rss_title(url)
        else:
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_selector(selector, state="attached", timeout=30000)
            latest_text = page.locator(selector).first.inner_text().strip()

        if not latest_text:
            print(f"[{site_name} Warning] No title/element text found.")
            return

        last_seen = get_last_notice(cache_file)

        if latest_text != last_seen:
            print(f"[{site_name} Update] New notice found: {latest_text}")
            send_telegram_alert(site_name, latest_text)
            save_last_notice(cache_file, latest_text)
        else:
            print(f"[{site_name}] No new updates.")

    except Exception as e:
        print(f"[{site_name} Failure] Could not locate announcement element: {e}")