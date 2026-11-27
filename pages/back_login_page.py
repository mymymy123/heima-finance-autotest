from tools import DriverTools
from base.page_base import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from config import BACK_URL
from selenium.webdriver.support import expected_conditions as EC
import time

class PageBackLogin(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.username=(By.ID,'username')
        self.password=By.ID,'password'
        self.code=By.ID,'valicode'
        self.login_buttton=By.CLASS_NAME,'login-button'

        self.success_result=By.XPATH,'//span[contains(@class,"user-info")]'

    def open_url(self):
        self.driver.get(BACK_URL)


    def back_login(self,username,password,code):
        self.base_input(self.username,username)
        self.base_input(self.password,password)
        self.base_input(self.code,code)
        self.base_click(self.login_buttton)

    def get_success_result(self):
        return self.fd_element(self.success_result).text