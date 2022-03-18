from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import (
    ProductLinks,
    ScrapeSchedule,
    ScrapeLog,
    PriceHistory,
    PriceCurrency,
    ProductHistory,
)
from .permissions import (
    IsSuperUser,
    IsAuthenticatedOwner
)
from .serializers import (
    ProductLinksSerializer,
    ScrapeScheduleSerializer,
    ScrapeLogSerializer,
    PriceHistorySerializer,
    ProductHistorySerializer,
    PriceCurrencySerializer,
    SuperAdminUserSerializer,
    UserSerializer
)

UserModel = get_user_model()


def home(request):
    return redirect('api/')


class ProductLinksViewSet(viewsets.ModelViewSet):
    queryset = ProductLinks.objects.all()
    serializer_class = ProductLinksSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner_id=self.request.user)

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return ProductLinks.objects.all()
        return ProductLinks.objects.all().filter(owner_id=self.request.user)


class ScrapeScheduleViewSet(viewsets.ModelViewSet):
    queryset = ScrapeSchedule.objects.all()
    serializer_class = ScrapeScheduleSerializer
    permission_classes = [IsAuthenticated]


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
    permission_classes = [IsAuthenticated]

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return UserModel.objects.all()
        return UserModel.objects.all().filter(id=self.request.user.id)

    def get_serializer_class(self):
        if self.request.user.is_superuser:
            return SuperAdminUserSerializer
        return UserSerializer

    # http_method_names = ['get', 'head', 'put', 'delete']


class ProductHistoryViewSet(viewsets.ModelViewSet):
    queryset = ProductHistory.objects.all()
    serializer_class = ProductHistorySerializer
    permission_classes = [IsAuthenticated]
