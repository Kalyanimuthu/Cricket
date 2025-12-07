from django import forms
from .models import Player

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ["name", "city", "team", "role", "photo"]
        widgets = {
            "name": forms.TextInput(attrs={"class":"form-control"}),
            "city": forms.TextInput(attrs={"class":"form-control"}),
            "team": forms.Select(attrs={"class":"form-select"}),
            "role": forms.Select(attrs={"class":"form-select"}),
            "photo": forms.FileInput(attrs={"class":"form-control"}),
        }
