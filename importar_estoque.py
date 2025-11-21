"""
Script para importar estoque do Excel para o Django
Execute: python importar_estoque.py
"""
import os
import sys
import django
import pandas as pd
from decimal import Decimal

# Configurar Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'autopecas_system.settings')
django.setup()

from estoque.models import Categoria, Fornecedor, Produto

def limpar_preco(preco_str):
    """Converte string de preço brasileiro para Decimal"""
    if pd.isna(preco_str) or preco_str == '':
        return Decimal('0.00')
    
    # Remove 'R$' e espaços
    preco_str = str(preco_str).replace('R$', '').strip()
    # Substitui vírgula por ponto
    preco_str = preco_str.replace(',', '.')
    
    try:
        return Decimal(preco_str)
    except:
        return Decimal('0.00')

def limpar_estoque(estoque_str):
    """Converte string de estoque para inteiro"""
    if pd.isna(estoque_str) or estoque_str == '':
        return 0
    
    try:
        # Remove vírgula e converte
        estoque_str = str(estoque_str).replace(',', '.')
        return int(float(estoque_str))
    except:
        return 0

def importar_estoque(arquivo_excel):
    """Importa produtos do Excel"""
    
    print("="*80)
    print("IMPORTAÇÃO DE ESTOQUE")
    print("="*80)
    
    # Ler Excel
    print("\n1. Lendo arquivo Excel...")
    df = pd.read_excel(arquivo_excel, engine='xlrd', header=15)
    
    # Limpar dados
    df = df.dropna(how='all')
    df = df[df['INT'].notna()]
    
    print(f"   ✓ {len(df)} produtos encontrados no Excel")
    
    # Criar categoria padrão
    print("\n2. Criando categorias e fornecedor padrão...")
    categoria_geral, _ = Categoria.objects.get_or_create(
        nome="Importado do Excel",
        defaults={'descricao': 'Produtos importados do estoque Excel'}
    )
    
    # Criar fornecedor padrão
    fornecedor_padrao, _ = Fornecedor.objects.get_or_create(
        cnpj="00.000.000/0000-00",
        defaults={
            'razao_social': 'Fornecedor Padrão',
            'nome_fantasia': 'Fornecedor Padrão',
            'telefone': '(00) 0000-0000',
            'cep': '00000-000',
            'logradouro': 'Importado',
            'numero': 'S/N',
            'bairro': 'Centro',
            'cidade': 'Cidade',
            'estado': 'RJ'
        }
    )
    
    print(f"   ✓ Categoria: {categoria_geral.nome}")
    print(f"   ✓ Fornecedor: {fornecedor_padrao.nome_fantasia}")
    
    # Criar categorias por fabricante
    print("\n3. Criando categorias por fabricante...")
    fabricantes_unicos = df['FABRICANTE'].dropna().unique()
    categorias_fabricante = {}
    
    for fabricante in fabricantes_unicos[:10]:  # Limitar primeiros 10
        if fabricante and fabricante != 'PADRAO':
            cat, _ = Categoria.objects.get_or_create(
                nome=str(fabricante)[:100],
                defaults={'descricao': f'Produtos {fabricante}'}
            )
            categorias_fabricante[fabricante] = cat
    
    print(f"   ✓ {len(categorias_fabricante)} categorias de fabricantes criadas")
    
    # Importar produtos
    print("\n4. Importando produtos...")
    produtos_criados = 0
    produtos_atualizados = 0
    produtos_erro = 0
    
    for index, row in df.iterrows():
        try:
            # Extrair dados
            codigo = str(row['CÓDIGO']).strip() if pd.notna(row['CÓDIGO']) else f"IMP{index}"
            codigo_barras = str(row['BARRAS']).strip() if pd.notna(row['BARRAS']) else ''
            descricao = str(row['PRODUTO']).strip() if pd.notna(row['PRODUTO']) else f"Produto {codigo}"
            referencia = str(row['REFERÊNCIA']).strip() if pd.notna(row['REFERÊNCIA']) else ''
            fabricante = str(row['FABRICANTE']).strip() if pd.notna(row['FABRICANTE']) else 'PADRAO'
            preco = limpar_preco(row['PREÇO'])
            estoque = limpar_estoque(row['ESTOQUE'])
            
            # Limitar tamanhos
            descricao = descricao[:200]
            codigo_barras = codigo_barras[:13] if codigo_barras else ''
            
            # Selecionar categoria
            categoria = categorias_fabricante.get(fabricante, categoria_geral)
            
            # Criar ou atualizar produto
            produto, criado = Produto.objects.update_or_create(
                codigo=codigo,
                defaults={
                    'codigo_barras': codigo_barras,
                    'descricao': descricao,
                    'categoria': categoria,
                    'fornecedor': fornecedor_padrao,
                    'unidade': 'UN',
                    'preco_custo': preco * Decimal('0.7'),  # 70% do preço de venda
                    'preco_venda': preco,
                    'estoque_atual': max(0, estoque),  # Não permitir estoque negativo
                    'estoque_minimo': 5,
                    'estoque_maximo': 100,
                    'ativo': True,
                }
            )
            
            if criado:
                produtos_criados += 1
            else:
                produtos_atualizados += 1
            
            # Mostrar progresso a cada 100 produtos
            if (produtos_criados + produtos_atualizados) % 100 == 0:
                print(f"   ... {produtos_criados + produtos_atualizados} produtos processados")
        
        except Exception as e:
            produtos_erro += 1
            if produtos_erro <= 5:  # Mostrar apenas os primeiros 5 erros
                print(f"   ✗ Erro na linha {index}: {str(e)[:100]}")
    
    # Resumo
    print("\n" + "="*80)
    print("RESUMO DA IMPORTAÇÃO")
    print("="*80)
    print(f"✓ Produtos criados: {produtos_criados}")
    print(f"✓ Produtos atualizados: {produtos_atualizados}")
    print(f"✗ Produtos com erro: {produtos_erro}")
    print(f"\nTOTAL PROCESSADO: {produtos_criados + produtos_atualizados}")
    print("="*80)
    
    return produtos_criados, produtos_atualizados, produtos_erro


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        arquivo = sys.argv[1]
    else:
        # Caminho padrão
        arquivo = 'estoque.xls'
    
    if not os.path.exists(arquivo):
        print(f"❌ Arquivo não encontrado: {arquivo}")
        print(f"\nUso: python importar_estoque.py [caminho/para/estoque.xls]")
        sys.exit(1)
    
    try:
        criados, atualizados, erros = importar_estoque(arquivo)
        
        if criados + atualizados > 0:
            print("\n✅ IMPORTAÇÃO CONCLUÍDA COM SUCESSO!")
            print("\nAcesse o sistema em: http://localhost:8000/admin/estoque/produto/")
        else:
            print("\n⚠️  Nenhum produto foi importado. Verifique o arquivo.")
    
    except Exception as e:
        print(f"\n❌ ERRO DURANTE A IMPORTAÇÃO:")
        print(f"   {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
