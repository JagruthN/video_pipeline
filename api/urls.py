# api/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # This gives our view the address 'api/upload/'
    path('upload/', views.VideoUploadView.as_view(), name='video-upload'),
]