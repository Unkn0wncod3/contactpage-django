# Contact Page (Django)

A small Django project that serves a themed contact form with server-side validation and success feedback.

## Features
- Responsive contact form styled with a dark theme
- CSRF-protected POST handling and validation feedback
- Success page after submitting messages
- Form submissions stay local: the message content is printed to the console instead of being sent anywhere

## Requirements
- Python 3.10+
- pip

## Quick Start
```bash
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Visit http://localhost:8000/ and check the server console to see submitted form data.

## Screenshots
![Contact form screenshot](contact_form.png)
![Success page screenshot](contact_success.png)

## Project Structure
- `contact/` - app with views, forms, and URLs for the contact workflow
- `templates/` - base layout plus form and success templates
- `static/css/` - dark theme styling

## Testing
No automated tests have been written yet.

## For Developers
Initial setup commands used for this project:
```bash
django-admin startproject contactpage .
python manage.py startapp contact
```