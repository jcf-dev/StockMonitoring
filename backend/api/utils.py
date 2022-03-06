import base64
import os
import uuid

from django.conf import settings
from selenium import webdriver


def get_screenshot(url):
    driver = webdriver.Remote(
        command_executor='http://127.0.0.1:4444/wd/hub',
        options=webdriver.ChromeOptions()
    )
    driver.get(url)
    ss = os.path.join(settings.MEDIA_ROOT, 'screenshots', f'{make_unique_code()}.png')
    return driver.save_screenshot(ss)


def make_unique_code():
    return base64.urlsafe_b64encode(uuid.uuid4().bytes).rstrip(b'=').decode('ascii')
