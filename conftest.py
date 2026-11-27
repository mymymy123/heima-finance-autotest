import pytest
from pages.login_page import PageLogin
from tools import DriverTools,read_json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.credit_application_page import PageCreditApplication
from pages.open_account_page import PageOpenAccount
from scripts import log

@pytest.fixture()
def browser():
    path =r"C:\Users\豆浆\AppData\Local\Google\Chrome\Application\chromedriver.exe"  # 定义驱动路径
    ser = Service(executable_path=path)  # 实例化Chrome浏览器服务驱动
    driver = webdriver.Chrome(service=ser)  # 打开Chrome浏览器
    # 设置浏览器最大化
    driver.maximize_window()
    driver.implicitly_wait(10)  # 全局隐式等待
    # 返回浏览器驱动对象
    yield driver
    driver.quit()

@pytest.fixture()
def a_login(browser):
    page_login=PageLogin(browser)
    page_login.open_url()
    return page_login

@pytest.fixture()
def a_open(browser,a_login):
    a_login.login('17733334444','admin123')
    page_open_account=PageOpenAccount(browser)
    return page_open_account


@pytest.fixture()
def credit_app(browser,a_login):
    a_login.login('15098765432','Aa123456')
    page_credit_app=PageCreditApplication(browser)
    page_credit_app.switch_role()
    page_credit_app.click_applicaton()
    return page_credit_app
    