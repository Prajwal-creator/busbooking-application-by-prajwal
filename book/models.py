from django.db import models
from django.contrib.auth.models import User

class Bus(models.Model):
    name = models.CharField(max_length=100)
    number=models.CharField(max_length=20, unique=True)
    starting_location = models.CharField(max_length=100)
    ending_location = models.CharField(max_length=100)
    departure_time = models.TimeField(null=True, blank=True)
    arrival_time = models.TimeField(null=True, blank=True)
    total_seats= models.CharField(max_length=100,null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.FloatField(default=4.0)
    bus_type = models.CharField(
        max_length=50,
        choices=[
            ("AC Sleeper", "AC Sleeper"),
            ("Non AC Sleeper", "Non AC Sleeper"),
            ("AC Seater", "AC Seater"),
            ("Non AC Seater", "Non AC Seater"),
        ])

    def __str__(self):
        return self.name

class Review(models.Model):
    user = models.ForeignKey(Bus, on_delete=models.CASCADE,null=True)
    username = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    email = models.EmailField(null=True)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    id_busy=models.IntegerField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)



class Seat(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE,related_name="seats")
    seat_number = models.CharField(max_length=5)
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.bus.name} - {self.seat_number}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100,null=True)
    email = models.EmailField(null=True, blank=True)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE ,null=True, blank=True)
    seats = models.CharField(max_length=200,null=True)
    starting_location = models.CharField(max_length=100, null=True)
    ending_location = models.CharField(max_length=100, null=True)
    is_confirmed = models.BooleanField(default=False)
    departure_time = models.TimeField(null=True, blank=True)
    arrival_time = models.TimeField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    time= models.DateTimeField(auto_now_add=True ,null=True)
    id_bus=models.IntegerField(null=True)
    

class OTP(models.Model):
    email = models.EmailField(null=True, blank=True)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

