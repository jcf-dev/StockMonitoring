from rest_framework import viewsets, permissions, generics
from django.contrib.auth import get_user_model
from django.shortcuts import redirect

from .permissions import IsSuperUser, IsOwner
from .models import (
    ProductLinks,
    ProductLinkPreview,
    ScrapeSchedule,
    ScrapeLog,
    PriceHistory,
    PriceCurrency,
    ProductHistory
)

from .serializers import (
    ProductLinksSerializer,
    ProductLinkPreviewSerializer,
    ScrapeScheduleSerializer,
    ScrapeLogSerializer,
    PriceHistorySerializer,
    ProductHistorySerializer,
    PriceCurrencySerializer,
    UserSerializer
)


def home(request):
    return redirect('api/openapi/')


class ProductLinksViewSet(viewsets.ModelViewSet):
    queryset = ProductLinks.objects.all()
    serializer_class = ProductLinksSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner_id=self.request.user)

    def get_queryset(self, *args, **kwargs):
        if self.request.user.is_superuser:
            return ProductLinks.objects.all()
        return ProductLinks.objects.all().filter(owner_id=self.request.user)


class ProductLinkPreviewViewSet(viewsets.ModelViewSet):
    queryset = ProductLinkPreview.objects.all()
    serializer_class = ProductLinkPreviewSerializer
    permission_classes = [permissions.IsAuthenticated]


class ScrapeScheduleViewSet(viewsets.ModelViewSet):
    queryset = ScrapeSchedule.objects.all()
    serializer_class = ScrapeScheduleSerializer
    permission_classes = [permissions.IsAuthenticated]


class ScrapeLogViewSet(viewsets.ModelViewSet):
    queryset = ScrapeLog.objects.all()
    serializer_class = ScrapeLogSerializer
    permission_classes = [permissions.IsAuthenticated]


class PriceHistoryViewSet(viewsets.ModelViewSet):
    queryset = PriceHistory.objects.all()
    serializer_class = PriceHistorySerializer
    permission_classes = [permissions.IsAuthenticated]


class PriceCurrencyViewSet(viewsets.ModelViewSet):
    queryset = PriceCurrency.objects.all()
    serializer_class = PriceCurrencySerializer
    permission_classes = [permissions.IsAuthenticated]


class UserViewSet(viewsets.ModelViewSet):
    queryset = get_user_model().objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsSuperUser]
    # http_method_names = ['get', 'head', 'put', 'delete']


class ProductHistoryViewSet(viewsets.ModelViewSet):
    queryset = ProductHistory.objects.all()
    serializer_class = ProductHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
