
from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'due_date',
            'priority',
            'contact',
            'deal',
        ]

        labels = {
            'title': _('Task Title'),
            'description': _('Description'),
            'due_date': _('Due Date'),
            'priority': _('Priority'),
            'contact': _('Contact'),
            'deal': _('Deal'),
        }

        widgets = {
            'due_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
