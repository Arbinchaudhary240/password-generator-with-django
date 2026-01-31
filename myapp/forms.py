from django import forms

class PasswordForm(forms.Form):
    lenth = forms.IntegerField(
        label="Enter password lenght",
        min_value=8,
        max_value=50,
        required=True,
        initial=12
    )
   