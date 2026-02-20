from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import render, get_object_or_404
from .models import Movie, Seat, Booking
from .serializers import MovieSerializer, SeatSerializer, BookingSerializer

# API ViewSets
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class SeatViewSet(viewsets.ModelViewSet):
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer

    @action(detail=True, methods=['post'])
    def book(self, request, pk=None):
        seat = self.get_object()
        if seat.is_booked:
            return Response({'error': 'Seat already booked'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        seat.is_booked = True
        seat.save()
        return Response({'status': 'seat booked'})

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def get_queryset(self):
        # Filter bookings by current user
        return Booking.objects.filter(user=self.request.user)

# Template Views
def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'bookings/movie_list.html', {'movies': movies})

def seat_booking(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    seats = Seat.objects.filter(is_booked=False)
    return render(request, 'bookings/seat_booking.html', 
                 {'movie': movie, 'seats': seats})

def booking_history(request):
    # Only filter by user if the user is authenticated
    if request.user.is_authenticated:
        bookings = Booking.objects.filter(user=request.user)
    else:
        bookings = []  # No bookings for anonymous users

    return render(request, 'bookings/booking_history.html', {'bookings': bookings})