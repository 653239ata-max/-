from django import forms

from .models import Veteran


class VeteranForm(forms.ModelForm):
    class Meta:
        model = Veteran

        exclude = ()

        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date"},
            ),
        }