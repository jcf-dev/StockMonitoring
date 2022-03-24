import os
import uuid
import datetime

from allauth.account.models import EmailAddress
from celery.utils.log import get_task_logger
from django.conf import settings
from django.contrib.auth import get_user_model

from core import celery_app as app
from .email import _send_email
from .models import ProductLinks, ScrapeLog, PriceHistory
from .scrapers import scrape_website
from .utils import _get_webdriver, _delete_file

UserModel = get_user_model()

logger = get_task_logger(__name__)


@app.task(name="get_storelink_preview_task")
def get_storelink_preview_task(pk, store_link, store_link_domain):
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

    driver.quit()


@app.task(name="scrape_website_task")
def scrape_website_task(product_pk):
    product = ProductLinks.objects.get(pk=product_pk)
    if product.is_active:
        owner_email = EmailAddress.objects.get(user=product.owner)
        product_info = scrape_website(product.store_link)
        if product_info:
            if product_info['is_available']:
                scrape_log = ScrapeLog.objects.create(
                    product=product,
                    status='in_stock',
                    email_sent=False
                )
                email_data = {
                    # 'name': '',
                    'to_address': [owner_email],
                    'subject': 'A product you\'re monitoring, came back in stock!',
                    'template': 'api/email_notification.txt',
                    'product': product.product_name,
                    'product_link': product.store_link,
                    'timestamp': datetime.datetime.now(datetime.timezone.utc).strftime('%b, %d %Y - %I:%M %p %Z')

                }
                if _send_email(email_data):
                    scrape_log.email_sent = True
                    scrape_log.save()
                else:
                    scrape_log.email_sent = False
                    scrape_log.save()
            else:
                ScrapeLog.objects.create(
                    product=product,
                    status='out_stock',
                    email_sent=False
                )
            # Update Product Details based from Scraped Data
            if product.product_name != product_info['product_name'] and product_info['product_name'] != 'Unknown':
                product.product_name = product_info['name']
            if product_info['size'] is not None and product_info['size'] != '':
                product.size = product_info['size']
            if product_info['color'] is not None and product_info['color'] != '':
                product.color = product_info['color']
            if product_info['sku'] is not None and product_info['sku'] != '':
                product.sku = product_info['sku']
            product.save()
        else:
            ScrapeLog.objects.create(
                product=product,
                status='out_stock',
                email_sent=False
            )


@app.task(name="send_email_task")
def send_email_task(product, email):
    email_data = {
        'to_address': [''],
        'product': '',
        'product_link': '',
        'subject': '',
        'template': 'api/email_notification.txt',
    }

    return _send_email(email_data)
