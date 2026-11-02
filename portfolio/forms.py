from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    name = forms.CharField(required=True, widget=forms.TextInput())
    email = forms.EmailField(required=True, widget=forms.EmailInput())
    subject = forms.CharField(required=True, widget=forms.TextInput() )
    message = forms.CharField(required=True, widget=forms.Textarea())


    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']