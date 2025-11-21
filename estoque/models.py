from django.db import models
from decimal import Decimal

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
    razao_social = models.CharField(max_length=200)
    nome_fantasia = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=18, unique=True)
    ie = models.CharField(max_length=20, blank=True, null=True)
    
    # Contato
    telefone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    contato = models.CharField(max_length=100, blank=True, null=True)
    
    # Endereço
    cep = models.CharField(max_length=9)
    logradouro = models.CharField(max_length=200)
    numero = models.CharField(max_length=10)
    complemento = models.CharField(max_length=100, blank=True, null=True)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    
    observacoes = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Fornecedor'
        verbose_name_plural = 'Fornecedores'
        ordering = ['nome_fantasia']
    
    def __str__(self):
        return self.nome_fantasia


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
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.PROTECT)
    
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
