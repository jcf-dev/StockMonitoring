from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceHistory,
    PriceCurrency,
    ProductHistory,
)

EXCLUDED_MODELS = [
    # 'LogEntry',
    # 'Permission',
    # 'Group',
    # 'ContentType',
    # 'Session',
    # 'User',
]


@admin.register(ProductLinks)
class ProductLinksAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'store_link',
        'amazon_link',
        'product_name',
        'amazon_title',
        'size',
        'color',
        'sku',
        'remarks',
        'owner_id',
        'is_active',
        'created_at',
        'updated_at',
        'store_link_preview',
    )

    list_filter = (
        ('is_active', admin.BooleanFieldListFilter),
    )

    readonly_fields = (
        'created_at',
        'updated_at',
        'store_link_preview',
    )

    search_fields = (
        'id',
        'product_name',
        'size',
        'color',
        'sku',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Store Link Details'), {
            'fields': (
                'store_link',
                'store_link_domain',
                'store_link_preview',
            )
        }),
        (_('Product Details'), {
            'fields': (
                'product_name',
                'size',
                'color',
                'sku',
            )
        }),
        (_('Amazon Details'), {
            'fields': (
                'amazon_title',
                'amazon_link',
            )
        }),
        (_('Other Details'), {
            'fields': (
                'is_active',
                'owner_id',
                'created_at',
                'updated_at',
            )
        }),
    )


@admin.register(ScrapeSchedule)
class ScrapeScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'every',
        'freq',
        'datetime_start',
        'datetime_end',
        'sunday',
        'monday',
        'tuesday',
        'wednesday',
        'thursday',
        'friday',
        'saturday',
        'is_onetime',
    )

    list_filter = (
        ('freq', admin.EmptyFieldListFilter),
        ('is_onetime', admin.BooleanFieldListFilter),
    )

    search_fields = (
        'id',
        'name',
        'freq',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Schedule Details'), {
            'fields': (
                'name',
                'every',
                'freq',
                'datetime_start',
                'datetime_end',
                'is_onetime',
            )
        }),
        (_('Active On'), {
            'fields': (
                'sunday',
                'monday',
                'tuesday',
                'wednesday',
                'thursday',
                'friday',
                'saturday',
            )
        }),
    )


@admin.register(ScrapeLog)
class ScrapeLogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'status',
        'email_sent',
        'timestamp',
    )

    readonly_fields = (
        'timestamp',
        'name',
    )

    list_filter = (
        ('status', admin.EmptyFieldListFilter),
        ('email_sent', admin.BooleanFieldListFilter),
    )

    search_fields = (
        'id',
        'status',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Log Details'), {
            'fields': (
                'status',
                'email_sent',
                'timestamp',
            )
        }),
    )


@admin.register(PriceCurrency)
class PriceCurrencyAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'currency',
    )

    search_fields = (
        'id',
        'currency',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Currency Details'), {
            'fields': (
                'currency',
            )
        }),
    )


@admin.register(PriceHistory)
class PriceHistoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'currency_id',
        'price',
        'price',
        'is_current',
        'timestamp',
    )

    readonly_fields = (
        'timestamp',
    )

    list_filter = (
        ('is_current', admin.BooleanFieldListFilter),
    )

    search_fields = (
        'id',
        'currency_id__currency',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Price History Details'), {
            'fields': (
                'currency_id',
                'price',
                'is_current',
                'timestamp',
            )
        }),
    )


@admin.register(ProductHistory)
class ProductHistoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'product_id',
        'scrape_sched_id',
        'scrape_log_id',
        'price_history_id',
    )

    search_fields = (
        'id',
    )

    ordering = ('id',)

    fieldsets = (
        (_('Product History Details'), {
            'fields': (
                'product_id',
                'scrape_sched_id',
                'scrape_log_id',
                'price_history_id',
            )
        }),
    )
