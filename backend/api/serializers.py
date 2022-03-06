import requests
from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import(
    ProductLinks,
    ProductLinkPreview,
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
        fields = ['url', 'domain', 'title', 'link', 'remarks',
                  'owner_id', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ('created_at', 'updated_at')


class ProductLinkPreviewSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:productlinkpreview-detail"
    )
    product_id = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        many=False,
        queryset=ProductLinks.objects.all()
    )

    class Meta:
        model = ProductLinkPreview
        fields = ['url', 'product_id', 'preview']


class ScrapeScheduleSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapeschedule-detail"
    )

    class Meta:
        model = ScrapeSchedule
        fields = [
            'url', 'freq', 'date_start', 'date_end',
            'time_start', 'time_end', 'sunday', 'monday',
            'tuesday', 'wednesday', 'thursday', 'friday',
            'saturday'
        ]


class ScrapeLogSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapelog-detail"
    )

    class Meta:
        model = ScrapeLog
        fields = [
            'url', 'status', 'email_sent', 'timestamp'
        ]
        read_only_fields = ('timestamp',)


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
        many=True,
        queryset=ProductLinks.objects.all()
    )

    scrape_sched_id = serializers.HyperlinkedRelatedField(
        view_name='api:scrapeschedule-detail',
        many=True,
        queryset=ScrapeSchedule.objects.all()
    )

    scrape_log_id = serializers.HyperlinkedRelatedField(
        view_name='api:scrapelog-detail',
        many=True,
        queryset=ScrapeLog.objects.all()
    )

    price_history_id = serializers.HyperlinkedRelatedField(
        view_name='api:pricehistory-detail',
        many=True,
        queryset=ProductHistory.objects.all()
    )

    class Meta:
        model = ProductHistory
        fields = [
            'url', 'product_id', 'scrape_sched_id', 'scrape_log_id', 'price_history_id'
        ]
