from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from datetime import date
from .models import Movie, Seat, Booking


class MovieModelTest(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(
            title="Test Movie",
            description="A test movie",
            release_date=date.today(),
            duration=120
        )
    
    def test_movie_creation(self):
        self.assertEqual(self.movie.title, "Test Movie")
        self.assertEqual(self.movie.duration, 120)


class SeatModelTest(TestCase):
    def test_seat_creation(self):
        seat = Seat.objects.create(seat_number="A1")
        self.assertFalse(seat.is_booked)


class BookingModelTest(TestCase):
    """Renamed from BookingAPITest to avoid duplicate class name"""
    def setUp(self):
        self.user = User.objects.create_user(username='modeltestuser', password='password')
        self.movie = Movie.objects.create(
            title="Test Movie",
            description="Test",
            release_date=date.today(),
            duration=120
        )
        self.seat = Seat.objects.create(seat_number="A1")
    
    def test_create_booking(self):
        booking = Booking.objects.create(
            movie=self.movie,
            seat=self.seat,
            user=self.user
        )
        self.assertEqual(booking.movie.title, "Test Movie")
        self.assertEqual(booking.user.username, 'modeltestuser')


class MovieAPITest(APITestCase):
    def setUp(self):
        self.movie = Movie.objects.create(
            title="API Movie",
            description="API Test",
            release_date=date.today(),
            duration=100
        )

    def test_get_movies(self):
        response = self.client.get('/api/movies/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class BookingAPITest(APITestCase):
    """Test booking creation via API"""
    def setUp(self):
        self.user = User.objects.create_user(username='apiuser', password='password')
        # Use force_authenticate for API tests instead of login
        self.client.force_authenticate(user=self.user)

        self.movie = Movie.objects.create(
            title="Booking Movie",
            description="Test",
            release_date=date.today(),
            duration=120
        )
        self.seat = Seat.objects.create(seat_number="B1")

    def test_create_booking_api(self):
        data = {
            "movie": self.movie.id,
            "seat": self.seat.id,
            "user": self.user.id  # Add user to the data
        }

        response = self.client.post('/api/bookings/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)