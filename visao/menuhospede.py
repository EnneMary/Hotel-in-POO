import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from modelo.hospede import Hospede
from dados.persistence_exception import PersistenceException


def tipo(valor: str):
    texto = str(valor).strip()
    try:
        return (0, float(texto.replace("R$", "").replace(",", ".").strip()))
    except ValueError:
        return (1, texto.lower())


def ordenaTabela(tabela: ttk.Treeview, colunas: tuple[str, ...]):
    estados = {col: False for col in colunas} #pra eu saber se eu devo ordenar por crescente ou descrescente

    def ordenar(col: str):
        reverso = estados[col]
        itens = [(tabela.set(item, col), item) for item in tabela.get_children("")] #pegas os itens da tabela 
        itens.sort(key=lambda par: tipo(par[0]), reverse=reverso)

        for indice, (_, item) in enumerate(itens): #Enumerate retorna indice e o item
            tabela.move(item, "", indice)

        estados[col] = not reverso

    for col in colunas:
        tabela.heading(col, command=lambda c=col: ordenar(c))


def Voltar(tela, telaInicial, ao_voltar=None):
    tela.pack_forget()
    telaInicial.pack(fill="both", expand=True)
    if ao_voltar:
        ao_voltar()


def verificarCampos(nome: str, cpf: str, idade_str: str):
    if not nome or not cpf or not idade_str:
        raise ValueError("Preencha todos os campos!")
    def ValidaCpf(cpf_str: str) -> str:
       # Remove pontos, traços e espaços comuns na digitação
       cpf_limpo = cpf_str.strip().replace(".", "").replace("-", "")
       if not cpf_limpo.isdigit() or len(cpf_limpo) != 11:
         raise ValueError("O CPF deve conter exatamente 11 dígitos numéricos.")
       # Se você precisar do valor numérico inteiro em algum lugar:
       cpf_numero = int(cpf_limpo)
       if cpf_numero <= 0:
         raise ValueError("O CPF deve ser um número válido.")

       return cpf_limpo
    
    try:
        idade = int(idade_str)
    except ValueError as erro:
        raise ValueError("A idade deve ser um número inteiro válido.") from erro

    if idade < 0 or idade > 130:
        raise ValueError("Informe uma idade válida (entre 0 e 130).")

    ValidaCpf(cpf)
    return nome, cpf, idade



def telacadastro(janela, tela, banco, ao_voltar=None):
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

    textoCPF = ctk.CTkLabel(telaCadastro, text="Digite seu CPF: ", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoCPF.place(relx=0.2, rely=0.4, anchor="w")

    inputcpf = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputcpf.place(relx=0.50, rely=0.37)

    textoIdade = ctk.CTkLabel(telaCadastro, text="Digite sua idade", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoIdade.place(relx=0.2, rely=0.5, anchor="w")

    inputIdade = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputIdade.place(relx=0.50, rely=0.47)

    def cadastrar():
        try:
            nome, cpf, idade = verificarCampos(inputnome.get().strip(),inputcpf.get().strip(),inputIdade.get().strip())
            novoHospede = Hospede(None, nome, cpf, idade)
            banco.hospedes.salvar(novoHospede)
            messagebox.showinfo("Sucesso", "Hóspede cadastrado!")
            Voltar(telaCadastro, tela, ao_voltar)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    cadastro = tk.Button(telaCadastro, text="Cadastrar", font=("Arial", 10, "bold"), command=cadastrar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.35, rely=0.7)

    voltar = tk.Button(telaCadastro, text="Voltar", command=lambda: Voltar(telaCadastro, tela, ao_voltar), bg="#f7ecde", font=("Arial", 10, "bold"), padx=20, pady=10)
    voltar.place(relx=0.5, rely=0.9, anchor="center")


def TelaAtualizar(janela, tela, banco, hospede, atualizarTabela):
    tela.pack_forget()

    telaAtualizar = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=350, height=400)
    telaAtualizar.pack(expand=True, padx=30, pady=30)
    telaAtualizar.pack_propagate(False)

    texto = ctk.CTkLabel(telaAtualizar, text="Editar Hospede", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.1, anchor="s")

    textoNome = ctk.CTkLabel(telaAtualizar, text="Digite seu nome:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoNome.place(relx=0.2, rely=0.3, anchor="w")

    inputnome = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputnome.place(relx=0.50, rely=0.27)
    inputnome.insert(0, hospede.nome)

    textoCPF = ctk.CTkLabel(telaAtualizar, text="Digite seu CPF:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoCPF.place(relx=0.2, rely=0.4, anchor="w")

    inputcpf = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputcpf.place(relx=0.50, rely=0.37)
    inputcpf.insert(0, hospede.cpf)

    textoIdade = ctk.CTkLabel(telaAtualizar, text="Digite sua idade:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoIdade.place(relx=0.2, rely=0.5, anchor="w")

    inputIdade = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputIdade.place(relx=0.50, rely=0.47)
    inputIdade.insert(0, str(hospede.idade))

    def atualizar():
        try:
            nome, cpf, idade = verificarCampos(
                inputnome.get().strip(),
                inputcpf.get().strip(),
                inputIdade.get().strip(),
            )
            novoHospede = Hospede(hospede.id, nome, cpf, idade)
            banco.hospedes.atualizar(novoHospede)
            messagebox.showinfo("Sucesso", "Hóspede atualizado!")
            Voltar(telaAtualizar, tela, atualizarTabela)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    cadastro = tk.Button(telaAtualizar, text="Atualizar", font=("Arial", 10, "bold"), command=atualizar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.35, rely=0.7)

    voltar = tk.Button(telaAtualizar, text="Voltar", command=lambda: Voltar(telaAtualizar, tela, atualizarTabela), bg="#f7ecde", font=("Arial", 10, "bold"), padx=20, pady=10)
    voltar.place(relx=0.5, rely=0.9, anchor="center")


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
    entrada = ctk.CTkEntry(FramePesquisa, placeholder_text="Digite ID, nome ou CPF...", width=300, height=35)
    entrada.pack(pady=5)
    entrada.bind("<Return>", lambda event: pesquisar())
    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    colunas = ("id", "nome", "cpf", "idade")
    tabela = ttk.Treeview(FrameTabela, columns=colunas, show="headings", height=10)
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("cpf", text="CPF")
    tabela.heading("idade", text="Idade")
    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=180)
    tabela.column("cpf", width=130, anchor="center")
    tabela.column("idade", width=60, anchor="center")
    tabela.pack(fill="both", expand=True)
    ordenaTabela(tabela, colunas)

    def pesquisar():
        termo = entrada.get().strip().lower()
        for item in tabela.get_children():
            tabela.delete(item)

        try:
            hospedes = banco.hospedes.carregar()
        except PersistenceException:
            return

        for hospede in hospedes:
            if (termo in str(hospede.id).lower() or termo in str(hospede.nome).lower() or termo in str(hospede.cpf).lower()):
                tabela.insert("", "end", values=(hospede.id, hospede.nome, hospede.cpf, hospede.idade))

    def atualizar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um hóspede")
            return

        try:
            id_hospede = int(tabela.item(selecionado[0], "values")[0])
            hospede = banco.hospedes.buscar(id_hospede)
            TelaAtualizar(janela, telaPrincipal, banco, hospede, pesquisar)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    def apagar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um hóspede para apagar.")
            return
        if not messagebox.askyesno("Confirmação", "Deseja realmente apagar este hóspede?"):
            return
        try:
            id_hospede = int(tabela.item(selecionado[0], "values")[0])
            banco.hospedes.apagar(id_hospede)
            messagebox.showinfo("Sucesso", "Hóspede apagado!")
            pesquisar()
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    pesquisar()
    botaoCadastrar = ctk.CTkButton(FrameBotoes, text="Cadastrar",width=145, height=38, corner_radius=8,fg_color="#4b3c29", hover_color="#72583d", command=lambda: telacadastro(janela, telaPrincipal, banco, pesquisar))
    botaoCadastrar.pack(side="top", pady=8)
    botaoPesquisar = ctk.CTkButton(FrameBotoes,text="Pesquisar", width=145,height=38, corner_radius=8,fg_color="#4b3c29", hover_color="#72583d", command=pesquisar)
    botaoPesquisar.pack(side="top", pady=8)
    botaoAtualizar = ctk.CTkButton(FrameBotoes,text="Atualizar",width=145, height=38,corner_radius=8,fg_color="#4b3c29", hover_color="#72583d",command=atualizar)
    botaoAtualizar.pack(side="top", pady=8)
    botaoApagar = ctk.CTkButton(FrameBotoes,text="Apagar",width=145,height=38,corner_radius=8,fg_color="#4b3c29",hover_color="#72583d", command=apagar)
    botaoApagar.pack(side="top", pady=8)
    voltar = ctk.CTkButton(FrameBotoes, text="Voltar", width=140, height=35, corner_radius=8,fg_color="#72583d", hover_color="#4b3c29",command=lambda: Voltar(telaPrincipal, MenuPrincipal))
    voltar.pack(side="top", pady=5)