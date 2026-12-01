# core/forms.py
import re

from django import forms

from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    # Honeypot: hidden from people, bots tend to fill it in.
    website = forms.CharField(
        required=False,
        label='',
        widget=forms.TextInput(attrs={'tabindex': '-1', 'autocomplete': 'off'}),
    )

    class Meta:
        model = Enquiry
        fields = ['name', 'phone', 'email', 'interest', 'message']
        labels = {
            'name': 'Full name',
            'phone': 'Phone number',
            'email': 'Email (optional)',
            'interest': 'What are you interested in?',
            'message': 'How can we help?',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Jane Wanjiru', 'autocomplete': 'name'}),
            'phone': forms.TextInput(attrs={'placeholder': '0114 542 427', 'type': 'tel', 'autocomplete': 'tel', 'inputmode': 'tel'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com', 'autocomplete': 'email'}),
            'interest': forms.Select(),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Tell us what you want to power, e.g. home backup for fridge, TV and lights, or a shop running 8 hours a day.'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        digits = re.sub(r'\D', '', phone)
        if not 9 <= len(digits) <= 13:
            raise forms.ValidationError('Please enter a valid phone number, e.g. 0114 542 427.')
        return phone

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 5:
            raise forms.ValidationError('Please tell us a little more so we can help.')
        return message