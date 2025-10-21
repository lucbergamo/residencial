from django.shortcuts import render, redirect
from django.contrib import auth, messages
from unidades.forms import UnidadeForms


def unidades(request):
        if not request.user.is_authenticated: #verificar usuário autenticado
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        
        return render(request, 'unidades/unidades.html')

def cadastro_unidade(request):
        form = UnidadeForms()
        if not request.user.is_authenticated:#verificar usuário autenticado
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        return render(request, 'unidades/cadastro_unidade.html', {'form': form})