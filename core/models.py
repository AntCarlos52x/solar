from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    TIPO_CLIENTE = [
        ('PF', 'Pessoa Física'),
        ('PJ', 'Pessoa Jurídica'),
    ]

    tipo = models.CharField(max_length=2, choices=TIPO_CLIENTE)
    nome = models.CharField(max_length=150)
    razao_social = models.CharField(max_length=150, blank=True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)
    cpf = models.CharField(max_length=11, blank=True, null=True)
    cnpj = models.CharField(max_length=14, blank=True, null=True)
    documento = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    telefone = models.CharField(max_length=15, blank=True)
    telefone02 = models.CharField(max_length=15, blank=True)
    cep = models.CharField(max_length=9,default='00.000-000')
    logradouro = models.CharField(max_length=150,default='00.000-000')
    complemento = models.CharField(max_length=50, blank=True)
    bairro = models.CharField(max_length=80, default='Centro')
    cidade = models.CharField(max_length=100,default='00.000-000')
    estado = models.CharField(max_length=2,default='00.000-000')
    pais = models.CharField(max_length=50,default='00.000-000')
    numero = models.CharField(max_length=20,default='00.000-000')
    endereco = models.CharField(max_length=200,default='00.000-000')
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.PositiveIntegerField()

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Pedido {self.id} - {self.cliente.nome}"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"
