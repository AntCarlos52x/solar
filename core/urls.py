from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # registro
    path('register/', views.register, name='register'),

    # CLIENTES (apenas admin)
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/novo/', views.cliente_create, name='cliente_create'),
    path('clientes/editar/<int:pk>/', views.cliente_edit, name='cliente_edit'),
    path('clientes/deletar/<int:pk>/', views.cliente_delete, name='cliente_delete'),

    # PRODUTOS
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/novo/', views.produto_create, name='produto_create'),
    path('produtos/editar/<int:pk>/', views.produto_edit, name='produto_edit'),
    path('produtos/deletar/<int:pk>/', views.produto_delete, name='produto_delete'),
]
