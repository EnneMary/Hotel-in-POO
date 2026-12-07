import tkinter as tk
import customtkinter as ctk
from dados.Banco import Banco
from tkinter import ttk, messagebox
from modelo.reserva import Reserva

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
            messagebox.showerror("Erro", "Preencha todos os campos com números válidos.")
            return

        if dias <= 0:
            messagebox.showwarning("Aviso", "A quantidade de dias deve ser maior que zero.")
            return

        hospede = banco.hospedes.buscar(id_hospede)
        if hospede is None:
            messagebox.showwarning("Aviso", f"Hóspede com ID {id_hospede} não encontrado.")
            return

        quarto = banco.quartos.buscar(id_quarto)
        if quarto is None:
            messagebox.showwarning("Aviso", f"Quarto com ID {id_quarto} não encontrado.")
            return

        if quarto.ocupado:
            messagebox.showwarning("Aviso", f"O quarto {id_quarto} já está ocupado.")
            return

        novaReserva = Reserva(None, hospede)
        novaReserva.adicionarQuarto(quarto, dias)

        # Marca o quarto como ocupado e salva no arquivo de quartos
        quarto.ocupado = True
        banco.quartos.persistir()

        # Salva a reserva
        banco.reservas.salvar(novaReserva)
        messagebox.showinfo("Sucesso", f"Reserva cadastrada para {hospede.nome}!")

        inputHospede.delete(0, "end")
        inputQuarto.delete(0, "end")
        inputDias.delete(0, "end")

    cadastro = tk.Button(telaCadastro, text="Cadastrar", font=("Arial", 10, "bold"), command=cadastrar, bg="#f7ecde", padx=20, pady=10)
    cadastro.place(relx=0.5, rely=0.72, anchor="center")

    voltar = tk.Button(telaCadastro, text="Voltar", command=lambda: Voltar(telaCadastro, tela, ao_voltar), bg="#f7ecde", font=('Arial', '10', 'bold'), padx=20, pady=10)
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

    FrameTabela = ctk.CTkFrame(FramePesquisa, fg_color="transparent")
    FrameTabela.pack(fill="both", expand=True, padx=20, pady=15)

    tabela = ttk.Treeview(FrameTabela, columns=("id", "hospede", "quartos", "dias", "total"), show="headings", height=10)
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

    def carregar_na_tabela(termo=""):
        for item in tabela.get_children():
            tabela.delete(item)

        reservas = banco.reservas.carregar()
        for reserva in reservas:
            ids_quartos = ", ".join(str(item.quarto.id) for item in reserva.itemreserva)
            total_diarias = sum(item.dias for item in reserva.itemreserva)
            preco_total = reserva.calcularprecoTotal()

            if (
                termo in str(reserva.id).lower()
                or termo in reserva.hospede.nome.lower()
                or termo in ids_quartos.lower()
            ):
                tabela.insert(
                    "",
                    "end",
                    values=(reserva.id, reserva.hospede.nome, ids_quartos, total_diarias, f"R$ {preco_total:.2f}")
                )

    def pesquisar():
        carregar_na_tabela(entrada.get().strip().lower())

    def atualizar():
        selecionado = tabela.selection()
        if not selecionado:
            return
        id_reserva = int(tabela.item(selecionado[0], "values")[0])
        reserva = banco.reservas.buscar(id_reserva)
        if reserva and reserva.itemreserva:
            # Adiciona +1 diária ao primeiro quarto da reserva ao clicar em Atualizar
            reserva.itemreserva[0].dias += 1
            banco.reservas.persistir()
            pesquisar()

    def apagar():
        selecionado = tabela.selection()
        if not selecionado:
            return
        id_reserva = int(tabela.item(selecionado[0], "values")[0])
        reserva = banco.reservas.buscar(id_reserva)
        if reserva:
            # Libera os quartos vinculados a esta reserva
            for item in reserva.itemreserva:
                item.quarto.ocupado = False
            banco.quartos.persistir()

            banco.reservas.entidades.remove(reserva)
            banco.reservas.persistir()
            pesquisar()

    carregar_na_tabela()

    botaoCadastrar = ctk.CTkButton(FrameBotoes, text="Cadastrar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=lambda: telacadastro(janela, telaPrincipal, banco, carregar_na_tabela))
    botaoCadastrar.pack(side="top", pady=8)
    botaoPesquisar = ctk.CTkButton(FrameBotoes, text="Pesquisar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=pesquisar)
    botaoPesquisar.pack(side="top", pady=8)
    botaoAtualizar = ctk.CTkButton(FrameBotoes, text="Atualizar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=atualizar)
    botaoAtualizar.pack(side="top", pady=8)
    botaoApagar = ctk.CTkButton(FrameBotoes, text="Apagar", width=145, height=38, corner_radius=8, fg_color="#4b3c29", hover_color="#72583d", command=apagar)
    botaoApagar.pack(side="top", pady=8)
    voltar = ctk.CTkButton(FrameBotoes, text="Voltar", width=140, height=35, corner_radius=8, fg_color="#72583d", hover_color="#4b3c29", command=lambda: Voltar(telaPrincipal, MenuPrincipal))
    voltar.pack(side="top", pady=5)