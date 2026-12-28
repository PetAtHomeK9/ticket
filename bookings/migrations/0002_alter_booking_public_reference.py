import bookings.models
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("bookings", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="booking",
            name="public_reference",
            field=models.CharField(
                default=bookings.models.generate_public_reference,
                editable=False,
                max_length=20,
                unique=True,
            ),
        ),
    ]
