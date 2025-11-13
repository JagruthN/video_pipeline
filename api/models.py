# api/models.py
from django.db import models

class Video(models.Model):
    # These are our "statuses" for the job
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PROCESSING = 'PROCESSING', 'Processing'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED', 'Failed'

    title = models.CharField(max_length=255)
    
    # This is key: FileField stores a *reference* to a file.
    # 'upload_to' tells Django to save all uploaded files
    # into a 'raw_videos/' folder inside our main MEDIA root.
    video_file = models.FileField(upload_to='raw_videos/')
    
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.PENDING
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Thumbnail(models.Model):
    # This links a Thumbnail back to its parent Video
    # 'related_name' lets us do video.thumbnails.all()
    # 'on_delete=models.CASCADE' means "If the Video is deleted,
    # delete all its thumbnails too."
    video = models.ForeignKey(
        Video, 
        related_name='thumbnails', 
        on_delete=models.CASCADE
    )
    
    # This will save thumbnails to 'thumbnails/raw/'
    thumbnail_file = models.FileField(upload_to='thumbnails/raw/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Thumbnail for {self.video.title}"