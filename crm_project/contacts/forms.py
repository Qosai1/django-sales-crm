
from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Contact


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            'company',
            'name',
            'job_title',
            'email',
            'phone',
        ]

        labels = {
            'company': _('Company'),
            'name': _('Contact Name'),
            'job_title': _('Job Title'),
            'email': _('Email'),
            'phone': _('Phone'),
        }
