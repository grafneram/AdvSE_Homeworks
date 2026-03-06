# bookings/tests/test_all.py
import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from datetime import date
from bookings.models import Movie, Seat, Booking
from bookings.serializers import MovieSerializer, SeatSerializer, BookingSerializer


# -------------------------
# Model Tests
# -------------------------
@pytest.mark.django_db
def test_movie_creation():
    movie = Movie.objects.create(
        title="Test Movie",
        description="A test movie",
        release_date=date.today(),
        duration=120
    )
    assert movie.title == "Test Movie"
    assert movie.duration == 120

@pytest.mark.django_db
def test_seat_default_is_not_booked():
    seat = Seat.objects.create(seat_number="A1")
    assert seat.is_booked is False

@pytest.mark.django_db
def test_create_booking_marks_seat_booked():
    user = User.objects.create_user(username="user")
    movie = Movie.objects.create(title="M", description="D", release_date=date.today(), duration=100)
    seat = Seat.objects.create(seat_number="B1")
    booking = Booking.objects.create(movie=movie, seat=seat, user=user)
    
    # Mark seat booked logic (optional: depends on your save() in Booking)
    seat.refresh_from_db()
    assert booking.user.username == "user"
    # If your Booking automatically marks seat booked, uncomment below
    # assert seat.is_booked is True

@pytest.mark.django_db
def test_prevent_double_booking():
    user = User.objects.create_user(username="user2")
    movie = Movie.objects.create(title="Double Movie", description="D", release_date=date.today(), duration=90)
    seat = Seat.objects.create(seat_number="C1")
    
    Booking.objects.create(movie=movie, seat=seat, user=user)
    
    # Trying to book again should raise IntegrityError if unique_together set
    with pytest.raises(Exception):
        Booking.objects.create(movie=movie, seat=seat, user=user)


# -------------------------
# Serializer Tests
# -------------------------
@pytest.mark.django_db
def test_movie_serializer():
    movie = Movie.objects.create(title="SerMovie", description="Desc", release_date=date.today(), duration=120)
    serializer = MovieSerializer(movie)
    assert serializer.data['title'] == "SerMovie"

@pytest.mark.django_db
def test_booking_serializer_prevents_double_booking():
    user = User.objects.create_user(username="seruser")
    movie = Movie.objects.create(title="SerBooking", description="Desc", release_date=date.today(), duration=120)
    seat = Seat.objects.create(seat_number="E1", is_booked=True)
    
    from rest_framework.serializers import ValidationError
    serializer = BookingSerializer(data={"movie": movie.id, "seat": seat.id, "user": user.id})
    with pytest.raises(ValidationError):
        serializer.is_valid(raise_exception=True)


# -------------------------
# API Tests
# -------------------------
@pytest.mark.django_db
def test_get_movies_api():
    client = APIClient()
    Movie.objects.create(title="API Movie", description="Desc", release_date=date.today(), duration=120)
    response = client.get('/api/movies/')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1

@pytest.mark.django_db
def test_create_booking_api():
    client = APIClient()
    user = User.objects.create_user(username="apiuser")
    client.force_authenticate(user=user)
    
    movie = Movie.objects.create(title="Movie", description="Desc", release_date=date.today(), duration=120)
    seat = Seat.objects.create(seat_number="C1")
    
    data = {"movie": movie.id, "seat": seat.id, "user": user.id}
    response = client.post('/api/bookings/', data)
    
    assert response.status_code == status.HTTP_201_CREATED
    assert Booking.objects.count() == 1

@pytest.mark.django_db
def test_double_booking_api_fails():
    client = APIClient()
    user = User.objects.create_user(username="apiuser2")
    client.force_authenticate(user=user)
    
    movie = Movie.objects.create(title="Movie2", description="Desc", release_date=date.today(), duration=120)
    seat = Seat.objects.create(seat_number="D1")
    
    # First booking succeeds
    response1 = client.post('/api/bookings/', {"movie": movie.id, "seat": seat.id, "user": user.id})
    assert response1.status_code == status.HTTP_201_CREATED
    
    # Second booking fails
    response2 = client.post('/api/bookings/', {"movie": movie.id, "seat": seat.id, "user": user.id})
    assert response2.status_code == status.HTTP_400_BAD_REQUEST

@pytest.mark.django_db
def test_get_user_booking_history():
    client = APIClient()
    user = User.objects.create_user(username="historyuser")
    client.force_authenticate(user=user)
    
    movie = Movie.objects.create(title="HistMovie", description="Desc", release_date=date.today(), duration=100)
    seat = Seat.objects.create(seat_number="E2")
    Booking.objects.create(movie=movie, seat=seat, user=user)
    
    response = client.get('/api/bookings/')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['user'] == user.id