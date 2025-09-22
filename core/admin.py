from django.contrib import admin
from .models import Aluno

# Register your models here.
@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'nome_aluno', 'cpf', 'curso', 'serie', 'turno', 'cidade' )
    fields = ('nome_aluno', 'endereco', 'email', 'nasc', 'sexo', 'cpf', 'telefone', 'cep', 'bairro', 'cidade', 'uf', 'matricula', 'curso', 'serie', 'turno', 'observacoes')