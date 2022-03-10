from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import(
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceCurrency,
    PriceHistory,
    ProductHistory
)


class ProductLinksSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:productlinks-detail"
    )
    owner_id = serializers.HyperlinkedRelatedField(
        view_name='api:user-detail',
        read_only=True
    )

    class Meta:
        model = ProductLinks
        fields = ['url', 'store_link', 'store_link_domain', 'store_link_preview',
                  'amazon_title', 'amazon_link', 'product_name', 'size', 'color', 'sku',
                  'remarks', 'owner_id', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ('store_link_domain', 'store_link_preview', 'created_at', 'updated_at')


class ScrapeScheduleSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapeschedule-detail"
    )

    class Meta:
        model = ScrapeSchedule
        fields = [
            'url', 'name', 'every', 'freq', 'datetime_start', 'datetime_end',
            'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday',
            'saturday', 'is_onetime'
        ]


class ScrapeLogSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapelog-detail"
    )

    class Meta:
        model = ScrapeLog
        fields = [
            'url', 'name', 'status', 'email_sent', 'timestamp'
        ]
        read_only_fields = ('name', 'timestamp',)


class PriceHistorySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:pricehistory-detail")

    currency_id = serializers.HyperlinkedRelatedField(
        view_name='api:pricecurrency-detail',
        queryset=PriceCurrency.objects.all()
    )

    class Meta:
        model = PriceHistory
        fields = [
            'url', 'currency_id', 'price', 'is_current', 'timestamp'
        ]
        read_only_fields = ('timestamp',)


class PriceCurrencySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:pricecurrency-detail")

    class Meta:
        model = PriceCurrency
        fields = [
            'url', 'currency'
        ]


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:user-detail")

    class Meta:
        model = get_user_model()
        fields = [
            'url', 'first_name', 'last_name', 'username', 'email', 'is_staff', 'is_superuser'
        ]


class ProductHistorySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:producthistory-detail")

    product_id = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        queryset=ProductLinks.objects.all()
    )

    scrape_sched_id = serializers.HyperlinkedRelatedField(
        view_name='api:scrapeschedule-detail',
        queryset=ScrapeSchedule.objects.all()
    )

    scrape_log_id = serializers.HyperlinkedRelatedField(
        view_name='api:scrapelog-detail',
        queryset=ScrapeLog.objects.all()
    )

    price_history_id = serializers.HyperlinkedRelatedField(
        view_name='api:pricehistory-detail',
        queryset=PriceHistory.objects.all()
    )

    class Meta:
        model = ProductHistory
        fields = [
            'url', 'product_id', 'scrape_sched_id', 'scrape_log_id', 'price_history_id'
        ]
