from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("book/", views.book, name="book"),
    path("ticket/<int:booking_id>/", views.ticket, name="ticket"),
    path("services/", views.services, name="services"),
    path("contact/", views.contact, name="contact"),
]
