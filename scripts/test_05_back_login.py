from pages.back_login_page import PageBackLogin
from tools import DriverTools,read_json
from scripts import log
import pytest

class TestBackLogin:
    def setup_method(self):
            driver=DriverTools.get_driver()
            self.page_login=PageBackLogin(driver)
            self.page_login.open_url()
    
    def teardown_method(self):
        self.page_login.get_shot('back_login.png')
        DriverTools.quit_driver()


    def test_01_back_login_success(self):
        self.page_login.back_login('admin','HM_2023_test','8888')
        result=self.page_login.get_success_result()
        log.info(f'后台登录结果：{result}')
        assert 'admin' in result
