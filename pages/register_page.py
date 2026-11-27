from tools import DriverTools
from base.page_base import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from config import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
import time


class PageRegister(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.phone=(By.NAME,'phone')
        self.password=(By.NAME,'password')
        self.captcha=(By.NAME,'verifycode')
        self.code=(By.NAME,'phone_code')
        self.get_code_button=(By.ID,'get_phone_code')
        self.register_buttton=(By.CLASS_NAME,'lg-btn')

        # 成功结果元素定位
        self.success_result = (By.CSS_SELECTOR, "div.reg-step-last > h1")

        self.fail_result = (By.CLASS_NAME, "reg-title")
        
    def open_url(self):
        self.driver.get(BASE_URL+'/common/member/reg')

    def register(self,phone,password,captcha,phone_code):
        self.base_input(self.phone,phone)
        self.base_input(self.password,password)
        self.base_input(self.captcha,captcha)
        self.base_click(self.get_code_button)
        time.sleep(2)
        self.base_input(self.code,phone_code)
        self.base_click(self.register_buttton)
        time.sleep(2)

    def get_success_result(self):
        return self.fd_element(self.success_result).text

    def get_fail_result(self):
            return self.fd_element(self.fail_result).text
