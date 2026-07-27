from django.conf import settings
from django.db import models
from django.db.models import Q


class RestaurantTable(models.Model):
    number = models.PositiveIntegerField(unique=True)
    capacity = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(capacity__gt=0),
                name="restaurant_table_capacity_positive",
            )
        ]

    def __str__(self) -> str:
        return f"Table {self.number} ({self.capacity} seats)"


class Timeslot(models.Model):
    start_time = models.TimeField(unique=True)

    def __str__(self) -> str:
        return self.start_time.strftime("%H:%M")


class Reservation(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    guest_name = models.CharField(max_length=100, blank=True, default="")
    table = models.ForeignKey(RestaurantTable, on_delete=models.CASCADE)
    reservation_date = models.DateField()
    timeslot = models.ForeignKey(Timeslot, on_delete=models.CASCADE)
    guest_count = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(guest_count__gt=0),
                name="reservation_guest_count_positive",
            ),
            models.UniqueConstraint(
                fields=["table", "reservation_date", "timeslot"],
                name="unique_table_reservation_timeslot",
            ),
        ]

    def __str__(self) -> str:
        name = self.user.username if self.user_id else self.guest_name
        return (
            f"{name} - Table {self.table.number} on "
            f"{self.reservation_date} at {self.timeslot}"
        )
