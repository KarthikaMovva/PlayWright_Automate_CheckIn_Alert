from playwright.sync_api import sync_playwright
from plyer import notification
import time
import winsound

CHECK_INTERVAL = 2  # seconds

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./my_profile",
        headless=False
    )

    page = browser.new_page()
    page.goto("https://kalvium.community")  

    print("Monitoring started...")

    while True:
        page.reload()
        page.wait_for_timeout(2000)  # wait for page to load

        # Check if Mark button exists
        if page.locator("text=Mark Attendance").count() > 0:

            # Windows popup notification
            notification.notify(
                title="Feature Alert",
                message="Mark Attendance is now available!",
                timeout=10
            )
            print("MARK BUTTON FOUND!")

            # Loud beep sound (3 times)
            for _ in range(3):
                winsound.PlaySound("alert.wav", winsound.SND_FILENAME)  # frequency, duration
                time.sleep(0.5)

            break

        print("Not available yet...")

        time.sleep(CHECK_INTERVAL)

    browser.close()


#Step-1 to setup your personalized my_profile file to automate the login in a safe way.


# from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     browser = p.chromium.launch_persistent_context(
#         user_data_dir="./my_profile",
#         headless=False
#     )

#     page = browser.new_page()
#     page.goto("https://example.com")

#     print("Click 'Continue with Google' manually the first time.")
#     input("After login completes, press Enter here...")

#     browser.close()

# Step - 1 run the commented code to record the session and cookies in my_profile folder and in step -2 run the uncommented code to automate the login process with help of my_profile folder created in step-1
# In my_profile folder we will store the session and cookies in login.