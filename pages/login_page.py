from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    signup_login_link = (By.LINK_TEXT, "Signup / Login")
    email_input = (By.NAME, "email")
    password_input = (By.NAME, "password")
    login_button = (By.XPATH, "//button[text()='Login']")
    error_message = (By.XPATH, "//p[text()='Your email or password is incorrect!']")
    logged_in_text = (By.XPATH, "//a[contains(text(),'Logged in as')] | //a[contains(text(),'Logout')]")

    def open_website(self):
        self.driver.get("https://automationexercise.com")

    def click_signup_login(self):
        self.wait.until(EC.element_to_be_clickable(self.signup_login_link)).click()

    def enter_email(self, email):
        self.wait.until(EC.visibility_of_element_located(self.email_input)).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def get_error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.error_message))

    def get_logged_in_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.logged_in_text))