import logging
import os
import uuid

from django.conf import settings

from core import celery_app as app
from celery.utils.log import get_task_logger
from .models import ProductLinks
from .utils import _get_webdriver, _delete_file
from .email import _send_email

logger = get_task_logger(__name__)


@app.task(name="get_storelink_screenshot_preview")
def get_storelink_screenshot_preview(pk, store_link, store_link_domain):

    driver = _get_webdriver()
    obj = ProductLinks.objects.get(pk=pk)

    if obj.store_link_preview:
        _delete_file(obj.store_link_preview.path)

    img_full_path = os.path.join(settings.MEDIA_ROOT, 'previews', store_link_domain)
    img_rel_path = os.path.join('previews', store_link_domain)

    if not os.path.exists(img_full_path):
        os.mkdir(img_full_path)

    driver.get(store_link)
    driver.implicitly_wait(5)

    file = f'{uuid.uuid4()}.png'
    filename = os.path.join(img_full_path, file)
    driver.save_screenshot(filename)

    obj.store_link_preview = os.path.join(img_rel_path, file)
    obj.save()

    driver.close()
    driver.quit()


@app.task(name="send_email")
def send_email(email, **kwargs):
    logger.info('Sent Test Email!')
    return _send_email(email, **kwargs)
