from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.userprofile.save()

class TripPlan(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_ai_generated = models.BooleanField(default=False)
    ai_suggestions = models.TextField(blank=True, null=True, default="")
    
    def __str__(self):
        return f"{self.title} - {self.destination} ({self.start_date} to {self.end_date})"

class TripPreference(models.Model):
    TRAVEL_TIME_CHOICES = [
        ('morning', 'Morning'),
        ('afternoon', 'Afternoon'),
        ('evening', 'Evening'),
        ('night', 'Night'),
    ]
    
    ACCOMMODATION_CHOICES = [
        ('hotel', 'Hotel'),
        ('hostel', 'Hostel'),
        ('airbnb', 'Airbnb'),
        ('resort', 'Resort'),
        ('guesthouse', 'Guest House'),
    ]
    
    TRANSPORTATION_CHOICES = [
        ('flight', 'Flight'),
        ('train', 'Train'),
        ('bus', 'Bus'),
        ('car', 'Car'),
        ('cruise', 'Cruise'),
    ]
    
    trip = models.OneToOneField(TripPlan, on_delete=models.CASCADE, related_name='trippreference')
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    preferred_travel_time = models.CharField(max_length=20, choices=TRAVEL_TIME_CHOICES)
    max_layovers = models.IntegerField()
    accommodation_type = models.CharField(max_length=20, choices=ACCOMMODATION_CHOICES)
    transportation_preference = models.CharField(max_length=20, choices=TRANSPORTATION_CHOICES)
    additional_notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"Preferences for {self.trip.title}"
