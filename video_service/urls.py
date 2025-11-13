# video_service/urls.py
from django.contrib import admin
# Add 'include'
from django.urls import path, include

# Add these lines for MEDIA files during development
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # This "includes" all URLs from 'api/urls.py'
    # and prefixes them with 'api/'.
    # So our final URL is: 'api/upload/'
    path('api/', include('api.urls')), 
]

# This part is for development ONLY
# It tells Django's dev server how to serve the files
# we just uploaded to the /media/ folder.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)