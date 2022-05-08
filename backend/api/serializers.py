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

DATE_TIME_FORMAT = "%Y-%m-%d %I:%M %p"


class ScrapeScheduleSerializer(serializers.ModelSerializer):
    datetime_start = serializers.DateTimeField(format=DATE_TIME_FORMAT)

    class Meta:
        model = ScrapeSchedule
        fields = [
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
        ]


class ScrapeLogSerializer(serializers.ModelSerializer):
    timestamp = serializers.DateTimeField(format=DATE_TIME_FORMAT)

    class Meta:
        model = ScrapeLog
        fields = ["id", "product", "name", "status", "email_sent", "timestamp"]
        read_only_fields = (
            "name",
            "timestamp",
        )


class PriceHistorySerializer(serializers.ModelSerializer):
    timestamp = serializers.DateTimeField(format=DATE_TIME_FORMAT)

    class Meta:
        model = PriceHistory
        fields = ["id", "product", "currency", "price", "is_current", "timestamp"]
        read_only_fields = ("timestamp",)


class PriceCurrencySerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceCurrency
        fields = ["id", "currency", "description"]


class SuperAdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = [
            "id",
            "first_name",
            "last_name",
            "username",
            "email",
            "is_staff",
            "is_superuser",
        ]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = ["id", "first_name", "last_name", "username", "email"]
        read_only_fields = ("is_staff", "is_superuser")


class ProductLinksSerializer(serializers.ModelSerializer):

    # scrape_sched = ScrapeScheduleSerializer(
    #     many=True,
    #     # read_only=True,
    #     source='product_scrapesched',
    #     required=False
    # )
    #
    # scrape_log = ScrapeLogSerializer(
    #     many=True,
    #     read_only=True,
    #     source='product_scrapelog',
    # )
    #
    # price_history = PriceHistorySerializer(
    #     many=True,
    #     read_only=True,
    #     source='product_price',
    # )
    created_at = serializers.DateTimeField(format=DATE_TIME_FORMAT, read_only=True)
    updated_at = serializers.DateTimeField(format=DATE_TIME_FORMAT, read_only=True)

    owner = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = ProductLinks

        fields = [
            "id",
            "store_link",
            "store_link_domain",
            "store_link_preview",
            "amazon_title",
            "amazon_link",
            "product_name",
            "size",
            "color",
            "sku",
            "remarks",
            "is_active",
            "created_at",
            "updated_at",
            "owner",
            # 'scrape_sched',
            # 'scrape_log',
            # 'price_history'
        ]

        read_only_fields = (
            "store_link_domain",
            "store_link_preview",
            "owner",
            "created_at",
            "updated_at",
        )
