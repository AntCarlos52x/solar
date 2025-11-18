from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Cliente, Produto
from .forms import ClienteForm, ProdutoForm, CustomUserCreationForm


def is_admin(user):
    return user.is_staff


def index(request):
    return render(request, 'index.html')


# === REGISTRO DE USUÁRIO (PÚBLICO) ===
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('loja')
    else:
        form = CustomUserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


# === LOJA / CATÁLOGO ===
@login_required
def loja(request):
    search = request.GET.get('search', '')

    if search:
        produtos = Produto.objects.filter(nome__icontains=search)
    else:
        produtos = Produto.objects.all()

    return render(request, 'loja/catalogo.html', {
        'produtos': produtos,
        'search': search,
    })


# === CARRINHO ===
@login_required
def add_carrinho(request, pk):
    produto = get_object_or_404(Produto, pk=pk)

    carrinho = request.session.get('carrinho', {})

    if str(pk) not in carrinho:
        carrinho[str(pk)] = {
            'nome': produto.nome,
            'preco': float(produto.preco),
            'quantidade': 1
        }
    else:
        carrinho[str(pk)]['quantidade'] += 1

    request.session['carrinho'] = carrinho
    return redirect('carrinho')


@login_required
def remove_carrinho(request, pk):
    carrinho = request.session.get('carrinho', {})

    if str(pk) in carrinho:
        del carrinho[str(pk)]

    request.session['carrinho'] = carrinho
    return redirect('carrinho')


@login_required
def carrinho(request):
    carrinho = request.session.get('carrinho', {})
    total = sum(item['preco'] * item['quantidade'] for item in carrinho.values())

    return render(request, 'loja/carrinho.html', {
        'carrinho': carrinho,
        'total': total
    })


# === CLIENTES (ADMIN) ===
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


# === PRODUTOS (ADMIN) ===
@login_required
def produto_list(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/produto_list.html', {'produtos': produtos})


@user_passes_test(is_admin, login_url='/login/')
def produto_create(request):
    form = ProdutoForm(request.POST or None)
    if form.is_valid():
        form.save()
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
