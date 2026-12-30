from datetime import date

from django import forms

COUNTRIES = [
    ("AF", "Afghanistan"), ("AL", "Albania"), ("DZ", "Algeria"), ("AD", "Andorra"),
    ("AO", "Angola"), ("AG", "Antigua and Barbuda"), ("AR", "Argentina"),
    ("AM", "Armenia"), ("AU", "Australia"), ("AT", "Austria"), ("AZ", "Azerbaijan"),
    ("BS", "Bahamas"), ("BH", "Bahrain"), ("BD", "Bangladesh"), ("BB", "Barbados"),
    ("BY", "Belarus"), ("BE", "Belgium"), ("BZ", "Belize"), ("BJ", "Benin"),
    ("BT", "Bhutan"), ("BO", "Bolivia"), ("BA", "Bosnia and Herzegovina"),
    ("BW", "Botswana"), ("BR", "Brazil"), ("BN", "Brunei"), ("BG", "Bulgaria"),
    ("BF", "Burkina Faso"), ("BI", "Burundi"), ("CV", "Cabo Verde"),
    ("KH", "Cambodia"), ("CM", "Cameroon"), ("CA", "Canada"),
    ("CF", "Central African Republic"), ("TD", "Chad"), ("CL", "Chile"),
    ("CN", "China"), ("CO", "Colombia"), ("KM", "Comoros"),
    ("CG", "Congo"), ("CD", "Democratic Republic of the Congo"),
    ("CR", "Costa Rica"), ("CI", "Cote d'Ivoire"), ("HR", "Croatia"), ("CU", "Cuba"),
    ("CY", "Cyprus"), ("CZ", "Czechia"), ("DK", "Denmark"), ("DJ", "Djibouti"),
    ("DM", "Dominica"), ("DO", "Dominican Republic"), ("EC", "Ecuador"),
    ("EG", "Egypt"), ("SV", "El Salvador"), ("GQ", "Equatorial Guinea"),
    ("ER", "Eritrea"), ("EE", "Estonia"), ("SZ", "Eswatini"), ("ET", "Ethiopia"),
    ("FJ", "Fiji"), ("FI", "Finland"), ("FR", "France"), ("GA", "Gabon"),
    ("GM", "Gambia"), ("GE", "Georgia"), ("DE", "Germany"), ("GH", "Ghana"),
    ("GR", "Greece"), ("GD", "Grenada"), ("GT", "Guatemala"), ("GN", "Guinea"),
    ("GW", "Guinea-Bissau"), ("GY", "Guyana"), ("HT", "Haiti"), ("HN", "Honduras"),
    ("HU", "Hungary"), ("IS", "Iceland"), ("IN", "India"), ("ID", "Indonesia"),
    ("IR", "Iran"), ("IQ", "Iraq"), ("IE", "Ireland"), ("IL", "Israel"),
    ("IT", "Italy"), ("JM", "Jamaica"), ("JP", "Japan"), ("JO", "Jordan"),
    ("KZ", "Kazakhstan"), ("KE", "Kenya"), ("KI", "Kiribati"), ("KP", "North Korea"),
    ("KR", "South Korea"), ("KW", "Kuwait"), ("KG", "Kyrgyzstan"), ("LA", "Laos"),
    ("LV", "Latvia"), ("LB", "Lebanon"), ("LS", "Lesotho"), ("LR", "Liberia"),
    ("LY", "Libya"), ("LI", "Liechtenstein"), ("LT", "Lithuania"),
    ("LU", "Luxembourg"), ("MG", "Madagascar"), ("MW", "Malawi"),
    ("MY", "Malaysia"), ("MV", "Maldives"), ("ML", "Mali"), ("MT", "Malta"),
    ("MH", "Marshall Islands"), ("MR", "Mauritania"), ("MU", "Mauritius"),
    ("MX", "Mexico"), ("FM", "Micronesia"), ("MD", "Moldova"), ("MC", "Monaco"),
    ("MN", "Mongolia"), ("ME", "Montenegro"), ("MA", "Morocco"),
    ("MZ", "Mozambique"), ("MM", "Myanmar"), ("NA", "Namibia"), ("NR", "Nauru"),
    ("NP", "Nepal"), ("NL", "Netherlands"), ("NZ", "New Zealand"),
    ("NI", "Nicaragua"), ("NE", "Niger"), ("NG", "Nigeria"), ("MK", "North Macedonia"),
    ("NO", "Norway"), ("OM", "Oman"), ("PK", "Pakistan"), ("PW", "Palau"),
    ("PS", "Palestine"), ("PA", "Panama"), ("PG", "Papua New Guinea"),
    ("PY", "Paraguay"), ("PE", "Peru"), ("PH", "Philippines"), ("PL", "Poland"),
    ("PT", "Portugal"), ("QA", "Qatar"), ("RO", "Romania"), ("RU", "Russia"),
    ("RW", "Rwanda"), ("KN", "Saint Kitts and Nevis"), ("LC", "Saint Lucia"),
    ("VC", "Saint Vincent and the Grenadines"), ("WS", "Samoa"),
    ("SM", "San Marino"), ("ST", "Sao Tome and Principe"), ("SA", "Saudi Arabia"),
    ("SN", "Senegal"), ("RS", "Serbia"), ("SC", "Seychelles"),
    ("SL", "Sierra Leone"), ("SG", "Singapore"), ("SK", "Slovakia"),
    ("SI", "Slovenia"), ("SB", "Solomon Islands"), ("SO", "Somalia"),
    ("ZA", "South Africa"), ("SS", "South Sudan"), ("ES", "Spain"),
    ("LK", "Sri Lanka"), ("SD", "Sudan"), ("SR", "Suriname"), ("SE", "Sweden"),
    ("CH", "Switzerland"), ("SY", "Syria"), ("TW", "Taiwan"),
    ("TJ", "Tajikistan"), ("TZ", "Tanzania"), ("TH", "Thailand"),
    ("TL", "Timor-Leste"), ("TG", "Togo"), ("TO", "Tonga"),
    ("TT", "Trinidad and Tobago"), ("TN", "Tunisia"), ("TR", "Turkiye"),
    ("TM", "Turkmenistan"), ("TV", "Tuvalu"), ("UG", "Uganda"), ("UA", "Ukraine"),
    ("AE", "United Arab Emirates"), ("GB", "United Kingdom"),
    ("US", "United States (America)"), ("UY", "Uruguay"), ("UZ", "Uzbekistan"),
    ("VU", "Vanuatu"), ("VA", "Vatican City"), ("VE", "Venezuela"),
    ("VN", "Vietnam"), ("YE", "Yemen"), ("ZM", "Zambia"), ("ZW", "Zimbabwe"),
]

CABIN_CHOICES = [
    ("economy", "Economy"),
    ("premium", "Premium economy"),
    ("business", "Business"),
    ("first", "First class"),
]


class FlightSearchForm(forms.Form):
    TRIP_CHOICES = [
        ("round", "Return"),
        ("oneway", "One way"),
        ("multicity", "Multi-city"),
    ]

    trip_type = forms.ChoiceField(
        choices=TRIP_CHOICES,
        initial="round",
        widget=forms.RadioSelect,
    )
    origin_city = forms.CharField(max_length=100, label="City or state")
    origin_country = forms.ChoiceField(choices=COUNTRIES, label="Country")
    origin_airport_code = forms.CharField(
        max_length=3,
        required=False,
        widget=forms.HiddenInput(),
    )
    origin_airport_name = forms.CharField(
        max_length=160,
        required=False,
        widget=forms.HiddenInput(),
    )
    destination_city = forms.CharField(max_length=100, label="City or state")
    destination_country = forms.ChoiceField(choices=COUNTRIES, label="Country")
    destination_airport_code = forms.CharField(
        max_length=3,
        required=False,
        widget=forms.HiddenInput(),
    )
    destination_airport_name = forms.CharField(
        max_length=160,
        required=False,
        widget=forms.HiddenInput(),
    )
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
        if trip_type in ("oneway", "multicity"):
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
