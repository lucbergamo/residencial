from django import forms
from morador.models import Morador

class LoginForms(forms.Form):
    nome_login=forms.CharField(
        label="Usuário",
        required=True,
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class":"form-control",
            }
        )
    )
    senha=forms.CharField(
        label="Senha",
        required=True,
        max_length=70,
        widget=forms.PasswordInput(
            attrs={
                "class":"form-control"
            }
        )
    )

class CadastroForms(forms.Form):
    OPCOES_MORADOR = [
        ('farmacia', 'Farmácia'),
        ('mercado', 'Mercado'),
        ('casa', 'Casa'),
        ('carro', 'Carro'),

    ]
    nome=forms.CharField(
        label="Nome",
        required=True,
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class":"form-control",
            }
        )
    )

    email = forms.EmailField(
        label="E-mail",
        required=True,
        max_length=70,
        widget=forms.EmailInput(
            attrs={
                "class":"form-control"
            }
        )
    )
    cpf = forms.CharField(
        label="CPF",
        required=False,
        max_length=15,
        widget=forms.TextInput(
            attrs={
                "class":"form-control"
            }
        )
    )
    telefone = forms.CharField(
        label="Telefone",
        required=False,
        max_length=15,
        widget=forms.TextInput(
            attrs={
                "class":"form-control",
                "type": "tel"
            }
        )
    )
    data_nascimento = forms.DateField(
        label="Data de Nascimento",
        required=False,
        widget=forms.DateInput(
            attrs={
                "class":"form-control",
                "type": "date"
            }
        )
    )
    tipo = forms.ChoiceField(
        label="Tipo de Morador",
        required=False,
        choices= OPCOES_MORADOR,
        widget=forms.Select(
            attrs={
                'class':'form-control'
            }
        )
    )
    foto = forms.ImageField(
        label="Foto do Morador",
        required=False,
        widget=forms.FileInput(
            attrs={
                "class":"form-control"
            }
        )
    )

class EditForms(forms.ModelForm):
    class Meta:
        model = Morador
        exclude = ['ativo']
        labels = {
            'cpf': 'CPF',
            'email': 'E-mail',
            'data_nascimento': 'Data de Nascimento',
        }

        widget = {
            'nome': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control'
                }
            ),
            'cpf': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),
            'telefone': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    "type": "tel"
                }
            ),
            'data_nascimento': forms.DateInput(
                format= '%d/%m/%Y',
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),
            'foto': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            ),

        }