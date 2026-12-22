
from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Deal
from contacts.models import Contact


class DealForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        company_id = self.data.get('company')

        if company_id:
            self.fields['contact'].queryset = Contact.objects.filter(
                company_id=company_id
            )
        else:
            self.fields['contact'].queryset = Contact.objects.none()

    class Meta:
        model = Deal

        fields = [
            'title',
            'company',
            'contact',
            'assigned_to',
            'value',
            'stage',
            'expected_close_date',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Enter deal title'),
            }),
            'company': forms.Select(attrs={
                'class': 'form-control',
            }),
            'contact': forms.Select(attrs={
                'class': 'form-control',
            }),
            'assigned_to': forms.Select(attrs={
                'class': 'form-control',
            }),
            'value': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': _('Enter deal value'),
                'step': '0.01',
                'min': '0',
            }),
            'stage': forms.Select(attrs={
                'class': 'form-control',
            }),
            'expected_close_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
        }

        labels = {
            'title': _('Deal Name'),
            'company': _('Company'),
            'contact': _('Contact Person'),
            'assigned_to': _('Responsible Employee'),
            'value': _('Deal Value'),
            'stage': _('Deal Stage'),
            'expected_close_date': _('Expected Closing Date'),
        }
