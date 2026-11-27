from tools import DriverTools
from scripts import log
from pages.open_account_page import PageOpenAccount
from pages.login_page import PageLogin


class TestOpenAccount:


    def setup_method(self):
        driver=DriverTools.get_driver()
        self.page_open_account=PageOpenAccount(driver)
        self.page_login=PageLogin(driver)
        self.page_open_account.open_url()
        self.page_login.login('15098765432','Aa123456')

    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_open_account_success(self):
        self.page_open_account.open_account('张伟明','11010519900101123X')
        result=self.page_open_account.get_success_result()
        log.info(f'开户结果：{result}')
        assert 'OK' in result
        
