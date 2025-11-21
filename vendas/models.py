from django.db import models
from clientes.models import Cliente, Veiculo
from estoque.models import Produto

class Venda(models.Model):
    STATUS_CHOICES = [
        ('A', 'Aberta'),
        ('F', 'Finalizada'),
        ('C', 'Cancelada'),
    ]
    
    FORMA_PAGAMENTO_CHOICES = [
        ('DI', 'Dinheiro'),
        ('CD', 'Cartão de Débito'),
        ('CC', 'Cartão de Crédito'),
        ('PI', 'PIX'),
        ('BO', 'Boleto'),
        ('CR', 'Crediário'),
    ]
    
    numero = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    veiculo = models.ForeignKey(Veiculo, on_delete=models.PROTECT, null=True, blank=True)
    
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='A')
    forma_pagamento = models.CharField(max_length=2, choices=FORMA_PAGAMENTO_CHOICES)
    
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    observacoes = models.TextField(blank=True, null=True)
    
    vendedor = models.CharField(max_length=100)
    data_venda = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Venda'
        verbose_name_plural = 'Vendas'
        ordering = ['-data_venda']
    
    def __str__(self):
        return f"Venda {self.numero} - {self.cliente.nome}"
    
    def calcular_total(self):
        self.subtotal = sum(item.total for item in self.itens.all())
        self.total = self.subtotal - self.desconto
        self.save()


class ItemVenda(models.Model):
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.IntegerField()
    valor_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Item de Venda'
        verbose_name_plural = 'Itens de Venda'
    
    def __str__(self):
        return f"{self.produto.descricao} - {self.quantidade}"
    
    def save(self, *args, **kwargs):
        self.total = (self.valor_unitario * self.quantidade) - self.desconto
        super().save(*args, **kwargs)


class OrdemServico(models.Model):
    STATUS_CHOICES = [
        ('AB', 'Aberta'),
        ('EA', 'Em Andamento'),
        ('AG', 'Aguardando Peças'),
        ('FI', 'Finalizada'),
        ('CA', 'Cancelada'),
    ]
    
    numero = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    veiculo = models.ForeignKey(Veiculo, on_delete=models.PROTECT)
    
    status = models.CharField(max_length=2, choices=STATUS_CHOICES, default='AB')
    
    defeito_reclamado = models.TextField()
    defeito_constatado = models.TextField(blank=True, null=True)
    servicos_executados = models.TextField(blank=True, null=True)
    
    km_entrada = models.IntegerField()
    data_entrada = models.DateTimeField(auto_now_add=True)
    data_prevista = models.DateTimeField(null=True, blank=True)
    data_saida = models.DateTimeField(null=True, blank=True)
    
    valor_pecas = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_servicos = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    mecanico = models.CharField(max_length=100)
    observacoes = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Ordem de Serviço'
        verbose_name_plural = 'Ordens de Serviço'
        ordering = ['-data_entrada']
    
    def __str__(self):
        return f"OS {self.numero} - {self.cliente.nome}"
    
    def calcular_total(self):
        self.valor_pecas = sum(item.total for item in self.pecas.all())
        self.valor_servicos = sum(servico.valor for servico in self.servicos.all())
        self.total = self.valor_pecas + self.valor_servicos - self.desconto
        self.save()


class PecaOS(models.Model):
    ordem_servico = models.ForeignKey(OrdemServico, on_delete=models.CASCADE, related_name='pecas')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.IntegerField()
    valor_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Peça da OS'
        verbose_name_plural = 'Peças da OS'
    
    def __str__(self):
        return f"{self.produto.descricao} - {self.quantidade}"
    
    def save(self, *args, **kwargs):
        self.total = self.valor_unitario * self.quantidade
        super().save(*args, **kwargs)


class ServicoOS(models.Model):
    ordem_servico = models.ForeignKey(OrdemServico, on_delete=models.CASCADE, related_name='servicos')
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Serviço da OS'
        verbose_name_plural = 'Serviços da OS'
    
    def __str__(self):
        return self.descricao
