from .entidade import Entidade
from .itemreserva import ItemReserva


class Reserva(Entidade):

    def __init__(self, id_reserva=None):
        super().__init__(id_reserva)
        self.itemreserva = []

    def adicionarQuarto(self, id_hospede, numero_quarto, dias):
        item = ItemReserva(id_hospede, numero_quarto, dias)
        self.itemreserva.append(item)

    def calcularPrecoTotal(self, dao_quartos):
        total = 0.0
        quartos = dao_quartos.carregar()

        for item in self.itemreserva:
            for quarto in quartos:
                if quarto.numero == item.numero_quarto:
                    total += float(quarto.preco) * item.dias
                    break

        return total

    def calcularTotalDiarias(self):
        return sum(item.dias for item in self.itemreserva)

    def __str__(self):
        return f'''
        ID RESERVA: {self.id}
        TOTAL DE DIÁRIAS: {self.calcularTotalDiarias()}
        '''