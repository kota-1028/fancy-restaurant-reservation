from django.contrib import admin
from django.urls import include, path

from fancy_restaurant_reservation.reservations import views

urlpatterns = [
    path("", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("reservations/", include("fancy_restaurant_reservation.reservations.urls")),
]
