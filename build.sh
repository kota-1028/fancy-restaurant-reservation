#!/usr/bin/env bash
set -o errexit

uv run --no-dev python manage.py migrate --noinput
uv run --no-dev python manage.py collectstatic --noinput
