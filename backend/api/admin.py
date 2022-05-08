from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceHistory,
    PriceCurrency,
)


@admin.register(ProductLinks)
class ProductLinksAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product_name",
        "size",
        "color",
        "sku",
        "store_link_domain",
        "store_link",
        "owner",
        "is_active",
        "store_link_preview",
        "amazon_link",
        "amazon_title",
        "remarks",
        "created_at",
        "updated_at",
    )

    list_filter = (("is_active", admin.BooleanFieldListFilter),)

    readonly_fields = (
        "store_link_domain",
        "created_at",
        "updated_at",
        "store_link_preview",
    )

    search_fields = (
        "id",
        "product_name",
        "size",
        "color",
        "sku",
    )

    ordering = ("id",)

    fieldsets = (
        (
            _("Store Link Details"),
            {
                "fields": (
                    "store_link",
                    "store_link_domain",
                    "store_link_preview",
                )
            },
        ),
        (
            _("Product Details"),
            {"fields": ("product_name", "size", "color", "sku", "remarks")},
        ),
        (
            _("Amazon Details"),
            {
                "fields": (
                    "amazon_title",
                    "amazon_link",
                )
            },
        ),
        (
            _("Other Details"),
            {
                "fields": (
                    "is_active",
                    "owner",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(ScrapeSchedule)
class ScrapeScheduleAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product",
        "name",
        "every",
        "freq",
        "datetime_start",
        "timezone",
        # "sunday",
        # "monday",
        # "tuesday",
        # "wednesday",
        # "thursday",
        # "friday",
        # "saturday",
        "is_onetime",
    )

    list_filter = (
        ("freq", admin.EmptyFieldListFilter),
        ("timezone", admin.EmptyFieldListFilter),
        ("is_onetime", admin.BooleanFieldListFilter),
    )

    search_fields = (
        "id",
        "name",
        "freq",
    )

    ordering = ("id",)

    fieldsets = (
        (_("Product Details"), {"fields": ("product",)}),
        (
            _("Schedule Details"),
            {
                "fields": (
                    "name",
                    "every",
                    "freq",
                    "datetime_start",
                    "timezone",
                    "is_onetime",
                )
            },
        ),
        # (
        #     _("Active On"),
        #     {
        #         "fields": (
        #             "sunday",
        #             "monday",
        #             "tuesday",
        #             "wednesday",
        #             "thursday",
        #             "friday",
        #             "saturday",
        #         )
        #     },
        # ),
    )


@admin.register(ScrapeLog)
class ScrapeLogAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product",
        "name",
        "status",
        "email_sent",
        "timestamp",
    )

    readonly_fields = (
        "timestamp",
        "name",
    )

    list_filter = (
        ("status", admin.EmptyFieldListFilter),
        ("email_sent", admin.BooleanFieldListFilter),
    )

    search_fields = (
        "id",
        "status",
    )

    ordering = ("id",)

    fieldsets = (
        (_("Product Details"), {"fields": ("product",)}),
        (
            _("Log Details"),
            {
                "fields": (
                    "status",
                    "email_sent",
                    "timestamp",
                )
            },
        ),
    )


@admin.register(PriceCurrency)
class PriceCurrencyAdmin(admin.ModelAdmin):
    list_display = ("id", "currency", "description")

    search_fields = (
        "id",
        "currency",
    )

    ordering = ("id",)

    fieldsets = ((_("Currency Details"), {"fields": ("currency", "description")}),)


@admin.register(PriceHistory)
class PriceHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product",
        "currency",
        "price",
        "price",
        "is_current",
        "timestamp",
    )

    readonly_fields = ("timestamp",)

    list_filter = (("is_current", admin.BooleanFieldListFilter),)

    search_fields = (
        "id",
        "currency__currency",
    )

    ordering = ("id",)

    fieldsets = (
        (_("Product Details"), {"fields": ("product",)}),
        (
            _("Price History Details"),
            {
                "fields": (
                    "currency",
                    "price",
                    "is_current",
                    "timestamp",
                )
            },
        ),
    )
