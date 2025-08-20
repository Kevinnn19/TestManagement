from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import StudentUser

class StudentRegistrationForm(UserCreationForm):
    dob = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=True
    )
    class Meta:
        model = StudentUser
        fields = ['email', 'full_name', 'age', 'gender', 'mobile_no', 'dob', 'password1', 'password2']

class StudentLoginForm(AuthenticationForm):
    username = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = StudentUser
        fields = ["full_name", "age", "dob", "gender", "email", "mobile_no"]  # Correct field name


from django import forms
from .models import Subject, Topic

class TestSelectionForm(forms.Form):
    subject = forms.ModelChoiceField(queryset=Subject.objects.all(), empty_label="Select a Subject")
    topic = forms.ModelChoiceField(queryset=Topic.objects.none(), empty_label="Select a Topic")

    def __init__(self, *args, **kwargs):
        super(TestSelectionForm, self).__init__(*args, **kwargs)
        if 'subject' in self.data:
            try:
                subject_id = int(self.data.get('subject'))
                self.fields['topic'].queryset = Topic.objects.filter(subject_id=subject_id)
            except (ValueError, TypeError):
                self.fields['topic'].queryset = Topic.objects.none()
