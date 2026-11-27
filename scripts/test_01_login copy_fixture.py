from pages.login_page import PageLogin
from tools import DriverTools,read_json
from scripts import log
import pytest

class TestLogin:

    @pytest.mark.parametrize('phone,password,expect',read_json('login_data.json'))
    def test_01_login(self,a_login,phone,password,expect):
        
        a_login.login(phone,password)
        result=a_login.get_success_result() or a_login.get_fail_result()
        log.info(f"登录结果为：{result}")
        assert expect in result
        