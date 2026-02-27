import os
import sys
import time
import winsound
from plyer import notification
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

TARGET_WEBSITE = "https://kalvium.community"
alert_triggered = False

# Fix path for EXE
def resource_path(relative_path):
    """ Get absolute path to resource (works for dev and PyInstaller EXE) """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

profile_path = resource_path("my_profile")

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=profile_path,
        headless=False,
        args=["--disable-cache"]
    )

    page = context.pages[0] if context.pages else context.new_page()

    try:
        page.goto(TARGET_WEBSITE, wait_until="load", timeout=60000)
    except PlaywrightTimeoutError:
        print("⚠️ Initial load timeout. Continuing...")

    print("Listening for 'Mark Attendance' button...")

    reload_interval = 60
    last_reload_time = time.time()

    while True:
        try:
            # 🔄 Auto reload every 60 seconds
            if time.time() - last_reload_time > reload_interval:
                print("🔄 Reloading page...")
                page.reload(timeout=60000)
                last_reload_time = time.time()

            button = page.locator("button:has-text('Mark Attendance')")

            if button.is_visible(timeout=3000):
                if not alert_triggered:
                    print("\n🚨 MARK ATTENDANCE BUTTON DETECTED!")

                    notification.notify(
                        title="Attendance Alert 🚨",
                        message="Mark Attendance button is visible!",
                        timeout=10
                    )

                    winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)
                    alert_triggered = True
            else:
                alert_triggered = False

        except PlaywrightTimeoutError:
            alert_triggered = False

        except Exception as e:
            print("Error:", e)

        time.sleep(5)