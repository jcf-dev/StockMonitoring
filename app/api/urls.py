from django.urls import path, include
from rest_framework import routers
from . import views

app_name = 'api'

router = routers.DefaultRouter()
router.register(r'product_links', views.ProductLinksViewSet)
router.register(r'users', views.UserViewSet)
router.register(r'groups', views.GroupViewSet)

urlpatterns = [
    # path('<int:pk>/', views.ProductLinksList, name='product_link_list_api'),
    path(r'', include(router.urls)),
    path(r'users/create', views.UserCreate.as_view()),
]
