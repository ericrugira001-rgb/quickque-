from django.contrib import admin

from .models import Booking, ContactMessage, Customer, Service


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["queue_number", "customer", "service", "priority_level", "preferred_date", "status"]
    list_filter = ["status", "service", "preferred_date"]
    list_editable = ["status"]


admin.site.register(Customer)
admin.site.register(Service)
admin.site.register(ContactMessage)
