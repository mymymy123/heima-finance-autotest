from tools import DriverTools
from base.page_base import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from config import BASE_URL
from selenium.webdriver.support import expected_conditions as EC
import time
class PageLogin(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.username=(By.ID,"keywords")
        self.password=(By.ID,"password")
        self.login_button=(By.ID,"login-btn")
        self.success_result=(By.CLASS_NAME,'a-link1')
        self.fail_result=(By.CSS_SELECTOR,'#err > span')

    def open_url(self):
        self.driver.get(BASE_URL+'/common/member/login')


    def login(self,username,password):
        self.base_input(self.username,username)
        self.base_input(self.password,password)
        self.base_click(self.login_button)
        time.sleep(2)

    def get_success_result(self):
        return self.fd_element(self.success_result).text
    
    def get_fail_result(self):
            return self.fd_element(self.fail_result).text


        
        




if __name__=='__main__':
    login=PageLogin(DriverTools.get_driver())
    login.open_url()
    login.login('13800001008','Aa123456')

