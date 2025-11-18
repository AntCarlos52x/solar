from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


# -----------------------------------------------------
# CLIENTE
# -----------------------------------------------------
class Cliente(models.Model):
    TIPO_CLIENTE = [
        ('PF', 'Pessoa Física'),
        ('PJ', 'Pessoa Jurídica'),
    ]

    tipo = models.CharField(max_length=2, choices=TIPO_CLIENTE)

    # --- Pessoa Física ---
    nome = models.CharField(max_length=150, blank=True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)
    cpf = models.CharField(max_length=11, blank=True, null=True)

    # --- Pessoa Jurídica ---
    razao_social = models.CharField(max_length=150, blank=True, null=True)
    cnpj = models.CharField(max_length=14, blank=True, null=True)

    # --- Contato / Endereço ---
    email = models.EmailField()
    telefone = models.CharField(max_length=15, blank=True)
    telefone02 = models.CharField(max_length=15, blank=True)
    cep = models.CharField(max_length=9, default='00.000-000')
    logradouro = models.CharField(max_length=150, default='')
    complemento = models.CharField(max_length=50, blank=True)
    bairro = models.CharField(max_length=80, default='')
    cidade = models.CharField(max_length=100, default='')
    estado = models.CharField(max_length=2, default='')
    pais = models.CharField(max_length=50, default='Brasil')
    numero = models.CharField(max_length=20, default='')
    endereco = models.CharField(max_length=200, default='')

    # --- Usuário vinculado ---
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def clean(self):
        # Validação conforme o tipo escolhido
        if self.tipo == 'PF':
            if not self.nome:
                raise ValidationError("Nome é obrigatório para Pessoa Física.")
            if not self.cpf:
                raise ValidationError("CPF é obrigatório para Pessoa Física.")

        if self.tipo == 'PJ':
            if not self.razao_social:
                raise ValidationError("Razão Social é obrigatória para Pessoa Jurídica.")
            if not self.cnpj:
                raise ValidationError("CNPJ é obrigatório para Pessoa Jurídica.")

    def __str__(self):
        return self.nome if self.tipo == 'PF' else self.razao_social



# -----------------------------------------------------
# PRODUTO
# -----------------------------------------------------
class Produto(models.Model):
    nome = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.PositiveIntegerField()
    criado_em = models.DateTimeField(auto_now_add=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nome



# -----------------------------------------------------
# PEDIDO
# -----------------------------------------------------
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"



# -----------------------------------------------------
# ITEM DO PEDIDO
# -----------------------------------------------------
class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.quantidade * self.produto.preco

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"
    def delete(self):
        super().delete()
        self.pedido.total -= self.subtotal()
        self.pedido.save()
