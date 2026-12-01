# estoque.py
# Tela e funções do ESTOQUE: cadastrar, editar, excluir, consultar produtos
# e adicionar unidades ao estoque.

import tkinter as tk
from tkinter import messagebox

import banco
import estilo


# ---------------------------------------------------------------
# FUNÇÕES DO BANCO (não mexem em tela, só em dados)
# Todas devolvem (True/False, mensagem) para a tela mostrar ao usuário.
# ---------------------------------------------------------------

def validar_produto(nome, preco_texto, quantidade_texto, id_produto=0):
    """Confere os dados do produto. Devolve (erro, nome, preco, quantidade).
    Se tudo estiver certo, 'erro' vem como None."""
    nome = nome.strip()
    if nome == "":
        return "Digite o nome do produto.", None, None, None

    preco = banco.ler_preco(preco_texto)
    if preco is None:
        return "Preço inválido. Digite um número igual ou maior que zero (ex: 4,50).", None, None, None

    quantidade = banco.ler_inteiro(quantidade_texto)
    if quantidade is None:
        return "Quantidade inválida. Digite um número inteiro igual ou maior que zero.", None, None, None

    # Não deixa cadastrar dois produtos com o mesmo nome
    for outro_id, outro_nome in banco.consultar("SELECT id, nome FROM produtos"):
        if outro_nome.lower() == nome.lower() and outro_id != id_produto:
            return "Já existe um produto com esse nome.", None, None, None

    return None, nome, preco, quantidade


def cadastrar_produto(nome, preco_texto, quantidade_texto):
    """Salva um produto novo no banco (INSERT)."""
    erro, nome, preco, quantidade = validar_produto(nome, preco_texto, quantidade_texto)
    if erro:
        return False, erro
    banco.executar("INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
                   (nome, preco, quantidade))
    return True, "Produto cadastrado com sucesso!"


def editar_produto(id_produto, nome, preco_texto, quantidade_texto):
    """Altera os dados de um produto que já existe (UPDATE)."""
    erro, nome, preco, quantidade = validar_produto(nome, preco_texto, quantidade_texto, id_produto)
    if erro:
        return False, erro
    banco.executar("UPDATE produtos SET nome = ?, preco = ?, quantidade = ? WHERE id = ?",
                   (nome, preco, quantidade, id_produto))
    return True, "Produto atualizado com sucesso!"


def excluir_produto(id_produto):
    """Apaga um produto (DELETE)."""
    banco.executar("DELETE FROM produtos WHERE id = ?", (id_produto,))
    return True, "Produto excluído com sucesso!"


def adicionar_estoque(id_produto, quantidade_texto):
    """Soma unidades ao estoque de um produto (UPDATE)."""
    quantidade = banco.ler_inteiro(quantidade_texto)
    if quantidade is None or quantidade == 0:
        return False, "Digite uma quantidade inteira maior que zero."
    banco.executar("UPDATE produtos SET quantidade = quantidade + ? WHERE id = ?",
                   (quantidade, id_produto))
    return True, f"{quantidade} unidade(s) adicionada(s) ao estoque!"


def buscar_produtos(texto=""):
    """Lista os produtos cujo nome contém o texto (SELECT). Texto vazio = todos."""
    return banco.consultar(
        "SELECT id, nome, preco, quantidade FROM produtos WHERE nome LIKE ? ORDER BY nome",
        ("%" + texto + "%",))


# ---------------------------------------------------------------
# TELA DO ESTOQUE
# ---------------------------------------------------------------

class TelaEstoque(tk.Frame):

    def __init__(self, pai):
        super().__init__(pai, bg=estilo.COR_FUNDO)
        self.id_selecionado = None     # id do produto clicado na tabela
        self.montar_tela()
        self.carregar_tabela()

    def montar_tela(self):
        estilo.titulo_tela(self, "Estoque", "Cadastre, edite e controle os produtos da cantina")

        corpo = tk.Frame(self, bg=estilo.COR_FUNDO)
        corpo.pack(fill="both", expand=True, padx=25, pady=(5, 20))

        # ----- Lado esquerdo: formulário -----
        formulario = tk.Frame(corpo, bg=estilo.COR_PAINEL, padx=18, pady=14)
        formulario.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(formulario, text="Dados do produto", bg=estilo.COR_PAINEL,
                 fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO).pack(anchor="w")
        self.campo_nome = estilo.criar_campo(formulario, "Nome")
        self.campo_preco = estilo.criar_campo(formulario, "Preço (R$)")
        self.campo_quantidade = estilo.criar_campo(formulario, "Quantidade em estoque")

        linha1 = tk.Frame(formulario, bg=estilo.COR_PAINEL)
        linha1.pack(fill="x", pady=(16, 0))
        estilo.criar_botao(linha1, "Cadastrar", self.cadastrar).pack(
            side="left", expand=True, fill="x", padx=(0, 4))
        estilo.criar_botao(linha1, "Salvar edição", self.salvar_edicao, estilo.COR_VINHO).pack(
            side="left", expand=True, fill="x", padx=(4, 0))

        linha2 = tk.Frame(formulario, bg=estilo.COR_PAINEL)
        linha2.pack(fill="x", pady=(8, 0))
        estilo.criar_botao(linha2, "Excluir", self.excluir, estilo.COR_CAMPO).pack(
            side="left", expand=True, fill="x", padx=(0, 4))
        estilo.criar_botao(linha2, "Limpar", self.limpar_formulario, estilo.COR_CAMPO).pack(
            side="left", expand=True, fill="x", padx=(4, 0))

        # Parte de "adicionar ao estoque"
        tk.Frame(formulario, bg=estilo.COR_VINHO, height=1).pack(fill="x", pady=(18, 4))
        self.campo_adicionar = estilo.criar_campo(formulario, "Adicionar ao estoque (unidades)")
        estilo.criar_botao(formulario, "+ Adicionar ao estoque", self.adicionar).pack(
            fill="x", pady=(10, 0))

        # ----- Lado direito: busca e tabela -----
        direita = tk.Frame(corpo, bg=estilo.COR_PAINEL, padx=12, pady=12)
        direita.pack(side="left", fill="both", expand=True)

        topo = tk.Frame(direita, bg=estilo.COR_PAINEL)
        topo.pack(fill="x")
        tk.Label(topo, text="Buscar:", bg=estilo.COR_PAINEL, fg=estilo.COR_CINZA,
                 font=estilo.FONTE).pack(side="left")
        self.campo_busca = estilo.criar_entrada(topo)
        self.campo_busca.pack(side="left", fill="x", expand=True, padx=8, ipady=4)
        # Cada letra digitada atualiza a tabela
        self.campo_busca.bind("<KeyRelease>", lambda evento: self.carregar_tabela())

        quadro, self.tabela = estilo.criar_tabela(
            direita, ("ID", "Nome", "Preço", "Quantidade", "Situação"), (45, 190, 90, 90, 110))
        quadro.pack(fill="both", expand=True, pady=8)
        self.tabela.bind("<<TreeviewSelect>>", self.ao_selecionar)

        tk.Label(direita, text=f"Produtos com {banco.ESTOQUE_BAIXO} unidades ou menos aparecem em vermelho.",
                 bg=estilo.COR_PAINEL, fg=estilo.COR_CINZA, font=estilo.FONTE_PEQUENA).pack(anchor="w")

    # ----- Funções da tela -----

    def carregar_tabela(self, selecionar_id=None):
        """Lê os produtos do banco e mostra na tabela."""
        estilo.limpar_tabela(self.tabela)
        produtos = buscar_produtos(self.campo_busca.get().strip())
        for id_produto, nome, preco, quantidade in produtos:
            situacao = "OK"
            tag = "normal"
            if quantidade == 0:
                situacao, tag = "Sem estoque", "baixo"
            elif quantidade <= banco.ESTOQUE_BAIXO:
                situacao, tag = "Estoque baixo", "baixo"
            # iid = id do produto, assim sabemos qual linha foi clicada
            self.tabela.insert("", "end", iid=str(id_produto), tags=(tag,),
                               values=(id_produto, nome, banco.formatar_dinheiro(preco),
                                       quantidade, situacao))
        if selecionar_id is not None and self.tabela.exists(str(selecionar_id)):
            self.tabela.selection_set(str(selecionar_id))

    def ao_selecionar(self, evento):
        """Quando clica numa linha, joga os dados do produto no formulário."""
        selecionado = self.tabela.selection()
        if not selecionado:
            return
        id_produto = int(selecionado[0])
        produto = banco.consultar("SELECT nome, preco, quantidade FROM produtos WHERE id = ?",
                                  (id_produto,))
        if not produto:
            return
        nome, preco, quantidade = produto[0]
        self.id_selecionado = id_produto
        estilo.preencher_campo(self.campo_nome, nome)
        estilo.preencher_campo(self.campo_preco, f"{preco:.2f}".replace(".", ","))
        estilo.preencher_campo(self.campo_quantidade, str(quantidade))

    def limpar_formulario(self):
        self.id_selecionado = None
        for campo in (self.campo_nome, self.campo_preco, self.campo_quantidade, self.campo_adicionar):
            campo.delete(0, "end")
        if self.tabela.selection():
            self.tabela.selection_remove(*self.tabela.selection())

    def cadastrar(self):
        ok, mensagem = cadastrar_produto(self.campo_nome.get(), self.campo_preco.get(),
                                         self.campo_quantidade.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            self.limpar_formulario()
            self.carregar_tabela()

    def salvar_edicao(self):
        if self.id_selecionado is None:
            estilo.mostrar_mensagem(False, "Clique em um produto da tabela para editar.")
            return
        ok, mensagem = editar_produto(self.id_selecionado, self.campo_nome.get(),
                                      self.campo_preco.get(), self.campo_quantidade.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            self.limpar_formulario()
            self.carregar_tabela()

    def excluir(self):
        if self.id_selecionado is None:
            estilo.mostrar_mensagem(False, "Clique em um produto da tabela para excluir.")
            return
        # Pergunta antes de apagar
        if not messagebox.askyesno("Confirmar exclusão",
                                   "Tem certeza que deseja excluir este produto?"):
            return
        ok, mensagem = excluir_produto(self.id_selecionado)
        estilo.mostrar_mensagem(ok, mensagem)
        self.limpar_formulario()
        self.carregar_tabela()

    def adicionar(self):
        if self.id_selecionado is None:
            estilo.mostrar_mensagem(False, "Clique em um produto da tabela para adicionar estoque.")
            return
        ok, mensagem = adicionar_estoque(self.id_selecionado, self.campo_adicionar.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            id_produto = self.id_selecionado
            self.limpar_formulario()
            self.carregar_tabela(selecionar_id=id_produto)   # mantém o produto selecionado
