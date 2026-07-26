from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.views.decorators.http import require_POST


def home(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Fancy Restaurant Reservation System")


def reservation_list(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Reservation List")


def reservation_create(request: HttpRequest) -> HttpResponse:
    return HttpResponse("New Reservation")


@require_POST
def reservation_process(request: HttpRequest) -> HttpResponse:
    return redirect("reservation_complete")


def reservation_complete(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Reservation Complete")
