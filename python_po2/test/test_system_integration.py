from time import sleep
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from page.flight_page import FlightPage
from page.login_page import LoginPage
from page.pass_page import PassPage
from page.system_page import SystemPage


data=[("BP8001","32A","修改为"),("BP8002","16B","修改为"),("BP8003","32Z","座位号格式不正确"),("BP8004","55D","修改为"),("BP8005"," ","座位号格式不正确"),]
data1=[("LP5001","CX345","转机信息已添加"),("LP5002","CX9999999","转机航班号格式不正确！应为2-3个大写字母加1-4个数字"),("LP5003","ES101","转机信息已添加"),("LP5004"," ","航班号格式不正确"),]

@allure.feature("集成测试模块")
class TestSystemIntegration:
    @allure.story("testcase10")
    @allure.title("申请登机牌后修改座位信息场景")
    @pytest.mark.parametrize("djp,zwh,dy",data)
    def test_web_integration_boarding_pass_apply_and_edit(self,djp,zwh,dy):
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
        system_page=SystemPage(driver)
        system_page.click_btn00()
        with allure.step("点击集成测试"):
            system_page.click_btn0()
        with allure.step("输入登机牌编号"):
            system_page.set_num1(djp)
        with allure.step("输入新座位号"):
            system_page.set_num2(zwh)
        with allure.step("点击修改座位"):
            system_page.click_btn3()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert dy in system_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("D:\\screenshots\\10.png")
            driver.quit()

    @allure.story("testcase11")
    @allure.title("申请登机牌后修改座位信息场景")
    @pytest.mark.parametrize("djp,zwh,dy",data1)
    def test_web_integration_luggage_pass_add_transfer(self,djp,zwh,dy):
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
        system_page=SystemPage(driver)
        system_page.click_btn00()
        with allure.step("点击集成测试"):
            system_page.click_btn0()
        with allure.step("点击添加转机信息"):
            system_page.click_btn01()
        with allure.step("输入行李牌编号"):
            system_page.set_num02(djp)
        with allure.step("输入转机航班号"):
            system_page.set_num03(zwh)
        with allure.step("输入新座位号"):
            system_page.set_time04("1212")
        with allure.step("点击添加转机信息"):
            system_page.click_btn05()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert dy in system_page.text_2()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("D:\\screenshots\\11.png")
            driver.quit()