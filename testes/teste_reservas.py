import os
import unittest
from dados.entidadeDAO import EntidadeDAO
from dados.persistence_exception import PersistenceException
from modelo.reserva import Reserva


class TestReserva(unittest.TestCase):
    def setUp(self):
        self.arquivo = "teste_reservas.txt"
        if os.path.exists(self.arquivo):
            os.remove(self.arquivo)

        self.dao = EntidadeDAO(Reserva, self.arquivo)

        self.r1 = Reserva(1)
        self.r1.adicionarQuarto(1, 101, 2)

        self.r2 = Reserva(2)
        self.r2.adicionarQuarto(2, 102, 4)

        self.dao.salvar(self.r1)
        self.dao.salvar(self.r2)

    def tearDown(self):
        if os.path.exists(self.arquivo):
            os.remove(self.arquivo)

    # SALVAR
    def test_salvar_novo(self):
        r3 = Reserva(3)
        r3.adicionarQuarto(1, 103, 5)
        self.dao.salvar(r3)

        achou = self.dao.buscar(3)
        self.assertEqual(achou.calcularTotalDiarias(), 5)

    def test_salvar_id_repetido(self):
        r_repetida = Reserva(1)
        r_repetida.adicionarQuarto(2, 105, 1)
        qtd_antes = len(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.salvar(r_repetida)

        self.assertEqual(len(self.dao.entidades), qtd_antes)
        self.assertEqual(self.dao.buscar(1).calcularTotalDiarias(), 2)

    # ATUALIZAR
    def test_atualizar_nao_existe(self):
        r_fake = Reserva(99)
        r_fake.adicionarQuarto(1, 101, 3)
        antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.atualizar(r_fake)

        self.assertEqual(self.dao.entidades, antes)

    def test_atualizar_existe(self):
        r1_nova = Reserva(1)
        r1_nova.adicionarQuarto(1, 101, 6)
        self.dao.atualizar(r1_nova)

        achou = self.dao.buscar(1)
        self.assertEqual(achou.calcularTotalDiarias(), 6)

    # APAGAR
    def test_apagar_nao_existe(self):
        antes = set(self.dao.entidades)

        with self.assertRaises(PersistenceException):
            self.dao.apagar(99)

        self.assertEqual(self.dao.entidades, antes)

    def test_apagar_existe(self):
        removida = self.dao.apagar(2)

        self.assertEqual(removida, self.r2)
        with self.assertRaises(PersistenceException):
            self.dao.buscar(2)

    # BUSCAR
    def test_buscar_nao_existe(self):
        with self.assertRaises(PersistenceException):
            self.dao.buscar(99)

    def test_buscar_existe(self):
        achou = self.dao.buscar(1)
        self.assertEqual(achou, self.r1)
        self.assertEqual(achou.calcularTotalDiarias(), 2)


if __name__ == "__main__":
    unittest.main()