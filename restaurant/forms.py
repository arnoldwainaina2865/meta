from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = "__all__"
        widgets = {
            'reservation_date': forms.DateInput(attrs={'type': 'date'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'guest_number': forms.NumberInput(attrs={'placeholder': 'Number of Guests'}),
            'comment': forms.Textarea(attrs={'placeholder': 'Any special requests?', 'rows': 4}),
        }