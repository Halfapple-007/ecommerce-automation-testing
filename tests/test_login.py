from pages.login_page import LoginPage


def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open_website()
    login.click_signup_login()
    login.enter_email("invalid@test.com")
    login.enter_password("wrongpassword")
    login.click_login()

    assert login.get_error_message().is_displayed()


def test_valid_login(driver):
    login = LoginPage(driver)
    login.open_website()
    login.click_signup_login()

    login.enter_email("sacet@gmail.com")
    login.enter_password("sacet123")
    login.click_login()

    assert login.get_logged_in_text().is_displayed()
