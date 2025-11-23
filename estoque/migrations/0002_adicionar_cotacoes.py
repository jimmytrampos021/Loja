# Generated migration file for adding CotacaoFornecedor model

from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    dependencies = [
        ('estoque', '0001_initial'),  # Ajuste para o número da última migration
    ]

    operations = [
        # Adicionar novos campos ao modelo Fornecedor
        migrations.AddField(
            model_name='fornecedor',
            name='celular',
            field=models.CharField(blank=True, max_length=15, null=True, verbose_name='Celular'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='website',
            field=models.URLField(blank=True, null=True, verbose_name='Site'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='contato_comercial',
            field=models.CharField(blank=True, max_length=100, null=True, verbose_name='Contato Comercial'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='telefone_comercial',
            field=models.CharField(blank=True, max_length=15, null=True, verbose_name='Tel. Comercial'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='email_comercial',
            field=models.EmailField(blank=True, max_length=254, null=True, verbose_name='E-mail Comercial'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='contato_financeiro',
            field=models.CharField(blank=True, max_length=100, null=True, verbose_name='Contato Financeiro'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='telefone_financeiro',
            field=models.CharField(blank=True, max_length=15, null=True, verbose_name='Tel. Financeiro'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='email_financeiro',
            field=models.EmailField(blank=True, max_length=254, null=True, verbose_name='E-mail Financeiro'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='forma_pagamento_padrao',
            field=models.CharField(
                choices=[
                    ('AVISTA', 'À Vista'),
                    ('7DD', '7 Dias'),
                    ('14DD', '14 Dias'),
                    ('21DD', '21 Dias'),
                    ('28DD', '28 Dias'),
                    ('30DD', '30 Dias'),
                    ('60DD', '60 Dias'),
                    ('90DD', '90 Dias'),
                    ('OUTROS', 'Outros'),
                ],
                default='30DD',
                max_length=10,
                verbose_name='Forma Pagamento Padrão'
            ),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='prazo_entrega_dias',
            field=models.IntegerField(default=0, verbose_name='Prazo de Entrega (dias)'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='pedido_minimo',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name='Pedido Mínimo'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='frete_gratis_acima',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name='Frete Grátis Acima de'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='banco',
            field=models.CharField(blank=True, max_length=100, null=True, verbose_name='Banco'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='agencia',
            field=models.CharField(blank=True, max_length=20, null=True, verbose_name='Agência'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='conta',
            field=models.CharField(blank=True, max_length=20, null=True, verbose_name='Conta'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='pix',
            field=models.CharField(blank=True, max_length=100, null=True, verbose_name='Chave PIX'),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='classificacao',
            field=models.IntegerField(
                choices=[
                    (5, '⭐⭐⭐⭐⭐ Excelente'),
                    (4, '⭐⭐⭐⭐ Muito Bom'),
                    (3, '⭐⭐⭐ Bom'),
                    (2, '⭐⭐ Regular'),
                    (1, '⭐ Ruim'),
                ],
                default=3,
                verbose_name='Classificação'
            ),
        ),
        migrations.AddField(
            model_name='fornecedor',
            name='data_atualizacao',
            field=models.DateTimeField(auto_now=True, verbose_name='Última Atualização'),
        ),
        
        # Criar modelo CotacaoFornecedor
        migrations.CreateModel(
            name='CotacaoFornecedor',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('preco_unitario', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Preço Unitário')),
                ('quantidade_minima', models.IntegerField(default=1, verbose_name='Quantidade Mínima')),
                ('forma_pagamento', models.CharField(
                    choices=[
                        ('AVISTA', 'À Vista'),
                        ('7DD', '7 Dias'),
                        ('14DD', '14 Dias'),
                        ('21DD', '21 Dias'),
                        ('28DD', '28 Dias'),
                        ('30DD', '30 Dias'),
                        ('60DD', '60 Dias'),
                        ('90DD', '90 Dias'),
                        ('OUTROS', 'Outros'),
                    ],
                    default='30DD',
                    max_length=10,
                    verbose_name='Forma de Pagamento'
                )),
                ('prazo_entrega_dias', models.IntegerField(default=0, verbose_name='Prazo de Entrega (dias)')),
                ('valor_frete', models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name='Valor do Frete')),
                ('desconto_percentual', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name='Desconto (%)')),
                ('observacoes', models.TextField(blank=True, null=True, verbose_name='Observações')),
                ('numero_cotacao', models.CharField(blank=True, max_length=50, null=True, verbose_name='Nº Cotação do Fornecedor')),
                ('data_cotacao', models.DateField(default=django.utils.timezone.now, verbose_name='Data da Cotação')),
                ('validade_dias', models.IntegerField(default=30, verbose_name='Validade (dias)')),
                ('ativo', models.BooleanField(default=True, verbose_name='Cotação Ativa')),
                ('usuario_cadastro', models.CharField(blank=True, max_length=100, null=True, verbose_name='Usuário')),
                ('data_cadastro', models.DateTimeField(auto_now_add=True, verbose_name='Data Cadastro')),
                ('data_atualizacao', models.DateTimeField(auto_now=True, verbose_name='Última Atualização')),
                ('fornecedor', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='cotacoes', to='estoque.fornecedor', verbose_name='Fornecedor')),
                ('produto', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='cotacoes', to='estoque.produto', verbose_name='Produto')),
            ],
            options={
                'verbose_name': 'Cotação de Fornecedor',
                'verbose_name_plural': 'Cotações de Fornecedores',
                'ordering': ['-data_cotacao', 'preco_unitario'],
                'unique_together': {('produto', 'fornecedor', 'data_cotacao')},
            },
        ),
    ]
