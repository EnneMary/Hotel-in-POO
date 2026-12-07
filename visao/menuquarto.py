import tkinter as tk
import customtkinter as ctk
from dados.Banco import Banco
from tkinter import ttk, messagebox
from modelo.quarto import Quarto

def Voltar(tela, telaInicial):
    tela.pack_forget()
    telaInicial.pack(fill="both", expand=True)

def telacadastro(janela, tela, banco):
    tela.pack_forget()

    telaCadastro = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=440, height=400)
    telaCadastro.pack(expand=True, padx=30, pady=30)
    telaCadastro.pack_propagate(False)

    texto = ctk.CTkLabel(telaCadastro, text="Cadastro Quartos", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.14, anchor="center")

    textoNumero = ctk.CTkLabel(telaCadastro, text="Número do quarto:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoNumero.place(relx=0.10, rely=0.32, anchor="w")

    inputNumero = ctk.CTkEntry(telaCadastro, corner_radius=8, width=150, placeholder_text="Ex: 11, 31, 61")
    inputNumero.place(relx=0.54, rely=0.32, anchor="w")

    textoOcupado = ctk.CTkLabel(telaCadastro, text="Ocupado (True/False):", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoOcupado.place(relx=0.10, rely=0.45, anchor="w")

    inputOcupado = ctk.CTkEntry(telaCadastro, corner_radius=8, width=150,placeholder_text="False")
    inputOcupado.place(relx=0.54, rely=0.45, anchor="w")

    def cadastrar():
        numero = int(inputNumero.get().strip())
        ocupado = inputOcupado.get().strip().lower() == "true"

        tipo, preco = Quarto.criarQuarto(numero)
        if tipo is not None and preco is not None:
            novoQuarto = Quarto(numero, preco, ocupado, tipo)
            banco.quartos.salvar(novoQuarto)

    cadastro = tk.Button(telaCadastro, text="Cadastrar", font=("Arial", 10, "bold"), command=cadastrar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.35, rely=0.7)

    voltar = tk.Button(telaCadastro, text="Voltar", command=lambda: Voltar(telaCadastro, tela), bg="#f7ecde", font=('Arial', '10', 'bold'), padx=20, pady=10)
    voltar.place(relx=0.5, rely=0.9, anchor="center")

def MenuQuarto(janela, MenuPrincipal, banco):
    janela.title("Hotel - Quartos")
    janela.geometry("900x500")
    janela.configure(bg="#4b3c29")

    MenuPrincipal.pack_forget()

    telaPrincipal = tk.Frame(janela, bg="#4b3c29")
    telaPrincipal.pack(fill="both", expand=True, padx=10, pady=10)

    FrameBotoes = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="#f7ecde", width=180)
    FrameBotoes.pack(side="left", fill="y", padx=(0, 10))
    FrameBotoes.pack_propagate(False)

    titulo = ctk.CTkLabel(FrameBotoes, text="QUARTOS", font=("Arial", 20, "bold"), text_color="#4b3c29")
    titulo.pack(pady=(30, 25))

    FramePesquisa = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="white")
    FramePesquisa.pack(side="right", fill="both", expand=True)

    tituloPesquisa = ctk.CTkLabel(FramePesquisa, text="Gerenciamento de quartos", font=("Arial", 22, "bold"), text_color="#4b3c29")
    tituloPesquisa.pack(pady=(20, 15))

    entrada = ctk.CTkEntry(FramePesquisa, placeholder_text="Digite número ou tipo...", width=300, height=35)
    entrada.pack(pady=5)

    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    tabela = ttk.Treeview(FrameTabela, columns=("id", "tipo", "preco", "ocupado"), show="headings", height=10)
    tabela.heading("id", text="ID")
    tabela.heading("tipo", text="Tipo")
    tabela.heading("preco", text="Preço")
    tabela.heading("ocupado", text="Status")
    tabela.column("id", width=50, anchor="center")
    tabela.column("tipo", width=250)
    tabela.column("preco", width=100, anchor="center")
    tabela.column("ocupado", width=90, anchor="center")
    tabela.pack(fill="both", expand=True)

    def carregar_na_tabela(termo=""):
        for item in tabela.get_children():
            tabela.delete(item)

        quartos = banco.quartos.carregar()
        for quarto in quartos:
            status = "Ocupado" if quarto.ocupado else "Livre"
            if termo in str(quarto.id).lower() or termo in quarto.tipo.lower() or termo in status.lower():
                tabela.insert("", "end", values=(quarto.id, quarto.tipo, f"R$ {quarto.preco:.2f}", status))

    def pesquisar():
        carregar_na_tabela(entrada.get().strip().lower())

    def atualizar():
        selecionado = tabela.selection()
        if not selecionado:
            return
        id_quarto = int(tabela.item(selecionado[0], "values")[0])
        quarto = banco.quartos.buscar(id_quarto)
        if quarto:
            quarto.ocupado = not quarto.ocupado
            banco.quartos.persistir()
            pesquisar()

    def apagar():
        selecionado = tabela.selection()
        if not selecionado:
            return
        id_quarto = int(tabela.item(selecionado[0], "values")[0])
        quarto = banco.quartos.buscar(id_quarto)
        if quarto:
            banco.quartos.entidades.remove(quarto)
            banco.quartos.persistir()
            pesquisar()

    carregar_na_tabela()

    botaoCadastrar = ctk.CTkButton(FrameBotoes, text="Cadastrar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=lambda: telacadastro(janela, telaPrincipal, banco))
    botaoCadastrar.pack(side="top", pady=8)
    botaoPesquisar = ctk.CTkButton(FrameBotoes, text="Pesquisar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=pesquisar)
    botaoPesquisar.pack(side="top", pady=8)
    botaoAtualizar = ctk.CTkButton(FrameBotoes, text="Atualizar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=atualizar)
    botaoAtualizar.pack(side="top", pady=8)
    botaoApagar = ctk.CTkButton(FrameBotoes, text="Apagar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=apagar)
    botaoApagar.pack(side="top", pady=8)
    voltar = ctk.CTkButton(FrameBotoes, text="Voltar", width=140, height=35, corner_radius=8, fg_color="#72583d", hover_color="#4b3c29", command=lambda: Voltar(telaPrincipal, MenuPrincipal))
    voltar.pack(side="top", pady=5)