from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_GET, require_POST

from .forms import LoginForm, RegistrationForm, ReservationForm
from .models import Reservation, RestaurantTable, Timeslot

ALTERNATE_TIMESLOT_LIMIT = 3


def _time_as_seconds(timeslot: Timeslot) -> int:
    start_time = timeslot.start_time
    return start_time.hour * 3600 + start_time.minute * 60 + start_time.second


def find_available_table(reservation_date, timeslot: Timeslot, guest_count: int):
    reserved_table_ids = Reservation.objects.filter(
        reservation_date=reservation_date,
        timeslot=timeslot,
    ).values("table_id")

    return (
        RestaurantTable.objects.filter(capacity__gte=guest_count)
        .exclude(id__in=reserved_table_ids)
        .order_by("capacity", "number")
        .first()
    )


def find_available_timeslots(reservation_date, guest_count: int) -> list[Timeslot]:
    return [
        timeslot
        for timeslot in Timeslot.objects.order_by("start_time")
        if find_available_table(reservation_date, timeslot, guest_count) is not None
    ]


def find_alternate_timeslots(
    reservation_date,
    requested_timeslot: Timeslot,
    guest_count: int,
) -> list[Timeslot]:
    requested_seconds = _time_as_seconds(requested_timeslot)
    available_timeslots = [
        timeslot
        for timeslot in find_available_timeslots(reservation_date, guest_count)
        if timeslot.id != requested_timeslot.id
    ]

    return sorted(
        available_timeslots,
        key=lambda timeslot: (
            abs(_time_as_seconds(timeslot) - requested_seconds),
            _time_as_seconds(timeslot),
        ),
    )[:ALTERNATE_TIMESLOT_LIMIT]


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


@login_required
def reservation_history(request: HttpRequest) -> HttpResponse:
    reservations = (
        Reservation.objects.filter(user=request.user)
        .select_related("table", "timeslot")
        .order_by("-reservation_date", "-timeslot__start_time", "-pk")
    )
    return render(
        request,
        "reservations/reservation_history.html",
        {"reservations": reservations},
    )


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
            available_timeslots = find_available_timeslots(
                reservation_date, guest_count
            )

    return render(
        request,
        "reservations/partials/available_times.html",
        {"available_timeslots": available_timeslots},
    )


@require_POST
def reservation_process(request: HttpRequest) -> HttpResponse:
    require_guest_name = not request.user.is_authenticated
    form_data = request.POST.copy()
    suggested_timeslot = form_data.get("suggested_timeslot")
    if suggested_timeslot:
        form_data["timeslot"] = suggested_timeslot

    form = ReservationForm(form_data, require_guest_name=require_guest_name)
    alternate_timeslots: list[Timeslot] = []
    if form.is_valid():
        guest_count = form.cleaned_data["guest_count"]
        reservation_date = form.cleaned_data["reservation_date"]
        timeslot = form.cleaned_data["timeslot"]
        table = find_available_table(reservation_date, timeslot, guest_count)

        if table is None:
            form.add_error(None, "No table is available for this reservation.")
            alternate_timeslots = find_alternate_timeslots(
                reservation_date,
                timeslot,
                guest_count,
            )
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
        {"form": form, "alternate_timeslots": alternate_timeslots},
    )


def reservation_complete(request: HttpRequest) -> HttpResponse:
    return render(request, "reservations/reservation_complete.html")
