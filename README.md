# MADARA — Sistema de Gestão de Cantina Escolar

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Tkinter](https://img.shields.io/badge/Interface-Tkinter-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)

**Uma solução desktop para gerenciamento de cantinas escolares.**

---

## Sobre o projeto

O **MADARA** é um sistema desktop desenvolvido em Python, voltado ao gerenciamento de cantinas escolares.

A aplicação centraliza as principais operações de uma cantina em um único ambiente, permitindo administrar produtos, controlar o estoque, gerenciar funcionários e registrar vendas.

O sistema possui interface gráfica desenvolvida com Tkinter e utiliza SQLite para armazenar as informações localmente.

## Funcionalidades

### Dashboard
- Visualização de produtos cadastrados.
- Quantidade de funcionários registrados.
- Total de vendas realizadas.
- Valor total arrecadado.
- Alertas de produtos com estoque baixo ou zerado.

### Controle de estoque
- Cadastro de produtos.
- Edição e exclusão de produtos.
- Pesquisa de produtos.
- Controle de preços e quantidades.
- Adição de unidades ao estoque.
- Identificação de produtos com estoque baixo.

### Funcionários
- Cadastro de funcionários.
- Registro de nome, documento, telefone e cargo.
- Edição de informações.
- Exclusão de registros.
- Pesquisa de funcionários.

### Cantina e vendas
- Listagem de produtos disponíveis.
- Adição de produtos ao carrinho.
- Controle de quantidades.
- Cálculo automático do valor da compra.
- Remoção de produtos do carrinho.
- Cancelamento de vendas.
- Finalização de vendas.
- Atualização automática do estoque após a venda.

### Histórico de vendas
- Consulta das vendas realizadas.
- Identificação dos produtos vendidos.
- Visualização de quantidades e valores.
- Registro de datas e horários.
- Acompanhamento do valor total arrecadado.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do projeto |
| Tkinter | Desenvolvimento da interface gráfica |
| SQLite | Gerenciamento do banco de dados |
| ttk | Componentes visuais e tabelas |

O projeto utiliza bibliotecas nativas do Python, não exigindo a instalação de pacotes externos adicionais.

## Estrutura do projeto

```text
MADARA/
│
├── assets/
│   └── logo.png
│
├── main.py
├── banco.py
├── cantina.py
├── estoque.py
├── funcionarios.py
├── estilo.py
│
├── LICENSE
└── README.md
```

## Banco de dados

O MADARA utiliza SQLite para armazenar os dados da aplicação.

O banco de dados é criado automaticamente na primeira execução, com o arquivo `madara.db`.

São utilizadas três tabelas principais:

- **produtos:** informações dos produtos, preços e quantidades.
- **funcionarios:** informações dos funcionários cadastrados.
- **vendas:** registros de produtos vendidos, quantidades, valores e datas.

## Como executar

### Pré-requisitos

- Python 3 instalado.
- Tkinter disponível na instalação do Python.

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta do projeto

```bash
cd madara
```

### 3. Execute a aplicação

```bash
python main.py
```

O sistema será iniciado e o banco de dados será criado automaticamente, caso ainda não exista.

## Identidade visual

O projeto possui uma interface personalizada baseada na identidade visual da logo MADARA.

A aplicação utiliza predominantemente tons de vermelho, vinho, preto e branco, proporcionando uma aparência consistente entre suas telas.

## Objetivo acadêmico

O MADARA foi desenvolvido com finalidade acadêmica, buscando aplicar conhecimentos de programação, desenvolvimento de interfaces gráficas, manipulação de dados e organização de sistemas.

O projeto demonstra a utilização de Python e SQLite na construção de uma aplicação desktop voltada a uma necessidade real: o gerenciamento de uma cantina escolar.

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).

---

**MADARA — Sistema de Gestão de Cantina Escolar.**

Desenvolvido com Python.
