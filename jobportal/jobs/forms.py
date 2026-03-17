from django import forms
from django.contrib.auth.models import User
from .models import Job, Application

class JobForm(forms.ModelForm):

    class Meta:
        model = Job
        fields = ['title','company','location','description','salary','job_type']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Job Title'
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Company'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Location'
            }),
            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Salary'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description',
                'style': 'height:120px'
            }),
            'job_type': forms.Select(attrs={
                'class': 'form-select'
            }),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['resume']
        widgets = {
            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            })
        }