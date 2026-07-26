import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "fancy_restaurant_reservation.settings")

application = get_wsgi_application()
