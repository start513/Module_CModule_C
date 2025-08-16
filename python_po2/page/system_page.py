from selenium import webdriver
from selenium.webdriver.common.by import By

from page.base_page import BasePage


class SystemPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # self.driver = webdriver.Chrome()

    def click_btn00(self):
        self.click_el((By.XPATH,'//*[@id="login-message"]/button[1]'))
    def click_btn0(self):
        self.click_el((By.XPATH,'//*[@id="main-section"]/nav/ul/li[4]/a'))

    def set_num1(self, value):
        self.set_el((By.XPATH,'//*[@id="modify-seat-boarding-id"]'),value)
    def set_num2(self, value):
        self.set_el((By.XPATH,'//*[@id="new-seat"]'),value)
    def click_btn3(self):
        self.click_el((By.XPATH,'//*[@id="modifySeatForm"]/button'))
    def click_btn01(self):
        self.click_el((By.XPATH,'//*[@id="integration-test"]/div[1]/button[2]'))
    def set_num02(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-luggage-id"]'),value)
    def set_num03(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-flight"]'),value)
    def set_time04(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-time"]'),value)

    def click_btn05(self):
        self.click_el((By.XPATH,'//*[@id="addTransferInfoForm"]/button'))

    def text_1(self):
        return self.text_el((By.XPATH,'//*[@id="modify-seat-message"]'))
    def text_2(self):
        return self.text_el((By.XPATH,'//*[@id="add-transfer-message"]'))