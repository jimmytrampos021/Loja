from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, F
from django.utils import timezone
from datetime import timedelta
from clientes.models import Cliente
from estoque.models import Produto
from vendas.models import Venda, OrdemServico


@login_required
def dashboard(request):
    """Dashboard principal com indicadores"""
    hoje = timezone.now().date()
    mes_atual = hoje.replace(day=1)
    
    # Vendas do dia
    vendas_hoje = Venda.objects.filter(
        data_venda__date=hoje,
        status='F'
    )
    
    # Vendas do mês
    vendas_mes = Venda.objects.filter(
        data_venda__date__gte=mes_atual,
        status='F'
    )
    
    # OS em aberto
    os_abertas = OrdemServico.objects.filter(
        status__in=['AB', 'EA', 'AG']
    )
    
    # Produtos com estoque baixo
    produtos_criticos = Produto.objects.filter(
        estoque_atual__lte=F('estoque_minimo'),
        ativo=True
    )
    
    context = {
        'vendas_hoje_total': vendas_hoje.aggregate(Sum('total'))['total__sum'] or 0,
        'vendas_hoje_qtd': vendas_hoje.count(),
        'vendas_mes_total': vendas_mes.aggregate(Sum('total'))['total__sum'] or 0,
        'vendas_mes_qtd': vendas_mes.count(),
        'os_abertas_qtd': os_abertas.count(),
        'os_abertas_total': os_abertas.aggregate(Sum('total'))['total__sum'] or 0,
        'produtos_criticos_qtd': produtos_criticos.count(),
        'total_clientes': Cliente.objects.filter(ativo=True).count(),
        'vendas_recentes': Venda.objects.filter(status='F').order_by('-data_venda')[:10],
        'os_recentes': OrdemServico.objects.order_by('-data_entrada')[:10],
        'produtos_criticos': produtos_criticos[:10],
    }
    
    return render(request, 'core/dashboard.html', context)


@login_required
def pdv(request):
    """Tela de Ponto de Venda"""
    produtos = Produto.objects.filter(ativo=True, estoque_atual__gt=0)
    clientes = Cliente.objects.filter(ativo=True)
    
    context = {
        'produtos': produtos,
        'clientes': clientes,
    }
    
    return render(request, 'core/pdv.html', context)


@login_required
def relatorios(request):
    """Tela de relatórios"""
    hoje = timezone.now().date()
    
    # Últimos 30 dias
    inicio_periodo = hoje - timedelta(days=30)
    
    vendas_periodo = Venda.objects.filter(
        data_venda__date__gte=inicio_periodo,
        status='F'
    )
    
    # Top 10 produtos mais vendidos
    from vendas.models import ItemVenda
    top_produtos = ItemVenda.objects.filter(
        venda__status='F',
        venda__data_venda__date__gte=inicio_periodo
    ).values(
        'produto__descricao'
    ).annotate(
        quantidade_total=Sum('quantidade'),
        valor_total=Sum('total')
    ).order_by('-quantidade_total')[:10]
    
    context = {
        'vendas_periodo': vendas_periodo,
        'total_vendido': vendas_periodo.aggregate(Sum('total'))['total__sum'] or 0,
        'top_produtos': top_produtos,
    }
    
    return render(request, 'core/relatorios.html', context)
