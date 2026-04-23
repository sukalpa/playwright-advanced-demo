from pages.login_page import LoginPage

def test_login(page):
    login = LoginPage(page)
    login.navigate()
    login.login("Admin", "admin123")
    page.wait_for_selector("text=Dashboard")
    #assert page.locator("text=Dashboard").is_visible()
