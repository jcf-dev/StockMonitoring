import logging
import os
import time

from django.conf import settings
from selenium import webdriver

from core import celery_app as app
from .models import ProductLinks
from .utils import _get_unique_code

logger = logging.getLogger(__name__)


@app.task(name="save_store_link_preview")
def save_store_link_preview(pk, store_link, store_link_domain):

    driver = webdriver.Remote(
        command_executor=os.getenv('SELENIUM_LINK'),
        options=webdriver.ChromeOptions()
    )
    driver.set_window_size(1920, 1080)
    obj = ProductLinks.objects.get(pk=pk)
    if not obj.store_link_preview:
        img_folder = os.path.join(settings.MEDIA_ROOT, 'previews')

        if not os.path.exists(img_folder):
            os.mkdir(img_folder)

        driver.get(store_link)
        time.sleep(5)
        file = f'{store_link_domain}-{_get_unique_code()}.png'
        filename = os.path.join(img_folder, file)
        driver.save_screenshot(filename)
        obj.store_link_preview = os.path.join('previews', file)
        obj.save()
    driver.close()
    driver.quit()
