from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'name',
            'registration_no',
            'email',
            'phone',
            'dob',
            'gender',
            'course',
            'department',
            'year',
            'address',
        ]

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter student name'
                }
            ),

            'registration_no': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter registration number'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email'
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }
            ),

            'dob': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'gender': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'course': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: MCA'
                }
            ),

            'department': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: Computer Science'
                }
            ),

            'year': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter address'
                }
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not phone.isdigit():
            raise forms.ValidationError(
                "Phone number must contain only digits."
            )

        if len(phone) != 10:
            raise forms.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        return phone