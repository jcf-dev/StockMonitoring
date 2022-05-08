import zoneinfo
from functools import lru_cache

from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

UserModel = get_user_model()


@lru_cache(maxsize=None)
def get_timezones():
    tz = []
    for t in zoneinfo.available_timezones():
        tz.append((f"{t}", t))
    tz.sort(key=lambda i: i[1], reverse=False)
    return tz


class ProductLinks(models.Model):
    class ProductLinksActiveObjects(models.Manager):
        def get_queryset(self):
            return super().get_queryset().filter(is_active=True)

    store_link = models.URLField(_("Store Link"))
    store_link_domain = models.CharField(
        _("Store Link Domain"), max_length=150, null=True, blank=True
    )
    store_link_preview = models.ImageField(
        _("Store Link Preview"), upload_to="previews/", null=True, blank=True
    )
    amazon_title = models.CharField(
        _("Amazon Title"), max_length=500, null=True, blank=True
    )
    amazon_link = models.URLField(_("Amazon Link"), null=True, blank=True)
    product_name = models.CharField(_("Product Name"), max_length=250)
    size = models.CharField(_("Size"), max_length=50, null=True, blank=True)
    color = models.CharField(_("Color"), max_length=50, null=True, blank=True)
    sku = models.CharField(_("SKU"), max_length=20, null=True, blank=True)
    remarks = models.TextField(_("Remarks"), null=True, blank=True)

    owner = models.ForeignKey(
        UserModel,
        on_delete=models.RESTRICT,
        verbose_name=_("Owner ID"),
        related_name="productlinks_user",
    )

    is_active = models.BooleanField(_("Is Active"), default=True)
    created_at = models.DateTimeField(_("Created At"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Updated At"), auto_now=True)

    objects = models.Manager()
    product_active = ProductLinksActiveObjects()

    class Meta:
        verbose_name = _("Product Link")
        verbose_name_plural = _("Product Links")

    def __str__(self):
        return self.product_name


class ScrapeSchedule(models.Model):
    freq_choices = [
        ("hour", _("Hour")),
        ("day", _("Day")),
    ]

    product = models.ForeignKey(
        ProductLinks,
        on_delete=models.CASCADE,
        verbose_name=_("Product"),
        related_name="product_scrapesched",
    )

    name = models.CharField(_("Name"), max_length=150, null=True, blank=True)
    every = models.IntegerField(_("Every"))
    freq = models.CharField(_("Frequency"), choices=freq_choices, max_length=150)
    datetime_start = models.DateTimeField(_("Datetime Start"), default=timezone.now)
    timezone = models.CharField(
        _("Timezone"),
        choices=get_timezones(),
        max_length=150,
        default="UTC",
        null=True,
        blank=True,
    )
    # sunday = models.BooleanField(_("Sunday"), default=False)
    # monday = models.BooleanField(_("Monday"), default=False)
    # tuesday = models.BooleanField(_("Tuesday"), default=False)
    # wednesday = models.BooleanField(_("Wednesday"), default=False)
    # thursday = models.BooleanField(_("Thursday"), default=False)
    # friday = models.BooleanField(_("Friday"), default=False)
    # saturday = models.BooleanField(_("Saturday"), default=False)
    is_onetime = models.BooleanField(_("Is Onetime"), default=False)

    objects = models.Manager()

    class Meta:
        verbose_name = _("Scrape Schedule")
        verbose_name_plural = _("Scrape Schedules")

    def __str__(self):
        return self.name


class ScrapeLog(models.Model):
    status_choices = [
        ("in_stock", _("In Stock")),
        ("out_stock", _("Out of Stock")),
        ("not_found", _("Not Found")),
        ("fetch_error", _("Link Fetch Error")),
    ]

    product = models.ForeignKey(
        ProductLinks,
        on_delete=models.CASCADE,
        verbose_name=_("Product"),
        related_name="product_scrapelog",
    )

    name = models.UUIDField(
        _("Name"), max_length=150, null=True, blank=True, unique=True
    )
    status = models.CharField(_("Status"), choices=status_choices, max_length=150)
    email_sent = models.BooleanField(_("Email Sent"))
    timestamp = models.DateTimeField(_("Timestamp"), auto_now_add=True)

    objects = models.Manager()

    class Meta:
        verbose_name = _("Scrape Log")
        verbose_name_plural = _("Scrape Logs")

    def __str__(self):
        return str(self.name)


class PriceCurrency(models.Model):
    currency = models.CharField(
        _("Currency"),
        max_length=3,
        help_text=_("Max 3 characters. Currency Abbreviation ex. USD, GDP, etc."),
    )
    description = models.CharField(
        _("Currency Description"), max_length=150, null=True, blank=True
    )

    objects = models.Manager()

    class Meta:
        verbose_name = _("Price Currency")
        verbose_name_plural = _("Price Currencies")

    def __str__(self):
        return str(self.currency)


class PriceHistory(models.Model):
    currency = models.ForeignKey(
        PriceCurrency,
        on_delete=models.RESTRICT,
        verbose_name=_("Currency"),
        related_name="pricehistory_currency",
    )

    product = models.ForeignKey(
        ProductLinks,
        on_delete=models.CASCADE,
        verbose_name=_("Product"),
        related_name="product_price",
    )

    price = models.FloatField(_("Price"))
    is_current = models.BooleanField(_("Is Current"))
    timestamp = models.DateTimeField(_("Timestamp"), auto_now_add=True)

    objects = models.Manager()

    class Meta:
        verbose_name = _("Price History")
        verbose_name_plural = _("Price Histories")

    def __str__(self):
        return str(self.price)
