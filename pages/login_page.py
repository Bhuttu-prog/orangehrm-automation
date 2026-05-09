from selenium.webdriver.common.by import By
from utilities.waits import visible, clickable, url_contains

class LoginPage:
    username=(By.NAME,"username")
    password=(By.NAME,"password")
    login_btn=(By.XPATH,"//button[@type='submit']")

    def __init__(self,driver):
        self.driver=driver

    def enter_username(self,uname):
        el = visible(self.driver, self.username)
        el.clear()
        el.send_keys(uname)

    def enter_password(self,pwd):
        el = visible(self.driver, self.password)
        el.clear()
        el.send_keys(pwd)

    def click_login(self):
        clickable(self.driver, self.login_btn).click()

    def login(self,uname,pwd):
        self.enter_username(uname)
        self.enter_password(pwd)
        self.click_login()
        url_contains(self.driver, "/dashboard")