from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from django.dispatch import receiver
from django.db.models.signals import post_save
# from .tasks import save_link_preview, test_add
from core import celery_app

User = get_user_model()


class ProductLinks(models.Model):
    class ProductLinksActiveObjects(models.Manager):
        def get_queryset(self):
            return super().get_queryset().filter(is_active=True)

    domain = models.CharField(_('Domain'), max_length=150)
    title = models.TextField(_('Title'))
    link = models.URLField(_('Link'))
    remarks = models.TextField(_('Remarks'), null=True, blank=True)
    owner_id = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('Owner ID'))
    preview = models.ImageField(_('Preview'), upload_to='previews/', null=True, blank=True)
    is_active = models.BooleanField(_('Is Active'), default=True)
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)

    objects = models.Manager()
    product_active = ProductLinksActiveObjects()

    class Meta:
        verbose_name = _('Product Link')
        verbose_name_plural = _('Product Links')

    def __str__(self):
        return self.domain


@receiver(post_save, sender=ProductLinks)
def take_preview(sender, instance, created, **kwargs):
    if created:
        celery_app.send_task('save_link_preview', (instance.pk, instance.link, instance.domain,))


class ScrapeSchedule(models.Model):

    freq_choices = [
        ('hourly', _('Hourly')),
        ('daily', _('Daily')),
        ('weekly', _('Weekly')),
        ('monthly', _('Monthly')),
        ('yearly', _('Yearly')),
    ]

    freq = models.CharField(_('Frequency'), choices=freq_choices, max_length=150)
    datetime_start = models.DateTimeField(_('Datetime Start'))
    datetime_end = models.DateTimeField(_('Datetime End'))
    sunday = models.BooleanField(_('Sunday'), default=False)
    monday = models.BooleanField(_('Monday'), default=False)
    tuesday = models.BooleanField(_('Tuesday'), default=False)
    wednesday = models.BooleanField(_('Wednesday'), default=False)
    thursday = models.BooleanField(_('Thursday'), default=False)
    friday = models.BooleanField(_('Friday'), default=False)
    saturday = models.BooleanField(_('Saturday'), default=False)

    objects = models.Manager()


class ScrapeLog(models.Model):
    status = models.CharField(_('Status'), max_length=150)
    email_sent = models.BooleanField(_('Email Sent'))
    timestamp = models.DateTimeField(_('Timestamp'), auto_now_add=True)

    objects = models.Manager()


class PriceCurrency(models.Model):
    currency = models.CharField(_('Currency'), max_length=3,
                                help_text=_('Max 3 characters. Currency Abbreviation ex. USD, GDP, etc.'))
    objects = models.Manager()

    def __str__(self):
        return self.currency


class PriceHistory(models.Model):
    currency_id = models.ForeignKey(PriceCurrency, on_delete=models.RESTRICT, verbose_name=_('Currency'))
    price = models.FloatField(_('Price'))
    is_current = models.BooleanField(_('Is Current'))
    timestamp = models.DateTimeField(_('Timestamp'), auto_now_add=True)

    objects = models.Manager()


class ProductHistory(models.Model):
    product_id = models.ForeignKey(ProductLinks, on_delete=models.CASCADE, verbose_name=_('Product ID'))
    scrape_sched_id = models.ForeignKey(ScrapeSchedule, on_delete=models.SET_NULL,
                                        null=True, blank=True, verbose_name=_('Scrape Schedule ID'))
    scrape_log_id = models.ForeignKey(ScrapeLog, on_delete=models.SET_NULL,
                                      null=True, blank=True, verbose_name=_('Scrape Log ID'))
    price_history_id = models.ForeignKey(PriceHistory, on_delete=models.SET_NULL,
                                         null=True, blank=True, verbose_name=_('Price History ID'))

    objects = models.Manager()
