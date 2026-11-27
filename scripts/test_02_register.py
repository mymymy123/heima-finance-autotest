from pages.register_page import PageRegister
from tools import DriverTools
from scripts import log


class TestRegister:

    def setup_method(self):
        driver=DriverTools.get_driver()
        self.page_register=PageRegister(driver)
        self.page_register.open_url()

    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_register_success(self):
        
        self.page_register.register('15098765432','Aa123456','8888','666666')
        result=self.page_register.get_success_result()
        log.info(f"注册成功，获取的结果为：{result}")
        assert '注册成功' in result
        

    def test_01_register_fail_phone_error(self):
        
        self.page_register.register('15098765432','Aa123456','8888','666666')
        result=self.page_register.get_fail_result()
        log.info(f"注册失败，获取的结果为：{result}")
        assert '注册抢88现金' in result
       