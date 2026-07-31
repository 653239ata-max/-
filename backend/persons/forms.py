from django import forms

from .models import Veteran, SupportType


class VeteranForm(forms.ModelForm):
    support_types = forms.MultipleChoiceField(
        label="Види супроводу",
        choices=SupportType.choices,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Veteran

        exclude = (
            "vis_number",
            "is_archived",
            "created_at",
            "updated_at",
        )

        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "service_start": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "service_end": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "support_start": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "support_end": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "notes": forms.Textarea(
                attrs={
                    "rows": 4,
                    "class": "form-control",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:
            self.initial["support_types"] = self.instance.support_types

        for name, field in self.fields.items():

            if name == "support_types":
                continue

            if name == "ubd":
                field.widget.attrs["class"] = "form-check-input"
                continue

            if not isinstance(
                field.widget,
                (
                    forms.DateInput,
                    forms.Textarea,
                ),
            ):
                field.widget.attrs["class"] = "form-control"

    def clean_support_types(self):
        return self.cleaned_data.get("support_types", [])

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.support_types = self.cleaned_data["support_types"]

        if commit:
            obj.save()

        return obj