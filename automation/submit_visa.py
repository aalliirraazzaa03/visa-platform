from playwright.sync_api import sync_playwright
import sys
import json

def submit_visa(application_data, passport_path, photo_path):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://visa-portal.example.com")
        
        # Fill form
        page.fill("#full_name", application_data["name"])
        page.fill("#passport_number", application_data["passport"])
        page.set_input_files("#passport_file", passport_path)
        page.set_input_files("#photo_file", photo_path)
        
        # Submit
        page.click("#submit_btn")
        page.wait_for_selector("#confirmation_number")
        confirmation = page.inner_text("#confirmation_number")
        browser.close()
        return confirmation

if __name__ == "__main__":
    app_data = json.loads(sys.argv[1])
    passport = sys.argv[2]
    photo = sys.argv[3]
    result = submit_visa(app_data, passport, photo)
    print(result)
