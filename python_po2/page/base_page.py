from selenium import webdriver
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self,driver):
        self.driver=driver
        # self.driver=webdriver.Chrome()
        self.driver.get("http://localhost:3000/pages/login.html")
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

    def click_el(self,path):
        self.driver.find_element(*path).click()

    def set_el(self,path,value):
        self.driver.find_element(*path).clear()
        self.driver.find_element(*path).send_keys(value)

    def text_el(self,path):
        return self.driver.find_element(*path).text
