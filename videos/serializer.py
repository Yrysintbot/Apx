from rest_framework import serializers
from .models import Video

class VideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Video
        fields = ['id', 'youtube_url', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']