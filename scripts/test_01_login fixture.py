from pages.login_page import PageLogin
from tools import DriverTools
from scripts import log


class TestLogin:


    def test_01_login_success(self,a_login):
        
        a_login.login('13800001008','Aa123456')
        result=a_login.get_success_result()
        log.info(f"登录成功，获取的结果为：{result}")
        assert '13800001008'== result
        

    def test_02_login_fail_pwd_error(self,browser):
        self.page_login=PageLogin(browser)
        self.page_login.open_url()
        self.page_login.login('13800001008','Aa12345')
        result=self.page_login.get_fail_result()
        log.info(f"登录失败，获取的结果为：{result}")
        assert '密码错误' in result
       