import uuid

import tldextract
from django.contrib.auth import get_user_model
from django.db.models.signals import post_save, pre_save, post_delete
from django.dispatch import receiver
from allauth.account.models import EmailAddress

from core import celery_app
from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
)
from .utils import _delete_file

UserModel = get_user_model()


@receiver(post_save, sender=UserModel)
def create_and_activate_superuser_email(sender, instance, created, **kwargs):
    if created and instance.is_superuser:
        allauth_email = EmailAddress(
            user=instance, email=instance.email, verified=True, primary=True
        )
        allauth_email.save()


@receiver(pre_save, sender=ProductLinks)
def extract_domain(sender, instance, **kwargs):
    domain = tldextract.extract(instance.store_link)
    instance.store_link_domain = domain.registered_domain
    title = None
    if not instance.amazon_title:
        if instance.product_name:
            title = instance.product_name
            if instance.size:
                title = f"{title}, {instance.size}"
            if instance.color:
                title = f"{title}, {instance.color}"
            if instance.sku:
                title = f"{title} ({instance.sku})"
        instance.amazon_title = title
    # else:
    #     if instance.product_name:
    #         title = instance.product_name
    #         if instance.size:
    #             title = f'{title}, {instance.size}'
    #         if instance.color:
    #             title = f'{title}, {instance.color}'
    #         if instance.sku:
    #             title = f'{title} ({instance.sku})'
    #     if title != instance.amazon_title:
    #         instance.amazon_title = title


@receiver(pre_save, sender=ScrapeLog)
def set_scrapelog_name(sender, instance, **kwargs):
    if not instance.name:
        instance.name = uuid.uuid4()


@receiver(post_save, sender=ScrapeSchedule)
def set_scrape_schedule_name_and_celery_beat(sender, instance, created, **kwargs):
    if created:
        if not instance.name:
            instance.name = f"Schedule-{instance.pk:05d}"
            instance.save()


@receiver(post_save, sender=ProductLinks)
def get_screenshot_preview(sender, instance, created, **kwargs):
    if created:
        celery_app.send_task(
            "get_storelink_preview_task",
            (
                instance.pk,
                instance.store_link,
                instance.store_link_domain,
            ),
        )


@receiver(post_delete, sender=ProductLinks)
def delete_preview(sender, instance, **kwargs):
    if instance.store_link_preview:
        _delete_file(instance.store_link_preview.path)
