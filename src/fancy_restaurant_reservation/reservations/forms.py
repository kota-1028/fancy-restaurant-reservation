from datetime import timedelta

from django import forms
from django.utils import timezone

from .models import Timeslot


class ReservationForm(forms.Form):
    guest_count = forms.IntegerField(min_value=1)
    reservation_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    timeslot = forms.ModelChoiceField(queryset=Timeslot.objects.none())

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)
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
