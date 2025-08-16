from selenium import webdriver
from selenium.webdriver.common.by import By

from page.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # self.driver = webdriver.Chrome()

    def set_name(self, value):
        self.set_el((By.XPATH,'//*[@id="username"]'),value)


    def set_pwd(self, value):
        self.set_el((By.XPATH,'//*[@id="password"]'),value)


    def click_login(self):
        self.click_el((By.XPATH,'//*[@id="loginForm"]/button'))


    def text_1(self):
        return self.text_el((By.XPATH,'//*[@id="logout-btn"]'))



