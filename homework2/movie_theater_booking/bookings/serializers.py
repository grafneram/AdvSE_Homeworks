# bookings/serializers.py
from rest_framework import serializers
from .models import Movie, Seat, Booking

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(source='movie.title', read_only=True)
    seat_number = serializers.CharField(source='seat.seat_number', read_only=True)
    
    class Meta:
        model = Booking
        fields = ['id', 'movie', 'movie_title', 'seat', 'seat_number', 
                  'user', 'booking_date']
        read_only_fields = ['booking_date']

    # Validate seat availability
    def validate_seat(self, value):
        if value.is_booked:
            raise serializers.ValidationError("This seat is already booked.")
        return value

    # Mark seat as booked when creating a booking
    def create(self, validated_data):
        seat = validated_data['seat']
        seat.is_booked = True
        seat.save()
        return super().create(validated_data)