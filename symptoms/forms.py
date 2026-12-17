"""symptoms forms"""

from django import forms
from .models import SymptomReport


class SymptomForm(forms.ModelForm):
    class Meta:
        model = SymptomReport
        fields = ['symptom_type', 'duration', 'severity', 'location', 'additional_info']
        widgets = {
            'symptom_type': forms.Select(attrs={'class': 'form-select'}),
            'duration': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 2 days, since last month'}),
            'severity': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., lower abdomen'}),
            'additional_info': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any additional information...'}),
        }
        labels = {
            'symptom_type': 'Type of Symptom',
            'duration': 'Duration',
            'severity': 'Severity Level',
            'location': 'Location/Location',
            'additional_info': 'Additional Information',
        }