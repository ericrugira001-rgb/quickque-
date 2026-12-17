# Adds the three starting services, so the booking form is not empty.
from django.db import migrations


def add_services(apps, schema_editor):
    Service = apps.get_model("bookings", "Service")
    Service.objects.create(
        service_name="Clinic Consultation",
        icon="🏥",
        description="Reserve your spot for a doctor's consultation and skip the "
                    "crowded waiting room. Get notified when it's almost your turn.",
    )
    Service.objects.create(
        service_name="Document Processing",
        icon="📄",
        description="Book a slot for document submissions, verifications, or "
                    "processing requests at government or corporate offices.",
    )
    Service.objects.create(
        service_name="Customer Support",
        icon="🎧",
        description="Schedule a time slot with our support agents for account, "
                    "billing, or technical assistance without waiting in line.",
    )


class Migration(migrations.Migration):

    dependencies = [
        ("bookings", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_services, migrations.RunPython.noop),
    ]
