from pages.login_page import PageLogin
from pages.credit_application_page import PageCreditApplication
from tools import DriverTools,read_json
from scripts import log
import pytest

class TestCreditApplication:
    def setup_method(self):
        driver=DriverTools.get_driver()
        self.page_login=PageLogin(driver)
        self.page_credit_application=PageCreditApplication(driver)
        self.page_login.open_url()
        self.page_login.login('15098765432','Aa123456')
        self.page_credit_application.switch_role()
        self.page_credit_application.click_applicaton()
    
    def teardown_method(self):
        DriverTools.quit_driver()


    def test_01_credit_application_success(self):
        try:
            self.page_credit_application.credit_application('10000','123','8888') 
            result=self.page_credit_application.get_success_result()
            log.info(f'申请额度结果：{result}')
            assert '10,000.00'==result
        except Exception as e:
            log.error(f'申请失败：{e}')
            raise