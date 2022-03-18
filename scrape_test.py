import datetime
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By


def scrape_website():

    # academy.com algorithm

    link = 'https://www.academy.com/p/nike-mens-legend-20-short-sleeve-t-shirt?gmc_feed=t&sku=red-x-large'
    # link = 'https://www.academy.com/p/brooks-womens-launch-8-running-shoes?sku=pink-raspberry-navy-7-5-b'

    driver = webdriver.Remote(
        command_executor='http://127.0.0.1:4444/wd/hub',
        options=webdriver.ChromeOptions()
    )

    driver.set_window_size(1920, 1080)
    driver.get(link)
    driver.implicitly_wait(10)
    product_name = driver.find_element(
        by=By.CSS_SELECTOR,
        value="h1[data-auid='PDP_ProductName']>div.flex-wrap"
    )

    product_price = driver.find_element(
        by=By.CSS_SELECTOR,
        value="div[data-auid='PDP_ProductPrice']>div>span"
    )

    # todo
    print(product_name.text)
    print(f'{float(product_price.text[1:-2]):.2f}')
    driver.quit()


if __name__ == "__main__":
    scrape_website()
