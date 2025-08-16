from time import sleep
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from page.flight_page import FlightPage
from page.login_page import LoginPage
from page.pass_page import PassPage


@allure.feature("登机牌管理模块")
class TestBoardingPassManage:
    @allure.story("testcase07")
    @allure.title("申请登机牌场景")
    def test_web_boarding_pass_apply(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            pass_page=PassPage(driver)
            sleep(1)
        with allure.step("点击登机牌管理"):
            pass_page.click_btn0()
            pass_page.click_btn1()
        with allure.step("输入乘客姓名"):
            pass_page.set_name2("123")
        with allure.step("输入航班号"):
            pass_page.set_num3("123")
        with allure.step("输入座位号"):
            pass_page.set_num4("f1")
        with allure.step("点击申请登记牌"):
            pass_page.click_btn5()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "申请成功" in pass_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("D:\\screenshots\\07.png")
            driver.quit()
    @allure.story("testcase08")
    @allure.title("取消登机牌场景")
    def test_web_boarding_pass_cancel(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            pass_page=PassPage(driver)
            sleep(1)
        with allure.step("点击登机牌管理"):
            pass_page.click_btn0()
            pass_page.click_btn1()
        with allure.step("点击取消登机牌"):
            pass_page.click_btn01()
        with allure.step("输入航班号"):
            pass_page.set_num02("BP001")
        with allure.step("点击取消登记牌"):
            pass_page.click_btn03()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "已取消" in pass_page.text_2()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("./screenshots/08.png")
            driver.quit()
    @allure.story("testcase09")
    @allure.title("申请行李牌场景")
    def test_web_luggage_pass_apply(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            pass_page=PassPage(driver)
            sleep(1)
        with allure.step("点击登机牌管理"):
            pass_page.click_btn0()
            pass_page.click_btn1()
        with allure.step("点击取消登机牌"):
            pass_page.click_btn001()
        with allure.step("输入乘客姓名"):
            pass_page.set_name002("3")
        with allure.step("输入行李重量"):
            pass_page.set_tz003("3")
        with allure.step("点击申请行李牌"):
            pass_page.click_btn004()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "申请成功" in pass_page.text_3()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("./screenshots/09.png")
            driver.quit()
    @allure.story("testcase10")
    @allure.title("转机查询场景")
    def test_web_transfer_search(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            pass_page=PassPage(driver)
            sleep(1)
        with allure.step("点击登机牌管理"):
            pass_page.click_btn0()
            pass_page.click_btn1()
        with allure.step("点击查询转机"):
            pass_page.click_btn0001()
        with allure.step("输入乘客姓名"):
            pass_page.set_name0002("3")
        with allure.step("输入出发地"):
            pass_page.set_address0003("3")
        with allure.step("输入目的地"):
            pass_page.set_address0004("4")
        with allure.step("点击申请行李牌"):
            pass_page.click_btn0005()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "转机信息查询结果" in pass_page.text_4()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("./screenshots/10.png")
            driver.quit()