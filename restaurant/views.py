from django.shortcuts import render
from django.core import serializers
from django.http import HttpResponse
from datetime import datetime
from .models import Booking, Menu
from .forms import BookingForm
import json


def index(request):
    return render(request, 'index.html', {})


def about(request):
    return render(request, 'about.html', {})


def menu(request):
    menu_items = Menu.objects.all()
    context = {'menu': menu_items}
    return render(request, 'menu.html', context)


def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form': form}
    return render(request, 'book.html', context)


def bookings(request):
    # Get date from query params or use today's date
    date = request.GET.get('date', datetime.today().date())
    
    # Get all bookings from database
    bookings = Booking.objects.all()
    
    # Serialize bookings to JSON format
    booking_json = serializers.serialize('json', bookings)
    
    # Render template with JSON data
    return render(request, 'bookings.html', {'bookings': booking_json})