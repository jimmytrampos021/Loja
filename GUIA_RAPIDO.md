# 🚀 Guia de Início Rápido - Sistema Autopeças

## Passos para começar a usar:

### 1. Criar um superusuário (administrador)
```bash
python manage.py createsuperuser
```
- Digite um nome de usuário (ex: admin)
- Digite um email (pode deixar em branco)
- Digite uma senha (ex: admin123)
- Confirme a senha

### 2. Popular o banco com dados de exemplo
```bash
python manage.py shell < populate_data.py
```

### 3. Iniciar o servidor
```bash
python manage.py runserver
```

### 4. Acessar o sistema
Abra no navegador: http://localhost:8000/admin

Faça login com o usuário e senha criados no passo 1.

## 📚 Como usar cada módulo:

### CLIENTES
1. Acesse "Clientes" no menu
2. Clique em "Adicionar Cliente"
3. Preencha os dados (tipo, nome, CPF/CNPJ, contatos, endereço)
4. Salve

Para adicionar um veículo:
1. Acesse "Veículos"
2. Clique em "Adicionar Veículo"
3. Selecione o cliente
4. Preencha dados do veículo (placa, marca, modelo, ano)
5. Salve

### ESTOQUE

**Categorias:**
1. Crie categorias primeiro (ex: Freios, Suspensão, Motor)

**Fornecedores:**
1. Cadastre fornecedores com CNPJ, contatos e endereço

**Produtos:**
1. Acesse "Produtos"
2. Clique em "Adicionar Produto"
3. Preencha:
   - Código único do produto
   - Descrição
   - Categoria e Fornecedor
   - Aplicação (marca/modelo do veículo) - opcional
   - Preços (custo e venda)
   - Estoque (atual, mínimo, máximo)
4. Salve (a margem é calculada automaticamente!)

**Movimentações:**
- Use para registrar entrada, saída ou ajustes de estoque

### VENDAS

**Nova Venda:**
1. Acesse "Vendas"
2. Clique em "Adicionar Venda"
3. Preencha:
   - Número da venda
   - Cliente
   - Veículo (opcional)
   - Status e forma de pagamento
   - Vendedor
4. Na seção "Itens de Venda", adicione produtos:
   - Clique no +
   - Selecione produto
   - Digite quantidade
   - Valor é preenchido automaticamente
   - Pode dar desconto
5. Salve

**Ordem de Serviço:**
1. Acesse "Ordens de Serviço"
2. Clique em "Adicionar Ordem de Serviço"
3. Preencha:
   - Número da OS
   - Cliente e Veículo
   - Status
   - Defeito reclamado
   - KM de entrada
   - Mecânico responsável
4. Na seção "Peças da OS", adicione peças usadas
5. Na seção "Serviços da OS", adicione serviços prestados
6. Os valores são calculados automaticamente
7. Salve

## 💡 Dicas:

1. **Busca rápida:** Use a barra de busca no topo de cada listagem

2. **Filtros:** Use os filtros na lateral direita para encontrar registros

3. **Ordenação:** Clique nos cabeçalhos das colunas para ordenar

4. **Edição rápida:** Clique no item para editar

5. **Exclusão:** Selecione itens e use "Deletar selecionados"

6. **Cálculos automáticos:**
   - Margem de lucro nos produtos
   - Total de vendas
   - Total de OS

## 📊 Relatórios básicos:

### Vendas por período:
1. Vá em "Vendas"
2. Use o filtro de data no topo
3. Use filtros de status e forma de pagamento

### Produtos com estoque baixo:
1. Vá em "Produtos"
2. Ordene por "Estoque atual"
3. Verifique os que estão abaixo do estoque mínimo

### Ordens em aberto:
1. Vá em "Ordens de Serviço"
2. Filtre por Status = "Aberta" ou "Em Andamento"

## 🔧 Manutenção:

### Backup do banco:
```bash
cp db.sqlite3 backup_$(date +%Y%m%d).sqlite3
```

### Ver logs:
Os logs aparecem no terminal onde o servidor está rodando

### Resetar senha de usuário:
```bash
python manage.py changepassword nome_usuario
```

## ❓ Problemas comuns:

**"Não consigo fazer login"**
- Verifique se criou o superusuário
- Use o comando: python manage.py createsuperuser

**"Produto não aparece na venda"**
- Verifique se o produto está marcado como "Ativo"

**"Erro ao salvar"**
- Verifique campos obrigatórios em vermelho
- CPF/CNPJ devem ser únicos

## 📞 Próximos passos:

1. Cadastre suas categorias reais
2. Cadastre seus fornecedores
3. Importe seus produtos
4. Cadastre seus clientes
5. Comece a registrar vendas!

---

**Bom trabalho! 🎉**
