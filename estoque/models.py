from django.db import models
from decimal import Decimal
from django.utils import timezone

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Fornecedor(models.Model):
    """Modelo melhorado de Fornecedor com mais informações"""
    
    # Dados cadastrais
    razao_social = models.CharField(max_length=200, verbose_name='Razão Social')
    nome_fantasia = models.CharField(max_length=200, verbose_name='Nome Fantasia')
    cnpj = models.CharField(max_length=18, unique=True, verbose_name='CNPJ')
    ie = models.CharField(max_length=20, blank=True, null=True, verbose_name='Inscrição Estadual')
    
    # Contato principal
    telefone = models.CharField(max_length=15, verbose_name='Telefone')
    celular = models.CharField(max_length=15, blank=True, null=True, verbose_name='Celular')
    email = models.EmailField(blank=True, null=True, verbose_name='E-mail')
    website = models.URLField(blank=True, null=True, verbose_name='Site')
    
    # Contatos adicionais
    contato_comercial = models.CharField(max_length=100, blank=True, null=True, verbose_name='Contato Comercial')
    telefone_comercial = models.CharField(max_length=15, blank=True, null=True, verbose_name='Tel. Comercial')
    email_comercial = models.EmailField(blank=True, null=True, verbose_name='E-mail Comercial')
    
    contato_financeiro = models.CharField(max_length=100, blank=True, null=True, verbose_name='Contato Financeiro')
    telefone_financeiro = models.CharField(max_length=15, blank=True, null=True, verbose_name='Tel. Financeiro')
    email_financeiro = models.EmailField(blank=True, null=True, verbose_name='E-mail Financeiro')
    
    # Endereço
    cep = models.CharField(max_length=9, verbose_name='CEP')
    logradouro = models.CharField(max_length=200, verbose_name='Logradouro')
    numero = models.CharField(max_length=10, verbose_name='Número')
    complemento = models.CharField(max_length=100, blank=True, null=True, verbose_name='Complemento')
    bairro = models.CharField(max_length=100, verbose_name='Bairro')
    cidade = models.CharField(max_length=100, verbose_name='Cidade')
    estado = models.CharField(max_length=2, verbose_name='Estado')
    
    # Condições comerciais
    FORMA_PAGAMENTO_CHOICES = [
        ('AVISTA', 'À Vista'),
        ('7DD', '7 Dias'),
        ('14DD', '14 Dias'),
        ('21DD', '21 Dias'),
        ('28DD', '28 Dias'),
        ('30DD', '30 Dias'),
        ('60DD', '60 Dias'),
        ('90DD', '90 Dias'),
        ('OUTROS', 'Outros'),
    ]
    
    forma_pagamento_padrao = models.CharField(
        max_length=10, 
        choices=FORMA_PAGAMENTO_CHOICES,
        default='30DD',
        verbose_name='Forma Pagamento Padrão'
    )
    prazo_entrega_dias = models.IntegerField(default=0, verbose_name='Prazo de Entrega (dias)')
    pedido_minimo = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Pedido Mínimo')
    frete_gratis_acima = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0, 
        blank=True, 
        null=True,
        verbose_name='Frete Grátis Acima de'
    )
    
    # Dados bancários
    banco = models.CharField(max_length=100, blank=True, null=True, verbose_name='Banco')
    agencia = models.CharField(max_length=20, blank=True, null=True, verbose_name='Agência')
    conta = models.CharField(max_length=20, blank=True, null=True, verbose_name='Conta')
    pix = models.CharField(max_length=100, blank=True, null=True, verbose_name='Chave PIX')
    
    # Avaliação
    CLASSIFICACAO_CHOICES = [
        (5, '⭐⭐⭐⭐⭐ Excelente'),
        (4, '⭐⭐⭐⭐ Muito Bom'),
        (3, '⭐⭐⭐ Bom'),
        (2, '⭐⭐ Regular'),
        (1, '⭐ Ruim'),
    ]
    classificacao = models.IntegerField(
        choices=CLASSIFICACAO_CHOICES,
        default=3,
        verbose_name='Classificação'
    )
    
    # Observações e status
    observacoes = models.TextField(blank=True, null=True, verbose_name='Observações')
    ativo = models.BooleanField(default=True, verbose_name='Ativo')
    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name='Data Cadastro')
    data_atualizacao = models.DateTimeField(auto_now=True, verbose_name='Última Atualização')
    
    class Meta:
        verbose_name = 'Fornecedor'
        verbose_name_plural = 'Fornecedores'
        ordering = ['nome_fantasia']
    
    def __str__(self):
        return self.nome_fantasia
    
    def get_classificacao_display_stars(self):
        return '⭐' * self.classificacao


class Produto(models.Model):
    UNIDADE_CHOICES = [
        ('UN', 'Unidade'),
        ('PC', 'Peça'),
        ('KG', 'Quilograma'),
        ('MT', 'Metro'),
        ('LT', 'Litro'),
        ('CX', 'Caixa'),
    ]
    
    codigo = models.CharField(max_length=50, unique=True)
    codigo_barras = models.CharField(max_length=13, blank=True, null=True)
    descricao = models.CharField(max_length=200)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    fornecedor = models.ForeignKey(
        Fornecedor, 
        on_delete=models.PROTECT,
        verbose_name='Fornecedor Principal',
        help_text='Fornecedor principal/preferencial do produto'
    )
    
    # Aplicação
    marca_veiculo = models.CharField(max_length=50, blank=True, null=True)
    modelo_veiculo = models.CharField(max_length=100, blank=True, null=True)
    ano_inicial = models.IntegerField(blank=True, null=True)
    ano_final = models.IntegerField(blank=True, null=True)
    
    # Preços e estoque
    unidade = models.CharField(max_length=2, choices=UNIDADE_CHOICES, default='UN')
    preco_custo = models.DecimalField(max_digits=10, decimal_places=2)
    preco_venda = models.DecimalField(max_digits=10, decimal_places=2)
    margem_lucro = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    estoque_atual = models.IntegerField(default=0)
    estoque_minimo = models.IntegerField(default=0)
    estoque_maximo = models.IntegerField(default=0)
    localizacao = models.CharField(max_length=50, blank=True, null=True)
    
    # Informações adicionais
    ncm = models.CharField(max_length=8, blank=True, null=True)
    peso = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    
    ativo = models.BooleanField(default=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['descricao']
    
    def __str__(self):
        return f"{self.codigo} - {self.descricao}"
    
    def calcular_margem(self):
        if self.preco_custo > 0:
            self.margem_lucro = ((self.preco_venda - self.preco_custo) / self.preco_custo) * 100
    
    def save(self, *args, **kwargs):
        self.calcular_margem()
        super().save(*args, **kwargs)
    
    def get_melhor_cotacao(self):
        """Retorna a cotação mais barata ativa deste produto"""
        cotacoes = self.cotacoes.filter(ativo=True).order_by('preco_unitario')
        return cotacoes.first() if cotacoes.exists() else None


class CotacaoFornecedor(models.Model):
    """Modelo para armazenar cotações de preços de fornecedores"""
    
    produto = models.ForeignKey(
        Produto, 
        on_delete=models.CASCADE, 
        related_name='cotacoes',
        verbose_name='Produto'
    )
    fornecedor = models.ForeignKey(
        Fornecedor, 
        on_delete=models.CASCADE,
        related_name='cotacoes',
        verbose_name='Fornecedor'
    )
    
    # Dados da cotação
    preco_unitario = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name='Preço Unitário'
    )
    quantidade_minima = models.IntegerField(
        default=1,
        verbose_name='Quantidade Mínima'
    )
    
    # Condições comerciais
    FORMA_PAGAMENTO_CHOICES = [
        ('AVISTA', 'À Vista'),
        ('7DD', '7 Dias'),
        ('14DD', '14 Dias'),
        ('21DD', '21 Dias'),
        ('28DD', '28 Dias'),
        ('30DD', '30 Dias'),
        ('60DD', '60 Dias'),
        ('90DD', '90 Dias'),
        ('OUTROS', 'Outros'),
    ]
    
    forma_pagamento = models.CharField(
        max_length=10,
        choices=FORMA_PAGAMENTO_CHOICES,
        default='30DD',
        verbose_name='Forma de Pagamento'
    )
    prazo_entrega_dias = models.IntegerField(
        default=0,
        verbose_name='Prazo de Entrega (dias)'
    )
    valor_frete = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Valor do Frete'
    )
    
    # Informações adicionais
    desconto_percentual = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        blank=True,
        null=True,
        verbose_name='Desconto (%)'
    )
    observacoes = models.TextField(
        blank=True,
        null=True,
        verbose_name='Observações'
    )
    numero_cotacao = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name='Nº Cotação do Fornecedor'
    )
    
    # Controle
    data_cotacao = models.DateField(
        default=timezone.now,
        verbose_name='Data da Cotação'
    )
    validade_dias = models.IntegerField(
        default=30,
        verbose_name='Validade (dias)'
    )
    ativo = models.BooleanField(
        default=True,
        verbose_name='Cotação Ativa'
    )
    
    usuario_cadastro = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Usuário'
    )
    data_cadastro = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Data Cadastro'
    )
    data_atualizacao = models.DateTimeField(
        auto_now=True,
        verbose_name='Última Atualização'
    )
    
    class Meta:
        verbose_name = 'Cotação de Fornecedor'
        verbose_name_plural = 'Cotações de Fornecedores'
        ordering = ['-data_cotacao', 'preco_unitario']
        unique_together = ['produto', 'fornecedor', 'data_cotacao']
    
    def __str__(self):
        return f"{self.produto.descricao} - {self.fornecedor.nome_fantasia} - R$ {self.preco_unitario}"
    
    def get_preco_total(self):
        """Calcula o preço total incluindo frete"""
        return self.preco_unitario + self.valor_frete
    
    def get_economia_percentual(self):
        """Calcula economia em relação ao preço de venda atual"""
        if self.produto.preco_venda > 0:
            economia = ((self.produto.preco_venda - self.preco_unitario) / self.produto.preco_venda) * 100
            return max(0, economia)
        return 0
    
    def esta_valida(self):
        """Verifica se a cotação ainda está dentro do prazo de validade"""
        from datetime import timedelta
        data_validade = self.data_cotacao + timedelta(days=self.validade_dias)
        return timezone.now().date() <= data_validade and self.ativo
    
    def get_data_validade(self):
        """Retorna a data de validade da cotação"""
        from datetime import timedelta
        return self.data_cotacao + timedelta(days=self.validade_dias)


class MovimentacaoEstoque(models.Model):
    TIPO_CHOICES = [
        ('E', 'Entrada'),
        ('S', 'Saída'),
        ('A', 'Ajuste'),
        ('D', 'Devolução'),
    ]
    
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    tipo = models.CharField(max_length=1, choices=TIPO_CHOICES)
    quantidade = models.IntegerField()
    valor_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    
    documento = models.CharField(max_length=50, blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    
    usuario = models.CharField(max_length=100)
    data_movimentacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Movimentação de Estoque'
        verbose_name_plural = 'Movimentações de Estoque'
        ordering = ['-data_movimentacao']
    
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.produto.descricao} - {self.quantidade}"