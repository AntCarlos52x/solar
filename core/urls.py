from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # REGISTRO
    path('register/', views.register, name='register'),

    # LOJA
    path('loja/', views.loja, name='loja'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('carrinho/add/<int:pk>/', views.add_carrinho, name='add_carrinho'),
    path('carrinho/remove/<int:pk>/', views.remove_carrinho, name='remove_carrinho'),

    # CLIENTES (ADMIN)
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/novo/', views.cliente_create, name='cliente_create'),
    path('clientes/editar/<int:pk>/', views.cliente_edit, name='cliente_edit'),
    path('clientes/deletar/<int:pk>/', views.cliente_delete, name='cliente_delete'),

    # PRODUTOS (ADMIN)
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/novo/', views.produto_create, name='produto_create'),
    path('produtos/editar/<int:pk>/', views.produto_edit, name='produto_edit'),
    path('produtos/deletar/<int:pk>/', views.produto_delete, name='produto_delete'),
]
