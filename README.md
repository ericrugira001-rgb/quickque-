# QuickQueue

A simple queue booking website built with HTML, CSS, JavaScript and Django.

## How to run (Windows)

Install Python from https://www.python.org/downloads/ (tick **Add Python to PATH**), then run:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/ (log in with the superuser you created)

## Project structure

- `quickqueue/` - project settings and main URLs
- `bookings/models.py` - database tables (Customer, Service, Booking, ContactMessage)
- `bookings/forms.py` - booking and contact forms
- `bookings/views.py` - what each page does
- `bookings/urls.py` - page addresses
- `bookings/admin.py` - admin dashboard setup
- `templates/` - HTML pages
- `static/` - CSS and JavaScript
- `docs/` - technical report
