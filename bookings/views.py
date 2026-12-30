import airportsdata

from django.http import JsonResponse
from decimal import Decimal

from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import FlightSearchForm, TrackingForm, TravelerForm
from .models import Booking

FLIGHT_OFFERS = [
    {
        "code": "SKY401",
        "airline": "Northstar Air",
        "departure_time": "08:30",
        "arrival_time": "13:10",
        "duration": "4h 40m",
        "stops": "Nonstop",
        "fare": Decimal("425.00"),
    },
    {
        "code": "SKY208",
        "airline": "Bluebird Airways",
        "departure_time": "12:15",
        "arrival_time": "17:35",
        "duration": "5h 20m",
        "stops": "Nonstop",
        "fare": Decimal("389.00"),
    },
    {
        "code": "SKY735",
        "airline": "Atlas Connect",
        "departure_time": "16:45",
        "arrival_time": "23:05",
        "duration": "6h 20m",
        "stops": "1 stop",
        "fare": Decimal("312.00"),
    },
]

COUNTRY_NAMES = dict(
    (code, name) for code, name in FlightSearchForm.base_fields["origin_country"].choices
)
AIRPORTS = airportsdata.load("IATA")


def airport_search(request):
    query = request.GET.get("q", "").strip().casefold()
    try:
        limit = max(1, min(int(request.GET.get("limit", "12")), 25))
    except (TypeError, ValueError):
        limit = 12
    if len(query) < 2:
        return JsonResponse([], safe=False)

    matches = []
    for airport in AIRPORTS.values():
        searchable = " ".join(
            (
                airport.get("iata", ""),
                airport.get("name", ""),
                airport.get("city", ""),
                airport.get("subd", ""),
                airport.get("country", ""),
            )
        ).casefold()
        if query in searchable:
            matches.append(
                {
                    "code": airport.get("iata", ""),
                    "name": airport.get("name", ""),
                    "city": airport.get("city", ""),
                    "country": airport.get("country", ""),
                }
            )
            if len(matches) >= limit:
                break
    return JsonResponse(matches, safe=False)


def home(request):
    return render(request, "bookings/home.html", {"form": FlightSearchForm()})


def search_flights(request):
    form = FlightSearchForm(request.GET)
    if not form.is_valid():
        return render(request, "bookings/home.html", {"form": form}, status=400)

    search = form.cleaned_data
    extra_segments = []
    if search["trip_type"] == "multicity":
        for index in range(2, 4):
            origin = request.GET.get(f"segment_{index}_origin", "").strip()
            destination = request.GET.get(f"segment_{index}_destination", "").strip()
            date_value = request.GET.get(f"segment_{index}_date", "").strip()
            if origin or destination or date_value:
                extra_segments.append(
                    {
                        "origin": origin,
                        "destination": destination,
                        "date": date_value,
                        "origin_code": request.GET.get(f"segment_{index}_origin_code", "").strip(),
                        "destination_code": request.GET.get(
                            f"segment_{index}_destination_code", ""
                        ).strip(),
                    }
                )
    search["extra_segments"] = extra_segments

    request.session["flight_search"] = {
        "trip_type": search["trip_type"],
        "origin_city": search["origin_city"],
        "origin_country": search["origin_country"],
        "destination_city": search["destination_city"],
        "destination_country": search["destination_country"],
        "origin_airport_code": search["origin_airport_code"],
        "origin_airport_name": search["origin_airport_name"],
        "destination_airport_code": search["destination_airport_code"],
        "destination_airport_name": search["destination_airport_name"],
        "departure_date": search["departure_date"].isoformat(),
        "return_date": search["return_date"].isoformat() if search["return_date"] else "",
        "adults": search["adults"],
        "cabin": search["cabin"],
        "extra_segments": extra_segments,
    }
    offers = [
        {
            **offer,
            "origin_city": search["origin_city"],
            "origin_country": COUNTRY_NAMES[search["origin_country"]],
            "destination_city": search["destination_city"],
            "destination_country": COUNTRY_NAMES[search["destination_country"]],
        }
        for offer in FLIGHT_OFFERS
    ]
    return render(
        request,
        "bookings/search_results.html",
        {
            "form": form,
            "offers": offers,
            "search": search,
        },
    )


def book_flight(request, flight_code):
    search = request.session.get("flight_search")
    if not search:
        return redirect("home")

    offer = next((item for item in FLIGHT_OFFERS if item["code"] == flight_code), None)
    if offer is None:
        raise Http404("Flight option not found.")

    form = TravelerForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        booking = Booking.objects.create(
            passenger_name=form.cleaned_data["passenger_name"],
            email=form.cleaned_data["email"],
            phone=form.cleaned_data["phone"],
            origin_city=search["origin_city"],
            origin_country=COUNTRY_NAMES[search["origin_country"]],
            origin_airport_code=search["origin_airport_code"],
            origin_airport_name=search["origin_airport_name"],
            destination_city=search["destination_city"],
            destination_country=COUNTRY_NAMES[search["destination_country"]],
            destination_airport_code=search["destination_airport_code"],
            destination_airport_name=search["destination_airport_name"],
            departure_date=search["departure_date"],
            return_date=search["return_date"] or None,
            adults=search["adults"],
            cabin=search["cabin"],
            flight_code=offer["code"],
            airline=offer["airline"],
            departure_time=offer["departure_time"],
            arrival_time=offer["arrival_time"],
            fare_usd=offer["fare"] * search["adults"],
            extra_segments=search["extra_segments"],
        )
        return redirect(
            reverse("confirmation", kwargs={"reference": booking.public_reference})
        )

    return render(
        request,
        "bookings/book.html",
        {
            "form": form,
            "offer": offer,
            "search": search,
            "origin_country": COUNTRY_NAMES[search["origin_country"]],
            "destination_country": COUNTRY_NAMES[search["destination_country"]],
            "total": offer["fare"] * search["adults"],
        },
    )


def confirmation(request, reference):
    booking = get_object_or_404(Booking, public_reference=reference.upper())
    return render(request, "bookings/confirmation.html", {"booking": booking})


def track_booking(request):
    form = TrackingForm(request.GET or None)
    booking = None
    searched = bool(request.GET.get("reference"))
    if form.is_valid() and searched:
        booking = Booking.objects.filter(
            public_reference=form.cleaned_data["reference"].strip().upper()
        ).first()
    return render(
        request,
        "bookings/tracking.html",
        {
            "form": form,
            "booking": booking,
            "searched": searched,
        },
    )
