from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "public_reference",
        "passenger_name",
        "origin_city",
        "destination_city",
        "departure_date",
        "created_at",
    )
    search_fields = ("public_reference", "passenger_name", "email")
    readonly_fields = ("public_reference", "created_at")
