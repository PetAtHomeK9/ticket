from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Booking


class FlightFlowTests(TestCase):
    def valid_search(self):
        return {
            "trip_type": "round",
            "origin_city": "Bogota",
            "origin_country": "CO",
            "destination_city": "Miami",
            "destination_country": "US",
            "departure_date": (date.today() + timedelta(days=30)).isoformat(),
            "return_date": (date.today() + timedelta(days=37)).isoformat(),
            "adults": "2",
            "cabin": "economy",
        }

    def test_search_displays_flight_offers(self):
        response = self.client.get(reverse("search_flights"), self.valid_search())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Northstar Air")
        self.assertEqual(len(response.context["offers"]), 3)

    def test_booking_can_be_tracked_by_its_reference(self):
        self.client.get(reverse("search_flights"), self.valid_search())
        response = self.client.post(
            reverse("book_flight", kwargs={"flight_code": "SKY401"}),
            {
                "passenger_name": "Avery Example",
                "email": "avery@example.com",
                "phone": "",
            },
        )

        self.assertRedirects(
            response,
            reverse(
                "confirmation",
                kwargs={"reference": Booking.objects.get().public_reference},
            ),
        )
        booking = Booking.objects.get()
        self.assertEqual(booking.fare_usd, 850)
        confirmation = self.client.get(response.url)
        self.assertContains(confirmation, "ITINERARY")
        self.assertContains(confirmation, booking.public_reference)
        self.assertContains(confirmation, "08:30")
        self.assertContains(confirmation, "Print / Save as PDF")
        tracked = self.client.get(
            reverse("track_booking"),
            {"reference": booking.public_reference.lower()},
        )
        self.assertContains(tracked, booking.public_reference)
        self.assertContains(tracked, "Site record saved")

    def test_round_trip_requires_a_return_date(self):
        data = self.valid_search()
        data["return_date"] = ""

        response = self.client.get(reverse("search_flights"), data)

        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "Add a return date", status_code=400)
