from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count, Min, Avg
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Categoria, Fornecedor, Produto, MovimentacaoEstoque

# Verificar se CotacaoFornecedor existe
try:
    from .models import CotacaoFornecedor
    COTACAO_EXISTS = True
except ImportError:
    COTACAO_EXISTS = False


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'total_produtos', 'ativo']
    list_filter = ['ativo']
    search_fields = ['nome']
    
    def total_produtos(self, obj):
        total = obj.produto_set.count()
        return format_html('<strong>{}</strong> produtos', total)
    total_produtos.short_description = 'Total de Produtos'


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    """Admin para Fornecedores"""
    
    list_display = [
        'nome_fantasia', 
        'razao_social', 
        'cnpj', 
        'telefone', 
        'cidade_estado',
        'total_produtos',
        'ativo_badge'
    ]
    
    list_filter = [
        'ativo', 
        'estado', 
        'cidade',
    ]
    
    search_fields = [
        'nome_fantasia', 
        'razao_social', 
        'cnpj',
        'email',
    ]
    
    readonly_fields = [
        'data_cadastro',
    ]
    
    fieldsets = (
        ('📋 Informações Básicas', {
            'fields': ('razao_social', 'nome_fantasia', 'cnpj', 'ie')
        }),
        ('📞 Contato Principal', {
            'fields': ('telefone', 'email')
        }),
        ('📍 Endereço', {
            'fields': ('cep', 'logradouro', 'numero', 'complemento', 'bairro', 'cidade', 'estado')
        }),
        ('📝 Informações Adicionais', {
            'fields': ('observacoes', 'ativo')
        }),
        ('📅 Datas', {
            'fields': ('data_cadastro',),
            'classes': ('collapse',)
        }),
    )
    
    def cidade_estado(self, obj):
        return f"{obj.cidade}/{obj.estado}"
    cidade_estado.short_description = 'Localização'
    
    def total_produtos(self, obj):
        total = obj.produto_set.count()
        if total > 0:
            return format_html('<strong>{}</strong> produtos', total)
        return '0 produtos'
    total_produtos.short_description = 'Produtos'
    
    def ativo_badge(self, obj):
        if obj.ativo:
            return format_html('<span style="color: white; background: #28a745; padding: 3px 10px; border-radius: 3px;">✓ ATIVO</span>')
        return format_html('<span style="color: white; background: #dc3545; padding: 3px 10px; border-radius: 3px;">✗ INATIVO</span>')
    ativo_badge.short_description = 'Status'


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = [
        'codigo',
        'descricao_curta',
        'categoria',
        'fornecedor',
        'preco_venda_display',
        'estoque_badge',
        'ativo'
    ]
    
    list_filter = [
        'categoria',
        'fornecedor',
        'ativo',
        'marca_veiculo'
    ]
    
    search_fields = [
        'codigo',
        'codigo_barras',
        'descricao'
    ]
    
    readonly_fields = [
        'data_cadastro',
        'data_atualizacao',
        'margem_lucro',
    ]
    
    autocomplete_fields = ['fornecedor']
    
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
    
    def descricao_curta(self, obj):
        return obj.descricao[:50] + '...' if len(obj.descricao) > 50 else obj.descricao
    descricao_curta.short_description = 'Descrição'
    
    def preco_venda_display(self, obj):
        # Converter para float para evitar erro de formatação
        try:
            preco = float(obj.preco_venda)
            return format_html(
                '<strong style="color: #28a745;">R$ {:.2f}</strong>',
                preco
            )
        except (ValueError, TypeError):
            return format_html('<strong>R$ 0,00</strong>')
    preco_venda_display.short_description = 'Preço Venda'
    
    def estoque_badge(self, obj):
        if obj.estoque_atual <= 0:
            return format_html('<span style="color: white; background: #dc3545; padding: 2px 8px; border-radius: 3px;">SEM ESTOQUE</span>')
        elif obj.estoque_atual <= obj.estoque_minimo:
            return format_html('<span style="color: white; background: #ffc107; padding: 2px 8px; border-radius: 3px;">BAIXO ({})</span>', obj.estoque_atual)
        else:
            return format_html('<span style="color: white; background: #28a745; padding: 2px 8px; border-radius: 3px;">OK ({})</span>', obj.estoque_atual)
    estoque_badge.short_description = 'Estoque'


@admin.register(MovimentacaoEstoque)
class MovimentacaoEstoqueAdmin(admin.ModelAdmin):
    list_display = [
        'data_movimentacao',
        'produto',
        'tipo',
        'quantidade',
        'valor_total',
        'usuario'
    ]
    list_filter = ['tipo', 'data_movimentacao']
    search_fields = ['produto__descricao', 'documento', 'usuario']
    readonly_fields = ['data_movimentacao']
    date_hierarchy = 'data_movimentacao'


# Registrar CotacaoFornecedor apenas se existir
if COTACAO_EXISTS:
    @admin.register(CotacaoFornecedor)
    class CotacaoFornecedorAdmin(admin.ModelAdmin):
        """Admin para Cotações"""
        
        list_display = [
            'produto_info',
            'fornecedor',
            'preco_display',
            'quantidade_minima',
            'prazo_entrega',
            'data_cotacao',
            'ativo_badge'
        ]
        
        list_filter = [
            'ativo',
            'fornecedor',
            'data_cotacao',
        ]
        
        search_fields = [
            'produto__codigo',
            'produto__descricao',
            'fornecedor__nome_fantasia',
            'numero_cotacao'
        ]
        
        readonly_fields = [
            'data_cadastro',
            'data_atualizacao',
        ]
        
        autocomplete_fields = ['produto', 'fornecedor']
        
        fieldsets = (
            ('🔍 Identificação', {
                'fields': ('produto', 'fornecedor', 'numero_cotacao')
            }),
            ('💰 Preços', {
                'fields': ('preco_unitario', 'quantidade_minima', 'valor_frete')
            }),
            ('📋 Condições', {
                'fields': ('prazo_entrega_dias',)
            }),
            ('📅 Validade', {
                'fields': ('data_cotacao', 'validade_dias', 'ativo')
            }),
            ('📝 Informações', {
                'fields': ('observacoes', 'usuario_cadastro')
            }),
            ('🕐 Controle', {
                'fields': ('data_cadastro', 'data_atualizacao'),
                'classes': ('collapse',)
            }),
        )
        
        def produto_info(self, obj):
            return format_html(
                '<strong>{}</strong><br><small style="color: #6c757d;">{}</small>',
                obj.produto.codigo,
                obj.produto.descricao[:50]
            )
        produto_info.short_description = 'Produto'
        
        def preco_display(self, obj):
            try:
                preco = float(obj.preco_unitario)
                frete = float(obj.valor_frete) if obj.valor_frete else 0
                
                html = f'<div style="text-align: right;"><strong style="font-size: 14px; color: #28a745;">R$ {preco:.2f}</strong>'
                if frete > 0:
                    html += f'<br><small style="color: #6c757d;">+ Frete: R$ {frete:.2f}</small>'
                html += '</div>'
                return format_html(html)
            except (ValueError, TypeError):
                return format_html('<strong>R$ 0,00</strong>')
        preco_display.short_description = 'Preço Unit.'
        
        def prazo_entrega(self, obj):
            if obj.prazo_entrega_dias == 0:
                return format_html('<span style="color: #28a745;">⚡ Imediato</span>')
            elif obj.prazo_entrega_dias <= 7:
                return format_html('<span style="color: #5cb85c;">{} dias</span>', obj.prazo_entrega_dias)
            else:
                return format_html('<span style="color: #ffc107;">{} dias</span>', obj.prazo_entrega_dias)
        prazo_entrega.short_description = 'Prazo'
        
        def ativo_badge(self, obj):
            if obj.ativo:
                return format_html('<span style="color: #28a745;">●</span>')
            return format_html('<span style="color: #dc3545;">●</span>')
        ativo_badge.short_description = 'Status'