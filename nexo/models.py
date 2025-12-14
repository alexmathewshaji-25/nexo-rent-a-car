from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class Cab(models.Model):
    cab_name = models.CharField(max_length=100)
    cab_number = models.CharField(max_length=20)
    driver_name = models.CharField(max_length=100)
    price_per_km = models.FloatField()
    image = models.ImageField(upload_to="cabs/", null=True, blank=True)

    def __str__(self):
        return self.cab_name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name


class BookingRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cab = models.ForeignKey("Cab", on_delete=models.CASCADE)

    pickup_date = models.DateField()
    return_date = models.DateField()

    total_days = models.IntegerField(default=1)
    total_amount = models.FloatField(default=0)

    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
        ],
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} → {self.cab} ({self.status})"