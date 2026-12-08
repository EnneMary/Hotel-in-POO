import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from modelo.quarto import Quarto
from dados.persistence_exception import PersistenceException


def _chave_ordenacao(valor: str):
    texto = str(valor).strip()
    try:
        return (0, float(texto.replace("R$", "").replace(",", ".").strip()))
    except ValueError:
        return (1, texto.lower())


def _habilitar_ordenacao(tabela: ttk.Treeview, colunas: tuple[str, ...]):
    estados = {col: False for col in colunas}

    def ordenar(col: str):
        reverso = estados[col]
        itens = [(tabela.set(item, col), item) for item in tabela.get_children("")]
        itens.sort(key=lambda par: _chave_ordenacao(par[0]), reverse=reverso)

        for indice, (_, item) in enumerate(itens):
            tabela.move(item, "", indice)

        estados[col] = not reverso

    for col in colunas:
        tabela.heading(col, command=lambda c=col: ordenar(c))


def Voltar(tela, telaInicial, ao_voltar=None):
    tela.pack_forget()
    telaInicial.pack(fill="both", expand=True)
    if ao_voltar:
        ao_voltar()


def _validar_campos_quarto(numero_str: str, tipo: str, preco_str: str, ocupado_str: str):
    if not numero_str or not tipo or not preco_str or not ocupado_str:
        raise ValueError("Preencha todos os campos!")

    try:
        numero = int(numero_str)
    except ValueError as erro:
        raise ValueError("O número do quarto deve ser um número inteiro.") from erro

    if numero <= 0:
        raise ValueError("O número do quarto deve ser maior que zero.")

    try:
        preco = float(preco_str.replace(",", "."))
    except ValueError as erro:
        raise ValueError("O preço deve ser um número válido.") from erro

    if preco < 0:
        raise ValueError("O preço não pode ser negativo.")

    status_limpo = ocupado_str.strip().lower()
    if status_limpo in ("sim", "ocupado", "true", "1"):
        ocupado = True
    elif status_limpo in ("nao", "não", "livre", "false", "0"):
        ocupado = False
    else:
        raise ValueError("Status inválido! Use 'Ocupado'/'Livre' ou 'Sim'/'Não'.")

    return numero, tipo, preco, ocupado


def telacadastro(janela, tela, banco, ao_voltar=None):
    tela.pack_forget()

    telaCadastro = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=350, height=400)
    telaCadastro.pack(expand=True, padx=30, pady=30)
    telaCadastro.pack_propagate(False)

    texto = ctk.CTkLabel(telaCadastro, text="Cadastro Quartos", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.1, anchor="s")

    textoNumero = ctk.CTkLabel(telaCadastro, text="Número do quarto:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoNumero.place(relx=0.2, rely=0.3, anchor="w")

    inputNumero = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputNumero.place(relx=0.50, rely=0.27)

    textoDescricao = ctk.CTkLabel(telaCadastro, text="Descrição:", font=("Arial", 11, "bold"), text_color="#4b3c29", pady=10)
    textoDescricao.place(relx=0.41, rely=0.42, anchor="s")

    inputDescricao = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputDescricao.place(relx=0.50, rely=0.35)

    textoOcupado = ctk.CTkLabel(telaCadastro, text="Ocupado (Sim/Não):", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoOcupado.place(relx=0.18, rely=0.57, anchor="w")

    inputOcupado = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputOcupado.place(relx=0.50, rely=0.55)

    textoPreco = ctk.CTkLabel(telaCadastro, text="Preço:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoPreco.place(relx=0.38, rely=0.67, anchor="w")

    inputPreco = ctk.CTkEntry(telaCadastro, corner_radius=2)
    inputPreco.place(relx=0.50, rely=0.65)

    def criarQuarto():
        try:
            numero, tipo, preco, status = _validar_campos_quarto(
                inputNumero.get().strip(),
                inputDescricao.get().strip(),
                inputPreco.get().strip(),
                inputOcupado.get().strip(),
            )
            novoQuarto = Quarto(None, numero, tipo, preco, status)
            banco.quartos.salvar(novoQuarto)
            messagebox.showinfo("Sucesso", "Quarto cadastrado!")
            Voltar(telaCadastro, tela, ao_voltar)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    cadastro = ctk.CTkButton(
        telaCadastro,
        text="Cadastrar",
        font=("Arial", 12, "bold"),
        fg_color="#f7ecde",
        text_color="#4b3c29",
        hover_color="#e8d9c5",
        width=150,
        height=35,
        command=criarQuarto,
    )
    cadastro.place(relx=0.5, rely=0.8, anchor="center")

    voltar = ctk.CTkButton(
        telaCadastro,
        text="Voltar",
        font=("Arial", 12, "bold"),
        fg_color="#f7ecde",
        text_color="#4b3c29",
        width=150,
        height=35,
        command=lambda: Voltar(telaCadastro, tela, ao_voltar),
    )
    voltar.place(relx=0.5, rely=0.9, anchor="center")


def TelaAtualizar(janela, tela, banco, quarto, atualizarTabela):
    tela.pack_forget()

    telaAtualizar = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=350, height=400)
    telaAtualizar.pack(expand=True, padx=30, pady=30)
    telaAtualizar.pack_propagate(False)

    texto = ctk.CTkLabel(telaAtualizar, text="Editar Quarto", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.15, anchor="s")

    textoNumero = ctk.CTkLabel(telaAtualizar, text="Número do quarto:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoNumero.place(relx=0.2, rely=0.28, anchor="w")

    inputNumero = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputNumero.place(relx=0.50, rely=0.25)
    inputNumero.insert(0, str(quarto.numero))

    textoDescricao = ctk.CTkLabel(telaAtualizar, text="Descrição:", font=("Arial", 11, "bold"), text_color="#4b3c29", pady=10)
    textoDescricao.place(relx=0.41, rely=0.42, anchor="s")

    inputDescricao = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputDescricao.place(relx=0.50, rely=0.35)
    inputDescricao.insert(0, quarto.tipo)

    textoOcupado = ctk.CTkLabel(telaAtualizar, text="Status:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoOcupado.place(relx=0.36, rely=0.52, anchor="w")

    inputOcupado = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputOcupado.place(relx=0.50, rely=0.49)
    inputOcupado.insert(0, "Ocupado" if quarto.ocupado else "Livre")

    textoPreco = ctk.CTkLabel(telaAtualizar, text="Preço:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoPreco.place(relx=0.38, rely=0.63, anchor="w")

    inputPreco = ctk.CTkEntry(telaAtualizar, corner_radius=2)
    inputPreco.place(relx=0.50, rely=0.61)
    inputPreco.insert(0, str(quarto.preco))

    def atualizar():
        try:
            numero, tipo, preco, status = _validar_campos_quarto(
                inputNumero.get().strip(),
                inputDescricao.get().strip(),
                inputPreco.get().strip(),
                inputOcupado.get().strip(),
            )
            novoQuarto = Quarto(quarto.id, numero, tipo, preco, status)
            banco.quartos.atualizar(novoQuarto)
            messagebox.showinfo("Sucesso", "Quarto atualizado!")
            Voltar(telaAtualizar, tela, atualizarTabela)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    cadastro = tk.Button(telaAtualizar, text="Atualizar", font=("Arial", 10, "bold"), command=atualizar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.35, rely=0.7)

    voltar = tk.Button(telaAtualizar, text="Voltar", command=lambda: Voltar(telaAtualizar, tela, atualizarTabela), bg="#f7ecde", font=("Arial", 10, "bold"), padx=20, pady=10)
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

    entrada = ctk.CTkEntry(FramePesquisa, placeholder_text="Digite número, tipo ou status...", width=300, height=35)
    entrada.pack(pady=5)
    entrada.bind("<Return>", lambda event: pesquisar())

    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    colunas = ("id", "numero", "tipo", "preco", "ocupado")
    tabela = ttk.Treeview(FrameTabela, columns=colunas, show="headings", height=10)

    tabela.heading("id", text="ID")
    tabela.heading("numero", text="Número")
    tabela.heading("tipo", text="Tipo")
    tabela.heading("preco", text="Preço")
    tabela.heading("ocupado", text="Status")

    tabela.column("id", width=45, anchor="center")
    tabela.column("numero", width=70, anchor="center")
    tabela.column("tipo", width=210)
    tabela.column("preco", width=100, anchor="center")
    tabela.column("ocupado", width=90, anchor="center")

    tabela.pack(fill="both", expand=True)
    _habilitar_ordenacao(tabela, colunas)

    def pesquisar():
        termo = entrada.get().strip().lower()
        for item in tabela.get_children():
            tabela.delete(item)

        try:
            quartos = banco.quartos.carregar()
        except PersistenceException:
            return

        for quarto in quartos:
            status = "Ocupado" if quarto.ocupado else "Livre"
            if (
                termo in str(quarto.id).lower()
                or termo in str(quarto.numero).lower()
                or termo in str(quarto.tipo).lower()
                or termo in status.lower()
            ):
                tabela.insert(
                    "",
                    "end",
                    values=(quarto.id, quarto.numero, quarto.tipo, f"R$ {float(quarto.preco):.2f}", status),
                )

    def atualizar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showerror("Erro", "Selecione um quarto")
            return

        try:
            id_quarto = int(tabela.item(selecionado[0], "values")[0])
            quarto = banco.quartos.buscar(id_quarto)
            TelaAtualizar(janela, telaPrincipal, banco, quarto, pesquisar)
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    def apagar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um quarto para apagar.")
            return

        if not messagebox.askyesno("Confirmação", "Deseja realmente apagar este quarto?"):
            return

        try:
            id_quarto = int(tabela.item(selecionado[0], "values")[0])
            banco.quartos.apagar(id_quarto)
            messagebox.showinfo("Sucesso", "Quarto apagado!")
            pesquisar()
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    pesquisar()

    botaoCadastrar = ctk.CTkButton(
        FrameBotoes,
        text="Cadastrar",
        width=145,
        height=38,
        corner_radius=8,
        fg_color="#4b3c29",
        hover_color="#72583d",
        command=lambda: telacadastro(janela, telaPrincipal, banco, pesquisar),
    )
    botaoCadastrar.pack(side="top", pady=8)

    botaoPesquisar = ctk.CTkButton(
        FrameBotoes,
        text="Pesquisar",
        width=145,
        height=38,
        corner_radius=8,
        fg_color="#4b3c29",
        hover_color="#72583d",
        command=pesquisar,
    )
    botaoPesquisar.pack(side="top", pady=8)

    botaoAtualizar = ctk.CTkButton(
        FrameBotoes,
        text="Atualizar",
        width=145,
        height=38,
        corner_radius=8,
        fg_color="#4b3c29",
        hover_color="#72583d",
        command=atualizar,
    )
    botaoAtualizar.pack(side="top", pady=8)

    botaoApagar = ctk.CTkButton(
        FrameBotoes,
        text="Apagar",
        width=145,
        height=38,
        corner_radius=8,
        fg_color="#4b3c29",
        hover_color="#72583d",
        command=apagar,
    )
    botaoApagar.pack(side="top", pady=8)

    voltar = ctk.CTkButton(
        FrameBotoes,
        text="Voltar",
        width=140,
        height=35,
        corner_radius=8,
        fg_color="#72583d",
        hover_color="#4b3c29",
        command=lambda: Voltar(telaPrincipal, MenuPrincipal),
    )
    voltar.pack(side="top", pady=5)