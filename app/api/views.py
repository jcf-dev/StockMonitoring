from rest_framework import viewsets, permissions, generics
from django.contrib.auth.models import User, Group

from .models import ProductLinks
from .permissions import IsSuperUser, IsOwner
from .serializers import (
    ProductLinksSerializer,
    UserSerializer,
    GroupSerializer,
    UserCreateSerializer
)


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


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsSuperUser]
    http_method_names = ['get', 'head', 'put']


class UserCreate(generics.CreateAPIView):
    serializer_class = UserCreateSerializer
    permission_classes = [permissions.AllowAny]


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = [IsSuperUser]