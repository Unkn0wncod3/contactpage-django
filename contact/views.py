from django.contrib import messages
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm
from django.conf import settings

def contact_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]
            consent = form.cleaned_data["consent"]

            if not consent:
                messages.error(request, "You must consent to data processing.")
                return render(request, "contact_form.html", {"form": form})

            body = (
                f"New contact request\n"
                f"------------------------\n"
                f"From: {name}, {email}\n"
                f"Subject: {subject}\n\n"
                f"Message:\n{message}\n"
            )

            try:
                send_mail(
                    subject=f"[Contact] {subject}",
                    message=body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=["test@example.com"],
                )
            except BadHeaderError:
                messages.error(request, "Invalid header found.")
                return render(request, "contact_form.html", {"form": form})

            messages.success(request, "Your message has been sent successfully.")
            return redirect(reverse("contact_success"))
        else:
            messages.error(request, "Error. Fill the form correctly.")
    else:
        form = ContactForm()

    return render(request, "contact_form.html", {"form": form})

def contact_success_view(request: HttpRequest) -> HttpResponse:
    return render(request, "contact_success.html")
