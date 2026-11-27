from tools import DriverTools
from base.page_base import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from config import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
import time

class PageOpenAccount(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.im_open=(By.LINK_TEXT,'立即开通')
        self.name=(By.NAME,"realname")
        self.card_id=(By.NAME,"card_id")
        self.submit_buttton=(By.CSS_SELECTOR,'[value="确认提交"]')
        self.open_button=(By.CSS_SELECTOR,".btn.ng-scope")

        self.success_result=(By.CSS_SELECTOR,'body')



    def open_url(self):
        self.driver.get(BASE_URL+'/common/member/login')
        

    def open_account(self,name,card):
        self.base_click(self.im_open)
        self.base_input(self.name,name)
        self.base_input(self.card_id,card)
        self.base_click(self.submit_buttton)
        self.base_click(self.open_button)

    def get_success_result(self):

        return self.base_switch_handle(self.success_result).text