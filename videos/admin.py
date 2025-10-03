from django.contrib import admin
from .models import Video

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['youtube_url', 'created_at']
    search_fields = ['youtube_url', 'description']
    list_filter = ['created_at']