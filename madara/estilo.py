# estilo.py
# Cores da MADARA (tiradas da logo) e pequenos "blocos prontos" de interface
# (botão, campo, tabela). Assim não repetimos o mesmo código em todas as telas.

import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------------------------------------------------
# CORES (retiradas da logo)
# ---------------------------------------------------------------
COR_FUNDO = "#170101"     # fundo vinho escuro da logo
COR_MENU = "#0D0000"      # menu lateral (um pouco mais escuro)
COR_PAINEL = "#2A0A0A"    # caixas e tabelas
COR_CAMPO = "#3D1414"     # campos de digitação
COR_VERMELHO = "#D90000"  # vermelho do leque da logo
COR_VINHO = "#9A0000"     # vermelho escuro das letras da logo
COR_BRANCO = "#F5F5F5"    # branco da logo
COR_CINZA = "#BFA5A5"     # textos secundários
COR_ALERTA = "#FF6B6B"    # estoque baixo

FONTE = ("Segoe UI", 10)
FONTE_NEGRITO = ("Segoe UI", 10, "bold")
FONTE_PEQUENA = ("Segoe UI", 9)
FONTE_TITULO = ("Segoe UI", 22, "bold")

# Cor do botão quando o mouse passa por cima
COR_HOVER = {
    COR_VERMELHO: "#FF2A2A",
    COR_VINHO: "#C40000",
    COR_CAMPO: "#5A2222",
}


# ---------------------------------------------------------------
# ESTILO DAS TABELAS, ABAS E BARRA DE ROLAGEM
# ---------------------------------------------------------------

def configurar_estilos(janela):
    """Define a aparência dos componentes 'ttk' (tabela, abas, rolagem)."""
    estilo = ttk.Style(janela)
    estilo.theme_use("clam")

    # Tabela
    estilo.configure("Treeview", background=COR_PAINEL, fieldbackground=COR_PAINEL,
                     foreground=COR_BRANCO, rowheight=28, borderwidth=0, font=FONTE)
    estilo.configure("Treeview.Heading", background=COR_VINHO, foreground=COR_BRANCO,
                     font=FONTE_NEGRITO, relief="flat", padding=6)
    estilo.map("Treeview", background=[("selected", COR_VERMELHO)],
               foreground=[("selected", COR_BRANCO)])
    estilo.map("Treeview.Heading", background=[("active", COR_VERMELHO)])

    # Abas (usadas na tela da Cantina)
    estilo.configure("TNotebook", background=COR_FUNDO, borderwidth=0)
    estilo.configure("TNotebook.Tab", background=COR_PAINEL, foreground=COR_CINZA,
                     padding=(20, 8), font=FONTE_NEGRITO, borderwidth=0)
    estilo.map("TNotebook.Tab", background=[("selected", COR_VERMELHO)],
               foreground=[("selected", COR_BRANCO)])

    # Barra de rolagem
    estilo.configure("Vertical.TScrollbar", background=COR_VINHO, troughcolor=COR_PAINEL,
                     bordercolor=COR_PAINEL, arrowcolor=COR_BRANCO)


# ---------------------------------------------------------------
# BLOCOS PRONTOS
# ---------------------------------------------------------------

def titulo_tela(pai, titulo, subtitulo):
    """Título grande no topo de cada tela, com uma linha vermelha embaixo."""
    quadro = tk.Frame(pai, bg=COR_FUNDO)
    quadro.pack(fill="x", padx=25, pady=(20, 10))
    tk.Label(quadro, text=titulo, bg=COR_FUNDO, fg=COR_BRANCO,
             font=FONTE_TITULO).pack(anchor="w")
    tk.Label(quadro, text=subtitulo, bg=COR_FUNDO, fg=COR_CINZA,
             font=FONTE).pack(anchor="w")
    tk.Frame(quadro, bg=COR_VERMELHO, height=3, width=70).pack(anchor="w", pady=(8, 0))


def criar_botao(pai, texto, comando, cor=COR_VERMELHO):
    """Cria um botão colorido. Quem chama precisa usar .pack() ou .grid()."""
    botao = tk.Label(pai, text=texto, bg=cor, fg=COR_BRANCO, font=FONTE_NEGRITO,
                     padx=12, pady=8, cursor="hand2")
    cor_hover = COR_HOVER.get(cor, cor)
    botao.bind("<Button-1>", lambda evento: comando())
    botao.bind("<Enter>", lambda evento: botao.config(bg=cor_hover))
    botao.bind("<Leave>", lambda evento: botao.config(bg=cor))
    return botao


def criar_entrada(pai, largura=20):
    """Cria uma caixa de texto estilizada (sem rótulo)."""
    return tk.Entry(pai, width=largura, bg=COR_CAMPO, fg=COR_BRANCO,
                    insertbackground=COR_BRANCO, relief="flat", font=FONTE,
                    highlightthickness=1, highlightbackground=COR_VINHO,
                    highlightcolor=COR_VERMELHO)


def criar_campo(pai, rotulo):
    """Cria um rótulo + caixa de texto, um embaixo do outro, e devolve a caixa."""
    tk.Label(pai, text=rotulo, bg=pai["bg"], fg=COR_CINZA, font=FONTE_PEQUENA,
             anchor="w").pack(fill="x", pady=(10, 2))
    campo = criar_entrada(pai)
    campo.pack(fill="x", ipady=6)
    return campo


def preencher_campo(campo, valor):
    """Apaga o que está escrito na caixa e escreve o novo valor."""
    campo.delete(0, "end")
    campo.insert(0, valor)


def criar_tabela(pai, colunas, larguras):
    """Cria uma tabela com barra de rolagem.
    Devolve (quadro, tabela): o quadro precisa de .pack(); a tabela recebe os dados."""
    quadro = tk.Frame(pai, bg=COR_PAINEL)
    tabela = ttk.Treeview(quadro, columns=colunas, show="headings", selectmode="browse")
    for coluna, largura in zip(colunas, larguras):
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, width=largura, anchor="center")
    barra = ttk.Scrollbar(quadro, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=barra.set)
    tabela.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    tabela.tag_configure("baixo", foreground=COR_ALERTA)   # linhas de estoque baixo
    return quadro, tabela


def limpar_tabela(tabela):
    """Remove todas as linhas de uma tabela."""
    for linha in tabela.get_children():
        tabela.delete(linha)


def mostrar_mensagem(ok, mensagem):
    """Mostra uma janelinha de sucesso (ok=True) ou de erro (ok=False)."""
    if ok:
        messagebox.showinfo("Tudo certo", mensagem)
    else:
        messagebox.showerror("Atenção", mensagem)
