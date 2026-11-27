from tools import DriverTools
from base.page_base import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from config import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
import time

class PageCreditApplication(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.change_role=(By.XPATH,'//em[text()="借款账户"]')
        self.applicaton=(By.LINK_TEXT,'申请额度')
        self.money=(By.ID,'amount_account')
        self.detail=(By.NAME,'remark')
        self.code=(By.ID,'verifycode')
        self.submit=(By.XPATH,'//input[contains(@class,"btn-submit")]')
        self.success_result=(By.XPATH,'//*[@id="amount_list"]/tr/td[3]')

    def switch_role(self):
        self.base_click(self.change_role)

    def click_applicaton(self):
        self.base_click(self.applicaton)

    def credit_application(self,money,detail,code):
        self.base_input(self.money,money)
        self.base_input(self.detail,detail)
        self.base_input(self.code,code)
        self.base_click(self.submit)

    def get_success_result(self):
        return self.fd_element(self.success_result).text