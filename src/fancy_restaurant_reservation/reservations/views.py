from django.contrib.auth import login, logout
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_GET, require_POST

from .forms import LoginForm, RegistrationForm, ReservationForm
from .models import Reservation, RestaurantTable, Timeslot


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/home.html")


def register(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("home")

    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")

    return render(request, "reservations/register.html", {"form": form})


def login_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("home")

    next_url = request.POST.get("next", request.GET.get("next", ""))
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = ""

    form = LoginForm(request, request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect(next_url or "home")

    return render(request, "reservations/login.html", {"form": form, "next": next_url})


@require_POST
def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    return redirect("home")


def reservation_list(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/reservation_list.html")


def reservation_create(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "reservations/reservation_form.html",
        {"form": ReservationForm(require_guest_name=not request.user.is_authenticated)},
    )


@require_GET
def available_times(request: HttpRequest) -> HttpResponse:
    reservation_date = request.GET.get("reservation_date")
    guest_count_text = request.GET.get("guest_count")

    available_timeslots = Timeslot.objects.none()

    if reservation_date and guest_count_text:
        try:
            guest_count = int(guest_count_text)
        except ValueError:
            guest_count = 0

        if guest_count > 0:
            suitable_tables = RestaurantTable.objects.filter(capacity__gte=guest_count)

            available_ids = []

            for timeslot in Timeslot.objects.order_by("start_time"):
                reserved_table_ids = Reservation.objects.filter(
                    reservation_date=reservation_date,
                    timeslot=timeslot,
                ).values_list("table_id", flat=True)

                if suitable_tables.exclude(id__in=reserved_table_ids).exists():
                    available_ids.append(timeslot.id)

            available_timeslots = Timeslot.objects.filter(
                id__in=available_ids
            ).order_by("start_time")

    return render(
        request,
        "reservations/partials/available_times.html",
        {"available_timeslots": available_timeslots},
    )


@require_POST
def reservation_process(request: HttpRequest) -> HttpResponse:
    require_guest_name = not request.user.is_authenticated
    form = ReservationForm(request.POST, require_guest_name=require_guest_name)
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
                user=request.user if request.user.is_authenticated else None,
                guest_name=form.cleaned_data.get("guest_name", "")
                if require_guest_name
                else "",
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
