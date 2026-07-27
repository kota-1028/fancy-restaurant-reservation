from django.urls import path

from . import views

urlpatterns = [
    path("", views.reservation_list, name="reservation_list"),
    path("new/", views.reservation_create, name="reservation_create"),
    path("available-times/", views.available_times, name="available_times"),
    path("create/", views.reservation_process, name="reservation_process"),
    path("complete/", views.reservation_complete, name="reservation_complete"),
]
