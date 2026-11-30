from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

def explicit_wait(func):
    def wrapper(self,locator,*args):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.presence_of_element_located(locator))
        return func(self,locator,*args)
    return wrapper


class utility:
    def __init__(self,driver):
        self.driver = driver

#launch browser
    def launch(self,url):
        self.driver.get(url)

#clicking element
    @explicit_wait
    def click_element(self,locator):
        self.driver.find_element(*locator).click()

#enter text
    @explicit_wait
    def enter_text(self,locator,text):
        self.driver.find_element(*locator).send_keys(text)





