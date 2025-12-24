from django import forms
from .models import Ahli, Tanggungan

class AhliForm(forms.ModelForm):
    class Meta:
        model = Ahli
        fields = '__all__'

class TanggunganForm(forms.ModelForm):
    class Meta:
        model = Tanggungan
        exclude = ['ahli']
