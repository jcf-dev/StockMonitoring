from django.contrib.auth import get_user_model
from django.core.paginator import Paginator
from rest_framework import serializers

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceCurrency,
    PriceHistory,
)

UserModel = get_user_model()


class ScrapeScheduleSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapeschedule-detail"
    )

    product = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        queryset=ProductLinks.objects.all()
    )

    class Meta:
        model = ScrapeSchedule
        fields = [
            'url',
            'product',
            'name',
            'every',
            'freq',
            'datetime_start',
            'sunday',
            'monday',
            'tuesday',
            'wednesday',
            'thursday',
            'friday',
            'saturday',
            'is_onetime'
        ]


class ScrapeLogSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:scrapelog-detail"
    )

    product = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        queryset=ProductLinks.objects.all()
    )

    class Meta:
        model = ScrapeLog
        fields = [
            'url',
            'product',
            'name',
            'status',
            'email_sent',
            'timestamp'
        ]
        read_only_fields = ('name', 'timestamp',)


class PriceHistorySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:pricehistory-detail")

    currency = serializers.HyperlinkedRelatedField(
        view_name='api:pricecurrency-detail',
        queryset=PriceCurrency.objects.all()
    )

    product = serializers.HyperlinkedRelatedField(
        view_name='api:productlinks-detail',
        queryset=ProductLinks.objects.all()
    )

    class Meta:
        model = PriceHistory
        fields = [
            'url',
            'product',
            'currency',
            'price',
            'is_current',
            'timestamp'
        ]
        read_only_fields = ('timestamp',)


class PriceCurrencySerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:pricecurrency-detail")

    class Meta:
        model = PriceCurrency
        fields = [
            'url',
            'currency',
            'description'
        ]


class SuperAdminUserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name='api:user-detail'
    )

    class Meta:
        model = UserModel
        fields = [
            'url',
            'first_name',
            'last_name',
            'username',
            'email',
            'is_staff',
            'is_superuser'
        ]


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name='api:user-detail'
    )

    class Meta:
        model = UserModel
        fields = [
            'url',
            'first_name',
            'last_name',
            'username',
            'email'
        ]
        read_only_fields = ('is_staff', 'is_superuser')


class ProductLinksSerializer(serializers.ModelSerializer):
    scrape_sched = ScrapeScheduleSerializer(
        many=True,
        read_only=True,
        source='product_scrapesched',
    )

    scrape_log = ScrapeLogSerializer(
        many=True,
        read_only=True,
        source='product_scrapelog',
    )

    price_history = PriceHistorySerializer(
        many=True,
        read_only=True,
        source='product_price',
    )

    owner = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = ProductLinks

        fields = [
            'id',
            'store_link',
            'store_link_domain',
            'store_link_preview',
            'amazon_title',
            'amazon_link',
            'product_name',
            'size',
            'color',
            'sku',
            'remarks',
            'is_active',
            'created_at',
            'updated_at',
            'owner',
            'scrape_sched',
            'scrape_log',
            'price_history'
        ]

        read_only_fields = (
            'store_link_domain',
            'store_link_preview',
            'owner',
            'created_at',
            'updated_at'
        )
