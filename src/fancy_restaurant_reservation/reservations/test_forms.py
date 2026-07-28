from datetime import time, timedelta

from django import forms
from django.test import TestCase
from django.utils import timezone

from .forms import ReservationForm
from .models import RestaurantTable, Timeslot


class ReservationFormTests(TestCase):
    def setUp(self) -> None:
        RestaurantTable.objects.all().delete()
        Timeslot.objects.all().delete()
        self.timeslot = Timeslot.objects.create(start_time=time(18, 0))

    def valid_data(self) -> dict[str, str]:
        return {
            "guest_count": "2",
            "reservation_date": timezone.localdate().isoformat(),
            "timeslot": str(self.timeslot.id),
        }

    def valid_guest_data(self) -> dict[str, str]:
        return self.valid_data() | {"guest_name": "Ada Lovelace"}

    def test_form_exposes_only_reservation_input_fields(self) -> None:
        form = ReservationForm()

        self.assertEqual(
            list(form.fields),
            ["guest_count", "reservation_date", "timeslot"],
        )

    def test_guest_name_field_is_added_when_required(self) -> None:
        form = ReservationForm(require_guest_name=True)

        self.assertEqual(
            list(form.fields),
            ["guest_name", "guest_count", "reservation_date", "timeslot"],
        )

    def test_widgets_describe_their_help_text_and_errors(self) -> None:
        form = ReservationForm()

        self.assertIsInstance(form["guest_count"], forms.BoundField)
        guest_form = ReservationForm(require_guest_name=True)

        self.assertEqual(
            guest_form.fields["guest_name"].widget.attrs["aria-describedby"],
            "id_guest_name-help id_guest_name-errors",
        )
        self.assertEqual(
            form.fields["guest_count"].widget.attrs["aria-describedby"],
            "id_guest_count-help id_guest_count-errors",
        )
        self.assertEqual(
            form.fields["reservation_date"].widget.attrs["aria-describedby"],
            "id_reservation_date-help id_reservation_date-errors",
        )
        self.assertEqual(
            form.fields["timeslot"].widget.attrs["aria-describedby"],
            "id_timeslot-help id_timeslot-errors",
        )

    def test_valid_input_is_accepted(self) -> None:
        form = ReservationForm(data=self.valid_data())

        self.assertTrue(form.is_valid())

    def test_valid_guest_input_is_accepted(self) -> None:
        form = ReservationForm(data=self.valid_guest_data(), require_guest_name=True)

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["guest_name"], "Ada Lovelace")

    def test_missing_required_fields_are_rejected(self) -> None:
        form = ReservationForm(data={})

        self.assertFalse(form.is_valid())
        self.assertIn("guest_count", form.errors)
        self.assertIn("reservation_date", form.errors)
        self.assertIn("timeslot", form.errors)

    def test_missing_guest_name_is_rejected_when_required(self) -> None:
        form = ReservationForm(data=self.valid_data(), require_guest_name=True)

        self.assertFalse(form.is_valid())
        self.assertIn("guest_name", form.errors)

    def test_whitespace_only_guest_name_is_rejected_when_required(self) -> None:
        data = self.valid_data() | {"guest_name": "   "}
        form = ReservationForm(data=data, require_guest_name=True)

        self.assertFalse(form.is_valid())
        self.assertIn("guest_name", form.errors)

    def test_non_positive_guest_count_is_rejected(self) -> None:
        data = self.valid_data() | {"guest_count": "0"}
        form = ReservationForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("guest_count", form.errors)

    def test_non_integer_guest_count_is_rejected(self) -> None:
        data = self.valid_data() | {"guest_count": "three"}
        form = ReservationForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("guest_count", form.errors)

    def test_past_reservation_date_is_rejected(self) -> None:
        data = self.valid_data() | {
            "reservation_date": (timezone.localdate() - timedelta(days=1)).isoformat()
        }
        form = ReservationForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("reservation_date", form.errors)

    def test_reservation_date_beyond_booking_window_is_rejected(self) -> None:
        data = self.valid_data() | {
            "reservation_date": (timezone.localdate() + timedelta(days=15)).isoformat()
        }
        form = ReservationForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("reservation_date", form.errors)

    def test_unknown_timeslot_is_rejected(self) -> None:
        data = self.valid_data() | {"timeslot": "999"}
        form = ReservationForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn("timeslot", form.errors)

    def test_timeslots_are_ordered_by_start_time(self) -> None:
        earlier_timeslot = Timeslot.objects.create(start_time=time(17, 0))

        form = ReservationForm()

        self.assertEqual(
            list(form.fields["timeslot"].queryset), [earlier_timeslot, self.timeslot]
        )
