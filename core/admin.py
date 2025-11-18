from django.contrib import admin
from .models import Produto, Pedido, ItemPedido


# Função para exibir CPF ou CNPJ dinamicamente no admin
def documento(obj):
    return obj.cpf if obj.tipo == 'PF' else obj.cnpj
documento.short_description = "Documento"


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'estoque', 'criado_em', 'criado_por')
    search_fields = ('nome',)
    list_filter = ('criado_em',)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'data', 'total')
    search_fields = ('cliente__nome', 'cliente__razao_social')


@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'produto', 'quantidade', 'subtotal')
