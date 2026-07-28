from datetime import time, timedelta

from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import resolve, reverse
from django.utils import timezone

from fancy_restaurant_reservation.reservations import views
from fancy_restaurant_reservation.reservations.models import (
    Reservation,
    RestaurantTable,
    Timeslot,
)


class ReservationViewTests(TestCase):
    def setUp(self) -> None:
        RestaurantTable.objects.all().delete()
        Timeslot.objects.all().delete()
        self.user = get_user_model().objects.create_user(
            username="guest", password="not-a-real-password"
        )
        self.timeslot = Timeslot.objects.create(start_time=time(18, 0))
        self.reservation_date = timezone.localdate() + timedelta(days=1)

    def valid_data(self) -> dict[str, str]:
        return {
            "guest_count": "3",
            "reservation_date": self.reservation_date.isoformat(),
            "timeslot": str(self.timeslot.id),
        }

    def valid_guest_data(self) -> dict[str, str]:
        return self.valid_data() | {"guest_name": "Ada Lovelace"}

    def test_get_pages_return_success_with_identifying_content(self) -> None:
        cases = [
            ("/", b"Fancy Restaurant Reservation System"),
            ("/reservations/", b"Reservation List"),
            ("/reservations/complete/", b"Reservation Complete"),
        ]

        for path, expected_content in cases:
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, expected_content.decode())

    def test_public_pages_use_shared_semantic_structure_and_navigation(self) -> None:
        for path in (
            "/",
            "/reservations/",
            "/reservations/new/",
            "/reservations/complete/",
        ):
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertContains(response, "<header", html=False)
                self.assertContains(response, "<nav", html=False)
                self.assertContains(response, "<main", html=False)
                self.assertContains(response, "<footer", html=False)
                self.assertContains(response, 'href="/"', html=False)
                self.assertContains(response, 'href="/reservations/"', html=False)
                self.assertContains(response, 'href="/reservations/new/"', html=False)
                self.assertContains(
                    response,
                    'href="/static/reservations/styles.css"',
                    html=False,
                )

    def test_unauthenticated_form_page_renders_reservation_form(self) -> None:
        response = self.client.get("/reservations/new/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "New Reservation")
        self.assertContains(response, 'name="guest_name"')
        self.assertContains(response, 'name="guest_count"')
        self.assertContains(response, 'name="reservation_date"')
        self.assertContains(response, 'name="timeslot"')
        self.assertContains(response, 'for="id_guest_name"')
        self.assertContains(response, 'for="id_guest_count"')
        self.assertContains(response, 'for="id_reservation_date"')
        self.assertContains(response, 'for="id_timeslot"')
        self.assertContains(response, "Fields marked")
        self.assertContains(
            response,
            'aria-describedby="id_guest_count-help id_guest_count-errors"',
        )
        self.assertContains(response, 'id="id_guest_count-help"')
        self.assertContains(response, 'id="id_guest_count-errors"')
        self.assertNotContains(response, 'class="field-errors" role="alert"')

    def test_authenticated_form_page_omits_guest_name_field(self) -> None:
        self.client.force_login(self.user)
        response = self.client.get("/reservations/new/")

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'name="guest_name"')
        self.assertContains(response, 'name="guest_count"')
        self.assertContains(response, 'name="reservation_date"')
        self.assertContains(response, 'name="timeslot"')

    def test_form_page_shows_available_timeslot_options(self) -> None:
        response = self.client.get("/reservations/new/")

        self.assertContains(
            response,
            f'<option value="{self.timeslot.id}">18:00</option>',
            html=True,
        )

    def test_process_reservation_redirects_valid_authenticated_post(self) -> None:
        RestaurantTable.objects.create(number=1, capacity=4)
        self.client.force_login(self.user)
        response = self.client.post(
            "/reservations/create/",
            data=self.valid_data() | {"guest_name": "Ignored Name"},
        )

        self.assertRedirects(
            response,
            "/reservations/complete/",
            fetch_redirect_response=False,
        )

    def test_process_reservation_persists_authenticated_user_and_smallest_table(
        self,
    ) -> None:
        RestaurantTable.objects.create(number=1, capacity=2)
        selected_table = RestaurantTable.objects.create(number=2, capacity=4)
        RestaurantTable.objects.create(number=3, capacity=6)
        self.client.force_login(self.user)

        self.client.post(
            "/reservations/create/",
            data=self.valid_data() | {"guest_name": "Ignored Name"},
        )

        reservation = Reservation.objects.get()
        self.assertEqual(reservation.user, self.user)
        self.assertEqual(reservation.guest_name, "")
        self.assertEqual(reservation.table, selected_table)
        self.assertEqual(reservation.guest_count, 3)
        self.assertEqual(reservation.reservation_date, self.reservation_date)
        self.assertEqual(reservation.timeslot, self.timeslot)

    def test_process_reservation_uses_lower_number_for_same_capacity_tables(
        self,
    ) -> None:
        RestaurantTable.objects.create(number=2, capacity=4)
        selected_table = RestaurantTable.objects.create(number=1, capacity=4)
        self.client.force_login(self.user)

        self.client.post("/reservations/create/", data=self.valid_data())

        reservation = Reservation.objects.get()
        self.assertEqual(reservation.table, selected_table)

    def test_process_reservation_skips_booked_table(self) -> None:
        booked_table = RestaurantTable.objects.create(number=1, capacity=4)
        available_table = RestaurantTable.objects.create(number=2, capacity=4)
        Reservation.objects.create(
            user=self.user,
            table=booked_table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=2,
        )
        another_user = get_user_model().objects.create_user(
            username="another", password="not-a-real-password"
        )
        self.client.force_login(another_user)

        self.client.post("/reservations/create/", data=self.valid_data())

        reservation = Reservation.objects.get(user=another_user)
        self.assertEqual(reservation.table, available_table)

    def test_process_reservation_renders_invalid_submission_errors(self) -> None:
        self.client.force_login(self.user)
        response = self.client.post("/reservations/create/", data={})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")
        self.assertContains(
            response,
            'aria-describedby="id_guest_count-help id_guest_count-errors"',
        )
        self.assertContains(response, 'id="id_guest_count-errors"')
        self.assertContains(
            response,
            'aria-describedby="id_reservation_date-help id_reservation_date-errors"',
        )
        self.assertContains(response, 'id="id_reservation_date-errors"')
        self.assertContains(
            response,
            'aria-describedby="id_timeslot-help id_timeslot-errors"',
        )
        self.assertContains(response, 'id="id_timeslot-errors"')
        self.assertEqual(Reservation.objects.count(), 0)

    def test_process_reservation_rejects_when_no_table_is_available(self) -> None:
        self.client.force_login(self.user)
        response = self.client.post("/reservations/create/", data=self.valid_data())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No table is available")
        self.assertContains(response, 'class="form-feedback"')
        self.assertEqual(Reservation.objects.count(), 0)

    def test_unavailable_timeslot_suggests_closest_alternates(self) -> None:
        table = RestaurantTable.objects.create(number=1, capacity=4)
        earlier_far = Timeslot.objects.create(start_time=time(16, 0))
        earlier_close = Timeslot.objects.create(start_time=time(17, 0))
        later_close = Timeslot.objects.create(start_time=time(19, 0))
        later_far = Timeslot.objects.create(start_time=time(20, 0))
        Timeslot.objects.create(start_time=time(21, 0))
        Reservation.objects.create(
            user=self.user,
            table=table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=3,
        )
        self.client.force_login(self.user)

        response = self.client.post("/reservations/create/", data=self.valid_data())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No table is available")
        self.assertContains(response, "Alternate Timeslots")
        self.assertContains(response, f"Reserve at {earlier_close}")
        self.assertContains(response, f"Reserve at {later_close}")
        self.assertContains(response, f"Reserve at {earlier_far}")
        self.assertNotContains(
            response,
            '<button type="submit" name="suggested_timeslot" '
            f'value="{self.timeslot.id}">'
            f"Reserve at {self.timeslot}</button>",
            html=True,
        )
        self.assertNotContains(response, f"Reserve at {later_far}")
        content = response.content.decode()
        self.assertLess(
            content.index(f"Reserve at {earlier_close}"),
            content.index(f"Reserve at {later_close}"),
        )
        self.assertLess(
            content.index(f"Reserve at {later_close}"),
            content.index(f"Reserve at {earlier_far}"),
        )
        self.assertEqual(Reservation.objects.count(), 1)

    def test_unavailable_timeslot_omits_empty_alternate_suggestions(self) -> None:
        table = RestaurantTable.objects.create(number=1, capacity=4)
        Reservation.objects.create(
            user=self.user,
            table=table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=3,
        )
        self.client.force_login(self.user)

        response = self.client.post("/reservations/create/", data=self.valid_data())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No table is available")
        self.assertNotContains(response, "Alternate Timeslots")
        self.assertEqual(Reservation.objects.count(), 1)

    def test_suggested_timeslot_creates_reservation_for_suggestion(self) -> None:
        table = RestaurantTable.objects.create(number=1, capacity=4)
        suggested_timeslot = Timeslot.objects.create(start_time=time(19, 0))
        Reservation.objects.create(
            user=self.user,
            table=table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=3,
        )
        self.client.force_login(self.user)

        response = self.client.post(
            "/reservations/create/",
            data=(
                "guest_count=3"
                f"&reservation_date={self.reservation_date.isoformat()}"
                f"&suggested_timeslot={suggested_timeslot.id}"
                f"&timeslot={self.timeslot.id}"
            ),
            content_type="application/x-www-form-urlencoded",
        )

        self.assertRedirects(
            response,
            "/reservations/complete/",
            fetch_redirect_response=False,
        )
        reservation = Reservation.objects.get(
            user=self.user,
            timeslot=suggested_timeslot,
        )
        self.assertEqual(reservation.table, table)

    def test_invalid_reservation_input_does_not_show_alternates(self) -> None:
        self.client.force_login(self.user)

        response = self.client.post("/reservations/create/", data={})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")
        self.assertNotContains(response, "Alternate Timeslots")

    def test_available_times_endpoint_returns_only_reservable_timeslots(self) -> None:
        table = RestaurantTable.objects.create(number=1, capacity=4)
        available_timeslot = Timeslot.objects.create(start_time=time(19, 0))
        Reservation.objects.create(
            user=self.user,
            table=table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=3,
        )

        response = self.client.get(
            reverse("available_times"),
            {
                "reservation_date": self.reservation_date.isoformat(),
                "guest_count": "3",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'<option value="{available_timeslot.id}">19:00</option>',
            html=True,
        )
        self.assertNotContains(
            response,
            f'<option value="{self.timeslot.id}">18:00</option>',
            html=True,
        )

    def test_unauthenticated_post_creates_guest_reservation(self) -> None:
        RestaurantTable.objects.create(number=1, capacity=4)
        response = self.client.post(
            "/reservations/create/", data=self.valid_guest_data()
        )

        self.assertRedirects(
            response,
            "/reservations/complete/",
            fetch_redirect_response=False,
        )
        reservation = Reservation.objects.get()
        self.assertIsNone(reservation.user)
        self.assertEqual(reservation.guest_name, "Ada Lovelace")

    def test_unauthenticated_post_requires_guest_name(self) -> None:
        RestaurantTable.objects.create(number=1, capacity=4)
        response = self.client.post("/reservations/create/", data=self.valid_data())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")
        self.assertContains(response, 'id="id_guest_name-errors"')
        self.assertEqual(Reservation.objects.count(), 0)

    def test_process_reservation_rejects_get(self) -> None:
        response = self.client.get("/reservations/create/")

        self.assertEqual(response.status_code, 405)

    def test_authenticated_user_can_open_reservation_history(self) -> None:
        self.client.force_login(self.user)

        response = self.client.get(reverse("reservation_history"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Reservation History")

    def test_unauthenticated_history_request_redirects_to_login(self) -> None:
        response = self.client.get("/reservations/history/")

        self.assertRedirects(
            response,
            "/accounts/login/?next=/reservations/history/",
            fetch_redirect_response=False,
        )

    def test_reservation_history_shows_only_current_user_reservations(
        self,
    ) -> None:
        user_table = RestaurantTable.objects.create(number=1, capacity=4)
        other_table = RestaurantTable.objects.create(number=2, capacity=4)
        guest_table = RestaurantTable.objects.create(number=3, capacity=4)
        other_user = get_user_model().objects.create_user(
            username="grace", password="not-a-real-password"
        )
        Reservation.objects.create(
            user=self.user,
            table=user_table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=3,
        )
        Reservation.objects.create(
            user=other_user,
            table=other_table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=4,
        )
        Reservation.objects.create(
            guest_name="Guest Diner",
            table=guest_table,
            reservation_date=self.reservation_date,
            timeslot=self.timeslot,
            guest_count=2,
        )
        self.client.force_login(self.user)

        response = self.client.get("/reservations/history/")

        self.assertContains(response, self.reservation_date.isoformat())
        self.assertContains(response, "18:00")
        self.assertContains(response, "3 guests")
        self.assertContains(response, "Table 1")
        self.assertNotContains(response, "4 guests")
        self.assertNotContains(response, "Table 2")
        self.assertNotContains(response, "2 guests")
        self.assertNotContains(response, "Table 3")
        self.assertNotContains(response, "Guest Diner")

    def test_reservation_history_shows_empty_state(self) -> None:
        self.client.force_login(self.user)

        response = self.client.get("/reservations/history/")

        self.assertContains(response, "No reservations are available in your history")

    def test_reservation_history_orders_reservations_newest_first(self) -> None:
        early_table = RestaurantTable.objects.create(number=1, capacity=4)
        late_table = RestaurantTable.objects.create(number=2, capacity=4)
        newest_table = RestaurantTable.objects.create(number=3, capacity=4)
        earlier_timeslot = Timeslot.objects.create(start_time=time(17, 0))
        later_timeslot = Timeslot.objects.create(start_time=time(19, 0))
        later_date = self.reservation_date + timedelta(days=1)
        Reservation.objects.create(
            user=self.user,
            table=early_table,
            reservation_date=self.reservation_date,
            timeslot=earlier_timeslot,
            guest_count=2,
        )
        Reservation.objects.create(
            user=self.user,
            table=late_table,
            reservation_date=self.reservation_date,
            timeslot=later_timeslot,
            guest_count=3,
        )
        Reservation.objects.create(
            user=self.user,
            table=newest_table,
            reservation_date=later_date,
            timeslot=self.timeslot,
            guest_count=4,
        )
        self.client.force_login(self.user)

        response = self.client.get("/reservations/history/")
        content = response.content.decode()

        self.assertLess(content.index("Table 3"), content.index("Table 2"))
        self.assertLess(content.index("Table 2"), content.index("Table 1"))


class AuthenticationViewTests(TestCase):
    password = "correct-horse-battery"

    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user(
            username="ada", password=self.password
        )

    def test_registration_creates_and_authenticates_user(self) -> None:
        response = self.client.post(
            "/accounts/register/",
            data={
                "username": "grace",
                "password1": self.password,
                "password2": self.password,
            },
        )

        self.assertRedirects(response, "/", fetch_redirect_response=False)
        user = get_user_model().objects.get(username="grace")
        self.assertEqual(self.client.session["_auth_user_id"], str(user.pk))

    def test_invalid_registration_shows_validation_feedback(self) -> None:
        initial_user_count = get_user_model().objects.count()

        response = self.client.post(
            "/accounts/register/",
            data={
                "username": "ada",
                "password1": self.password,
                "password2": "different-password",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A user with that username already exists")
        self.assertContains(response, "password fields")
        self.assertEqual(get_user_model().objects.count(), initial_user_count)

    def test_authenticated_user_is_redirected_from_account_entry_pages(self) -> None:
        self.client.force_login(self.user)

        for path in ("/accounts/register/", "/accounts/login/"):
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertRedirects(response, "/", fetch_redirect_response=False)

    def test_login_authenticates_user(self) -> None:
        response = self.client.post(
            "/accounts/login/",
            data={"username": "ada", "password": self.password},
        )

        self.assertRedirects(response, "/", fetch_redirect_response=False)
        self.assertEqual(self.client.session["_auth_user_id"], str(self.user.pk))

    def test_login_honors_safe_local_next_destination(self) -> None:
        response = self.client.post(
            "/accounts/login/?next=/reservations/new/",
            data={"username": "ada", "password": self.password},
        )

        self.assertRedirects(
            response, "/reservations/new/", fetch_redirect_response=False
        )

    def test_login_rejects_unsafe_next_destination(self) -> None:
        response = self.client.post(
            "/accounts/login/",
            data={
                "username": "ada",
                "password": self.password,
                "next": "https://example.com/",
            },
        )

        self.assertRedirects(response, "/", fetch_redirect_response=False)

    def test_invalid_login_shows_validation_feedback(self) -> None:
        response = self.client.post(
            "/accounts/login/",
            data={"username": "ada", "password": "incorrect-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a correct username and password")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_post_logout_ends_the_authenticated_session(self) -> None:
        self.client.force_login(self.user)

        response = self.client.post("/accounts/logout/")

        self.assertRedirects(response, "/", fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_get_logout_does_not_end_the_authenticated_session(self) -> None:
        self.client.force_login(self.user)

        response = self.client.get("/accounts/logout/")

        self.assertEqual(response.status_code, 405)
        self.assertEqual(self.client.session["_auth_user_id"], str(self.user.pk))

    def test_guest_navigation_includes_account_links(self) -> None:
        response = self.client.get("/")

        self.assertContains(response, 'href="/accounts/register/"', html=False)
        self.assertContains(response, 'href="/accounts/login/"', html=False)
        self.assertNotContains(response, 'href="/reservations/history/"', html=False)
        self.assertNotContains(response, 'action="/accounts/logout/"', html=False)

    def test_authenticated_navigation_includes_username_and_logout_control(
        self,
    ) -> None:
        self.client.force_login(self.user)

        response = self.client.get("/")

        self.assertContains(response, "ada")
        self.assertContains(response, 'href="/reservations/history/"', html=False)
        self.assertContains(response, 'action="/accounts/logout/"', html=False)
        self.assertContains(response, 'method="post"', html=False)
        self.assertNotContains(response, 'href="/accounts/register/"', html=False)
        self.assertNotContains(response, 'href="/accounts/login/"', html=False)


class ReservationUrlTests(SimpleTestCase):
    def test_named_urls_reverse_to_expected_paths(self) -> None:
        cases = [
            ("home", "/", views.home),
            ("reservation_list", "/reservations/", views.reservation_list),
            ("reservation_create", "/reservations/new/", views.reservation_create),
            (
                "reservation_history",
                "/reservations/history/",
                views.reservation_history,
            ),
            (
                "reservation_process",
                "/reservations/create/",
                views.reservation_process,
            ),
            (
                "reservation_complete",
                "/reservations/complete/",
                views.reservation_complete,
            ),
            ("register", "/accounts/register/", views.register),
            ("login", "/accounts/login/", views.login_view),
            ("logout", "/accounts/logout/", views.logout_view),
        ]

        for name, path, view_func in cases:
            with self.subTest(name=name):
                self.assertEqual(reverse(name), path)
                self.assertIs(resolve(path).func, view_func)
