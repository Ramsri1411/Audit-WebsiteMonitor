import os
# config.py
TESSERACT_CMD = os.getenv("TESSERACT_CMD", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
# Telegram Credentials
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "8612323305:AAFWdWUUAEaMm8MU0oLwEg83c3xNFd5uSqw")
CHAT_ID = os.getenv("CHAT_ID", "1417372406")

# Tesseract Path
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Site Configurations
NETLIFY_CONFIG = {
    "url": "https://frabjous-treacle-fc1e28.netlify.app/",
    "username": os.getenv("SITE_USERNAME", "auditor"),
    "password": os.getenv("SITE_PASSWORD", "audit2026"),
    "cache_file": "last_netlify.txt",
    "selectors": {
        "username": "#username",
        "password": "#password",
        "captcha_canvas": "#captcha-canvas",
        "captcha_input": "#captcha",
        "login_btn": 'button[type="submit"]',
        "notif_count": "#notices > article:nth-child(1) > p"
    }
}

PUBLIC_SITES = {
    "IBBI": {
        "url": "https://ibbi.gov.in/",
        "selector": "a[href*='/uploads/whatsnew/'], a[href*='/en/'], ul li a",
        "cache_file": "last_ibbi.txt"
    },
    "NFRA": {
        "url": "https://nfra.gov.in/",
        "selector": "#whats-new-content > div > ul > li:nth-child(1) > a",
        "cache_file": "last_nfra.txt"
    },
    "SEBI": {
        "url": "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListingAll=yes",
        "selector": "#sample_1 > tbody > tr:nth-child(1) > td:nth-child(3) > a",
        "cache_file": "last_sebi.txt"
    },
    "CBIC": {
        "url": "https://www.cbic.gov.in/entities/view-sticker",
        "selector": "#main-content > div > div > div > cbic-view-all-sticker > div > div.row.offset-md-1 > div > ul > li:nth-child(1) > button",
        "cache_file": "last_cbic.txt"
    },
    "ICAI": {
        "url": "https://www.icai.org/category/announcements",
        "selector": "body > div.container.mx-3 > div > ul > li:nth-child(1) > a",
        "cache_file": "last_icai.txt"
    },
    "RBI": {
        "url": "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx",
        "selector": "#doublescroll > table.tablebg > tbody > tr:nth-child(2) > td:nth-child(1) > a",
        "cache_file": "last_rbi.txt"
    },
   "PIB": {
        "url": "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3",
        "type": "rss",
        "cache_file": "last_pib.txt"
    }
}
