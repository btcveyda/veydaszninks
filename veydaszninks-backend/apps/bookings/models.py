from django.db import models

class Booking(models.Model):
    artist = models.ForeignKey('artists.Artist', on_delete=models.CASCADE)
    client_name = models.CharField(max_length=255)
    client_email = models.EmailField()
    appointment_date = models.DateTimeField()
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking for {self.client_name} with {self.artist.name} on {self.appointment_date}"