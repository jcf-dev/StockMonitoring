from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from ..utils import _get_webdriver


# TODO:
def _scrape_walmart_com(product_link, **kwargs):
    driver = _get_webdriver()
    if driver:
        try:
            driver.get(product_link)
            driver.implicitly_wait(5)
        except TimeoutException:
            return False

        wait = WebDriverWait(driver, timeout=5)

        # Get Product Name
        try:
            product_name = wait.until(
                ec.visibility_of_element_located(
                    (
                        By.XPATH,
                        "//*[@id='__next']/div[1]/div/div/div/div/section/main/div/div[2]/div/div[1]/div/div/div[1]/div/div/div[1]/section/h1",
                    )
                )
            )
            product_name = product_name.text
        except TimeoutException:
            product_name = "Unknown"

        product_info = {
            "product_name": product_name,
            # 'size': None,
            # 'color': color,
            # 'sku': sku,
            # 'currency': currency,
            # 'price': price[1:],
            # 'is_available': None
        }

        driver.quit()

        return product_info
