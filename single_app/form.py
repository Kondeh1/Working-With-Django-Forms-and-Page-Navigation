from django import forms
from django.contrib.auth.models import User

class contactForm(forms.Form):
    name = forms.CharField(max_length=100)
    address = forms.CharField(max_length=50)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

    def send_email(self):
        print(f'Sending email from {cleaned_data['email']} with message {cleaned_data['message']}')   

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    class Meta():
        model = User
        fields = ['username', 'password', 'password_confirm']
        help_texts = {
            'username': None
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')

        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Invalid Credentials!")
        return cleaned_data