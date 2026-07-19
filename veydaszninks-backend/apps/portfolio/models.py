from django.db import models

class TattooDesign(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/')
    artist = models.ForeignKey('artists.Artist', on_delete=models.CASCADE, related_name='tattoo_designs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Portfolio(models.Model):
    artist = models.ForeignKey('artists.Artist', on_delete=models.CASCADE, related_name='portfolios')
    designs = models.ManyToManyField(TattooDesign, related_name='portfolios')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Portfolio of {self.artist.name}"