from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("bookings", "0003_booking_airports"),
    ]

    operations = [
        migrations.AddField(
            model_name="booking",
            name="extra_segments",
            field=models.JSONField(blank=True, default=list),
        ),
    ]
