# funcionarios.py
# Tela e funções dos FUNCIONÁRIOS: cadastrar, editar, excluir e consultar.

import tkinter as tk
from tkinter import messagebox

import banco
import estilo


# ---------------------------------------------------------------
# FUNÇÕES DO BANCO (não mexem em tela, só em dados)
# ---------------------------------------------------------------

def validar_funcionario(nome, telefone, cargo):
    """Confere os campos obrigatórios. Devolve a mensagem de erro ou None."""
    if nome.strip() == "":
        return "Digite o nome completo do funcionário."
    if telefone.strip() == "":
        return "Digite o telefone do funcionário."
    if cargo.strip() == "":
        return "Digite o cargo do funcionário."
    return None


def cadastrar_funcionario(nome, documento, telefone, cargo):
    """Salva um funcionário novo (INSERT). O documento é opcional."""
    erro = validar_funcionario(nome, telefone, cargo)
    if erro:
        return False, erro
    banco.executar(
        "INSERT INTO funcionarios (nome, documento, telefone, cargo) VALUES (?, ?, ?, ?)",
        (nome.strip(), documento.strip(), telefone.strip(), cargo.strip()))
    return True, "Funcionário cadastrado com sucesso!"


def editar_funcionario(id_funcionario, nome, documento, telefone, cargo):
    """Altera os dados de um funcionário (UPDATE)."""
    erro = validar_funcionario(nome, telefone, cargo)
    if erro:
        return False, erro
    banco.executar(
        "UPDATE funcionarios SET nome = ?, documento = ?, telefone = ?, cargo = ? WHERE id = ?",
        (nome.strip(), documento.strip(), telefone.strip(), cargo.strip(), id_funcionario))
    return True, "Funcionário atualizado com sucesso!"


def excluir_funcionario(id_funcionario):
    """Apaga um funcionário (DELETE)."""
    banco.executar("DELETE FROM funcionarios WHERE id = ?", (id_funcionario,))
    return True, "Funcionário excluído com sucesso!"


def buscar_funcionarios(texto=""):
    """Lista os funcionários cujo nome contém o texto (SELECT)."""
    return banco.consultar(
        "SELECT id, nome, documento, telefone, cargo FROM funcionarios WHERE nome LIKE ? ORDER BY nome",
        ("%" + texto + "%",))


# ---------------------------------------------------------------
# TELA DOS FUNCIONÁRIOS
# ---------------------------------------------------------------

class TelaFuncionarios(tk.Frame):

    def __init__(self, pai):
        super().__init__(pai, bg=estilo.COR_FUNDO)
        self.id_selecionado = None     # id do funcionário clicado na tabela
        self.montar_tela()
        self.carregar_tabela()

    def montar_tela(self):
        estilo.titulo_tela(self, "Funcionários", "Cadastre e gerencie a equipe da cantina")

        corpo = tk.Frame(self, bg=estilo.COR_FUNDO)
        corpo.pack(fill="both", expand=True, padx=25, pady=(5, 20))

        # ----- Lado esquerdo: formulário -----
        formulario = tk.Frame(corpo, bg=estilo.COR_PAINEL, padx=18, pady=14)
        formulario.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(formulario, text="Dados do funcionário", bg=estilo.COR_PAINEL,
                 fg=estilo.COR_BRANCO, font=estilo.FONTE_NEGRITO).pack(anchor="w")
        self.campo_nome = estilo.criar_campo(formulario, "Nome completo")
        self.campo_documento = estilo.criar_campo(formulario, "CPF ou documento (opcional)")
        self.campo_telefone = estilo.criar_campo(formulario, "Telefone")
        self.campo_cargo = estilo.criar_campo(formulario, "Cargo")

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

        # ----- Lado direito: busca e tabela -----
        direita = tk.Frame(corpo, bg=estilo.COR_PAINEL, padx=12, pady=12)
        direita.pack(side="left", fill="both", expand=True)

        topo = tk.Frame(direita, bg=estilo.COR_PAINEL)
        topo.pack(fill="x")
        tk.Label(topo, text="Buscar:", bg=estilo.COR_PAINEL, fg=estilo.COR_CINZA,
                 font=estilo.FONTE).pack(side="left")
        self.campo_busca = estilo.criar_entrada(topo)
        self.campo_busca.pack(side="left", fill="x", expand=True, padx=8, ipady=4)
        self.campo_busca.bind("<KeyRelease>", lambda evento: self.carregar_tabela())

        quadro, self.tabela = estilo.criar_tabela(
            direita, ("ID", "Nome", "Documento", "Telefone", "Cargo"), (40, 170, 110, 100, 100))
        quadro.pack(fill="both", expand=True, pady=(8, 0))
        self.tabela.bind("<<TreeviewSelect>>", self.ao_selecionar)

    # ----- Funções da tela -----

    def carregar_tabela(self):
        """Lê os funcionários do banco e mostra na tabela."""
        estilo.limpar_tabela(self.tabela)
        for id_funcionario, nome, documento, telefone, cargo in buscar_funcionarios(
                self.campo_busca.get().strip()):
            self.tabela.insert("", "end", iid=str(id_funcionario),
                               values=(id_funcionario, nome, documento or "", telefone, cargo))

    def ao_selecionar(self, evento):
        """Quando clica numa linha, joga os dados do funcionário no formulário."""
        selecionado = self.tabela.selection()
        if not selecionado:
            return
        id_funcionario = int(selecionado[0])
        dados = banco.consultar(
            "SELECT nome, documento, telefone, cargo FROM funcionarios WHERE id = ?",
            (id_funcionario,))
        if not dados:
            return
        nome, documento, telefone, cargo = dados[0]
        self.id_selecionado = id_funcionario
        estilo.preencher_campo(self.campo_nome, nome)
        estilo.preencher_campo(self.campo_documento, documento or "")
        estilo.preencher_campo(self.campo_telefone, telefone)
        estilo.preencher_campo(self.campo_cargo, cargo)

    def limpar_formulario(self):
        self.id_selecionado = None
        for campo in (self.campo_nome, self.campo_documento, self.campo_telefone, self.campo_cargo):
            campo.delete(0, "end")
        if self.tabela.selection():
            self.tabela.selection_remove(*self.tabela.selection())

    def cadastrar(self):
        ok, mensagem = cadastrar_funcionario(self.campo_nome.get(), self.campo_documento.get(),
                                             self.campo_telefone.get(), self.campo_cargo.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            self.limpar_formulario()
            self.carregar_tabela()

    def salvar_edicao(self):
        if self.id_selecionado is None:
            estilo.mostrar_mensagem(False, "Clique em um funcionário da tabela para editar.")
            return
        ok, mensagem = editar_funcionario(self.id_selecionado, self.campo_nome.get(),
                                          self.campo_documento.get(), self.campo_telefone.get(),
                                          self.campo_cargo.get())
        estilo.mostrar_mensagem(ok, mensagem)
        if ok:
            self.limpar_formulario()
            self.carregar_tabela()

    def excluir(self):
        if self.id_selecionado is None:
            estilo.mostrar_mensagem(False, "Clique em um funcionário da tabela para excluir.")
            return
        if not messagebox.askyesno("Confirmar exclusão",
                                   "Tem certeza que deseja excluir este funcionário?"):
            return
        ok, mensagem = excluir_funcionario(self.id_selecionado)
        estilo.mostrar_mensagem(ok, mensagem)
        self.limpar_formulario()
        self.carregar_tabela()
