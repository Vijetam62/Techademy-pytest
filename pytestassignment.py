import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

def test_makemytrip_search(browser):
    browser.get("https://www.makemytrip.com/")
    time.sleep(3)
    try:
        browser.find_element(By.XPATH, "//span[@class='commonModal__close']").click()
    except:
        pass

    browser.find_element(By.XPATH, "//span[text()='Flights']").click()
    time.sleep(3)

    browser.find_element(By.XPATH, "//li[@data-cy='roundTrip']").click()
    time.sleep(3)

    # Enter FROM = HYD
    browser.find_element(By.XPATH, "//input[@id='fromCity']").send_keys("HYD")
    time.sleep(2)
    browser.find_element(By.XPATH, "//span[contains(text(),'Hyderabad')]").click()
    time.sleep(3)

    browser.find_element(By.XPATH, "//input[@id='toCity']").send_keys("MAA")
    time.sleep(2)
    browser.find_element(By.XPATH, "//p[contains(text(),'Chennai')]").click()
    time.sleep(3)

    browser.find_element(By.XPATH, "//div[@aria-label='Fri Sep 26 2025']/div").click()
    time.sleep(3)
    browser.find_element(By.XPATH, "//div[@aria-label='Sat Sep 27 2025']/div").click()
    time.sleep(3)
    browser.find_element(By.XPATH, "//a[text()='Search']").click()
    time.sleep(2)
    assert "flights" in browser.current_url.lower()
    browser.quit()


