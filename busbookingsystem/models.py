from django.db import models


# Model to store bus details
class Bus(models.Model):
    # Name of the bus
    name = models.CharField(max_length=100)

    # Source location of the bus
    source = models.CharField(max_length=100)

    # Destination location of the bus
    destination = models.CharField(max_length=100)

    # Date on which the bus will travel
    travel_date = models.DateField()

    # Total number of seats available in the bus
    total_seats = models.PositiveBigIntegerField(default=20)

    # Number of seats already booked
    booked_seats = models.PositiveBigIntegerField(default=0)

    # Method to calculate remaining available seats
    def available_seats(self):
        return self.total_seats - self.booked_seats

    # String representation of the Bus object
    def __str__(self):
        return f"{self.name} from {self.source} to {self.destination} on {self.travel_date}"


# Model to store booking details
class Booking(models.Model):
    # Foreign key relation with Bus model
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)

    # Name of the user who booked the seats
    user_name = models.CharField(max_length=100)

    # Number of seats booked by the user
    seats_booked = models.PositiveBigIntegerField()

    # Date and time when booking was created
    created_at = models.DateTimeField(auto_now_add=True)

    # String representation of the Booking object
    def __str__(self):
        return f"Booking by {self.user_name} for {self.seats_booked} seats on bus {self.bus.name}"
