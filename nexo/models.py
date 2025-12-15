from django.db import models
from django.contrib.auth.models import User

class Car(models.Model):
    name = models.CharField(max_length=100)          # Car model name
    registration_number = models.CharField(max_length=20, unique=True)
    price_per_day = models.FloatField()
    image = models.ImageField(upload_to="cars/", null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.registration_number})"

    class Meta:
        db_table = "nexo_car"


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name


class RentalRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("returned", "Returned"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    pickup_date = models.DateField()
    return_date = models.DateField()

    total_days = models.IntegerField()
    total_amount = models.FloatField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "nexo_rental_request"

    def __str__(self):
        return f"{self.user.username} → {self.car.name} ({self.status})"
