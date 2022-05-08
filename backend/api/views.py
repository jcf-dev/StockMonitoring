import json
import uuid
import datetime
import pytz

from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from rest_framework import viewsets, status
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django_celery_beat.models import (
    PeriodicTask,
    PeriodicTasks,  # This model is only used as an index to keep track of when the schedule has changed.
    IntervalSchedule,
)

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceHistory,
    PriceCurrency,
)
from .permissions import IsSuperUser
from .serializers import (
    ProductLinksSerializer,
    ScrapeScheduleSerializer,
    ScrapeLogSerializer,
    PriceHistorySerializer,
    PriceCurrencySerializer,
    SuperAdminUserSerializer,
    UserSerializer,
)

UserModel = get_user_model()


def home(request):
    return redirect("api/v1/")


class ProductLinksViewSet(viewsets.ModelViewSet):
    queryset = ProductLinks.objects.all()
    serializer_class = ProductLinksSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return ProductLinks.objects.all()
        return ProductLinks.objects.all().filter(owner=self.request.user)


class ScrapeScheduleViewSet(viewsets.ModelViewSet):
    queryset = ScrapeSchedule.objects.all()
    serializer_class = ScrapeScheduleSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        scrape_sched = ScrapeScheduleSerializer(data=request.data)
        if scrape_sched.is_valid():
            product_link = get_object_or_404(
                ProductLinks, id=scrape_sched.validated_data.get("product").pk
            )

            task = "scrape_website_task"
            every = scrape_sched.validated_data.get("every")
            freq = str(scrape_sched.validated_data.get("freq")).lower()
            timezone = scrape_sched.validated_data.get("timezone")
            is_onetime = scrape_sched.validated_data.get("is_onetime")
            start_time: datetime.datetime = scrape_sched.validated_data.get(
                "datetime_start"
            )
            start_time.replace(tzinfo=pytz.timezone(timezone))

            interval, _ = IntervalSchedule.objects.get_or_create(
                every=every,
                period=IntervalSchedule.HOURS
                if freq == "hour"
                else IntervalSchedule.DAYS,
            )
            interval.save()

            periodic_task = PeriodicTask(
                name=f"pk_{product_link.pk}_{uuid.uuid4()}_",
                task=task,
                interval=interval,
                one_off=is_onetime,
                start_time=start_time,
                args=json.dumps([product_link.pk]),
            )
            periodic_task.save()

            scrape_sched.save()
            return Response(
                scrape_sched.data,
                status=status.HTTP_201_CREATED,
            )
        return Response(scrape_sched.errors, status=status.HTTP_400_BAD_REQUEST)

    # def perform_create(self, serializer):
    #     pass

    def update(self, request, *args, **kwargs):
        pass


class ScrapeLogViewSet(viewsets.ModelViewSet):
    queryset = ScrapeLog.objects.all()
    serializer_class = ScrapeLogSerializer
    permission_classes = [IsSuperUser]


class PriceHistoryViewSet(viewsets.ModelViewSet):
    queryset = PriceHistory.objects.all()
    serializer_class = PriceHistorySerializer
    permission_classes = [IsAuthenticated]


class PriceCurrencyViewSet(viewsets.ModelViewSet):
    queryset = PriceCurrency.objects.all()
    serializer_class = PriceCurrencySerializer
    permission_classes = [IsSuperUser]


class UserViewSet(viewsets.ModelViewSet):
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsSuperUser]

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return UserModel.objects.all()
        return UserModel.objects.all().filter(id=self.request.user.id)

    def get_serializer_class(self):
        if self.request.user.is_superuser:
            return SuperAdminUserSerializer
        return UserSerializer

    # http_method_names = ['get', 'head', 'put', 'delete']
