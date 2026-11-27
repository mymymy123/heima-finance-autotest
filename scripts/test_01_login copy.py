from pages.login_page import PageLogin
from tools import DriverTools,read_json
from scripts import log
import pytest

class TestLogin:

    def setup_method(self):
        driver=DriverTools.get_driver()
        self.page_login=PageLogin(driver)
        self.page_login.open_url()

    def teardown_method(self):
        DriverTools.quit_driver()

        
    @pytest.mark.parametrize('phone,password,expect',read_json('login_data.json'))
    def test_01_login(self,phone,password,expect):
        
        self.page_login.login(phone,password)
        result=self.page_login.get_success_result() or self.page_login.get_fail_result()
        log.info(f"登录结果为：{result}")
        assert expect in result
        