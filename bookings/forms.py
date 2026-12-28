from datetime import date

from django import forms

COUNTRIES = [
    ("CA", "Canada"),
    ("CO", "Colombia"),
    ("FR", "France"),
    ("IN", "India"),
    ("NG", "Nigeria"),
    ("GB", "United Kingdom"),
    ("AE", "United Arab Emirates"),
    ("US", "United States"),
]

CABIN_CHOICES = [
    ("economy", "Economy"),
    ("premium", "Premium economy"),
    ("business", "Business"),
]


class FlightSearchForm(forms.Form):
    TRIP_CHOICES = [("round", "Round trip"), ("oneway", "One way")]

    trip_type = forms.ChoiceField(
        choices=TRIP_CHOICES,
        initial="round",
        widget=forms.RadioSelect,
    )
    origin_city = forms.CharField(max_length=100, label="City or state")
    origin_country = forms.ChoiceField(choices=COUNTRIES, label="Country")
    destination_city = forms.CharField(max_length=100, label="City or state")
    destination_country = forms.ChoiceField(choices=COUNTRIES, label="Country")
    departure_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date", "min": date.today().isoformat()}),
    )
    return_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date", "min": date.today().isoformat()}),
    )
    adults = forms.TypedChoiceField(
        choices=[(str(value), str(value)) for value in range(1, 10)],
        coerce=int,
        initial=1,
        label="Passengers",
    )
    cabin = forms.ChoiceField(choices=CABIN_CHOICES, initial="economy", label="Cabin")

    def clean(self):
        cleaned_data = super().clean()
        origin_city = cleaned_data.get("origin_city", "").strip()
        destination_city = cleaned_data.get("destination_city", "").strip()
        trip_type = cleaned_data.get("trip_type")
        departure_date = cleaned_data.get("departure_date")
        return_date = cleaned_data.get("return_date")

        if origin_city and destination_city:
            if (
                origin_city.casefold() == destination_city.casefold()
                and cleaned_data.get("origin_country")
                == cleaned_data.get("destination_country")
            ):
                raise forms.ValidationError("Choose different origin and destination locations.")

        if departure_date and departure_date < date.today():
            self.add_error("departure_date", "Choose today or a future date.")

        if trip_type == "round" and not return_date:
            self.add_error("return_date", "Add a return date for a round trip.")
        if trip_type == "oneway":
            cleaned_data["return_date"] = None
        elif return_date and departure_date and return_date < departure_date:
            self.add_error("return_date", "The return date cannot be before departure.")

        cleaned_data["origin_city"] = origin_city
        cleaned_data["destination_city"] = destination_city
        return cleaned_data


class TravelerForm(forms.Form):
    passenger_name = forms.CharField(max_length=120, label="Passenger full name")
    email = forms.EmailField()
    phone = forms.CharField(max_length=32, required=False)


class TrackingForm(forms.Form):
    reference = forms.CharField(max_length=20, label="Booking reference")
