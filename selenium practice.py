# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # webdriver = Chrome()
# # from time import sleep
# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # driver = Chrome()
# # driver.get('https://demowebshop.tricentis.com/')
# # sleep(5)
# # driver.maximize_window()
# # from time import sleep
# # # from selenium.webdriver.common.action_chains import ActionChains
# # # from selenium.webdriver.common.keys import Keys
# # # from selenium.webdriver.common.by import By
# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # driver = Chrome()
# # driver.get("https://www.babyforest.in/")
# # driver.maximize_window()
# # sleep(5)
# # size = driver.get_window_size()
# # print(size)
# # position = driver.get_window_position()
# # print(position)
# # title = driver.title
# # print(title)
# # url = driver.current_url
# # print(url)
# # handle = driver.current_window_handle
# # print(handle)
# # # driver.find_element("class name","header-controls__account").click()
# # # driver.find_element("id","customer-authentication-web-email").send_keys("spoothivijaykumar15@gmail.com")
# # # driver.find_element("xpath","//button[@aria-busy='false']").click()
# # # sleep(20)
# # from time import sleep
# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # from selenium.webdriver.common.by import By
# # driver = Chrome()
# # # driver.get('https://www.babyforest.in/?country=IN')
# # driver.maximize_window()
# # sleep(3)
# # driver.find_element("class name","cstm_coll_title").click()
# # sleep(5)
# # driver.find_element("link text"," Baby Face Cream").click()
# # sleep(5)
# # driver.get("https://testautomationpractice.blogspot.com/")
# # driver.find_element("id","alertBtn").click()
# # sleep(3)
# # print(driver.switch_to.alert.text)
# # driver.switch_to.alert.accept()
# # sleep(3)
# # driver.find_element("id","confirmBtn").click()
# # sleep(3)
# # driver.switch_to.alert.dismiss()
# # sleep(3)
# # driver.find_element("id","promptBtn").click()
# # sleep(5)
# # driver.switch_to.alert.send_keys("shishir")
# # sleep(3)
# # driver.switch_to.alert.accept()
# # sleep(10)
# # driver.find_element("xpath","//button[text()='New Tab']").click()
# # sleep(5)
# # driver.find_element("xpath","//button[text()='New Tab']").click()
# # sleep(5)
# # tabs = driver.window_handles
# # parent = tabs[0]
# # driver.switch_to.window(parent)
# # sleep(3)
# # driver.switch_to.window(tabs[1])
#
# # driver.find_element("id","PopUp").click()
# # child_browser = driver.window_handles
# # sleep(5)
# # driver.switch_to.window(child_browser[0])
# # sleep(4)
# # driver.switch_to.window(child_browser[1])
# # sleep(3)
# #
# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # from time import sleep
# # driver = Chrome()
# # driver.get("https://testautomationpractice.blogspot.com/")
# # driver.maximize_window()
# # driver.find_element("id","alertBtn").click()
# # sleep(3)
# # driver.switch_to.alert.accept()
# # sleep(3)
# # driver.find_element("id","confirmBtn").click()
# # sleep(3)
# # driver.switch_to.alert.dismiss()
# # sleep(3)
# # driver.find_element("id","promptBtn").click()
# # sleep(3)
# # driver.switch_to.alert.send_keys("afternoon")
# # sleep(20)
#
# # from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# # driver = Chrome()
# # from time import sleep
# # driver.get("https://testautomationpractice.blogspot.com/")
# # driver.find_element("xpath","//button[text()='New Tab']").click()
# # sleep(5)
# # tabs=driver.window_handles
# # driver.switch_to.window(tabs[0])
# # sleep(3)
# # driver.switch_to.window(tabs[1])
# # sleep(5)
#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("id","PopUp").click()
# new = driver.window_handles
# sleep(5)
# driver.switch_to.window(new[0])
# sleep(5)
# driver.switch_to.window(new[1])
# sleep(3)
#

# driver.find_element('xpath',"//span[text() = 'Deal of the Day']").click()
# sleep(30)
#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# driver.find_element("id","alertBtn").click()
# sleep(4)
# driver.switch_to.alert.accept()
# sleep(5)
# driver.find_element("id",'confirmBtn').click()
# sleep(5)
# driver.switch_to.alert.dismiss()
# sleep(2)
# driver.find_element("id",'promptBtn').click()
# sleep(2)
# driver.switch_to.alert.send_keys("evening")
# sleep(10)

# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# driver.find_element("xpath",'//button[text()="New Tab"]').click()
# sleep(5)
# tab = driver.window_handles
# print(tab)
# driver.switch_to.window(tab[0])
# print(tab[0])
# sleep(5)
# driver.switch_to.window(tab[1])
# print(tab[1])
# sleep(5)

# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("id","PopUp").click()
# window = driver.window_handles
# print(window)
# sleep(3)
# driver.switch_to.window(window[0])
# print(window[0])
# sleep(3)
# driver.switch_to.window(window[1])
# print(window[1])
# sleep(5)
#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.get("https://www.babyforest.in/")
# link = driver.find_elements("xpath",'((//div[@class="footer-top__block-content"])[2]//a[contains(@href,"/policies/shipping")])')
# print(link[0].text)
# link[0].click()
#
# from time import sleep
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# chrome_options=Options()
# chrome_options.add_argument("--disable-notfications")
# driver = webdriver.Chrome(options=chrome_options)
# # driver = Chrome()
# driver.get("https://www.babyforest.in/")
# driver.implicitly_wait(20)
# driver.maximize_window()
# driver.find_element("xpath",'//button[@id="deny"]').click()
# # driver.find_element("xpath",'(//a[@href="/collections/combo"])[2]').click()
# # driver.find_element("xpath",'(//button[@id="custom-add-tocart"])[1]').click()
# sleep(20)

# from time import sleep
# from selenium.webdriver import Chrome, ChromeOptions
# o=ChromeOptions()
# o.add_experimental_option("detach", True)
# driver = Chrome(options=o)
#
# driver.get("https://www.babyforest.in/")
# driver.maximize_window()
# sleep(10)
# driver.find_element("xpath","(//div[@id='webpush-prompt'])[1]")
# driver.switch_to.alert.dismiss()
# driver.find_element("xpath",'(//button[@id="custom-add-tocart"])[1]').click()
# sleep(20)
#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# driver.implicitly_wait(5)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# driver.find_element("id","alertBtn").click()
# sleep(3)
# driver.switch_to.alert.accept()
# driver.find_element("id","confirmBtn").click()
# driver.switch_to.alert.dismiss()
# sleep(3)
# driver.find_element("id","promptBtn").click()
# driver.switch_to.alert.send_keys("today is saturday")
# sleep(10)

#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# from time import sleep
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.find_element("xpath",'//a[@href="/sitemap"]').click()
# wait = WebDriverWait(driver,10)
# wait.until(EC.visibility_of_element_located(("class name","submit"))).click()
#
# from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
# driver = Chrome()
# driver.maximize_window()
# driver.get("https://demoapps.qspiders.com/ui/frames/nested?sublist=1")
# outer_iframe = driver.find_element("xpath",'//iframe[@class="w-full h-96"]')
# driver.switch_to.frame(outer_iframe)
# email = driver.find_element("xpath","//p[text()='Admin@gmail.com']").text
# nested_iframe = driver.find_element("xpath","")


from selenium.webdriver.chrome.webdriver import WebDriver as Chrome
Chrome()










