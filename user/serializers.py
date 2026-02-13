from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.exceptions import ValidationError


class UserBaseSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=50)
    password = serializers.CharField()
    

class UserAuthSerializer(UserBaseSerializer):
    pass


class UserCreateSerializer(UserBaseSerializer):


    def validate_username(self, name):
        try:
            User.objects.get(name=name)
        except User.DoesNotExist:
            return name
        raise ValidationError('user already exists')