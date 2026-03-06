import os
import django
from datetime import date

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "movie_theater_booking.settings")
django.setup()

from behave import given, when, then
from bookings.models import Movie, Seat, Booking
from django.contrib.auth.models import User


@given('a movie exists')
def step_impl(context):
    context.movie = Movie.objects.create(
        title="Test Movie",
        description="Test Description",
        release_date=date.today(),
        duration=120
    )


@given('a seat exists')
def step_impl(context):
    context.seat = Seat.objects.create(
        seat_number="A1",
        is_booked=False
    )


@given('a user exists')
def step_impl(context):
    context.user = User.objects.create_user(
        username="testuser",
        password="password123"
    )


@when('the user books the seat')
def step_impl(context):
    context.booking = Booking.objects.create(
        user=context.user,
        movie=context.movie,
        seat=context.seat
    )

    context.seat.is_booked = True
    context.seat.save()


@then('the booking should be created')
def step_impl(context):
    booking_exists = Booking.objects.filter(
        user=context.user,
        movie=context.movie,
        seat=context.seat
    ).exists()

    assert booking_exists is True
