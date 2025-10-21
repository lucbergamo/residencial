from django.urls import path
from morador.views import index, moradores, cadastro_morador, users_profile, buscar_moradores, login, logout, detalhe_morador, editar_morador

urlpatterns = [
    path('', index, name='index'),
    path('moradores/', moradores, name='moradores'),
    path('cadastro_morador/', cadastro_morador, name='cadastro_morador'),
    path('users_profile/', users_profile, name="users_profile" ),
    path('buscar_moradores/', buscar_moradores, name="buscar_moradores"),
    path('login/', login, name='login'),
    path('logout', logout, name='logout'),
    path('detalhe_morador/<int:foto_id>', detalhe_morador, name="detalhe_morador" ),
    path('editar_morador/<int:morador_id>', editar_morador, name='editar_morador'),
    
]