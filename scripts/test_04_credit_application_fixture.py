from pages.login_page import PageLogin
from pages.credit_application_page import PageCreditApplication
from tools import DriverTools,read_json
from scripts import log
import pytest

class TestCreditApplication:
   


    def test_01_credit_application_success(self,credit_app):
        try:
            credit_app.credit_application('10000','123','8888') 
            result=credit_app.get_success_result()
            log.info(f'申请额度结果：{result}')
            assert '10,000.00'==result
        except Exception as e:
            log.error(f'申请失败：{e}')
            raise