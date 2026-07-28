from datetime import time

from django.db import migrations

TABLES = (
    (1, 2),
    (2, 2),
    (3, 2),
    (4, 2),
    (5, 4),
    (6, 4),
    (7, 4),
    (8, 4),
    (9, 6),
    (10, 6),
    (11, 6),
    (12, 6),
    (13, 8),
    (14, 8),
    (15, 8),
    (16, 8),
    (17, 10),
    (18, 10),
    (19, 10),
    (20, 10),
)

TIMESLOTS = (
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
)


def seed_initial_restaurant_data(apps, schema_editor):
    RestaurantTable = apps.get_model("reservations", "RestaurantTable")
    Timeslot = apps.get_model("reservations", "Timeslot")

    for number, capacity in TABLES:
        RestaurantTable.objects.get_or_create(
            number=number,
            defaults={"capacity": capacity},
        )

    for start_time in TIMESLOTS:
        Timeslot.objects.get_or_create(start_time=start_time)


def remove_initial_restaurant_data(apps, schema_editor):
    RestaurantTable = apps.get_model("reservations", "RestaurantTable")
    Timeslot = apps.get_model("reservations", "Timeslot")

    for number, capacity in TABLES:
        RestaurantTable.objects.filter(
            number=number,
            capacity=capacity,
            reservation__isnull=True,
        ).delete()

    Timeslot.objects.filter(
        start_time__in=TIMESLOTS,
        reservation__isnull=True,
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("reservations", "0002_guest_name_optional_user"),
    ]

    operations = [
        migrations.RunPython(
            seed_initial_restaurant_data, remove_initial_restaurant_data
        ),
    ]
