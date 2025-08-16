from selenium import webdriver
from selenium.webdriver.common.by import By

from page.base_page import BasePage


class FlightPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # self.driver = webdriver.Chrome()
    def click_btn0(self):
        self.click_el((By.XPATH,'//*[@id="login-message"]/button[1]'))
    def click_btn1(self):
        self.click_el((By.XPATH,'//*[@id="main-section"]/nav/ul/li[2]/a'))

    def set_num2(self, value):
        self.set_el((By.XPATH,'//*[@id="domestic-flight-number"]'),value)

    def set_city3(self, value):
        self.set_el((By.XPATH,'//*[@id="domestic-departure"]'),value)

    def set_city4(self, value):
        self.set_el((By.XPATH,'//*[@id="domestic-arrival"]'),value)

    def set_date5(self, value):
        self.set_el((By.XPATH,'//*[@id="domestic-date"]'),value)

    def set_time6(self, value):
        self.set_el((By.XPATH,'//*[@id="domestic-time"]'),value)
    def click_btn7(self):
        self.click_el((By.XPATH,'//*[@id="domesticFlightForm"]/button'))

    def click_btn01(self):
        self.click_el((By.XPATH,'//*[@id="flight-management"]/div[1]/button[2]'))

    def set_num02(self, value):
        self.set_el((By.XPATH,'//*[@id="international-flight-number"]'),value)

    def set_city03(self, value):
        self.set_el((By.XPATH,'//*[@id="international-departure"]'),value)

    def set_city04(self, value):
        self.set_el((By.XPATH,'//*[@id="international-arrival"]'),value)

    def set_date05(self, value):
        self.set_el((By.XPATH,'//*[@id="international-date"]'),value)

    def set_time06(self, value):
        self.set_el((By.XPATH,'//*[@id="international-time"]'),value)
    def set_gj07(self, value):
        self.set_el((By.XPATH,'//*[@id="international-country"]'),value)

    def click_btn08(self):
        self.click_el((By.XPATH,'//*[@id="internationalFlightForm"]/button'))


    def click_btn001(self):
        self.click_el((By.XPATH,'//*[@id="flight-management"]/div[1]/button[3]'))

    def set_num002(self, value):
        self.set_el((By.XPATH,'//*[@id="modify-flight-number"]'),value)


    def set_date003(self, value):
        self.set_el((By.XPATH,'//*[@id="new-date"]'),value)


    def click_btn004(self):
        self.click_el((By.XPATH,'//*[@id="modifyFlightDateForm"]/button'))



    def text_1(self):
        return self.text_el((By.XPATH,'//*[@id="domestic-message"]'))
    def text_2(self):
        return self.text_el((By.XPATH,'//*[@id="international-message"]'))
    def text_3(self):
        return self.text_el((By.XPATH,'//*[@id="modify-date-message"]'))



