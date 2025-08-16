from time import sleep

import allure
from selenium import webdriver
from selenium.webdriver.common.by import By

from page.flight_page import FlightPage
from page.login_page import LoginPage

@allure.feature("航班管理模块")
class TestFlightManage:
    @allure.story("testcase04")
    @allure.title("添加国内航班场景")
    def test_web_add_local_flight(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            flight_page=FlightPage(driver)
            sleep(1)
        with allure.step("点击航班管理"):
            flight_page.click_btn0()
            flight_page.click_btn1()
        with allure.step("输入航班号"):
            flight_page.set_num2("asd123")
        with allure.step("输入出发城市"):
            flight_page.set_city3("123")
        with allure.step("输入到达城市"):
            flight_page.set_city4("345")
        with allure.step("输入日期"):
            flight_page.set_date5("0020260202")
        with allure.step("输入时间"):
            flight_page.set_time6("1212")
        with allure.step("点击添加"):
            flight_page.click_btn7()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "添加成功" in flight_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file("D:\\screenshots\\04.png")
            driver.quit()
    @allure.story("testcase05")
    @allure.title("添加国际航班场景")
    def test_web_add_international_flight(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            flight_page=FlightPage(driver)
            sleep(1)
        with allure.step("点击航班管理"):
            flight_page.click_btn0()
            flight_page.click_btn1()
        with allure.step("点击添加国际航班"):
            flight_page.click_btn01()
        with allure.step("输入航班号"):
            flight_page.set_num02("as123")
        with allure.step("输入出发城市"):
            flight_page.set_city03("123")
        with allure.step("输入到达城市"):
            flight_page.set_city04("345")
        with allure.step("输入日期"):
            flight_page.set_date05("0020260202")
        with allure.step("输入时间"):
            flight_page.set_time06("1212")
        with allure.step("输入国家"):
            flight_page.set_gj07("1")
        with allure.step("点击添加"):
            flight_page.click_btn08()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "添加成功" in flight_page.text_2()
        with (allure.step("退出浏览器")):
            driver.get_screenshot_as_file(r"D:\123\python_po2\screenshots\05.png")
            driver.quit()
    @allure.story("testcase06")
    @allure.title("修改航班场景")
    def test_web_edit_flight_datetime(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
            flight_page=FlightPage(driver)
            sleep(1)
        with allure.step("点击航班管理"):
            flight_page.click_btn0()
            flight_page.click_btn1()
        with allure.step("点击修改航班日期"):
            flight_page.click_btn001()
        with allure.step("输入航班号"):
            flight_page.set_num002("CA123")
        with allure.step("输入日期"):
            flight_page.set_date003("0020260202")
        with allure.step("点击修改"):
            flight_page.click_btn004()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "已修改为" in flight_page.text_3()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file(r"D:\123\python_po2\screenshots\06.png")
            driver.quit()