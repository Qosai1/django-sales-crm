
from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Company


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = [
            'name',
            'industry',
            'website',
            'phone',
            'email',
            'address',
            'city',
        ]

        labels = {
            'name': _('Company Name'),
            'industry': _('Industry'),
            'website': _('Website'),
            'phone': _('Phone'),
            'email': _('Email'),
            'address': _('Address'),
            'city': _('City'),
        }
