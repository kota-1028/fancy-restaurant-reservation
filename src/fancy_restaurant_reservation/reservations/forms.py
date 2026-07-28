from datetime import timedelta

from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.utils import timezone

from .models import Timeslot


class ReservationForm(forms.Form):
    guest_count = forms.IntegerField(
        min_value=1,
        help_text="Enter the number of guests.",
        widget=forms.NumberInput(
            attrs={"aria-describedby": "id_guest_count-help id_guest_count-errors"}
        ),
    )
    reservation_date = forms.DateField(
        help_text="Choose a date within the next 14 days.",
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "aria-describedby": (
                    "id_reservation_date-help id_reservation_date-errors"
                ),
            }
        ),
    )
    timeslot = forms.ModelChoiceField(
        help_text="Choose an available dining time.",
        queryset=Timeslot.objects.none(),
        widget=forms.Select(
            attrs={"aria-describedby": "id_timeslot-help id_timeslot-errors"}
        ),
    )

    def __init__(
        self, *args: object, require_guest_name: bool = False, **kwargs: object
    ) -> None:
        super().__init__(*args, **kwargs)
        if require_guest_name:
            self.fields["guest_name"] = forms.CharField(
                help_text="Enter the name for this reservation.",
                widget=forms.TextInput(
                    attrs={
                        "aria-describedby": "id_guest_name-help id_guest_name-errors"
                    }
                ),
            )
            self.order_fields(
                ["guest_name", "guest_count", "reservation_date", "timeslot"]
            )

        self.fields["timeslot"].queryset = Timeslot.objects.order_by("start_time")

    def clean_reservation_date(self):
        reservation_date = self.cleaned_data["reservation_date"]
        today = timezone.localdate()
        latest_date = today + timedelta(days=14)

        if reservation_date < today:
            raise forms.ValidationError("Reservation date cannot be in the past.")
        if reservation_date > latest_date:
            raise forms.ValidationError(
                "Reservation date must be within the next 14 days."
            )

        return reservation_date


class RegistrationForm(UserCreationForm):
    """Create a user with Django's built-in username and password validation."""


class LoginForm(AuthenticationForm):
    """Authenticate a user with Django's built-in credential validation."""
