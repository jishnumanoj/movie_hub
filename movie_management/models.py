from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=200)
    actor = models.CharField(max_length=200)
    duration = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.title}"
    