from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        label="Your Name",
        max_length=100,
        widget=forms.TextInput(attrs={
            "placeholder": "Max Mustermann",
            "class": "input"
        })
    )
    email = forms.EmailField(
        label="Your Email",
        widget=forms.EmailInput(attrs={
            "placeholder": "test@example.com",
            "class": "input"
        })
    )
    subject = forms.CharField(
        label="Subject",
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Subject",
            "class": "input"
        })
    )
    message = forms.CharField(
        label="Message",
        widget=forms.Textarea(attrs={
            "placeholder": "Write your message ...",
            "rows": 6,
            "class": "textarea"
        })
    )
    consent = forms.BooleanField(
        label="I consent to my data being processed for the purpose of handling my request.",
        required=True
    )
