from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse 
from morador.models import Morador
from django.contrib.auth.models import User
from morador.forms import LoginForms, CadastroForms, EditForms
from django.contrib import auth, messages

 
def index(request): 
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        return render(request,'index.html')

def login(request):
        form = LoginForms()

        if request.method == "POST":
                form = LoginForms(request.POST)
                
                if form.is_valid():
                        nome=form['nome_login'].value()
                        senha=form['senha'].value()

                usuario = auth.authenticate(
                        username=nome,
                        password=senha
                )

                if usuario is not None:
                        auth.login(request, usuario)
                        messages.success(request, f"{nome} logado com sucesso!")
                        return redirect('index')
                else:
                        messages.error(request, "Usuário ou senha incorreto")
                        return redirect('login')

        return render(request,'login.html',{"form": form})

def moradores(request):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        
        nome_moradores = Morador.objects.filter(ativo=True)
        return render(request, 'morador/moradores.html', {"moradores": nome_moradores})

def cadastro_morador(request):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        form = CadastroForms()

        if request.method == 'POST':
                form = CadastroForms(request.POST)

                if form.is_valid():
                       nome_morador=form['nome'].value()
                       email_morador=form['email'].value()
                       cpf_morador=form['cpf'].value()
                       telefone_morador=form['telefone'].value()
                       data_morador=form['data_nascimento'].value()
                       foto_morador=form.cleaned_data['foto']

                       if Morador.objects.filter(nome=nome_morador).exists():
                               messages.error(request, "Usuário já existente")
                               return redirect('moradores')
                       
                       morador = Morador.objects.create(
                               nome = nome_morador,
                               email=email_morador,
                               cpf= cpf_morador,
                               data_nascimento=data_morador,
                               telefone = telefone_morador,
                               ativo=True,
                               foto = foto_morador


                       )
                       morador.save()
                       messages.success(request, "Usuário cadastrado com sucesso!")

                       usuario = User.objects.create_user(
                               username = email_morador,
                               email = email_morador,
                               password = "senhas123"
                       )
                       return redirect('moradores')

        return render(request, 'morador/cadastro_morador.html', {"form": form})

def users_profile(request):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        nome_moradores = Morador.objects.filter(id=2)
        return render(request, 'morador/users_profile.html', {"dados": nome_moradores})

def buscar_moradores(request):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        
        nome_moradores = Morador.objects.filter(ativo=True)
        
        if "buscar" in request.GET:
                nome_a_buscar = request.GET['buscar']
                if nome_a_buscar:
                        nome_moradores = nome_moradores.filter(nome__icontains = nome_a_buscar)
        return render(request, 'morador/buscar_moradores.html', {"buscar_moradores": nome_moradores})

def detalhe_morador(request, foto_id):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        nome_morador = get_object_or_404(Morador, pk=foto_id)
        return render(request, 'morador/detalhe_morador.html', {"dados": nome_morador})

def logout(request):
        auth.logout(request)
        return redirect('login')

def editar_morador(request, morador_id):
        if not request.user.is_authenticated:
                messages.error(request, 'Usuário não logado')
                return redirect('login')
        
        morador = Morador.objects.get(id=morador_id)
        form = EditForms(instance=morador)

        if request.method == 'POST':
                form = EditForms(request.POST, request.FILES, instance=morador)
                if form.is_valid():
                        form.save()
                        messages.success(request, "Informações do morador atualizados com sucesso!")
                        return redirect('moradores')
        return render(request, 'morador/editar_morador.html', {'form': form, 'morador_id': morador_id})