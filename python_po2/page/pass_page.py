from selenium import webdriver
from selenium.webdriver.common.by import By

from page.base_page import BasePage


class PassPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # self.driver = webdriver.Chrome()
    def click_btn0(self):
        self.click_el((By.XPATH,'//*[@id="login-message"]/button[1]'))
    def click_btn1(self):
        self.click_el((By.XPATH,'//*[@id="main-section"]/nav/ul/li[3]/a'))

    def set_name2(self, value):
        self.set_el((By.XPATH,'//*[@id="boarding-passenger"]'),value)
    def set_num3(self, value):
        self.set_el((By.XPATH,'//*[@id="boarding-flight"]'),value)
    def set_num4(self, value):
        self.set_el((By.XPATH,'//*[@id="boarding-seat"]'),value)
    def click_btn5(self):
        self.click_el((By.XPATH,'//*[@id="applyBoardingPassForm"]/button'))

    def click_btn01(self):
        self.click_el((By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[2]'))


    def set_num02(self, value):
        self.set_el((By.XPATH,'//*[@id="cancel-boarding-id"]'),value)

    def click_btn03(self):
        self.click_el((By.XPATH,'//*[@id="cancelBoardingPassForm"]/button'))

    def click_btn001(self):
        self.click_el((By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[3]'))

    def set_name002(self, value):
        self.set_el((By.XPATH,'//*[@id="luggage-passenger"]'),value)
    def set_tz003(self, value):
        self.set_el((By.XPATH,'//*[@id="luggage-weight"]'),value)

    def click_btn004(self):
        self.click_el((By.XPATH,'//*[@id="applyLuggageTagForm"]/button'))

    def click_btn0001(self):
        self.click_el((By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[4]'))

    def set_name0002(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-passenger"]'),value)
    def set_address0003(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-origin"]'),value)
    def set_address0004(self, value):
        self.set_el((By.XPATH,'//*[@id="transfer-destination"]'),value)

    def click_btn0005(self):
        self.click_el((By.XPATH,'//*[@id="transferQueryForm"]/button'))


    def text_1(self):
        return self.text_el((By.XPATH,'//*[@id="apply-boarding-message"]'))
    def text_2(self):
        return self.text_el((By.XPATH,'//*[@id="cancel-boarding-message"]'))
    def text_3(self):
        return self.text_el((By.XPATH,'//*[@id="apply-luggage-message"]'))
    def text_4(self):
        return self.text_el((By.XPATH,'//*[@id="transfer-query-result"]/h4'))

