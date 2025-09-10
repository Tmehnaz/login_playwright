from playwright.sync_api import sync_playwright, expect
import re

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.automationexercise.com/signup")

    # Prefer locators (auto-retrying, not stale until you navigate)
    page.locator('input[name="name"]').fill('user2')
    email = page.locator('input[data-qa="signup-email"]')
    email.fill('user231@gmail.com')

    # Client-side validity before navigation
    if not email.evaluate("el => el.checkValidity()"):
        msg = email.evaluate("el => el.validationMessage")
        print("Browser tooltip:", msg)
        browser.close()
        raise SystemExit(1)

    # Click and wait for navigation to finish
    with page.expect_navigation():
        page.locator("//button[text()='Signup']").click()

    # Assert we reached the next step by heading
    heading = page.get_by_role("heading", name=re.compile(r"Enter Account Information", re.I))
    expect(heading).to_be_visible()
    print("Success: Reached 'Enter Account Information' page.")

    #After successful login
    #second page flow

    radio_btn = page.locator('input[id="id_gender2"]')
    radio_btn.check()

    if radio_btn.is_checked():
        print("passed")
    else:
        print("failed")

    set_pswrd = page.locator('input[id="password"]')
    set_pswrd.fill('12345$Addd')

    #Date_of_birth
    page.select_option('//select[@id="days"]', value="11")
    page.select_option('//select[@id="months"]', value="1")
    page.select_option('//select[@id="years"]', value="1995")

    page.check('//input[@id="optin"]')

    #Address_infor
    page.wait_for_selector('//input[@id="first_name"]').type('John')
    page.wait_for_selector('//input[@id="last_name"]').type('Doe')
    page.wait_for_selector('//input[@id="address1"]').type('street1')
    page.select_option('//select[@id="country"]', value="United States")
    page.wait_for_selector('//input[@id="state"]').type('California')
    page.wait_for_selector('//input[@id="city"]').type('Los Angeles')
    page.wait_for_selector('//input[@id="zipcode"]').type('90005')
    page.wait_for_selector('//input[@id="mobile_number"]').type('0162343535435')

    page.wait_for_selector('button[type="submit"]').click()



