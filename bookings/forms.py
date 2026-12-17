from django import forms
from django.utils import timezone

from .models import Booking, ContactMessage


class BookingForm(forms.ModelForm):
    # These two belong to the Customer table, so we add them ourselves
    full_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"placeholder": "Enter your full name"}),
    )
    phone_number = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={"type": "tel", "placeholder": "Enter your phone number"}),
    )

    class Meta:
        model = Booking
        fields = ["service", "priority_level", "preferred_date", "message"]
        widgets = {
            "priority_level": forms.RadioSelect(),
            "preferred_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Write additional details..."}),
        }

    def clean_preferred_date(self):
        date = self.cleaned_data["preferred_date"]
        if date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return date


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["full_name", "email", "subject", "message"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Enter your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Enter your email"}),
            "subject": forms.TextInput(attrs={"placeholder": "What is this about?"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Write your message..."}),
        }
