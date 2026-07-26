from django.contrib import admin

from .models import Reservation, RestaurantTable, Timeslot

admin.site.register(RestaurantTable)
admin.site.register(Timeslot)
admin.site.register(Reservation)
