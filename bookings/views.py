from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm, ContactForm
from .models import Booking, Customer, Service


def home(request):
    return render(request, "index.html")


def services(request):
    all_services = Service.objects.all()
    return render(request, "services.html", {"services": all_services})


def book(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            # 1. Find the customer, or create a new one
            customer, created = Customer.objects.get_or_create(
                full_name=form.cleaned_data["full_name"],
                phone_number=form.cleaned_data["phone_number"],
            )

            # 2. Save the booking and link it to the customer
            booking = form.save(commit=False)
            booking.customer = customer
            booking.save()

            # 3. Use the booking id to make a unique queue number (Q-101, Q-102, ...)
            booking.queue_number = f"Q-{100 + booking.id}"
            booking.save()

            return redirect("ticket", booking_id=booking.id)
    else:
        form = BookingForm()

    return render(request, "book.html", {"form": form})


def ticket(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, "ticket.html", {"booking": booking})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out! We'll get back to you soon.")
            return redirect("contact")
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})
