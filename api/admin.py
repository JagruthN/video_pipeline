
# api/admin.py
from django.contrib import admin
from .models import Video, Thumbnail

# This "registers" the model with the admin site
@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'status', 'uploaded_at')
    list_filter = ('status',)

@admin.register(Thumbnail)
class ThumbnailAdmin(admin.ModelAdmin):
    list_display = ('id', 'video', 'uploaded_at')
    search_fields = ('video__title',)