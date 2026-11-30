from framework import utility
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
from time import sleep
driver = Chrome()
driver.maximize_window()
u = utility(driver)
u.launch("https://demowebshop.tricentis.com/")

u.click_element(("class name","ico-register"))
u.click_element(("id","gender-female"))
u.enter_text(("id","FirstName"),"spoorthi")
u.enter_text(("id","LastName"),"BV")
u.enter_text(("id","Email"),"spoorthi15@gmail.com")
u.enter_text(("id","Password"),"12345abc")
u.enter_text(("id","ConfirmPassword"),"12345abc")
u.click_element(("id","register-button"))

sleep(5)
