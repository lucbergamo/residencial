from django.urls import path
from unidades.views import unidades, cadastro_unidade

urlpatterns = [
    path('unidades/', unidades, name='unidades'),
    path('cadastro_unidade/', cadastro_unidade, name='cadastro_unidade')
]