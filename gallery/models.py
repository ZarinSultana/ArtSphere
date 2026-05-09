from django.db import models

# Create your models here.
class Artwork(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    image = models.ImageField(upload_to='artworks/')


    def __str(self):
        return self.title