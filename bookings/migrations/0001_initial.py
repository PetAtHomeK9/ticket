import bookings.models
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Booking",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "public_reference",
                    models.CharField(
                        default=bookings.models.generate_public_reference,
                        editable=False,
                        max_length=15,
                        unique=True,
                    ),
                ),
                ("passenger_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(blank=True, max_length=32)),
                ("origin_city", models.CharField(max_length=100)),
                ("origin_country", models.CharField(max_length=80)),
                ("destination_city", models.CharField(max_length=100)),
                ("destination_country", models.CharField(max_length=80)),
                ("departure_date", models.DateField()),
                ("return_date", models.DateField(blank=True, null=True)),
                ("adults", models.PositiveSmallIntegerField()),
                ("cabin", models.CharField(max_length=20)),
                ("flight_code", models.CharField(max_length=20)),
                ("airline", models.CharField(max_length=80)),
                ("departure_time", models.CharField(max_length=10)),
                ("arrival_time", models.CharField(max_length=10)),
                ("fare_usd", models.DecimalField(decimal_places=2, max_digits=9)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
