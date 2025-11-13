# api/views.py
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Video
from .serializers import VideoSerializer
from .tasks import generate_thumbnails_task  # <--- 1. CHANGE THIS IMPORT

class VideoUploadView(generics.CreateAPIView):
    queryset = Video.objects.all()
    serializer_class = VideoSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        video_obj = serializer.save() # Save the object, get an instance
        
        # --- 2. CALL THE *NEW* TASK ---
        # We pass the ID because it's lightweight and safe for Celery.
        generate_thumbnails_task.delay(video_obj.id) 

        # This response is now 100% accurate
        return Response(
            {"status": "Upload successful. Processing has started."}, 
            status=status.HTTP_201_CREATED, 
            headers=self.get_success_headers(serializer.data)
        )