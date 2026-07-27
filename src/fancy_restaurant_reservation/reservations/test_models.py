from datetime import date, time
from importlib import import_module

from django.apps import apps
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import Reservation, RestaurantTable, Timeslot


class ReservationModelTests(TestCase):
    def setUp(self) -> None:
        RestaurantTable.objects.all().delete()
        Timeslot.objects.all().delete()
        self.user = get_user_model().objects.create_user(
            username="guest", password="not-a-real-password"
        )
        self.table = RestaurantTable.objects.create(number=1, capacity=4)
        self.timeslot = Timeslot.objects.create(start_time=time(18, 0))

    def test_models_persist_and_have_readable_labels(self) -> None:
        reservation = Reservation.objects.create(
            user=self.user,
            table=self.table,
            reservation_date=date(2026, 7, 27),
            timeslot=self.timeslot,
            guest_count=2,
        )

        self.assertEqual(reservation.user, self.user)
        self.assertEqual(reservation.table, self.table)
        self.assertEqual(reservation.timeslot, self.timeslot)
        self.assertEqual(str(self.table), "Table 1 (4 seats)")
        self.assertEqual(str(self.timeslot), "18:00")
        self.assertEqual(str(reservation), "guest - Table 1 on 2026-07-27 at 18:00")

    def test_guest_reservation_persists_without_user_and_has_readable_label(
        self,
    ) -> None:
        reservation = Reservation.objects.create(
            user=None,
            guest_name="Ada Lovelace",
            table=self.table,
            reservation_date=date(2026, 7, 27),
            timeslot=self.timeslot,
            guest_count=2,
        )

        self.assertIsNone(reservation.user)
        self.assertEqual(reservation.guest_name, "Ada Lovelace")
        self.assertEqual(
            str(reservation), "Ada Lovelace - Table 1 on 2026-07-27 at 18:00"
        )

    def test_database_rejects_duplicate_table_number(self) -> None:
        with self.assertRaises(IntegrityError):
            RestaurantTable.objects.create(number=1, capacity=2)

    def test_database_rejects_duplicate_timeslot(self) -> None:
        with self.assertRaises(IntegrityError):
            Timeslot.objects.create(start_time=time(18, 0))

    def test_database_rejects_conflicting_reservation(self) -> None:
        Reservation.objects.create(
            user=self.user,
            table=self.table,
            reservation_date=date(2026, 7, 27),
            timeslot=self.timeslot,
            guest_count=2,
        )

        with self.assertRaises(IntegrityError):
            Reservation.objects.create(
                user=self.user,
                table=self.table,
                reservation_date=date(2026, 7, 27),
                timeslot=self.timeslot,
                guest_count=3,
            )

    def test_database_rejects_non_positive_capacity_and_guest_count(self) -> None:
        with transaction.atomic():
            with self.assertRaises(IntegrityError):
                RestaurantTable.objects.create(number=2, capacity=0)

        with transaction.atomic():
            with self.assertRaises(IntegrityError):
                Reservation.objects.create(
                    user=self.user,
                    table=self.table,
                    reservation_date=date(2026, 7, 27),
                    timeslot=self.timeslot,
                    guest_count=0,
                )


class InitialRestaurantDataTests(TestCase):
    def test_migration_creates_initial_tables_and_timeslots(self) -> None:
        self.assertEqual(RestaurantTable.objects.count(), 20)
        self.assertEqual(
            list(
                RestaurantTable.objects.order_by("number").values_list(
                    "capacity", flat=True
                )
            ),
            [2, 2, 2, 2, 4, 4, 4, 4, 6, 6, 6, 6, 8, 8, 8, 8, 10, 10, 10, 10],
        )
        self.assertEqual(
            list(
                Timeslot.objects.order_by("start_time").values_list(
                    "start_time", flat=True
                )
            ),
            [
                time(11, 30),
                time(12, 0),
                time(12, 30),
                time(13, 0),
                time(13, 30),
                time(17, 0),
                time(17, 30),
                time(18, 0),
                time(18, 30),
                time(19, 0),
            ],
        )

    def test_migration_is_idempotent_and_reverse_preserves_other_inventory(
        self,
    ) -> None:
        migration = import_module(
            "fancy_restaurant_reservation.reservations.migrations."
            "0003_seed_initial_restaurant_data"
        )
        other_table = RestaurantTable.objects.create(number=21, capacity=2)
        other_timeslot = Timeslot.objects.create(start_time=time(20, 0))

        migration.seed_initial_restaurant_data(apps, None)
        migration.remove_initial_restaurant_data(apps, None)

        self.assertEqual(RestaurantTable.objects.count(), 1)
        self.assertEqual(Timeslot.objects.count(), 1)
        self.assertEqual(RestaurantTable.objects.get(), other_table)
        self.assertEqual(Timeslot.objects.get(), other_timeslot)
