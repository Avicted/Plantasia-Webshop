from django import forms


class CreateCardForm(forms.Form):
    color = forms.CharField(required=True, max_length=15)
    price = forms.FloatField(min_value=10)
