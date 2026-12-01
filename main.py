# main.py
# Arquivo principal: abre a janela, mostra o menu lateral e troca as telas.
# Para executar o sistema:  python main.py

import tkinter as tk

import banco
import estilo
from cantina import TelaCantina
from estoque import TelaEstoque
from funcionarios import TelaFuncionarios


# ---------------------------------------------------------------
# TELA INICIAL (resumo do sistema)
# ---------------------------------------------------------------

class TelaInicio(tk.Frame):

    def __init__(self, pai):
        super().__init__(pai, bg=estilo.COR_FUNDO)
        estilo.titulo_tela(self, "Bem-vindo ao MADARA", "Resumo da sua cantina escolar")

        # Números que vêm do banco de dados
        total_produtos = banco.consultar("SELECT COUNT(*) FROM produtos")[0][0]
        total_funcionarios = banco.consultar("SELECT COUNT(*) FROM funcionarios")[0][0]
        vendas = banco.consultar("SELECT COUNT(*), COALESCE(SUM(valor_total), 0) FROM vendas")[0]
        estoque_baixo = banco.consultar("SELECT COUNT(*) FROM produtos WHERE quantidade <= ?",
                                        (banco.ESTOQUE_BAIXO,))[0][0]

        cartoes = tk.Frame(self, bg=estilo.COR_FUNDO)
        cartoes.pack(fill="x", padx=25, pady=15)
        for coluna in range(3):
            cartoes.columnconfigure(coluna, weight=1)

        self.criar_cartao(cartoes, 0, "Produtos cadastrados", total_produtos, "itens no estoque")
        self.criar_cartao(cartoes, 1, "Funcionários", total_funcionarios, "na equipe")
        self.criar_cartao(cartoes, 2, "Vendas realizadas", vendas[0],
                          "total: " + banco.formatar_dinheiro(vendas[1]))

        if estoque_baixo > 0:
            tk.Label(self, text=f"⚠  {estoque_baixo} produto(s) com estoque baixo ou zerado. Veja na tela Estoque.",
                     bg=estilo.COR_FUNDO, fg=estilo.COR_ALERTA,
                     font=estilo.FONTE_NEGRITO).pack(anchor="w", padx=25, pady=10)

    def criar_cartao(self, pai, coluna, titulo, numero, detalhe):
        cartao = tk.Frame(pai, bg=estilo.COR_PAINEL, padx=20, pady=18)
        cartao.grid(row=0, column=coluna, sticky="nsew", padx=6)
        tk.Frame(cartao, bg=estilo.COR_VERMELHO, height=3).pack(fill="x", pady=(0, 12))
        tk.Label(cartao, text=titulo, bg=estilo.COR_PAINEL, fg=estilo.COR_CINZA,
                 font=estilo.FONTE).pack(anchor="w")
        tk.Label(cartao, text=str(numero), bg=estilo.COR_PAINEL, fg=estilo.COR_BRANCO,
                 font=("Segoe UI", 34, "bold")).pack(anchor="w")
        tk.Label(cartao, text=detalhe, bg=estilo.COR_PAINEL, fg=estilo.COR_VERMELHO,
                 font=estilo.FONTE_PEQUENA).pack(anchor="w")


# ---------------------------------------------------------------
# JANELA PRINCIPAL
# ---------------------------------------------------------------

class Madara:

    def __init__(self):
        banco.criar_tabelas()    # cria o madara.db na primeira vez

        self.janela = tk.Tk()
        self.janela.title("MADARA - Cantina Escolar")
        self.janela.geometry("1120x720")
        self.janela.minsize(1000, 680)
        self.janela.configure(bg=estilo.COR_FUNDO)
        estilo.configurar_estilos(self.janela)

        self.tela_atual = None       # tela que está aparecendo no centro
        self.nome_tela = None        # nome da tela ativa ("cantina", "estoque"...)
        self.botoes_menu = {}        # guarda os botões do menu pelo nome

        # Cada nome do menu aponta para a classe da tela correspondente
        self.telas = {
            "inicio": TelaInicio,
            "cantina": TelaCantina,
            "estoque": TelaEstoque,
            "funcionarios": TelaFuncionarios,
        }

        self.montar_menu_lateral()

        self.area_central = tk.Frame(self.janela, bg=estilo.COR_FUNDO)
        self.area_central.pack(side="left", fill="both", expand=True)

        self.mostrar_tela("inicio")

    def montar_menu_lateral(self):
        menu = tk.Frame(self.janela, bg=estilo.COR_MENU, width=240)
        menu.pack(side="left", fill="y")
        menu.pack_propagate(False)   # mantém a largura fixa

        # Logo (clicar nela volta para a tela inicial)
        try:
            self.imagem_logo = tk.PhotoImage(file=banco.CAMINHO_LOGO)
            logo = tk.Label(menu, image=self.imagem_logo, bg=estilo.COR_MENU, cursor="hand2")
        except tk.TclError:
            # Se a imagem não for encontrada, mostra só o nome
            logo = tk.Label(menu, text="MADARA", bg=estilo.COR_MENU, fg=estilo.COR_VERMELHO,
                            font=("Segoe UI", 20, "bold"), cursor="hand2")
        logo.pack(pady=(25, 5))
        logo.bind("<Button-1>", lambda evento: self.mostrar_tela("inicio"))

        tk.Label(menu, text="MADARA", bg=estilo.COR_MENU, fg=estilo.COR_BRANCO,
                 font=("Segoe UI", 20, "bold")).pack()
        tk.Label(menu, text="Cantina Escolar", bg=estilo.COR_MENU, fg=estilo.COR_CINZA,
                 font=estilo.FONTE).pack(pady=(0, 25))

        # As três opções do menu
        self.criar_item_menu(menu, "cantina", "$   Cantina")
        self.criar_item_menu(menu, "estoque", "▦   Estoque")
        self.criar_item_menu(menu, "funcionarios", "☻   Funcionários")

        tk.Label(menu, text="Clique na logo para voltar ao início", bg=estilo.COR_MENU,
                 fg=estilo.COR_CINZA, font=estilo.FONTE_PEQUENA).pack(side="bottom", pady=15)

    def criar_item_menu(self, menu, nome, texto):
        botao = tk.Label(menu, text=texto, bg=estilo.COR_MENU, fg=estilo.COR_BRANCO,
                         font=("Segoe UI", 12, "bold"), anchor="w", padx=30, pady=13,
                         cursor="hand2")
        botao.pack(fill="x")
        botao.bind("<Button-1>", lambda evento: self.mostrar_tela(nome))
        # Efeito ao passar o mouse (só nos botões que não estão ativos)
        botao.bind("<Enter>", lambda evento: self.pintar_botao(nome, estilo.COR_PAINEL))
        botao.bind("<Leave>", lambda evento: self.pintar_botao(nome, estilo.COR_MENU))
        self.botoes_menu[nome] = botao

    def pintar_botao(self, nome, cor):
        """Muda a cor de um botão do menu (sem mexer no botão da tela ativa)."""
        if nome != self.nome_tela:
            self.botoes_menu[nome].config(bg=cor)

    def mostrar_tela(self, nome):
        """Troca a tela da área central."""
        if self.tela_atual is not None:
            self.tela_atual.destroy()    # remove a tela antiga

        # Cria a nova tela (os dados são lidos do banco de novo, então sempre estão atualizados)
        self.nome_tela = nome
        self.tela_atual = self.telas[nome](self.area_central)
        self.tela_atual.pack(fill="both", expand=True)

        # Destaca o botão da tela ativa
        for nome_botao, botao in self.botoes_menu.items():
            if nome_botao == nome:
                botao.config(bg=estilo.COR_VERMELHO)
            else:
                botao.config(bg=estilo.COR_MENU)

    def iniciar(self):
        self.janela.mainloop()


if __name__ == "__main__":
    Madara().iniciar()
