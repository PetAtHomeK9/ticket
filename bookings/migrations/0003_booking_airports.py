from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("bookings", "0002_alter_booking_public_reference"),
    ]

    operations = [
        migrations.AddField(
            model_name="booking",
            name="origin_airport_code",
            field=models.CharField(blank=True, max_length=3),
        ),
        migrations.AddField(
            model_name="booking",
            name="origin_airport_name",
            field=models.CharField(blank=True, max_length=160),
        ),
        migrations.AddField(
            model_name="booking",
            name="destination_airport_code",
            field=models.CharField(blank=True, max_length=3),
        ),
        migrations.AddField(
            model_name="booking",
            name="destination_airport_name",
            field=models.CharField(blank=True, max_length=160),
        ),
    ]
