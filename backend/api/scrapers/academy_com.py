from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from ..utils import _get_webdriver


def _scrape_academy_com(product_link, **kwargs):
    driver = _get_webdriver()
    if driver:
        try:
            driver.get(product_link)
            driver.implicitly_wait(5)
        except TimeoutException:
            return False

        wait = WebDriverWait(driver, timeout=1)

        # Get Product Name
        try:
            product_name = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.XPATH,
                        "//*[@id='pdpContentWrapper']/section[2]/div[1]/h1"
                    )
                )
            )
            product_name = product_name.text
        except TimeoutException:
            product_name = 'Unknown'

        # Get Product Price & Currency
        try:
            price = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.CSS_SELECTOR,
                        "div[data-auid='PDP_ProductPrice']>div>span"
                    )
                )
            )
            price = price.text
        except TimeoutException:
            price = "$000"
        currency = price[0]

        # Get Product Size
        try:
            size = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.XPATH,
                        "//*[@id='pdpContentWrapper']/section[3]/header/div/span[2]"
                    )
                )
            )
            size = size.text
        except TimeoutException:
            size = None

        # Get Product Color
        try:
            color = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.XPATH,
                        "//*[@id='pdpContentWrapper']/section[4]/header/div/span[2]"
                    )
                )
            )
            color = color.text
        except TimeoutException:
            color = None

        # Get Product SKU
        try:
            sku = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.CSS_SELECTOR,
                        "div[data-auid='sku-data']>span"
                    )
                )
            )
            sku = sku.text
        except TimeoutException:
            sku = None

        # Get Out of Stock Status, True if On Stock, otherwise False
        is_available = False

        try:
            elem = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.CSS_SELECTOR,
                        "div[data-auid='sku-data']>span"
                    )
                )
            )
            elem.find_element(
                by=By.XPATH,
                value="//div[contains(text(),'Out Of Stock')]"
            )
        except TimeoutException:
            is_available = True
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
