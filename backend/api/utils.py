import base64
import os
import uuid

from selenium import webdriver


def _get_unique_code():
    return base64.urlsafe_b64encode(uuid.uuid4().bytes).rstrip(b'=').decode('ascii')


def _delete_file(path: str):
    if os.path.isfile(path):
        os.remove(path)


def _get_webdriver(width: int = 1920, height: int = 1080):
    driver = webdriver.Remote(
        command_executor=os.getenv('SELENIUM_LINK'),
        options=webdriver.ChromeOptions()
    )
    driver.set_window_size(width, height)
    return driver
