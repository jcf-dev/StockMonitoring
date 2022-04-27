from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from ..utils import _get_webdriver


# TODO: asos.com requires size to be supplied to determining if the product is in-stock

# //*[@id="att_lightbox_close"]
def _scrape_asos_com(product_link, **kwargs):
    driver = _get_webdriver()
    if driver:
        try:
            driver.get(product_link)
            driver.implicitly_wait(5)
        except TimeoutException:
            return False

        wait = WebDriverWait(driver, timeout=1)

        # Click Lightbox X if exists
        try:
            lightbox_x = wait.until(
                ec.visibility_of_element_located(
                    (By.XPATH, "//*[@id='att_lightbox_close']")
                )
            )
            lightbox_x.click()
        except TimeoutException:
            pass

        # Get Product Name
        try:
            product_name = wait.until(
                ec.visibility_of_element_located(
                    (By.XPATH, "//*[@id='aside-content']/div[1]/h1")
                )
            )
            product_name = product_name.text
        except TimeoutException:
            product_name = "Unknown"

        # Get Product Price
        try:
            price = wait.until(
                ec.visibility_of_element_located(
                    (By.XPATH, "//span[@class='current-price']")
                )
            )
            price = price.text
        except TimeoutException:
            price = "$0.00"
        currency = price[0]

        # Get Product Color
        try:
            color = wait.until(
                ec.visibility_of_element_located(
                    (By.XPATH, "//span[@class='product-colour']")
                )
            )
            color = color.text
        except TimeoutException:
            color = None

        # Get Product SKU
        wait = WebDriverWait(driver, timeout=15)
        try:
            sku = wait.until(
                ec.visibility_of_element_located(
                    (By.XPATH, "//*[@id='product-details-container']/div[2]/div[1]/p")
                )
            )
            sku = sku.text
        except TimeoutException:
            sku = None

        wait = WebDriverWait(driver, timeout=15)
        try:
            wait.until(
                ec.visibility_of_element_located((By.XPATH, "//*[@id='oos-label']/h3"))
            )
            is_available = False
        except TimeoutException:
            is_available = True

        product_info = {
            "product_name": product_name,
            "size": None,
            "color": color,
            "sku": sku,
            "currency": currency,
            "price": price[1:],
            "is_available": is_available,
        }

        driver.quit()

        return product_info
