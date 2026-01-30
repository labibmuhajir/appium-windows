from appium.webdriver.common.appiumby import AppiumBy

class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.btn_five = driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Group[5]/Button[6]")
        self.btn_six = driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Group[5]/Button[7]")

        self.btn_plus_sign =  driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Group[4]/Button[4]")
        self.btn_squared = driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Group[3]/Button[2]")
        self.btn_equals_sign = driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Group[4]/Button[5]")

        self.text_result = driver.find_element(by=AppiumBy.XPATH, value="//Custom/Group/Text[2]")
    
    def get_result(self):
        actual_text = self.text_result.get_attribute("Name") 

        clean_text = actual_text.replace("Display is ", "").strip()

        return clean_text