import os
from dj_rest_auth.registration.views import VerifyEmailView, ConfirmEmailView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, re_path, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

from api.views import home

schema_view = get_schema_view(
    openapi.Info(
        title=os.getenv('API_TITLE'),
        default_version=os.getenv('API_VERSION'),
        description=os.getenv('API_DESCRIPTION'),
        contact=openapi.Contact(email=os.getenv('API_CONTACT')),

    ),
    public=True,
    permission_classes=(permissions.AllowAny,)
)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/v1/', include('api.urls')),
    re_path(
        r'^api/v1/docs(?P<format>\.json|\.yaml)$',
        schema_view.without_ui(cache_timeout=0),
        name='schema-json'
    ),
    path(
        'api/v1/docs/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui'
    ),
    path('api/v1/auth/', include('dj_rest_auth.urls')),
    path(
        'api/v1/auth/register/account-confirm-email/<str:key>/',
        ConfirmEmailView.as_view()
    ),
    path(
        'api/v1/auth/register/',
        include('dj_rest_auth.registration.urls')
    ),
    path(
        'api/v1/auth/register/account-confirm-email/',
        VerifyEmailView.as_view(),
        name='account_email_verification_sent'
    ),


]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
