
import tkinter as tk
from dados.Banco import Banco
from modelo.hospede import Hospede
from tkinter import ttk
import customtkinter as ctk

def Voltar(tela, telaInicial):
    tela.pack_forget()
    telaInicial.pack(fill="both", expand=True)

def telacadastro(janela, tela, banco):
    tela.pack_forget()

    telaCadastro = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=350, height=400)
    telaCadastro.pack(expand=True, padx=30, pady=30)
    telaCadastro.pack_propagate(False)

    texto = ctk.CTkLabel(telaCadastro, text="Cadastro Hospedes", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.1, anchor="s")

    textoNome = ctk.CTkLabel(telaCadastro, text="Digite seu nome: ", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoNome.place(relx=0.2, rely=0.3, anchor="w")

    inputnome = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputnome.place(relx=0.50, rely=0.27)

    textoCPF =  ctk.CTkLabel(telaCadastro, text="Digite seu CPF: ", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoCPF.place(relx=0.2, rely=0.4, anchor="w")

    inputcpf = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputcpf.place(relx=0.50, rely=0.37)

    textoIdade = ctk.CTkLabel(telaCadastro, text="Digite sua idade", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoIdade.place(relx=0.2, rely=0.5, anchor="w")

    inputIdade = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputIdade.place(relx=0.50, rely=0.47)

    def cadastrar():
        nome = inputnome.get()
        cpf = inputcpf.get()
        idade = inputIdade.get()

        novoHospede = Hospede(None, nome, cpf, idade)
        banco.hospedes.salvar(novoHospede)
        

    cadastro =  tk.Button(telaCadastro, text="Cadastrar", font=("Arial", 10, "bold"), command=cadastrar,bg="#f7ecde",  padx=20, pady=10)
    cadastro.place(relx=0.35, rely=0.7)

    voltar = tk.Button(telaCadastro, text="Voltar", command=lambda: Voltar(telaCadastro, tela), bg="#f7ecde", font=('Arial', '10', 'bold'), padx=20, pady=10)
    voltar.place(relx=0.5, rely=0.9, anchor="center")


def Telaconsultas(janela, tela, banco):
    tela.pack_forget()

    telaConsulta = tk.Frame(janela, bg="#4b3c29")
    telaConsulta.pack(fill="both", expand=True)

    # Título
    textoCadastro = tk.Label(telaConsulta,text="Consulta de hóspedes",bg="#4b3c29",font=('Arial', 15, 'italic', 'bold'),fg="#f7ecde",padx=20,pady=10)
    textoCadastro.pack(pady=15)

   

    

def MenuHospede(janela, MenuPrincipal, banco):
    janela.title("Hotel - Hóspedes")
    janela.geometry("900x500")
    janela.configure(bg="#4b3c29")

    MenuPrincipal.pack_forget()

    telaPrincipal = tk.Frame(janela, bg="#4b3c29")
    telaPrincipal.pack(fill="both", expand=True, padx=10, pady=10)
    FrameBotoes = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="#f7ecde", width=180)
    FrameBotoes.pack(side="left", fill="y", padx=(0, 10))
    FrameBotoes.pack_propagate(False)
    titulo = ctk.CTkLabel(FrameBotoes, text="HÓSPEDES", font=("Arial", 20, "bold"), text_color="#4b3c29")
    titulo.pack(pady=(30, 25))
    FramePesquisa = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="white")
    FramePesquisa.pack(side="right", fill="both", expand=True)

    tituloPesquisa = ctk.CTkLabel(FramePesquisa, text="Gerenciamento de hóspedes", font=("Arial", 22, "bold"), text_color="#4b3c29")
    tituloPesquisa.pack(pady=(20, 15))

    entrada = ctk.CTkEntry(FramePesquisa, placeholder_text="Digite nome ou CPF...", width=300, height=35)
    entrada.pack(pady=5)

    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    tabela = ttk.Treeview(FrameTabela, columns=("id", "nome", "cpf", "idade"), show="headings", height=10)
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("cpf", text="CPF")
    tabela.heading("idade", text="Idade")
    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=180)
    tabela.column("cpf", width=130, anchor="center")
    tabela.column("idade", width=60, anchor="center")
    tabela.pack(fill="both", expand=True)
    def pesquisar():
        termo = entrada.get().strip().lower()

        for item in tabela.get_children():
            tabela.delete(item)

        hospedes = banco.hospedes.carregar()

        for hospede in hospedes:
            if termo in hospede.nome.lower() or termo in hospede.cpf.lower():
                tabela.insert("", "end", values=(hospede.id, hospede.nome, hospede.cpf, hospede.idade))

    hospedes = banco.hospedes.carregar()
    for hospede in hospedes:
        tabela.insert("", "end", values=(hospede.id, hospede.nome, hospede.cpf, hospede.idade))

   # Botões do Frame
    botaoCadastrar = ctk.CTkButton(FrameBotoes, text="Cadastrar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=lambda: telacadastro(janela, telaPrincipal, banco))
    botaoCadastrar.pack(side="top", pady=8)
    botaoPesquisar = ctk.CTkButton(FrameBotoes, text="Pesquisar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=pesquisar)
    botaoPesquisar.pack(side="top", pady=8)
    botaoAtualizar = ctk.CTkButton(FrameBotoes, text="Atualizar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d")
    botaoAtualizar.pack(side="top", pady=8)
    botaoApagar = ctk.CTkButton(FrameBotoes, text="Apagar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d")
    botaoApagar.pack(side="top", pady=8)
    voltar = ctk.CTkButton(FrameBotoes, text="Voltar", width=140, height=35,corner_radius=8, fg_color="#72583d", hover_color="#4b3c29",command=lambda: Voltar(telaPrincipal, MenuPrincipal))
    voltar.pack(side="top",pady=5)
    # Espaço para separar os botões
    espaco = ctk.CTkFrame(FrameBotoes, fg_color="transparent")
    espaco.pack(fill="both") 
