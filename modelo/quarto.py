from .entidade import Entidade

class Quarto(Entidade):
    def __init__(self, id_quarto=None, numero=0, tipo='', preco=0.0, ocupado=False):
        super().__init__(id_quarto)
        self.numero = numero
        self.preco = preco
        self.tipo = tipo
        self.ocupado = ocupado

    def __str__(self):
        status = "Ocupado" if self.ocupado else "Livre"
        return f'''
        ID: {self.id}
        DISPONIBILIDADE: [{status}]
        NUMERO DO QUARTO: [{self.numero}]
        TIPO DO QUARTO: {self.tipo}
        PREÇO POR DIA: R${self.preco:.2f}
        '''