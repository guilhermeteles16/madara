# banco.py
# Cuida do banco de dados SQLite: conexão, criação das tabelas
# e algumas funções pequenas que os outros arquivos reutilizam.

import sqlite3
import os
import math

# Pasta onde estão os arquivos do projeto (assim o programa funciona
# mesmo se for aberto de outro lugar).
PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(PASTA_PROJETO, "madara.db")
CAMINHO_LOGO = os.path.join(PASTA_PROJETO, "assets", "logo.png")

# Produtos com essa quantidade (ou menos) são considerados "estoque baixo".
ESTOQUE_BAIXO = 5


# ---------------------------------------------------------------
# CONEXÃO E TABELAS
# ---------------------------------------------------------------

def conectar():
    """Abre a conexão com o arquivo madara.db (se não existir, o SQLite cria)."""
    return sqlite3.connect(CAMINHO_BANCO)


def criar_tabelas():
    """Cria as 3 tabelas, caso ainda não existam. Roda toda vez que o sistema abre."""
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            nome       TEXT    NOT NULL,
            preco      REAL    NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS funcionarios (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            nome      TEXT NOT NULL,
            documento TEXT,
            telefone  TEXT NOT NULL,
            cargo     TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id  INTEGER NOT NULL,
            quantidade  INTEGER NOT NULL,
            valor_total REAL    NOT NULL,
            data        TEXT    NOT NULL
        )
    """)

    conexao.commit()   # grava as alterações no arquivo
    conexao.close()


def consultar(sql, parametros=()):
    """Executa um SELECT e devolve a lista de linhas encontradas."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(sql, parametros)
    linhas = cursor.fetchall()
    conexao.close()
    return linhas


def executar(sql, parametros=()):
    """Executa INSERT, UPDATE ou DELETE e salva a alteração no banco."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(sql, parametros)
    conexao.commit()
    conexao.close()


# ---------------------------------------------------------------
# FUNÇÕES AUXILIARES (validação e formatação)
# ---------------------------------------------------------------

def ler_preco(texto):
    """Converte o texto digitado em preço. Aceita vírgula (4,50).
    Devolve None se o valor for inválido ou negativo."""
    texto = texto.strip().replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        return None
    if not math.isfinite(valor) or valor < 0:
        return None
    return round(valor, 2)


def ler_inteiro(texto):
    """Converte o texto em número inteiro.
    Devolve None se não for número inteiro ou se for negativo."""
    try:
        numero = int(texto.strip())
    except ValueError:
        return None
    if numero < 0:
        return None
    return numero


def formatar_dinheiro(valor):
    """Transforma 1234.5 em 'R$ 1.234,50'."""
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "#").replace(".", ",").replace("#", ".")
    return "R$ " + texto
