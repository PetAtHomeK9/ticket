from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("api/airports/", views.airport_search, name="airport_search"),
    path("search/", views.search_flights, name="search_flights"),
    path("book/<str:flight_code>/", views.book_flight, name="book_flight"),
    path(
        "confirmation/<str:reference>/",
        views.confirmation,
        name="confirmation",
    ),
    path("track/", views.track_booking, name="track_booking"),
]
