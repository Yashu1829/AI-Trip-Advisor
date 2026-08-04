from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import TripPlan, TripPreference, UserProfile
from .forms import TripPlanForm, TripPreferenceForm, CustomUserCreationForm
import requests
import json
from django.conf import settings

def landing_page(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/landing.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('landing')

@login_required(login_url='login')
def dashboard(request):
    user_trips = TripPlan.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'core/dashboard.html', {'trips': user_trips})

@login_required(login_url='login')
def create_trip(request):
    if request.method == 'POST':
        trip_form = TripPlanForm(request.POST)
        preference_form = TripPreferenceForm(request.POST)
        
        if trip_form.is_valid() and preference_form.is_valid():
            trip = trip_form.save(commit=False)
            trip.user = request.user
            trip.save()
            
            preferences = preference_form.save(commit=False)
            preferences.trip = trip
            preferences.save()
            
            # Generate AI suggestions
            generate_ai_suggestions(trip)
            
            messages.success(request, 'Trip plan created successfully!')
            return redirect('dashboard')
    else:
        trip_form = TripPlanForm()
        preference_form = TripPreferenceForm()
    
    return render(request, 'core/create_trip.html', {
        'trip_form': trip_form,
        'preference_form': preference_form
    })

@login_required(login_url='login')
def trip_detail(request, trip_id):
    trip = get_object_or_404(TripPlan, id=trip_id, user=request.user)
    preferences = trip.trippreference
    return render(request, 'core/trip_detail.html', {
        'trip': trip,
        'preferences': preferences
    })

def generate_ai_suggestions(trip):
    # Prepare the prompt
    prompt = f"""
    Create a detailed travel plan for a trip to {trip.destination} from {trip.start_date} to {trip.end_date}.
    Consider the following preferences:
    - Budget: ₹{trip.trippreference.budget}
    - Preferred travel time: {trip.trippreference.preferred_travel_time}
    - Maximum layovers: {trip.trippreference.max_layovers}
    - Accommodation type: {trip.trippreference.accommodation_type}
    - Transportation preference: {trip.trippreference.transportation_preference}
    
    Please provide:
    1. Recommended itinerary
    2. Suggested accommodations
    3. Transportation options
    4. Must-visit attractions
    5. Local tips and recommendations
    """
    
    # Prepare the API request
    api_url = f"{settings.GEMINI_API_URL}?key={settings.GEMINI_API_KEY}"
    headers = {
        'Content-Type': 'application/json',
    }
    data = {
        "contents": [{
            "parts": [{
                "text": prompt
            }]
        }]
    }
    
    try:
        # Make the API request
        response = requests.post(api_url, headers=headers, json=data)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the response
        result = response.json()
        if 'candidates' in result and len(result['candidates']) > 0:
            ai_suggestions = result['candidates'][0]['content']['parts'][0]['text']
            
            # Update the trip with AI suggestions
            trip.ai_suggestions = ai_suggestions
            trip.is_ai_generated = True
            trip.save()
            
            return True
    except Exception as e:
        print(f"Error generating AI suggestions: {e}")
        return False
