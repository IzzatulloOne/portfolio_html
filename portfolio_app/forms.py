from django import forms
from .models import ContactMessage
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message', 'subject', 'created_at', 'is_read']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'created_at': forms.DateTimeInput(attrs={'class': 'form-control', 'placeholder': 'Created At'}),
            'is_read': forms.CheckboxInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'name',
            'email': 'email',
            'message': 'message',
            'subject': 'subject',
            'created_at': 'created',
            'is_read': 'radio',
        }
        help_texts = {
            'name': 'Enter your full name.',
            'email': 'Enter a valid email address.',
            'message': 'Write your message here.',
            'subject': 'Enter the subject of your message.',
        }