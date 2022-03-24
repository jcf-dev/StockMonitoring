from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from ..utils import _get_webdriver


# TODO: asos.com requires size to be supplied to determining if the product is on-stock
def _scrape_asos_com(product_link, **kwargs):
    driver = _get_webdriver()
    if driver:
        try:
            driver.get(product_link)
            driver.implicitly_wait(10)
        except TimeoutException:
            return False

        # Get Product Name
        try:
            product_name = driver.find_element(
                by=By.XPATH,
                value="//*[@id='aside-content']/div[1]/h1"
            ).text
        except NoSuchElementException:
            product_name = 'Unknown'

        # Get Product Price
        try:
            price = driver.find_element(
                by=By.XPATH,
                value="//span[@class='current-price']"
            ).text
        except NoSuchElementException:
            price = "$0.00"
        currency = price[0]

        # Get Product SKU
        try:
            sku = driver.find_element(
                by=By.XPATH,
                value="//*[@id='product-details-container']/div[2]/div[1]/p"
            ).text
        except NoSuchElementException:
            sku = None

        # Get Product Color
        try:
            color = driver.find_element(
                by=By.XPATH,
                value="//span[@class='product-colour']"
            ).text
        except NoSuchElementException:
            color = None

        product_info = {
            'product_name': product_name,
            'size': None,
            'color': color,
            'sku': sku,
            'currency': currency,
            'price': price[1:],
            'is_available': None
        }

        driver.quit()

        return product_info
