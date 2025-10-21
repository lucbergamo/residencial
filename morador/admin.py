from django.contrib import admin
from morador.models import Morador

class ListandoMoradores(admin.ModelAdmin):
    list_display = ("id", "nome", "email", "ativo")
    list_display_links = ("id", "nome")
    search_fields = ("nome",)
    list_per_page = 10

admin.site.register(Morador, ListandoMoradores)
