# api/tasks.py
import os
import subprocess
from celery import shared_task
from django.conf import settings
from django.core.files.base import ContentFile
from .models import Video, Thumbnail

@shared_task
def generate_thumbnails_task(video_id):
    try:
        # 1. Get the Video object
        video = Video.objects.get(id=video_id)
        video.status = Video.Status.PROCESSING
        video.save()

        # 2. Get the full local path to the video file
        # video.video_file.path gives the absolute path
        # e.g., /home/user/dev/video_pipeline/media/raw_videos/my_vid.mp4
        input_path = video.video_file.path
        
        # 3. Define a temporary output path for thumbnails
        # We'll save them, then read them back into the Thumbnail model
        output_dir = os.path.join(settings.MEDIA_ROOT, 'thumbnails', 'raw')
        # Ensure the directory exists
        os.makedirs(output_dir, exist_ok=True)
        
        # 4. Run ffmpeg command for 3 thumbnails (at 1s, 2s, 3s)
        for i in range(1, 4):
            # e.g., /home/user/dev/.../thumbnails/raw/thumb_1_1.jpg
            temp_thumb_filename = f'thumb_{video_id}_{i}.jpg'
            temp_thumb_path = os.path.join(output_dir, temp_thumb_filename)
            
            # The actual ffmpeg command
            subprocess.run([
                'ffmpeg',
                '-i', input_path,      # Input file
                '-ss', f'00:00:0{i}',  # Seek to the i-th second
                '-vframes', '1',       # Get only 1 frame
                temp_thumb_path,       # Output file path
                '-y'                   # Overwrite output file if it exists
            ], check=True) # 'check=True' will raise an error if ffmpeg fails

            # 5. Save the generated thumbnail to the Thumbnail model
            with open(temp_thumb_path, 'rb') as f_thumb:
                # We use ContentFile to wrap the raw binary data
                thumb_content = ContentFile(f_thumb.read())
                
                thumb_obj = Thumbnail(video=video)
                # Django's FileField .save() method is smart.
                # It takes the filename and the content,
                # and handles saving it to the correct 'upload_to' path.
                thumb_obj.thumbnail_file.save(temp_thumb_filename, thumb_content, save=True)

            # 6. Clean up the temporary file from disk
            os.remove(temp_thumb_path)
        
        # 7. Update the video status to COMPLETED
        video.status = Video.Status.COMPLETED
        video.save()
        print(f"--- Task Finished: Thumbnails generated for Video {video_id} ---")

    except Exception as e:
        # If ANYTHING goes wrong, log it and mark the video as FAILED
        print(f"--- Task FAILED for Video {video_id}: {e} ---")
        if 'video' in locals():
            video.status = Video.Status.FAILED
            video.save()