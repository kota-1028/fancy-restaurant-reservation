from django.contrib import admin
from django.urls import include, path

from fancy_restaurant_reservation.reservations import views

urlpatterns = [
    path("", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("accounts/register/", views.register, name="register"),
    path("accounts/login/", views.login_view, name="login"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("reservations/", include("fancy_restaurant_reservation.reservations.urls")),
]
