import secrets

from django.db import models


def generate_public_reference():
    return f"SAMPLE-{secrets.token_hex(5).upper()}"


class Booking(models.Model):
    public_reference = models.CharField(
        max_length=20,
        unique=True,
        default=generate_public_reference,
        editable=False,
    )
    passenger_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=32, blank=True)
    origin_city = models.CharField(max_length=100)
    origin_country = models.CharField(max_length=80)
    origin_airport_code = models.CharField(max_length=3, blank=True)
    origin_airport_name = models.CharField(max_length=160, blank=True)
    destination_city = models.CharField(max_length=100)
    destination_country = models.CharField(max_length=80)
    destination_airport_code = models.CharField(max_length=3, blank=True)
    destination_airport_name = models.CharField(max_length=160, blank=True)
    departure_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    adults = models.PositiveSmallIntegerField()
    cabin = models.CharField(max_length=20)
    flight_code = models.CharField(max_length=20)
    airline = models.CharField(max_length=80)
    departure_time = models.CharField(max_length=10)
    arrival_time = models.CharField(max_length=10)
    fare_usd = models.DecimalField(max_digits=9, decimal_places=2)
    extra_segments = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.public_reference} - {self.passenger_name}"
