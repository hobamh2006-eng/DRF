from rest_framework import serializers
from .models import product , Review

class ProuductSerializer(serializers.ModelSerializer):
    class Meta:
        model = product
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'        