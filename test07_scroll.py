# Scroll to an element on a webpage using Selenium WebDriver

# Import the necessary modules from Selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

# Create a Chrome browser instance
driver = webdriver.Chrome()

# Wait for x seconds
t=2
time.sleep(t)

# Navigate to the page on pixabay
driver.get('https://pixabay.com/')

# Maximize the window
driver.maximize_window()

# if the element is found, it is scrolled into view using the execute_script method
try:
    time.sleep(t)
    find = driver.find_element(By.XPATH, "//*[@id='app']/div[1]/div[2]/div[2]/div/div[2]/a")
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", find)
except NoSuchElementException as ex:
    print("Element Unvailable: " + str(ex))
    time.sleep(t)
finally:
    driver.quit()