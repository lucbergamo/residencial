from django import forms
from unidades.models import Unidades

class UnidadeForms(forms.ModelForm):
    class Meta:
        model = Unidades
        exclude = ['ativo',]

        widgets = {
            'nome' : forms.TextInput(attrs={'class': 'form-control'}),
            'numero_id' : forms.TextInput(attrs={'class': 'form-control'}),
            'bloco' : forms.TextInput(attrs={'class': 'form-control'})
        }