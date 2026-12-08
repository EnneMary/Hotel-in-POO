import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from modelo.reserva import Reserva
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


def telacadastro(janela, tela, banco, ao_voltar=None):
    tela.pack_forget()

    telaCadastro = ctk.CTkFrame(janela, corner_radius=15, fg_color="#ffffff", width=440, height=420)
    telaCadastro.pack(expand=True, padx=30, pady=30)
    telaCadastro.pack_propagate(False)

    texto = ctk.CTkLabel(telaCadastro, text="Cadastro Reservas", font=("Arial", 20, "bold"), text_color="#4b3c29", pady=10)
    texto.place(relx=0.5, rely=0.12, anchor="center")

    textoHospede = ctk.CTkLabel(telaCadastro, text="ID do Hóspede:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoHospede.place(relx=0.10, rely=0.28, anchor="w")

    inputHospede = ctk.CTkEntry(telaCadastro, corner_radius=8, width=150, placeholder_text="Ex: 1")
    inputHospede.place(relx=0.54, rely=0.28, anchor="w")

    textoQuarto = ctk.CTkLabel(telaCadastro, text="ID do Quarto:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoQuarto.place(relx=0.10, rely=0.41, anchor="w")

    inputQuarto = ctk.CTkEntry(telaCadastro, corner_radius=8, width=150, placeholder_text="Ex: 1")
    inputQuarto.place(relx=0.54, rely=0.41, anchor="w")

    textoDias = ctk.CTkLabel(telaCadastro, text="Quantidade de dias:", font=("Arial", 11, "bold"), text_color="#4b3c29")
    textoDias.place(relx=0.10, rely=0.54, anchor="w")

    inputDias = ctk.CTkEntry(telaCadastro, corner_radius=8, width=150, placeholder_text="Ex: 3")
    inputDias.place(relx=0.54, rely=0.54, anchor="w")

    def cadastrar():
        try:
            id_hospede = int(inputHospede.get().strip())
            id_quarto = int(inputQuarto.get().strip())
            dias = int(inputDias.get().strip())
        except ValueError:
            messagebox.showerror("Erro", "Preencha todos os campos com números inteiros válidos.")
            return

        if dias <= 0:
            messagebox.showwarning("Aviso", "A quantidade de dias deve ser maior que zero.")
            return

        try:
            hospede = banco.hospedes.buscar(id_hospede)
        except PersistenceException:
            messagebox.showwarning("Aviso", f"Hóspede com ID {id_hospede} não encontrado.")
            return

        try:
            quarto = banco.quartos.buscar(id_quarto)
        except PersistenceException:
            messagebox.showwarning("Aviso", f"Quarto com ID {id_quarto} não encontrado.")
            return

        if quarto.ocupado:
            messagebox.showwarning("Aviso", f"O quarto {quarto.numero} já está ocupado.")
            return

        estado_anterior_quarto = quarto.ocupado
        try:
            novaReserva = Reserva(None)
            novaReserva.adicionarQuarto(hospede.id, quarto.numero, dias)

            quarto.ocupado = True
            banco.quartos.atualizar(quarto)
            banco.reservas.salvar(novaReserva)
        except PersistenceException as erro:
            quarto.ocupado = estado_anterior_quarto
            try:
                banco.quartos.atualizar(quarto)
            except PersistenceException:
                pass
            messagebox.showerror("Erro", f"Não foi possível concluir a reserva: {erro}")
            return

        messagebox.showinfo("Sucesso", f"Reserva cadastrada para {hospede.nome}!")
        inputHospede.delete(0, "end")
        inputQuarto.delete(0, "end")
        inputDias.delete(0, "end")

    cadastro = tk.Button(telaCadastro, text="Cadastrar", font=("Arial", 10, "bold"), command=cadastrar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.5, rely=0.72, anchor="center")

    voltar = tk.Button(telaCadastro, text="Voltar", command=lambda: Voltar(telaCadastro, tela, ao_voltar), bg="#f7ecde", font=("Arial", 10, "bold"), padx=20, pady=10)
    voltar.place(relx=0.5, rely=0.88, anchor="center")


def MenuReserva(janela, MenuPrincipal, banco):
    janela.title("Hotel - Reservas")
    janela.geometry("900x500")
    janela.configure(bg="#4b3c29")

    MenuPrincipal.pack_forget()

    telaPrincipal = tk.Frame(janela, bg="#4b3c29")
    telaPrincipal.pack(fill="both", expand=True, padx=10, pady=10)

    FrameBotoes = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="#f7ecde", width=180)
    FrameBotoes.pack(side="left", fill="y", padx=(0, 10))
    FrameBotoes.pack_propagate(False)

    titulo = ctk.CTkLabel(FrameBotoes, text="RESERVAS", font=("Arial", 20, "bold"), text_color="#4b3c29")
    titulo.pack(pady=(30, 25))

    FramePesquisa = ctk.CTkFrame(telaPrincipal, corner_radius=15, fg_color="white")
    FramePesquisa.pack(side="right", fill="both", expand=True)

    tituloPesquisa = ctk.CTkLabel(FramePesquisa, text="Gerenciamento de reservas", font=("Arial", 22, "bold"), text_color="#4b3c29")
    tituloPesquisa.pack(pady=(20, 15))

    entrada = ctk.CTkEntry(FramePesquisa, placeholder_text="Digite ID ou nome do hóspede...", width=300, height=35)
    entrada.pack(pady=5)
    entrada.bind("<Return>", lambda event: pesquisar())

    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    colunas = ("id", "hospede", "quartos", "dias", "total")
    tabela = ttk.Treeview(FrameTabela, columns=colunas, show="headings", height=10)
    tabela.heading("id", text="ID")
    tabela.heading("hospede", text="Hóspede")
    tabela.heading("quartos", text="Quarto(s)")
    tabela.heading("dias", text="Diárias")
    tabela.heading("total", text="Total")

    tabela.column("id", width=45, anchor="center")
    tabela.column("hospede", width=180)
    tabela.column("quartos", width=90, anchor="center")
    tabela.column("dias", width=70, anchor="center")
    tabela.column("total", width=100, anchor="center")
    tabela.pack(fill="both", expand=True)
    _habilitar_ordenacao(tabela, colunas)

    def pesquisar():
        for item in tabela.get_children():
            tabela.delete(item)

        termo = entrada.get().strip().lower()
        try:
            reservas = banco.reservas.carregar()
        except PersistenceException:
            return

        for reserva in reservas:
            nomes_hospedes = []
            quartos_nums = []

            for item in reserva.itemreserva:
                try:
                    hospede = banco.hospedes.buscar(item.id_hospede)
                    if hospede.nome not in nomes_hospedes:
                        nomes_hospedes.append(hospede.nome)
                except PersistenceException:
                    rotulo_id = f"ID {item.id_hospede}"
                    if rotulo_id not in nomes_hospedes:
                        nomes_hospedes.append(rotulo_id)

                quartos_nums.append(str(item.numero_quarto))

            nome_hospede = ", ".join(nomes_hospedes)
            numeros_quartos = ", ".join(quartos_nums)
            dias = reserva.calcularTotalDiarias()

            try:
                total = reserva.calcularPrecoTotal(banco.quartos)
            except PersistenceException:
                total = 0.0

            if termo in str(reserva.id).lower() or termo in nome_hospede.lower():
                tabela.insert(
                    "",
                    "end",
                    values=(reserva.id, nome_hospede, numeros_quartos, dias, f"R$ {total:.2f}"),
                )

    def atualizar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma reserva!")
            return

        try:
            id_reserva = int(tabela.item(selecionado[0], "values")[0])
            reserva = banco.reservas.buscar(id_reserva)
            if not reserva.itemreserva:
                messagebox.showwarning("Aviso", "Essa reserva não possui itens para atualizar.")
                return

            reserva.itemreserva[0].dias += 1
            banco.reservas.atualizar(reserva)
            messagebox.showinfo("Sucesso", "Reserva atualizada (+1 diária)!")
            pesquisar()
        except (ValueError, PersistenceException) as erro:
            messagebox.showerror("Erro", str(erro))

    def apagar():
        selecionado = tabela.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma reserva!")
            return

        if not messagebox.askyesno("Confirmação", "Deseja realmente apagar esta reserva?"):
            return

        try:
            id_reserva = int(tabela.item(selecionado[0], "values")[0])
            reserva = banco.reservas.buscar(id_reserva)

            try:
                quartos_cadastrados = banco.quartos.carregar()
            except PersistenceException:
                quartos_cadastrados = []

            for item in reserva.itemreserva:
                for quarto in quartos_cadastrados:
                    if quarto.numero == item.numero_quarto:
                        quarto.ocupado = False
                        banco.quartos.atualizar(quarto)
                        break

            banco.reservas.apagar(id_reserva)
            messagebox.showinfo("Sucesso", "Reserva apagada!")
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