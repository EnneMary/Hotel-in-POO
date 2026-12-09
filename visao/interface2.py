import tkinter as tk
from visao import menuhospede, menuquarto, menureserva
from dados.Banco import Banco
from dados.persistence_exception import PersistenceException


def TelaPrincipal():
    banco = Banco()

    janela = tk.Tk()
    janela.title("Hotel")
    janela.geometry("600x400")

    FundoMarrom = tk.Frame(janela, bg="#4b3c29")
    FundoMarrom.pack(fill="both", expand=True)

    menu_branco = tk.Frame(FundoMarrom, bg="#f7ecde")
    menu_branco.place(relx=0, rely=0, width=200, relwidth=0.1, relheight=1, anchor="nw")

    texto = tk.Label(FundoMarrom,text="Bem vindo ao Hotel!",bg="#4b3c29",font=("Arial", 20, "italic", "bold"),fg="#f7ecde",padx=20,pady=10)
    texto.place(relx=0.45, rely=0.8, anchor="nw")

    def AcaoFechar():
        try:
            banco.hospedes.persistir()
            banco.quartos.persistir()
            banco.reservas.persistir()
        except PersistenceException:
            pass
        janela.destroy()

    def ConfigHospedes():
        menuhospede.MenuHospede(janela, FundoMarrom, banco)

    def ConfigQuartos():
        menuquarto.MenuQuarto(janela, FundoMarrom, banco)

    def ConfigReservas():
        menureserva.MenuReserva(janela, FundoMarrom, banco)

    botao_h = tk.Button(menu_branco,text="Hospede",command=ConfigHospedes,bg="#f7ecde",font=("Arial", 10, "bold"), padx=70, pady=20,)
    botao_h.place(relx=0.1, rely=0.3, anchor="w")
    botao_q = tk.Button(menu_branco,text="Quarto",command=ConfigQuartos,bg="#f7ecde",font=("Arial", 10, "bold"),padx=70,pady=20,)
    botao_q.place(relx=0.1, rely=0.5, anchor="w")
    botao_r = tk.Button(menu_branco,text="Reserva",command=ConfigReservas,bg="#f7ecde",font=("Arial", 10, "bold"),padx=70,pady=20,)
    botao_r.place(relx=0.1, rely=0.7, anchor="w")
    janela.protocol("WM_DELETE_WINDOW", AcaoFechar)
    janela.mainloop()


if __name__ == "__main__":
    TelaPrincipal()