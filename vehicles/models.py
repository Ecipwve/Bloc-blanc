from django.db import models


class Vehicle(models.Model):
    class VehicleStatus(models.TextChoices):
        AVAILABLE = "available", "Disponible"
        IN_SERVICE = "in_service", "En service"
        SOLD = "sold", "Vendu"

    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    mileage = models.PositiveIntegerField(default=0)
    vin = models.CharField(max_length=64, unique=True)
    status = models.CharField(
        max_length=20,
        choices=VehicleStatus.choices,
        default=VehicleStatus.AVAILABLE,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.make} {self.model} ({self.year})"


