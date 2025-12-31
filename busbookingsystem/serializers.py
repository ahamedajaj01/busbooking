from rest_framework import serializers
from .models import Bus


# Serializer to validate input data for bus search
class BusSearchInputSerializer(serializers.Serializer):
    # Source location entered by user
    source = serializers.CharField()

    # Destination location entered by user
    destination = serializers.CharField()

    # Travel date entered by user
    travel_date = serializers.DateField()


# Serializer to return bus details in search response
class BusSearchOutputSerializer(serializers.ModelSerializer):
    # Field to show available seats for each bus
    available_seats = serializers.IntegerField()

    class Meta:
        # Connect serializer to Bus model
        model = Bus

        # Fields to include in API response
        fields = ['id', 'name', 'available_seats']


# Serializer to validate booking request data
class BookingSerializer(serializers.Serializer):
    # ID of the bus to be booked
    bus_id = serializers.IntegerField()

    # Name of the user making the booking
    user_name = serializers.CharField()

    # Number of seats to book (must be at least 1)
    seats = serializers.IntegerField(min_value=1)
