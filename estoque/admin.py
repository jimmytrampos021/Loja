from django.contrib import admin
from .models import Categoria, Fornecedor, Produto, MovimentacaoEstoque


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'ativo']
    list_filter = ['ativo']
    search_fields = ['nome']


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ['nome_fantasia', 'razao_social', 'cnpj', 'telefone', 'cidade', 'ativo']
    list_filter = ['ativo', 'cidade', 'estado']
    search_fields = ['nome_fantasia', 'razao_social', 'cnpj']
    readonly_fields = ['data_cadastro']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('razao_social', 'nome_fantasia', 'cnpj', 'ie')
        }),
        ('Contato', {
            'fields': ('telefone', 'email', 'contato')
        }),
        ('Endereço', {
            'fields': ('cep', 'logradouro', 'numero', 'complemento', 'bairro', 'cidade', 'estado')
        }),
        ('Informações Adicionais', {
            'fields': ('observacoes', 'ativo', 'data_cadastro')
        }),
    )


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'descricao', 'categoria', 'fornecedor', 'preco_venda', 'estoque_atual', 'ativo']
    list_filter = ['categoria', 'fornecedor', 'ativo', 'marca_veiculo']
    search_fields = ['codigo', 'codigo_barras', 'descricao']
    readonly_fields = ['data_cadastro', 'data_atualizacao', 'margem_lucro']
    
    fieldsets = (
        ('Identificação', {
            'fields': ('codigo', 'codigo_barras', 'descricao', 'categoria', 'fornecedor')
        }),
        ('Aplicação', {
            'fields': ('marca_veiculo', 'modelo_veiculo', 'ano_inicial', 'ano_final')
        }),
        ('Preços', {
            'fields': ('unidade', 'preco_custo', 'preco_venda', 'margem_lucro')
        }),
        ('Estoque', {
            'fields': ('estoque_atual', 'estoque_minimo', 'estoque_maximo', 'localizacao')
        }),
        ('Informações Adicionais', {
            'fields': ('ncm', 'peso', 'observacoes', 'ativo')
        }),
        ('Datas', {
            'fields': ('data_cadastro', 'data_atualizacao'),
            'classes': ('collapse',)
        }),
    )


@admin.register(MovimentacaoEstoque)
class MovimentacaoEstoqueAdmin(admin.ModelAdmin):
    list_display = ['data_movimentacao', 'produto', 'tipo', 'quantidade', 'valor_total', 'usuario']
    list_filter = ['tipo', 'data_movimentacao']
    search_fields = ['produto__descricao', 'documento', 'usuario']
    readonly_fields = ['data_movimentacao']
    date_hierarchy = 'data_movimentacao'
