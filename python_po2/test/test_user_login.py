import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from page.login_page import LoginPage

@allure.feature("登录模块")
class TestUserLogin:
    @allure.story("testcase01")
    @allure.title("管理员成功登录场景")
    def test_web_user_login1(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("admin")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "退出登录" in login_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file(r"D:\123\python_po2\screenshots\01.png")
            driver.quit()
    @allure.story("testcase02")
    @allure.title("普通用户1成功登录场景")
    def test_web_user_login2(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("user1")
        with allure.step("输入密码"):
            login_page.set_pwd("123456")
        with allure.step("点击登录"):
            login_page.click_login()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "退出登录" in login_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file(r"D:\123\python_po2\screenshots\02.png")
            driver.quit()
    @allure.story("testcase03")
    @allure.title("普通用户2成功登录场景")
    def test_web_user_login3(self):
        with allure.step("打开网站"):
            driver=webdriver.Chrome()
            login_page=LoginPage(driver)
        with allure.step("输入账号"):
            login_page.set_name("user2")
        with allure.step("输入密码"):
            login_page.set_pwd("abcdef")
        with allure.step("点击登录"):
            login_page.click_login()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),"页面截图",allure.attachment_type.PNG)
            assert "退出登录" in login_page.text_1()
        with allure.step("退出浏览器"):
            driver.get_screenshot_as_file(r"D:\123\python_po2\screenshots\03.png")
            driver.quit()