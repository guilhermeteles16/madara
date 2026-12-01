# MADARA — Sistema de Gestão de Cantina Escolar

\<p align="center">
&#x20; \<img src="assets/logo.png" alt="MADARA Logo" width="180">
\</p>

\<p align="center">
&#x20; \<strong>Uma solução desktop para gerenciamento de cantinas escolares.\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" alt="Python">
&#x20; \<img src="[https://img.shields.io/badge/Interface-Tkinter-orange](https://img.shields.io/badge/Interface-Tkinter-orange)" alt="Tkinter">
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)" alt="SQLite">
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-green](https://img.shields.io/badge/License-MIT-green)" alt="MIT License">
\</p>

---

## Sobre o projeto

O **MADARA** é um sistema desktop desenvolvido em Python, voltado ao gerenciamento de cantinas escolares.

A aplicação foi projetada para centralizar as principais operações administrativas de uma cantina, oferecendo recursos para controle de estoque, gerenciamento de funcionários, registro de vendas e acompanhamento do histórico financeiro.

Com uma interface gráfica intuitiva e armazenamento local, o sistema busca proporcionar uma experiência simples, organizada e eficiente.

## Funcionalidades

### Dashboard

- Visualização da quantidade de produtos cadastrados.
- Indicador de funcionários registrados.
- Acompanhamento da quantidade de vendas realizadas.
- Visualização do total arrecadado.
- Alertas de produtos com estoque baixo ou zerado.

### Gestão de estoque

- Cadastro de produtos.
- Edição e exclusão de registros.
- Consulta e pesquisa de produtos.
- Controle de preços e quantidades.
- Adição de unidades ao estoque.
- Identificação visual de produtos com estoque baixo.

### Gestão de funcionários

- Cadastro de funcionários.
- Registro de nome, documento, telefone e cargo.
- Edição e exclusão de informações.
- Pesquisa de funcionários cadastrados.

### Operações da cantina

- Visualização dos produtos disponíveis.
- Adição de produtos ao carrinho.
- Controle de quantidades.
- Cálculo automático do valor total.
- Remoção de itens do carrinho.
- Cancelamento de vendas.
- Finalização e registro de vendas.
- Atualização automática do estoque após as vendas.

### Histórico de vendas

- Consulta das vendas realizadas.
- Identificação dos produtos vendidos.
- Visualização de quantidades e valores.
- Registro de data e horário.
- Acompanhamento do total arrecadado.

## Tecnologias utilizadas

| Tecnologia | Aplicação                                        |
| ---------- | ------------------------------------------------ |
| Python     | Desenvolvimento da aplicação e regras de negócio |
| Tkinter    | Construção da interface gráfica                  |
| SQLite     | Armazenamento e gerenciamento dos dados          |
| ttk        | Componentes visuais, tabelas e abas              |

O projeto utiliza bibliotecas nativas do Python, dispensando a instalação de dependências externas para seu funcionamento básico.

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

### Organização dos arquivos

- `main.py` — Inicialização da aplicação, dashboard e navegação entre telas.
- `banco.py` — Conexão SQLite, criação das tabelas e funções auxiliares.
- `cantina.py` — Operações de venda, carrinho e histórico.
- `estoque.py` — Cadastro e gerenciamento de produtos.
- `funcionarios.py` — Cadastro e gerenciamento de funcionários.
- `estilo.py` — Configurações visuais, cores e componentes da interface.
- `assets/` — Recursos gráficos utilizados pelo sistema.

## Banco de dados

O MADARA utiliza **SQLite** para armazenar os dados localmente.

O banco de dados é criado automaticamente na primeira execução da aplicação, sem necessidade de configuração manual.

São utilizadas três tabelas principais:

- `produtos` — Armazena nome, preço e quantidade dos produtos.
- `funcionarios` — Armazena informações dos funcionários.
- `vendas` — Registra produtos vendidos, quantidades, valores e datas.

O sistema também realiza validações para evitar informações inválidas e utiliza operações de banco de dados para manter os registros organizados.

## Como executar

### Requisitos

- Python 3 instalado.
- Sistema operacional com suporte ao Tkinter.

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar a pasta

```bash
cd MADARA
```

### 3. Executar o sistema

```bash
python main.py
```

Após a execução, a janela principal do MADARA será aberta.

## Identidade visual

A interface utiliza uma identidade visual baseada na própria logo do MADARA, com predominância de tons escuros, vermelho e branco.

O objetivo é manter uma aparência consistente, organizada e agradável durante a utilização do sistema.

## Objetivo acadêmico

O MADARA foi desenvolvido como projeto acadêmico, com o propósito de aplicar conhecimentos de desenvolvimento de software, programação em Python, interfaces gráficas e manipulação de bancos de dados.

O projeto também busca demonstrar como ferramentas simples podem ser utilizadas para desenvolver soluções práticas para necessidades do cotidiano.

## Licença

Este projeto está disponibilizado sob a licença [MIT](LICENSE).

---

\<p align="center">   \<strong>MADARA\</strong>\<br>   Sistema de Gestão de Cantina Escolar   \<br>\<br>   Desenvolvido com Python. \</p>
