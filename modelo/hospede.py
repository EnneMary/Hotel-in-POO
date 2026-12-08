# subclasse 1

from .entidade import Entidade


class Hospede(Entidade):
    def __init__(self, id_hospede=None, nome='', cpf='', idade=0):
        super().__init__(id_hospede)  # chama o id da classe mae
        self.nome = nome
        self.cpf = cpf
        self.idade = idade

    @staticmethod
    def verificaIdade(idade):
        return idade >= 18

    def __str__(self):
        return f'''
        ID: {self.id}
        NOME: {self.nome}
        CPF: {self.cpf}
        IDADE: {self.idade}
        '''