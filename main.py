# from playwright.sync_api import sync_playwright
# from pathlib import Path
# import time
# import random

# # toggle this to False while debugging
# HEADLESS = False

# PROFILE_DIR = Path.home() / "Library/Application Support/Google/Chrome/PokeClaudia"
# CLAUDE_URL = "https://claude.ai/new"
# POKE_MESSAGE = "ping"

# # Replace this with your real Chrome UA (from navigator.userAgent) if you want it perfect
# USER_AGENT = (
#     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
#     "(KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
# )


# def looks_logged_in(page) -> bool:
#     """Health check: are we on a chat page with an input box, not a login/CAPTCHA page?"""
#     # obvious Cloudflare / login checks
#     text_to_check = ["Verify you are human", "Sign in", "Log in", "Continue with Google"]
#     body_text = page.inner_text("body")[:4000]

#     if any(t in body_text for t in text_to_check):
#         print("[health-check] Looks like login or human verification is required.")
#         return False

#     # try to find the message box
#     try:
#         box = page.get_by_placeholder("Message Claude", exact=False)
#         if box.is_visible():
#             return True
#     except Exception:
#         pass

#     # fallback: any editable area?
#     try:
#         editable = page.query_selector("div[contenteditable='true'], textarea")
#         if editable and editable.is_visible():
#             return True
#     except Exception:
#         pass

#     print("[health-check] Could not find a visible message input. Not sending ping.")
#     return False


# def poke():
#     with sync_playwright() as p:
#         browser = p.chromium.launch_persistent_context(
#             user_data_dir=str(PROFILE_DIR),
#             headless=HEADLESS,
#             user_agent=USER_AGENT,
#             args=[
#                 "--disable-blink-features=AutomationControlled",
#                 "--start-maximized",
#             ],
#             viewport={"width": 1400, "height": 900},
#         )

#         # anti-bot hardening
#         browser.add_init_script("""
#             Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
#             window.chrome = window.chrome || {};
#             window.chrome.runtime = {};
#             Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
#             Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3, 4, 5] });
#         """)

#         page = browser.new_page()
#         page.goto(CLAUDE_URL, wait_until="domcontentloaded")

#         # small random delay like a human
#         page.wait_for_timeout(2000 + random.randint(0, 2000))

#         # health check: only send if we look logged in and have an input box
#         if not looks_logged_in(page):
#             browser.close()
#             return

#         # click into body/input just in case, then type with human-ish delay
#         try:
#             page.click("body", timeout=3000)
#         except Exception:
#             pass

#         time.sleep(random.uniform(0.5, 1.5))
#         page.keyboard.type(POKE_MESSAGE, delay=random.randint(30, 90))
#         page.keyboard.press("Enter")

#         time.sleep(3)
#         browser.close()


# if __name__ == "__main__":
#     poke()
#     print("Poked Claudia")


from playwright.sync_api import sync_playwright
from pathlib import Path
import time

PROFILE_DIR = Path.home() / "Library/Application Support/Google/Chrome/PokeClaudia"
CLAUDE_URL = "https://claude.ai/new"
POKE_MESSAGE = "ping"

def poke():
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE_DIR),
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--start-maximized",
            ],
            viewport={"width": 1400, "height": 900},
        )

        browser.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)

        page = browser.new_page()
        page.goto(CLAUDE_URL, wait_until="domcontentloaded")

        page.wait_for_timeout(10000)
        
        page.keyboard.type(POKE_MESSAGE)
        page.keyboard.press("Enter")

        time.sleep(3)
        browser.close()


if __name__ == "__main__":
    poke()
    print("Poked Claudia")