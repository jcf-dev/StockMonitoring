from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from ..utils import _get_webdriver


def _scrape_academy_com(product_link, **kwargs):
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
                value="//*[@id='pdpContentWrapper']/section[2]/div[1]/h1"
            ).text
        except NoSuchElementException:
            product_name = 'Unknown'

        # Get Product Price & Currency
        try:
            price = driver.find_element(
                by=By.CSS_SELECTOR,
                value="div[data-auid='PDP_ProductPrice']>div>span"
            ).text
        except NoSuchElementException:
            price = "$000"
        currency = price[0]

        # Get Product Size
        try:
            size = driver.find_element(
                by=By.XPATH,
                value="//*[@id='pdpContentWrapper']/section[3]/header[1]/div/span[2]"
            ).text
        except NoSuchElementException:
            size = None

        # Get Product Color
        try:
            color = driver.find_element(
                by=By.XPATH,
                value="//*[@id='pdpContentWrapper']/section[4]/header/div/span[2]"
            ).text
        except NoSuchElementException:
            color = None

        # Get Product SKU
        try:
            sku = driver.find_element(
                by=By.CSS_SELECTOR,
                value="div[data-auid='sku-data']>span"
            ).text
        except NoSuchElementException:
            sku = None

        is_available = False

        # Get Out of Stock Status, True if On Stock, otherwise False
        try:
            elem = driver.find_element(
                by=By.CSS_SELECTOR,
                value="div[data-auid='PDP_DeliveryInfo_ShipToHome']"
            )
            elem.find_element(
                by=By.XPATH,
                value="//div[contains(text(),'Out Of Stock')]"
            )
        except NoSuchElementException:
            is_available = True

        product_info = {
            'product_name': product_name,
            'size': size,
            'color': color,
            'sku': sku,
            'currency': currency,
            'price': price,
            'is_available': is_available
        }

        driver.quit()

        return product_info
    return False
