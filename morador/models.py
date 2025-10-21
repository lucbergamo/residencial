from django.db import models
from datetime import datetime
from django.contrib.auth.models import User

class Morador(models.Model):

    OPCOES_MORADOR = [
        ('farmacia', 'Farmácia'),
        ('mercado', 'Mercado'),
        ('casa', 'Casa'),
        ('carro', 'Carro'),

    ]
    nome = models.CharField(max_length=100, null=False, blank=False)
    email = models.EmailField(max_length=50, null=False, blank=False)
    cpf = models.CharField(max_length=15,null=False,  blank=False)
    telefone = models.CharField(max_length=30)
    foto = models.ImageField(null=True, blank=True, upload_to="fotos/%Y/%m/%d/" )
    data_nascimento = models.DateTimeField(default = datetime.now)
    ativo = models.BooleanField()
    tipo = models.CharField(max_length=20, choices=OPCOES_MORADOR, null=True)


    def __str__(self):
        return f"Morador [nome={self.nome}]"