import email

from django import forms
from student.models import Student


class StudentForm(forms.ModelForm):

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Confirm Password',
            }
        )
    )

    terms_condition = forms.BooleanField(
        required=False,
        label='I agree to the all terms and conditions',
    )

    class Meta:
        model = Student
        fields = ['username', 'age', 'gender', 'email', 'phone', 'password']

        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Username',
                }
            ),
            'age': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Age',
                }
            ),
            'gender': forms.Select(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Gender',
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Email',
                }
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Phone Number',
                }
            ),
            'password': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Password',
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['password'].required = False
            self.fields['confirm_password'].required = False
            # Optional: Change labels to indicate they are optional
            self.fields['password'].label = "New Password (leave blank to keep current)"

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        age = cleaned_data.get('age')
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError('Passwords do not match')

        if age < 13 or age > 30:
            raise forms.ValidationError('Age must be between 13 and 30')
        
        return cleaned_data