from django.db import transaction
from django.db.models import F 
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Bus, Booking
from .serializers import (
    BusSearchInputSerializer,
    BusSearchOutputSerializer,
    BookingSerializer,
)


# API to search buses based on source, destination, and travel date
class BusSearchView(APIView):

    # Handles GET request for bus search
    def get(self, request):
        # Validate query parameters using input serializer
        input_serializer = BusSearchInputSerializer(data=request.GET)
        input_serializer.is_valid(raise_exception=True)

        # Extract validated data
        data = input_serializer.validated_data

        # Filter buses matching the search criteria
        buses = Bus.objects.filter(
            source__iexact=data["source"],
            destination__iexact=data["destination"],
            travel_date=data["travel_date"],
        )

        # Serialize bus data for response
        output_serializer = BusSearchOutputSerializer(buses, many=True)

        # If no buses found, return empty list with message
        if not buses.exists():
            return Response(
                {
                    "message": "No buses available for this route and date",
                    "data": [],
                },
                status=status.HTTP_200_OK,
            )

        # Return available buses
        return Response(output_serializer.data, status=status.HTTP_200_OK)


# API to book seats on a bus
class BookingView(APIView):

    # Only authenticated users can book seats
    permission_classes = [IsAuthenticated]

    # Ensure the entire booking process runs as a single transaction
    @transaction.atomic
    def post(self, request):
        # Validate request body using booking serializer
        serializer = BookingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Extract validated booking details
        bus_id = serializer.validated_data["bus_id"]
        user_name = serializer.validated_data["user_name"]
        seats = serializer.validated_data["seats"]

        try:
            # Lock the bus row to avoid concurrent booking issues(meanst that no other transaction can modify this row until the current transaction is complete)
            bus = Bus.objects.select_for_update().get(id=bus_id)
        except Bus.DoesNotExist:
            # Return error if bus does not exist
            return Response(
                {"error": "Bus not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Check if enough seats are available
        if bus.booked_seats + seats > bus.total_seats:
            return Response(
                {"error": "Not enough seats available"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Increase booked seats using F expression (safe for concurrency)
        bus.booked_seats = F("booked_seats") + seats
        bus.save()

        # Create booking record
        Booking.objects.create(
            bus=bus,
            user_name=user_name,
            seats_booked=seats
        )

        # Refresh bus object to get updated seat count
        bus.refresh_from_db()

        # Return booking success response
        return Response(
            {
                "message": "Booking successful",
                "bus_id": bus.id,
                "seats_booked": seats,
                "remaining_seats": bus.available_seats(),
            }
        )
