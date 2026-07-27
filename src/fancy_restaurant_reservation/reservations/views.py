from django.http import HttpRequest, HttpResponse, HttpResponseForbidden
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import ReservationForm
from .models import Reservation, RestaurantTable


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/home.html")


def reservation_list(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/reservation_list.html")


def reservation_create(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "reservations/reservation_form.html",
        {"form": ReservationForm()},
    )


@require_POST
def reservation_process(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        return HttpResponseForbidden("Authentication required.")

    form = ReservationForm(request.POST)
    if form.is_valid():
        guest_count = form.cleaned_data["guest_count"]
        reservation_date = form.cleaned_data["reservation_date"]
        timeslot = form.cleaned_data["timeslot"]
        reserved_table_ids = Reservation.objects.filter(
            reservation_date=reservation_date,
            timeslot=timeslot,
        ).values("table_id")
        table = (
            RestaurantTable.objects.filter(capacity__gte=guest_count)
            .exclude(id__in=reserved_table_ids)
            .order_by("capacity", "number")
            .first()
        )

        if table is None:
            form.add_error(None, "No table is available for this reservation.")
        else:
            Reservation.objects.create(
                user=request.user,
                table=table,
                reservation_date=reservation_date,
                timeslot=timeslot,
                guest_count=guest_count,
            )
            return redirect("reservation_complete")

    return render(
        request,
        "reservations/reservation_form.html",
        {"form": form},
    )


def reservation_complete(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/reservation_complete.html")
