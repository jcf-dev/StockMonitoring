from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model

User = get_user_model()


class ProductLinks(models.Model):

    class ProductActiveObjects(models.Manager):
        def get_queryset(self):
            return super().get_queryset() .filter(is_active=True)

    domain = models.CharField(_('Domain'), max_length=150)
    title = models.TextField(_('Title'))
    link = models.URLField(_('URL'))
    remarks = models.TextField(_('Remarks'), null=True, blank=True)
    owner_id = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('Owner ID'))
    is_active = models.BooleanField(_('Is Active'), default=True)
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)

    objects = models.Manager()
    product_active = ProductActiveObjects()


class ScrapeSched(models.Model):
    date_start = models.DateField(_('Date Start'))
    date_end = models.DateField(_('Date End'))
    freq = models.CharField(_('Frequency'), max_length=150)


class ScrapeLog(models.Model):
    status = models.CharField(_('Status'), max_length=150)
    email_sent = models.BooleanField(_('Email Sent'))
    timestamp = models.DateTimeField(_('Timestamp'), auto_now_add=True)


class PriceHistory(models.Model):
    price = models.FloatField(_('Price'))
    is_current = models.BooleanField(_('Is Current'))
    timestamp = models.DateTimeField(_('Timestamp'), auto_now_add=True)


class ProductHistory(models.Model):
    product_id = models.ForeignKey(ProductLinks, on_delete=models.CASCADE, verbose_name=_('Product ID'))
    scrape_sched_id = models.ForeignKey(ScrapeSched, on_delete=models.CASCADE, verbose_name=_('Scrape Schedule ID'))
    scrape_log_id = models.ForeignKey(ScrapeLog, on_delete=models.CASCADE, verbose_name=_('Scrape Log ID'))
    price_history_id = models.ForeignKey(PriceHistory, on_delete=models.CASCADE, verbose_name=_('Price History ID'))
