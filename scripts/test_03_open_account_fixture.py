from tools import DriverTools
from scripts import log
from pages.open_account_page import PageOpenAccount
from pages.login_page import PageLogin


class TestOpenAccount:


    def test_01_open_account_success(self,a_open):
        a_open.open_account('王强','44010619851120345X')
        result=a_open.get_success_result()
        log.info(f'开户结果：{result}')
        assert 'OK' in result
        
