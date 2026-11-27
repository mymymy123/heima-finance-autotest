# 理财金融系统自动化测试项目

## 📖 项目简介

本项目是针对理财金融系统（包含用户端与后台管理端）的自动化测试框架。采用 **Python** 语言编写，基于 **Pytest** 测试框架，通过**Selenium**进行自动化操作，结合 **Allure** 生成可视化测试报告。项目采用 Page Object (PO) 设计模式，将页面元素与测试逻辑分离，提高了代码的可维护性和复用性。

## 🛠️ 技术栈

| 类别          | 技术/工具        |
| :------------ | :--------------- |
| **编程语言**  | Python 3         |
| **测试框架**  | Pytest           |
| **Web自动化** | Selenium         |
| **报告生成**  | Allure Report    |
| **设计模式**  | Page Object (PO) |
| **版本控制**  | Git              |

## 📂 项目结构

```text
├── base/                   # 基础层封装（如：请求封装、驱动封装等）
├── data/                   # 测试数据文件（Excel、YAML、JSON等）
├── img/                    # 图片资源
├── log/                    # 运行日志存放目录
├── new_report/             # 新生成的测试报告目录
├── pages/                  # 页面对象层 (Page Object)
│   ├── __init__.py
│   ├── back_login_page.py         # 后台登录页
│   ├── credit_application_page.py # 额度申请页
│   ├── credit_review_page.py      # 额度审核页
│   ├── login_page.py              # 前台登录页
│   ├── open_account_page.py       # 开户页
│   └── register_page.py           # 注册页
├── report/                 # 历史测试报告目录
├── scripts/                # 测试脚本层 (Test Cases)
│   ├── __pycache__/
│   ├── .pytest_cache/
│   ├── __init__.py
│   ├── test_01_login.py           # 登录测试用例
│   ├── test_01_login_fixture.py   # 登录测试用例 (Fixture版本)
│   ├── test_02_register.py        # 注册测试用例
│   ├── test_03_open_account.py    # 开户测试用例
│   ├── test_04_credit_application.py # 额度申请测试用例
│   ├── test_05_back_login.py      # 后台登录测试用例
│   ├── test_06_credit_review.py   # 额度审核测试用例
│   ├── config.py                  # 配置文件 (如URL、数据库配置)
│   └── conftest.py                # Pytest 共享夹具配置
├── .gitignore              # Git 忽略文件配置
├── cmd_allure.py           # 生成 Allure 报告的脚本
├── pytest.ini              # Pytest 配置文件 (如 markers、执行参数)
├── requirements.txt        # 项目依赖库清单
└── tools.py                # 通用工具类/函数封装
```
