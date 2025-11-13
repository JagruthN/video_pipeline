# api/serializers.py
from rest_framework import serializers
from .models import Video

class VideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Video
        # 'fields' lists all the properties the API will read/write
        # We only want users to set the 'title' and 'video_file'
        fields = ['id', 'title', 'video_file', 'status', 'uploaded_at']
        
        # 'status' and 'uploaded_at' should be set by the server, not the user
        read_only_fields = ['id', 'status', 'uploaded_at']