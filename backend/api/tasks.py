import logging
import os
import time

from django.conf import settings
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException

from core import celery_app as app
from .models import ProductLinks
from .utils import get_unique_code


@app.task(name="save_link_preview")
def save_link_preview(pk, link, domain):
    try:
        driver = webdriver.Remote(
            command_executor=os.getenv('SELENIUM_LINK'),
            options=webdriver.ChromeOptions()
        )
        driver.set_window_size(1920, 1080)
        obj = ProductLinks.objects.get(pk=pk)
        if not obj.preview:
            img_folder = os.path.join(settings.MEDIA_ROOT, 'previews')

            if not os.path.exists(img_folder):
                os.mkdir(img_folder)

            driver.get(link)
            time.sleep(5)
            file = f'{domain}-{get_unique_code()}.png'
            filename = os.path.join(img_folder, file)
            driver.save_screenshot(filename)
            obj.preview = os.path.join('previews', file)
            obj.save()
        driver.quit()
    except WebDriverException as e:
        logging.error(e, exc_info=True)
