from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Cliente, Produto
from .forms import ClienteForm, ProdutoForm, CustomUserCreationForm

def is_admin(user):
    return user.is_staff

def index(request):
    return render(request, 'index.html')  # crie index.html ou aponte para a página inicial que preferir

# REGISTRO DE USUÁRIO (público)
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('produto_list')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

# CLIENTES - somente admin pode acessar/editar/criar/deletar
@user_passes_test(is_admin, login_url='/login/')
def cliente_list(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/cliente_list.html', {'clientes': clientes})

@user_passes_test(is_admin, login_url='/login/')
def cliente_create(request):
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('cliente_list')
    return render(request, 'clientes/cliente_form.html', {'form': form})

@user_passes_test(is_admin, login_url='/login/')
def cliente_edit(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    form = ClienteForm(request.POST or None, instance=cliente)
    if form.is_valid():
        form.save()
        return redirect('cliente_list')
    return render(request, 'clientes/cliente_form.html', {'form': form})

@user_passes_test(is_admin, login_url='/login/')
def cliente_delete(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    cliente.delete()
    return redirect('cliente_list')


# PRODUTOS
# lista de produtos: qualquer usuário autenticado vê
@login_required(login_url='/login/')
def produto_list(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/produto_list.html', {'produtos': produtos})

# criar/editar/excluir produto: apenas admin
@user_passes_test(is_admin, login_url='/login/')
def produto_create(request):
    form = ProdutoForm(request.POST or None)
    if form.is_valid():
        produto = form.save(commit=False)
        produto.criado_por = request.user
        produto.save()
        return redirect('produto_list')
    return render(request, 'produtos/produto_form.html', {'form': form})

@user_passes_test(is_admin, login_url='/login/')
def produto_edit(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    form = ProdutoForm(request.POST or None, instance=produto)
    if form.is_valid():
        form.save()
        return redirect('produto_list')
    return render(request, 'produtos/produto_form.html', {'form': form})

@user_passes_test(is_admin, login_url='/login/')
def produto_delete(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    produto.delete()
    return redirect('produto_list')
