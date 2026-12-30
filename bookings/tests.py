from datetime import date, timedelta

from django.test import TestCase
from django.test import override_settings
from django.urls import reverse

from .forms import CABIN_CHOICES, COUNTRIES, FlightSearchForm
from .models import Booking


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        }
    }
)
class FlightFlowTests(TestCase):
    def test_country_and_cabin_choices_cover_requested_options(self):
        self.assertGreaterEqual(len(COUNTRIES), 190)
        self.assertIn(("CA", "Canada"), COUNTRIES)
        self.assertIn(("US", "United States (America)"), COUNTRIES)
        self.assertIn(("first", "First class"), CABIN_CHOICES)
        self.assertIn(("multicity", "Multi-city"), FlightSearchForm.TRIP_CHOICES)

    def test_multi_city_search_saves_additional_segments(self):
        data = self.valid_search()
        data["trip_type"] = "multicity"
        data["return_date"] = ""
        data["segment_2_origin"] = "Ottawa"
        data["segment_2_destination"] = "Toronto"
        data["segment_2_date"] = (date.today() + timedelta(days=40)).isoformat()

        response = self.client.get(reverse("search_flights"), data)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Multi-city itinerary")
        self.assertContains(response, "Ottawa")
        self.assertContains(response, "Toronto")
        self.assertEqual(
            self.client.session["flight_search"]["extra_segments"][0]["origin"],
            "Ottawa",
        )

    def test_airport_search_returns_worldwide_airport_details(self):
        response = self.client.get(reverse("airport_search"), {"q": "London Heathrow"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "London Heathrow Airport")
        self.assertContains(response, "LHR")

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
