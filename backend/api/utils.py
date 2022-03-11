import base64
import os
import uuid

from selenium import webdriver


def _get_unique_code():
    return base64.urlsafe_b64encode(uuid.uuid4().bytes).rstrip(b'=').decode('ascii')


def _delete_file(path):
    # Deletes file from filesystem.
    if os.path.isfile(path):
        os.remove(path)


def _get_webdriver():
    driver = webdriver.Remote(
        command_executor=os.getenv('SELENIUM_LINK'),
        options=webdriver.ChromeOptions()
    )
    driver.set_window_size(1920, 1080)
    return driver
