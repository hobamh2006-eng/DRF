from rest_framework import serializers
from django.contrib.auth.models import User

class SignUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'first_name','last_name','email','password'
        ]

        extra = {
            'first_name':{'requierd': True , 'allow_blank': False},
            'last_name':{'requierd': True , 'allow_blank': False},
            'email':{'requierd': False},
            'password':{'requierd': True , 'allow_blank': False},
        }


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'first_name','last_name','email','password'
        ]