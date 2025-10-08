from rest_framework import serializers
from .models import LikedItem
from django.contrib.contenttypes.models import ContentType


class LikedItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LikedItem
        fields = ['id', 'user', 'content_type', 'object_id', 'reaction']
        read_only_fields = ['user', 'created_at']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
    
    