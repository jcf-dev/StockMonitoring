from django.contrib.auth.models import User, Group
from rest_framework import serializers

from .models import ProductLinks


class ProductLinksSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="api:productlinks-detail"
    )
    owner_id = serializers.HyperlinkedRelatedField(
        view_name="api:user-detail",
        read_only=True
    )

    class Meta:
        model = ProductLinks
        fields = ['url', 'domain', 'title', 'link', 'remarks',
                  'owner_id', 'is_active', 'created_at', 'updated_at']


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="api:user-detail")

    class Meta:
        model = User
        fields = ['url', 'first_name', 'last_name', 'username', 'email', 'is_staff', 'is_superuser', 'groups']


class UserCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'username', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        user = User(**validated_data)
        password = validated_data.pop('password')
        user.set_password(password)
        user.save()
        return user


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ['url', 'name']
