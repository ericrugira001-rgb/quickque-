from django.db import models


class Customer(models.Model):
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name


class Service(models.Model):
    service_name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=10, blank=True)  # an emoji, e.g. 🏥

    def __str__(self):
        return self.service_name


class Booking(models.Model):
    PRIORITY_CHOICES = [
        ("normal", "Normal"),
        ("urgent", "Urgent"),
    ]
    STATUS_CHOICES = [
        ("waiting", "Waiting"),
        ("served", "Served"),
        ("cancelled", "Cancelled"),
    ]

    # One customer can have many bookings, one service can have many bookings
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    queue_number = models.CharField(max_length=10, blank=True)
    priority_level = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default="normal")
    preferred_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="waiting")

    def __str__(self):
        return self.queue_number


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
