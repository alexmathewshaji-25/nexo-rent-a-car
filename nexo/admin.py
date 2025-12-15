from django.contrib import admin
from .models import Car, Contact, RentalRequest


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("name", "registration_number", "price_per_day")
    search_fields = ("name", "registration_number")


@admin.register(RentalRequest)
class RentalRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "car", "status", "pickup_date", "return_date")
    list_filter = ("status",)


admin.site.register(Contact)
