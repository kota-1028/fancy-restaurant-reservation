Fancy Restaurant Reservation System

Project Overview

This project is a web application for restaurant table reservations.

Users can enter the number of guests, select a date and timeslot, and make a reservation. The system will assign the smallest available table that can accommodate the number of guests.

Development Environment

・Python、uv、Git、GitHub

Development Tools

・Ruff: formatting and linting
・pytest: testing
・pytest-cov: test coverage
・Git: version control

Setup
Install the required packages and create the virtual environment.
uv sync

Run the Application
uv run fancy-restaurant-reservation

Formatting
Format the source code.
uv run ruff format .

Check the formatting.
uv run ruff format --check .

Linting
Check the source code.
uv run ruff check .

Testing and Coverage
Run the tests and check test coverage.
uv run pytest

Project Structure
fancy-restaurant-reservation/
├── src/
├── tests/
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock

Version Control
This project uses Git and GitHub for version control.
The Python virtual environment, cache files, and generated coverage files are excluded using .gitignore.