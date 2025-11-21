# Sistema de Gestão para Autopeças

Sistema completo de gestão para autopeças desenvolvido em Python com Django, inspirado no GDoor.

## 🚀 Funcionalidades Principais

### 1. Gestão de Clientes
- Cadastro de clientes (Pessoa Física e Jurídica)
- Controle de veículos por cliente
- Histórico completo de compras
- Limite de crédito
- Dados completos: endereço, contatos, documentos

### 2. Controle de Estoque
- Cadastro de produtos com código e código de barras
- Categorização de produtos
- Controle de fornecedores
- Gestão de estoque (mínimo, máximo, atual)
- Localização física dos produtos
- Aplicação por veículo (marca, modelo, ano)
- Cálculo automático de margem de lucro
- Movimentações de estoque (entrada, saída, ajuste, devolução)

### 3. Vendas
- Emissão de vendas
- Múltiplas formas de pagamento
- Descontos por item e total
- Vinculação com cliente e veículo
- Controle de status (Aberta, Finalizada, Cancelada)

### 4. Ordens de Serviço
- Controle completo de OS
- Registro de defeitos reclamados e constatados
- Controle de peças e serviços
- Acompanhamento de status
- Controle de prazos
- Valores separados (peças e serviços)
- Vinculação com veículo e mecânico

## 📋 Requisitos

- Python 3.8+
- Django 5.2+
- SQLite (padrão) ou PostgreSQL/MySQL

## 🔧 Instalação

### 1. Clone ou extraia o projeto

```bash
cd autopecas_system
```

### 2. Instale as dependências

```bash
pip install django --break-system-packages
```

### 3. Execute as migrações (já aplicadas)

```bash
python manage.py migrate
```

### 4. Crie um superusuário para acessar o admin

```bash
python manage.py createsuperuser
```

### 5. Inicie o servidor

```bash
python manage.py runserver
```

### 6. Acesse o sistema

- Interface administrativa: http://localhost:8000/admin
- Login com o superusuário criado

## 📦 Estrutura do Projeto

```
autopecas_system/
├── clientes/           # App de gestão de clientes
│   ├── models.py      # Cliente, Veiculo
│   └── admin.py       # Interface administrativa
├── estoque/           # App de gestão de estoque
│   ├── models.py      # Produto, Categoria, Fornecedor, MovimentacaoEstoque
│   └── admin.py       # Interface administrativa
├── vendas/            # App de vendas e serviços
│   ├── models.py      # Venda, ItemVenda, OrdemServico, PecaOS, ServicoOS
│   └── admin.py       # Interface administrativa
└── core/              # App principal (configurações futuras)
```

## 💾 Modelos de Dados

### Cliente
- Tipo (PF/PJ), Nome, CPF/CNPJ
- Contatos (telefone, celular, email)
- Endereço completo
- Limite de crédito
- Status (ativo/inativo)

### Veículo
- Placa, Marca, Modelo
- Ano fabricação/modelo
- Cor, Chassi, Renavam
- KM atual
- Vinculado ao cliente

### Produto
- Código único e código de barras
- Descrição e categoria
- Fornecedor
- Aplicação (marca/modelo/ano do veículo)
- Preços (custo e venda)
- Margem de lucro (calculada automaticamente)
- Controle de estoque (atual, mínimo, máximo)
- Localização física

### Venda
- Número único
- Cliente e veículo (opcional)
- Status e forma de pagamento
- Itens da venda
- Valores (subtotal, desconto, total)
- Vendedor responsável

### Ordem de Serviço
- Número único
- Cliente e veículo
- Status do serviço
- Defeitos (reclamado e constatado)
- Serviços executados
- Peças utilizadas
- Serviços prestados
- Valores separados
- Controle de prazos
- Mecânico responsável

## 🎯 Próximos Passos

### Interface Web Personalizada
1. Dashboard com indicadores
2. Tela de PDV (Ponto de Venda)
3. Relatórios gerenciais
4. Gráficos de vendas e estoque

### Funcionalidades Adicionais
1. Sistema de login e permissões
2. Impressão de notas e OS
3. Integração com nota fiscal eletrônica
4. Contas a pagar e receber
5. Fluxo de caixa
6. Relatórios fiscais
7. Backup automático
8. API REST para integração com outros sistemas

## 🛠️ Customização

### Adicionar novos campos

Edite os arquivos `models.py` dos respectivos apps e execute:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Personalizar interface administrativa

Edite os arquivos `admin.py` para modificar:
- Campos exibidos nas listagens
- Filtros disponíveis
- Campos de busca
- Formulários de edição

## 📊 Relatórios Disponíveis

Através do Django Admin você pode:
- Filtrar vendas por período, cliente, status
- Filtrar produtos por categoria, fornecedor
- Visualizar movimentações de estoque
- Acompanhar ordens de serviço

## 🔐 Segurança

- Senhas criptografadas
- Proteção CSRF ativada
- Sessões seguras
- Controle de acesso por usuário

## 📝 Licença

Este é um projeto de exemplo para fins educacionais.

## 🤝 Contribuindo

Para melhorar o sistema:
1. Adicione novas funcionalidades
2. Melhore a interface
3. Crie relatórios personalizados
4. Implemente testes automatizados

## 📧 Suporte

Para dúvidas ou sugestões, consulte a documentação do Django:
https://docs.djangoproject.com/

---

**Desenvolvido com Django 5.2**
