# cantina.py
# Tela e funções da CANTINA: vender produtos, cadastrar produto novo
# e ver o histórico de vendas.

import sqlite3
import tkinter as tk
from tkinter import ttk
from datetime import datetime

import banco
import estilo
from estoque import cadastrar_produto   # reaproveita a função do estoque


# ---------------------------------------------------------------
# FUNÇÕES DE VENDA (não mexem em tela, só em dados)
#
# O "carrinho" é uma lista simples. Cada item do carrinho é uma lista:
#   [id_do_produto, nome, preco, quantidade]
# ---------------------------------------------------------------

def adicionar_ao_carrinho(carrinho, id_produto, quantidade_texto):
    """Coloca um produto no carrinho, se houver estoque suficiente.
    Devolve (True/False, mensagem)."""
    quantidade = banco.ler_inteiro(quantidade_texto)
    if quantidade is None or quantidade == 0:
        return False, "Digite uma quantidade inteira maior que zero."

    produto = banco.consultar("SELECT id, nome, preco, quantidade FROM produtos WHERE id = ?",
                              (id_produto,))
    if not produto:
        return False, "Produto não encontrado."
    id_produto, nome, preco, estoque = produto[0]

    # Se o produto já está no carrinho, soma com o que já foi escolhido
    item_existente = None
    for item in carrinho:
        if item[0] == id_produto:
            item_existente = item
    ja_no_carrinho = item_existente[3] if item_existente else 0

    if quantidade + ja_no_carrinho > estoque:
        disponivel = estoque - ja_no_carrinho
        return False, f"Estoque insuficiente! Ainda há {disponivel} unidade(s) disponível(is) de {nome}."

    if item_existente:
        item_existente[3] = item_existente[3] + quantidade
    else:
        carrinho.append([id_produto, nome, preco, quantidade])
    return True, "Produto adicionado ao carrinho."


def calcular_total(carrinho):
    """Soma o valor de todos os itens do carrinho."""
    total = 0
    for item in carrinho:
        total = total + item[2] * item[3]
    return round(total, 2)


def registrar_venda(carrinho):
    """Grava a venda no banco e diminui o estoque.
    Cada item do carrinho vira uma linha na tabela vendas."""
    if len(carrinho) == 0:
        return False, "O carrinho está vazio."

    conexao = banco.conectar()
    cursor = conexao.cursor()
    data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    try:
        # 1) Confere o estoque de TODOS os itens antes de gravar qualquer coisa
        for item in carrinho:
            cursor.execute("SELECT quantidade FROM produtos WHERE id = ?", (item[0],))
            linha = cursor.fetchone()
            if linha is None or linha[0] < item[3]:
                conexao.close()
                return False, f"Estoque insuficiente para {item[1]}. Venda cancelada."

        # 2) Grava a venda e atualiza o estoque de cada item
        for item in carrinho:
            id_produto, nome, preco, quantidade = item
            valor_total = round(preco * quantidade, 2)
            cursor.execute(
                "INSERT INTO vendas (produto_id, quantidade, valor_total, data) VALUES (?, ?, ?, ?)",
                (id_produto, quantidade, valor_total, data))
            cursor.execute("UPDATE produtos SET quantidade = quantidade - ? WHERE id = ?",
                           (quantidade, id_produto))

        conexao.commit()   # só aqui tudo é salvo de verdade
    except sqlite3.Error as erro:
        conexao.rollback()  # se deu erro, desfaz tudo
        conexao.close()
        return False, f"Erro ao registrar a venda: {erro}"

    conexao.close()
    return True, f"Venda registrada! Total: {banco.formatar_dinheiro(calcular_total(carrinho))}"


# ---------------------------------------------------------------
# TELA DA CANTINA (com 3 abas: Vender, Novo produto, Histórico)
# ---------------------------------------------------------------

class TelaCantina(tk.Frame):

    def __init__(self, pai):
        super().__init__(pai, bg=estilo.COR_FUNDO)
        self.carrinho = []     # itens da venda em andamento

        estilo.titulo_tela(self, "Cantina", "Venda produtos e acompanhe o histórico")

        self.abas = ttk.Notebook(self)
        self.abas.pack(fill="both", expand=True, padx=25, pady=(5, 20))

        self.aba_vender = tk.Frame(self.abas, bg=estilo.COR_FUNDO, pady=10)
        self.aba_novo = tk.Frame(self.abas, bg=estilo.COR_FUNDO, pady=10)
        self.aba_historico = tk.Frame(self.abas, bg=estilo.COR_FUNDO, pady=10)
        self.abas.add(self.aba_vender, text="Vender")
        self.abas.add(self.aba_novo, text="Novo produto")
        self.abas.add(self.aba_historico, text="Histórico de vendas")

        self.montar_aba_vender()
        self.montar_aba_novo()
        self.montar_aba_historico()

        self.carregar_produtos()
        self.carregar_historico()
        # Ao trocar de aba, atualiza as tabelas
        self.abas.bind("<<NotebookTabChanged>>", self.ao_trocar_aba)

    # ---------- Aba VENDER ----------

    def montar_aba_vender(self):
        # Lado esquerdo: produtos disponíveis
        esquerda = tk.Frame(self.aba_vender, bg=estilo.COR_PAINEL, padx=12, pady=12)
        esquerda.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(esquerda, text="Produtos disponíveis", bg=estilo.COR_PAINEL,
                 fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO).pack(anchor="w")
        quadro, self.tabela_produtos = estilo.criar_tabela(
            esquerda, ("ID", "Produto", "Preço", "Estoque"), (40, 140, 80, 65))
        quadro.pack(fill="both", expand=True, pady=8)

        linha = tk.Frame(esquerda, bg=estilo.COR_PAINEL)
        linha.pack(fill="x")
        tk.Label(linha, text="Quantidade:", bg=estilo.COR_PAINEL, fg=estilo.COR_CINZA,
                 font=estilo.FONTE).pack(side="left")
        self.campo_quantidade = estilo.criar_entrada(linha, largura=6)
        self.campo_quantidade.pack(side="left", padx=8, ipady=4)
        self.campo_quantidade.insert(0, "1")
        estilo.criar_botao(linha, "Adicionar ao carrinho", self.adicionar_item).pack(side="right")

        # Lado direito: carrinho
        direita = tk.Frame(self.aba_vender, bg=estilo.COR_PAINEL, padx=12, pady=12)
        direita.pack(side="left", fill="both", expand=True, padx=(8, 0))

        tk.Label(direita, text="Carrinho da venda", bg=estilo.COR_PAINEL,
                 fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO).pack(anchor="w")
        quadro, self.tabela_carrinho = estilo.criar_tabela(
            direita, ("Produto", "Qtd", "Preço", "Subtotal"), (130, 45, 80, 90))
        quadro.pack(fill="both", expand=True, pady=8)

        self.rotulo_total = tk.Label(direita, text="Total: R$ 0,00", bg=estilo.COR_PAINEL,
                                     fg=estilo.COR_BRANCO, font=("Segoe UI", 18, "bold"))
        self.rotulo_total.pack(anchor="e", pady=(0, 8))

        botoes = tk.Frame(direita, bg=estilo.COR_PAINEL)
        botoes.pack(fill="x")
        estilo.criar_botao(botoes, "Finalizar venda", self.finalizar_venda).pack(
            side="left", expand=True, fill="x", padx=(0, 4))
        estilo.criar_botao(botoes, "Remover item", self.remover_item, estilo.COR_VINHO).pack(
            side="left", expand=True, fill="x", padx=4)
        estilo.criar_botao(botoes, "Cancelar", self.cancelar_venda, estilo.COR_CAMPO).pack(
            side="left", expand=True, fill="x", padx=(4, 0))

    def carregar_produtos(self):
        """Mostra só os produtos que ainda têm estoque."""
        estilo.limpar_tabela(self.tabela_produtos)
        produtos = banco.consultar(
            "SELECT id, nome, preco, quantidade FROM produtos WHERE quantidade > 0 ORDER BY nome")
        for id_produto, nome, preco, quantidade in produtos:
            tag = "baixo" if quantidade <= banco.ESTOQUE_BAIXO else "normal"
            self.tabela_produtos.insert("", "end", iid=str(id_produto), tags=(tag,),
                                        values=(id_produto, nome, banco.formatar_dinheiro(preco),
                                                quantidade))

    def atualizar_carrinho(self):
        """Mostra os itens do carrinho e o total."""
        estilo.limpar_tabela(self.tabela_carrinho)
        for id_produto, nome, preco, quantidade in self.carrinho:
            self.tabela_carrinho.insert(
                "", "end", iid=str(id_produto),
                values=(nome, quantidade, banco.formatar_dinheiro(preco),
                        banco.formatar_dinheiro(preco * quantidade)))
        self.rotulo_total.config(text="Total: " + banco.formatar_dinheiro(calcular_total(self.carrinho)))

    def adicionar_item(self):
        selecionado = self.tabela_produtos.selection()
        if not selecionado:
            estilo.mostrar_mensagem(False, "Clique em um produto da lista para vendê-lo.")
            return
        ok, mensagem = adicionar_ao_carrinho(self.carrinho, int(selecionado[0]),
                                             self.campo_quantidade.get())
        if ok:
            self.atualizar_carrinho()
            estilo.preencher_campo(self.campo_quantidade, "1")
        else:
            estilo.mostrar_mensagem(False, mensagem)

    def remover_item(self):
        selecionado = self.tabela_carrinho.selection()
        if not selecionado:
            estilo.mostrar_mensagem(False, "Clique em um item do carrinho para removê-lo.")
            return
        id_produto = int(selecionado[0])
        self.carrinho = [item for item in self.carrinho if item[0] != id_produto]
        self.atualizar_carrinho()

    def cancelar_venda(self):
        self.carrinho = []
        self.atualizar_carrinho()

    def finalizar_venda(self):
        ok, mensagem = registrar_venda(self.carrinho)
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            self.carrinho = []
            self.atualizar_carrinho()
            self.carregar_produtos()     # estoque mudou
            self.carregar_historico()    # nova venda no histórico

    # ---------- Aba NOVO PRODUTO ----------

    def montar_aba_novo(self):
        formulario = tk.Frame(self.aba_novo, bg=estilo.COR_PAINEL, padx=25, pady=20)
        formulario.pack(anchor="nw")

        tk.Label(formulario, text="Registrar novo produto", bg=estilo.COR_PAINEL,
                 fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO).pack(anchor="w")
        self.campo_nome = estilo.criar_campo(formulario, "Nome do produto")
        self.campo_preco = estilo.criar_campo(formulario, "Preço (R$)")
        self.campo_estoque = estilo.criar_campo(formulario, "Quantidade disponível")
        estilo.criar_botao(formulario, "Salvar produto", self.salvar_produto).pack(
            fill="x", pady=(18, 0))

    def salvar_produto(self):
        ok, mensagem = cadastrar_produto(self.campo_nome.get(), self.campo_preco.get(),
                                         self.campo_estoque.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            for campo in (self.campo_nome, self.campo_preco, self.campo_estoque):
                campo.delete(0, "end")
            self.carregar_produtos()

    # ---------- Aba HISTÓRICO ----------

    def montar_aba_historico(self):
        quadro_externo = tk.Frame(self.aba_historico, bg=estilo.COR_PAINEL, padx=12, pady=12)
        quadro_externo.pack(fill="both", expand=True)

        self.rotulo_resumo = tk.Label(quadro_externo, text="", bg=estilo.COR_PAINEL,
                                      fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO)
        self.rotulo_resumo.pack(anchor="w")

        quadro, self.tabela_historico = estilo.criar_tabela(
            quadro_externo, ("ID", "Data", "Produto", "Qtd", "Total"), (50, 150, 220, 60, 110))
        quadro.pack(fill="both", expand=True, pady=(8, 0))

    def carregar_historico(self):
        """Lê as vendas do banco (mais recentes primeiro)."""
        estilo.limpar_tabela(self.tabela_historico)
        # LEFT JOIN: junta a venda com o nome do produto
        vendas = banco.consultar("""
            SELECT vendas.id, vendas.data, produtos.nome, vendas.quantidade, vendas.valor_total
            FROM vendas LEFT JOIN produtos ON vendas.produto_id = produtos.id
            ORDER BY vendas.id DESC
        """)
        soma = 0
        for id_venda, data, nome, quantidade, valor_total in vendas:
            if nome is None:
                nome = "(produto excluído)"
            soma = soma + valor_total
            self.tabela_historico.insert("", "end", values=(
                id_venda, data, nome, quantidade, banco.formatar_dinheiro(valor_total)))
        self.rotulo_resumo.config(
            text=f"{len(vendas)} venda(s) registrada(s)  |  Total arrecadado: {banco.formatar_dinheiro(soma)}")

    def ao_trocar_aba(self, evento):
        self.carregar_produtos()
        self.carregar_historico()
