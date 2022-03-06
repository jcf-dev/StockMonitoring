
from django.urls import path, include
from rest_framework import routers

from . import views

app_name = 'api'

router = routers.DefaultRouter()
router.register('product-links', views.ProductLinksViewSet)
router.register('product-preview', views.ProductLinkPreviewViewSet)
router.register('scrape-schedule', views.ScrapeScheduleViewSet)
router.register('scrape-log', views.ScrapeLogViewSet)
router.register('price-history', views.PriceHistoryViewSet)
router.register('price-currency', views.PriceCurrencyViewSet)
router.register('product-history', views.ProductHistoryViewSet)
router.register('users', views.UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
