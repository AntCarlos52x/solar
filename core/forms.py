from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Cliente, Produto


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'tipo',

            # Pessoa Física
            'nome',
            'data_nascimento',
            'cpf',

            # Pessoa Jurídica
            'razao_social',
            'cnpj',

            # Contato / Endereço
            'email',
            'telefone',
            'telefone02',
            'cep',
            'logradouro',
            'complemento',
            'bairro',
            'cidade',
            'estado',
            'pais',
            'numero',
            'endereco',

            'usuario'
        ]

    # Personalização para esconder/exigir campos conforme PF/PJ
    def clean(self):
        cleaned = super().clean()
        tipo = cleaned.get('tipo')

        if tipo == 'PF':
            if not cleaned.get('nome'):
                self.add_error('nome', "Nome é obrigatório para Pessoa Física.")
            if not cleaned.get('cpf'):
                self.add_error('cpf', "CPF é obrigatório para Pessoa Física.")

        elif tipo == 'PJ':
            if not cleaned.get('razao_social'):
                self.add_error('razao_social', "Razão Social é obrigatória para Pessoa Jurídica.")
            if not cleaned.get('cnpj'):
                self.add_error('cnpj', "CNPJ é obrigatório para Pessoa Jurídica.")

        return cleaned



class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'estoque']



class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
