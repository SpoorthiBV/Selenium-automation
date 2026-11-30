# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
#
# from selenium.webdriver.common.by import By
#
# o = ChromeOptions()
# o.add_experimental_option("detach", True)
# driver = Chrome(options=o)

# driver.get('https://demoqa.com/text-box')
# driver.maximize_window()
# sleep(3)
# ele = driver.find_element(By.ID, 'userName')
# ele.send_keys("spoorthi")
# ele1 = driver.find_element(By.ID, 'userEmail')
# ele1.send_keys("fun.spoorthivijaykumar@gmail.com")
# ele2 = driver.find_element(By.ID, 'currentAddress')
# ele2.send_keys("bangalore")
# ele3 = driver.find_element(By.ID, 'permanentAddress')
# ele3.send_keys("bangalore yes")
# submit = driver.find_element(By.ID, 'submit')
# submit.click()

# driver.get('https://www.amazon.com/')
# driver.maximize_window()
# sleep(3)
# ele = driver.find_element(By.ID, 'twotabsearchtextbox')
# ele.send_keys('earpods')
# submit = driver.find_element(By.ID, 'nav-search-submit-button')
# submit.click()

# driver.get('https://www.amazon.in/')
# driver.maximize_window()
# sleep(5)
# ele = driver.find_element(By.NAME, 'field-keywords')
# ele.send_keys('books')
# search = driver.find_element(By.ID, 'nav-search-submit-button')
# search.click()
#
# driver.get('https://www.facebook.com/')
# driver.maximize_window()
# sleep(3)
# ele = driver.find_element(By.NAME, 'email')
# ele.send_keys('spoorthi')
# ele2 = driver.find_element(By.NAME, 'pass')
# ele2.send_keys('123')

# driver.get('https://demowebshop.tricentis.com/register')
# driver.maximize_window()
# sleep(3)
# ele = driver.find_element(By.ID ,'gender-male')
# ele.click()
# ele1 = driver.find_element(By.NAME ,'FirstName')
# ele1.send_keys('John')
# ele2 = driver.find_element(By.NAME ,'LastName')
# ele2.send_keys('Doe')
# ele3 = driver.find_element(By.NAME ,'Email')
# ele3.send_keys('doespoorthi@gmail.com')
# ele4 = driver.find_element(By.NAME ,'Password')
# ele4.send_keys('1234567')
# ele5 = driver.find_element(By.NAME,'ConfirmPassword')
# ele5.send_keys('1234567')
# ele6 = driver.find_element(By.NAME, 'register-button')
# ele6.click()
#
# from selenium.webdriver import Chrome,ChromeOptions
# o=ChromeOptions()
# o.add_experimental_option("detach", True)
# driver = Chrome(options=o)
# driver.get('https://demowebshop.tricentis.com/register')

from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
from selenium.webdriver.common.by import By
# driver.get('https://www.google.com')
# driver.maximize_window()
# sleep(3)
# driver.find_element(By.TAG_NAME,'textarea').send_keys('selenium')
# driver.find_element(By.TAG_NAME,'a').click()

# driver.get('https://demoqa.com/text-box')
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.TAG_NAME,'input').send_keys('spoorthi')
# driver.find_element(By.TAG_NAME,'input').send_keys('@gmail.com')
# driver.find_element(By.TAG_NAME,'textarea').send_keys('bangalore')
# driver.find_element(By.TAG_NAME,'textarea').send_keys('bangalore')


# driver.get("https://www.amazon.com")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.LINK_TEXT,"Sells").click()

# driver.get('https://www.flipkart.com/')
# driver.maximize_window()
# sleep(5)
# driver.find_element(By.LINK_TEXT,'Beauty').click()

# driver.get('https://www.flipkart.com/')
# driver.maximize_window()
# sleep(5)
# driver.find_element(By.PARTIAL_LINK_TEXT,'Beaut').click()

# driver.get("https://www.amazon.in")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.PARTIAL_LINK_TEXT,"Bestsellers").click()
# sleep(2)
# driver.find_element(By.PARTIAL_LINK_TEXT,"Frido Cloud Comfort").click()

# driver.get("https://www.amazon.in")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,'a[href="/mobile-phones/b/?ie=UTF8&node=1389401031&ref_=nav_cs_mobiles"]').click()


# driver.get("https://www.amazon.in")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR, 'input[placeholder="Search Amazon.in"]').send_keys('mobiles')
# sleep(2)
# driver.find_element(By.CSS_SELECTOR, 'input[value="Go"]').click()

# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,'a[href="/shop/men"]').click()

# driver.get("https://www.myntra.com")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,'a[href="/shop/fwd-women"][data-index="5"]').click()

# driver.get("https://www.instagram.com/")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR, 'input[dir="ltr"][name ="email').send_keys("spoo")
# driver.find_element(By.CSS_SELECTOR,'input[dir="ltr"][name ="pass').send_keys("123")

driver.get('https://www.facebook.com/')
driver.maximize_window()
sleep(2)
driver.find_element(By.CSS_SELECTOR,'input[type="text"][name="email"]').send_keys('spoo')
driver.find_element(By.CSS_SELECTOR,'input[type="password"][name="pass"]').send_keys('hello')
driver.find_element()
