from django.contrib.auth import get_user_model
from django.core.paginator import Paginator
from rest_framework import serializers

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceCurrency,
    PriceHistory,
    ProductHistory,
)

UserModel = get_user_model()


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

    currency = serializers.HyperlinkedRelatedField(
        view_name='api:pricecurrency-detail',
        queryset=PriceCurrency.objects.all()
    )

    class Meta:
        model = PriceHistory
        fields = [
            'url', 'currency', 'price', 'is_current', 'timestamp'
        ]
        read_only_fields = ('timestamp',)


class PriceCurrencySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:pricecurrency-detail")

    class Meta:
        model = PriceCurrency
        fields = [
            'url', 'currency', 'description'
        ]


class SuperAdminUserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name='api:user-detail'
    )

    class Meta:
        model = UserModel
        fields = [
            'url', 'first_name', 'last_name', 'username', 'email', 'is_staff', 'is_superuser'
        ]


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name='api:user-detail'
    )

    class Meta:
        model = UserModel
        fields = [
            'url', 'first_name', 'last_name', 'username', 'email'
        ]
        read_only_fields = ('is_staff', 'is_superuser')


class ProductHistorySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:producthistory-detail"
    )

    product = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        queryset=ProductLinks.objects.all(),
    )

    scrape_sched = serializers.HyperlinkedRelatedField(
        view_name='api:scrapeschedule-detail',
        queryset=ScrapeSchedule.objects.all(),
        required=False,
        allow_null=True
    )

    scrape_log = serializers.HyperlinkedRelatedField(
        view_name='api:scrapelog-detail',
        queryset=ScrapeLog.objects.all(),
        required=False,
        allow_null=True
    )

    price_history = serializers.HyperlinkedRelatedField(
        view_name='api:pricehistory-detail',
        queryset=PriceHistory.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = ProductHistory
        fields = [
            'url', 'product', 'scrape_sched', 'scrape_log', 'price_history',
        ]


class ProductHistoryDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductHistory
        fields = [
            'id', 'product', 'scrape_sched', 'scrape_log', 'price_history',
        ]


class ProductLinksSerializer(serializers.ModelSerializer):

    product_history = ProductHistoryDetailSerializer(
        many=True,
        read_only=True,
        source='producthistory_productlink',
    )

    owner = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = ProductLinks
        fields = ['id', 'store_link', 'store_link_domain', 'store_link_preview',
                  'amazon_title', 'amazon_link', 'product_name', 'size', 'color', 'sku',
                  'remarks', 'is_active', 'created_at', 'updated_at', 'owner', 'product_history']
        read_only_fields = ('store_link_domain', 'store_link_preview', 'owner', 'created_at', 'updated_at')
