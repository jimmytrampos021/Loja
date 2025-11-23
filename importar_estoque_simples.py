"""
Script para importar estoque do Excel para o Django (SEM PANDAS)
Execute: python importar_estoque_simples.py estoque.xls
"""
import os
import sys
import django
import xlrd
from decimal import Decimal

# Configurar Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'autopecas_system.settings')
django.setup()

from estoque.models import Categoria, Fornecedor, Produto

def limpar_preco(preco_str):
    """Converte string de preço brasileiro para Decimal"""
    if not preco_str or str(preco_str).strip() == '':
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
    if not estoque_str or str(estoque_str).strip() == '':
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
    
    # Abrir Excel
    print("\n1. Lendo arquivo Excel...")
    try:
        workbook = xlrd.open_workbook(arquivo_excel)
        sheet = workbook.sheet_by_index(0)
    except Exception as e:
        print(f"❌ Erro ao abrir arquivo: {e}")
        return 0, 0, 0
    
    print(f"   ✓ Planilha aberta: {sheet.nrows} linhas")
    
    # Encontrar linha de cabeçalho (linha 15)
    header_row = 15
    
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
    
    # Mapear colunas (baseado na estrutura encontrada)
    # INT=1, CÓDIGO=2, BARRAS=3, REFERÊNCIA=5, PRODUTO=7, FABRICANTE=12, PREÇO=14, ESTOQUE=20
    COL_INT = 1
    COL_CODIGO = 2
    COL_BARRAS = 3
    COL_REFERENCIA = 5
    COL_PRODUTO = 7
    COL_FABRICANTE = 12
    COL_PRECO = 14
    COL_ESTOQUE = 20
    
    # Criar categorias por fabricante
    print("\n3. Analisando fabricantes...")
    fabricantes_unicos = set()
    for row_idx in range(header_row + 2, sheet.nrows, 2):  # Pular linhas em branco
        try:
            if row_idx >= sheet.nrows:
                break
            
            fabricante = sheet.cell_value(row_idx, COL_FABRICANTE)
            if fabricante and str(fabricante).strip() and fabricante != 'PADRAO':
                fabricantes_unicos.add(str(fabricante).strip())
            
            if len(fabricantes_unicos) >= 10:  # Limitar a 10
                break
        except:
            continue
    
    categorias_fabricante = {}
    for fabricante in list(fabricantes_unicos)[:10]:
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
    
    for row_idx in range(header_row + 2, sheet.nrows, 2):  # Pular linhas em branco (padrão do arquivo)
        try:
            if row_idx >= sheet.nrows:
                break
            
            # Verificar se a linha tem dados (INT não vazio)
            try:
                int_value = sheet.cell_value(row_idx, COL_INT)
                if not int_value or str(int_value).strip() == '':
                    continue
            except:
                continue
            
            # Extrair dados
            try:
                codigo = str(sheet.cell_value(row_idx, COL_CODIGO)).strip()
            except:
                codigo = f"IMP{row_idx}"
            
            try:
                codigo_barras = str(sheet.cell_value(row_idx, COL_BARRAS)).strip()
                if codigo_barras == '':
                    codigo_barras = ''
            except:
                codigo_barras = ''
            
            try:
                descricao = str(sheet.cell_value(row_idx, COL_PRODUTO)).strip()
                if not descricao or descricao == '':
                    descricao = f"Produto {codigo}"
            except:
                descricao = f"Produto {codigo}"
            
            try:
                fabricante = str(sheet.cell_value(row_idx, COL_FABRICANTE)).strip()
            except:
                fabricante = 'PADRAO'
            
            try:
                preco = limpar_preco(sheet.cell_value(row_idx, COL_PRECO))
            except:
                preco = Decimal('0.00')
            
            try:
                estoque = limpar_estoque(sheet.cell_value(row_idx, COL_ESTOQUE))
            except:
                estoque = 0
            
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
                    'preco_venda': preco if preco > 0 else Decimal('10.00'),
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
            total_processado = produtos_criados + produtos_atualizados
            if total_processado % 100 == 0:
                print(f"   ... {total_processado} produtos processados")
        
        except Exception as e:
            produtos_erro += 1
            if produtos_erro <= 5:  # Mostrar apenas os primeiros 5 erros
                print(f"   ✗ Erro na linha {row_idx}: {str(e)[:100]}")
    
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
        print(f"\nUso: python importar_estoque_simples.py [caminho/para/estoque.xls]")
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
