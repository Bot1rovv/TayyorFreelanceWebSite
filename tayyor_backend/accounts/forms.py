from .models import Education
from django import forms

class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['institution', 'degree', 'field', 'start_year', 'end_year']
        widgets = {
            'institution': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Учебное заведение'}),
            'degree': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Степень'}),
            'field': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Специальность'}),
            'start_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Год начала'}),
            'end_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Год окончания'}),
        }