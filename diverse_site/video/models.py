from django.db import models

# Create your models here.
class BaseModel (models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True
# 视频详细数据
class Video(BaseModel):
    title=models.CharField(max_length=32)
    descrition=models.TextField()