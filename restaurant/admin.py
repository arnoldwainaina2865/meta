from django.contrib import admin
from .models import Booking, Menu


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'reservation_date', 'reservation_slot', 'guest_number')
    list_filter = ('reservation_date', 'reservation_slot')
    search_fields = ('first_name', 'last_name')


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)