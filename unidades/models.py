from django.db import models

class Unidades (models.Model):
    nome = models.CharField(max_length=100, null=False, blank=False)
    numero_id = models.CharField(max_length=100, null=False, blank=False)
    bloco = models.CharField(max_length=100, null=False, blank=False)
    quartos = models.CharField(max_length=3, null=False, blank=False)
    foto = models.ImageField(null=True, blank=True, upload_to="fotos/%Y/%m/%d/" )
    ativo = models.BooleanField()


    def __str__(self):
        return f"Unidade [nome={self.nome}]"