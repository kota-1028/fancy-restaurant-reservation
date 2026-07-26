from django.test import SimpleTestCase
from django.urls import resolve, reverse

from fancy_restaurant_reservation.reservations import views


class ReservationViewTests(SimpleTestCase):
    def test_get_pages_return_success_with_identifying_content(self) -> None:
        cases = [
            ("/", b"Fancy Restaurant Reservation System"),
            ("/reservations/", b"Reservation List"),
            ("/reservations/new/", b"New Reservation"),
            ("/reservations/complete/", b"Reservation Complete"),
        ]

        for path, expected_content in cases:
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, expected_content.decode())

    def test_process_reservation_redirects_post_to_completion_page(self) -> None:
        response = self.client.post(
            "/reservations/create/",
            data={"guest_count": "2", "reservation_date": "2026-08-01"},
        )

        self.assertRedirects(
            response,
            "/reservations/complete/",
            fetch_redirect_response=False,
        )

    def test_process_reservation_rejects_get(self) -> None:
        response = self.client.get("/reservations/create/")

        self.assertEqual(response.status_code, 405)


class ReservationUrlTests(SimpleTestCase):
    def test_named_urls_reverse_to_expected_paths(self) -> None:
        cases = [
            ("home", "/", views.home),
            ("reservation_list", "/reservations/", views.reservation_list),
            ("reservation_create", "/reservations/new/", views.reservation_create),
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
        ]

        for name, path, view_func in cases:
            with self.subTest(name=name):
                self.assertEqual(reverse(name), path)
                self.assertIs(resolve(path).func, view_func)
