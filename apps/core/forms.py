from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Enter your name"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder": "Your email address"}))
    phone_number = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Phone number"}))
    message = forms.CharField(widget=forms.Textarea(attrs={"placeholder": "Your message"}))

    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone_number', 'message']
